#!/usr/bin/env python3
"""Steers Aftershock through waypoints for the preview recording
(asciiverse/record-preview.sh): it reads the player's position and facing
from the session log (--log, with AFTERSHOCK_STATE_EVERY=6 for ten states
a second) and sends keys to the game's tmux pane.

pilot.py SOCKET TARGET LOG ROUTE
ROUTE: ';'-separated steps:
  x,y          walk to the point (within 48 units)
  x,y,f        walk there firing now and then
  aim:x,y      turn to face the point
  fire:N       fire N shots, one a second (holding still)
  wait:S       S seconds doing nothing
  look:DEG     turn to absolute yaw DEG
Prints a line per step: where it ended and how long it took.
"""
# SPDX-License-Identifier: GPL-2.0-or-later
import math, subprocess, sys, time, re

sock, target, log, route = sys.argv[1:5]
POS = re.compile(rb"pos=(-?\d+),(-?\d+),(-?\d+) yaw=(-?\d+)")

def key(k):
    subprocess.run(["tmux", "-L", sock, "send-keys", "-t", target, k])

f = open(log, "rb")
state = None
def poll():
    global state
    data = f.read()
    for m in POS.finditer(data):
        state = tuple(float(v) for v in m.groups())
    return state

def wrap(a):
    return (a + 180) % 360 - 180

def face(yaw_to, tol=10, limit=3.0):
    end = time.time() + limit
    while time.time() < end:
        s = poll()
        if not s:
            time.sleep(0.04); continue
        err = wrap(yaw_to - s[3])
        if abs(err) < tol:
            return True
        key("Left" if err > 0 else "Right")
        time.sleep(0.04)
    return False

def goto(x, y, fire=False, limit=12.0):
    t0 = time.time(); last_prog = time.time(); best = 1e9; n = 0; side = "a"
    while time.time() - t0 < limit:
        s = poll()
        if not s:
            time.sleep(0.04); continue
        dx, dy = x - s[0], y - s[1]
        d = math.hypot(dx, dy)
        if d < 48:
            return "ok"
        if d < best - 8:
            best = d; last_prog = time.time()
        elif time.time() - last_prog > 1.2:
            # stuck: slide sideways a little and go on
            for _ in range(10):
                key(side); time.sleep(0.04)
            side = "d" if side == "a" else "a"
            last_prog = time.time()
        want = math.degrees(math.atan2(dy, dx))
        err = wrap(want - s[3])
        if abs(err) > 25:
            key("Left" if err > 0 else "Right")
        else:
            if abs(err) > 6:
                key("Left" if err > 0 else "Right")
            key("Up")
        n += 1
        if fire and n % 25 == 0:
            key("f")
        time.sleep(0.04)
    return "timeout"

for step in [s.strip() for s in route.split(";") if s.strip()]:
    t = time.time()
    if step.startswith("aim:"):
        x, y = map(float, step[4:].split(","))
        s = poll()
        r = face(math.degrees(math.atan2(y - s[1], x - s[0])))
    elif step.startswith("look:"):
        r = face(float(step[5:]))
    elif step.startswith("fire:"):
        for _ in range(int(step[5:])):
            key("f"); time.sleep(1.0)
        r = "fired"
    elif step.startswith("wait:"):
        time.sleep(float(step[5:])); r = "waited"
    else:
        p = step.split(",")
        r = goto(float(p[0]), float(p[1]), fire=len(p) > 2)
    s = poll()
    print(f"{step:>20} -> {r} at {s[0]:.0f},{s[1]:.0f},{s[2]:.0f} yaw {s[3]:.0f} after {time.time()-t:.1f}s", flush=True)
