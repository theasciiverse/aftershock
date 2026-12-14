#!/bin/sh
# Records the catalog preview, asciiverse/aftershock.cast: 100x30, sound
# off, in Mosaic (PICTURE sets another picture, PICTURE=--video=half for
# half blocks; the game itself still starts in half blocks).
# The prequel's first level, flown by asciiverse/pilot.py: out of the pool,
# down the cave past the dogs and soldiers, through the doors into the
# base and a fight in the room with the round windows. God mode and the
# rocket launcher come through AFTERSHOCK_CMD_INGAME, with the notify lines
# off so the console commands do not show. The pilot steers by the
# player's position in the session log, ten states a second
# (AFTERSHOCK_STATE_EVERY=6); the waypoints are map units, picked from the
# map drawn from above.
# Runs asciinema in a detached tmux pane; a throwaway state folder keeps
# real settings and saves untouched. Re-encode afterwards:
#
#   make && sh tools/build-data.sh && sh asciiverse/record-preview.sh
#   python3 asciiverse/recast.py build/raw.cast asciiverse/aftershock.cast 6 24
#   (then set the header's "command" to "aftershock": asciinema writes the full path)
set -eu
cd "$(dirname "$0")/.."
out=build/raw.cast
tmp=$PWD/build/rec-state
rm -rf "$tmp"; mkdir -p "$tmp"
trap 'tmux -L asrec kill-server 2>/dev/null || true; rm -rf "$tmp"' EXIT
rm -f "$out"
picture=${PICTURE:---video=chafa --symbols=mosaic}
tmux -L asrec new-session -d -s rec -x 100 -y 30 \
  "env -i PATH=/usr/bin:/bin:/snap/bin HOME=$tmp XDG_STATE_HOME=$tmp USER=player LOGNAME=player \
     TERM=xterm-256color COLORTERM=truecolor LANG=C.UTF-8 \
     AFTERSHOCK_CMD='map lq_e0m1' AFTERSHOCK_STATE_EVERY=6 \
     AFTERSHOCK_CMD_INGAME='con_notifytime 0; god; give 7; give r 60; wait; wait; wait; impulse 7' \
   asciinema rec --window-size 100x30 --idle-time-limit 2 \
     --capture-env TERM,COLORTERM,LANG --title 'Aftershock' \
     --command '$PWD/build/aftershock $picture --no-sound --mouse=none --no-pad --log=$tmp/session.log' $out"
sleep 4
# x,y walks there (,f firing now and then); aim:x,y turns to a point;
# fire:N shoots N times; look:DEG turns to a heading; wait:S stands still
route="1045,2214; 1240,1900; 1230,1500; 1200,1300,f; aim:760,1150; fire:2"
route="$route; 950,1200,f; 800,1140,f; 700,1050,f; 650,900; 650,780; 650,640,f"
route="$route; aim:768,560; fire:3; 500,560,f; aim:900,560; fire:3"
route="$route; 850,520,f; aim:400,600; fire:2; 600,600; look:0; wait:3"
python3 asciiverse/pilot.py asrec rec "$tmp/session.log" "$route"
tmux -L asrec send-keys -t rec F10; sleep 2
grep -a "state:" "$tmp/session.log" | tail -1 | grep -o "kills=[0-9/]*" || true
ls -la "$out"
