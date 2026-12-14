# Roadmap

Versions stay 0.x.0 until the whole game is in. 0.2.0 is the first
release (2026-11-27), Linux x86-64 and ARM64; 0.3.1 (2026-11-28) adds
macOS (x86-64 and ARM64) and Windows (x86-64).

## 0.1.0, first light
- [x] OmaQuake's frontend on the libretro tyrquake core, LibreQuake's data,
      our own game folder over it, no id data searched for
- [x] Our half-block backend: truecolour, changed cells only, synchronised
      output, sized to the terminal, the default
- [x] Keyboard: kitty key releases, plus doom-ascii's hold timings and real
      typing on plain terminals
- [x] Keyboard-first bindings with autoaim
- [x] LibreQuake's start map and episode 0 load and play
- [x] Sound off unless `--sound`
- [x] Saves and settings in `$XDG_STATE_HOME/aftershock`, session log
- [x] `make CHAFA=0`: the shippable build, no chafa linked

## 0.2.0, readable and ours (released 2026-11-27)
- [x] HUD, centre messages and notify lines as real terminal text
- [x] Menus and console as terminal text
- [x] Identity: Aftershock in menus, title, messages and endings; no id
      names or texts shown (text table, our own quit prompts and level
      lists)
- [x] Family-friendly by default: debris and sparks, clean obituaries,
      `av_gore 1` for the originals
- [x] Credits on the Help page, in the README and the store draft
- [x] Gamepad (Linux /dev/input), untested with a real pad
- [x] Our own terminal frontend, written clean room (GPL-2.0-or-later)
- [x] Release archives: libc and libm only, chafa linked in, ALSA loaded
      when sound starts
- [x] Our own sextant mode
- [x] Every real LibreQuake map loads (BSP2, FitzQuake protocol,
      non-fatal object errors)

## 0.3.0, credits, a title of our own, every map checked
- [x] 100x30 .cast preview, a fight
- [x] Our own terminal frontend, written clean room from
      docs/FRONTEND-SPEC.md: the program is GPL-2.0-or-later
- [x] QuakeC built from source with gmqcc; texts and gore defaults in it
- [x] A credits screen of its own in the menu
- [x] Title graphics (conback) of our own
- [x] LibreQuake's episodes 1 to 4 checked by machine
      (tools/check-maps.py, docs/MAP-CHECK.txt): all 30 maps load, run
      and lead on to the next; fixed on the way: the slime sound, a
      false "Bad surface extents" error on every map, a stray path corner

## 0.3.1, macOS and Windows
- [x] Release workflow (Linux static, macOS, Windows): macOS x86-64 and
      ARM64 built on macos-15, Windows x86-64 built with MinGW-w64, each
      smoke-tested on the first map (the Windows build under wine)
- [x] The frontend's platform layer: termios on Linux and macOS, the
      console in VT mode on Windows
- [x] Sound on macOS and Windows through miniaudio

## 0.4.0, Mosaic
- [x] Mosaic picture (Options, Video, Picture, after Sextants;
      `--video=chafa --symbols=mosaic`): chafa with blocks, quadrants,
      sextants and the diagonal wedges only, picture number 7

## Later
- [ ] Play episodes 1 to 4 through by hand and fix what turns up
- [ ] An octant mode (Unicode 16) once terminals draw octants widely
- [ ] Windows on ARM64 natively (it runs the x86-64 build emulated)
- [ ] A gamepad on macOS and Windows (Linux reads /dev/input)
