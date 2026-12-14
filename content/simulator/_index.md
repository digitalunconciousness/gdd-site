+++
title = "Simulator"
empty = "The list of simulated faults is still being written."
+++
The Arcade Cabinet Fault Simulator runs Centipede in MAME and is meant to let you break it: a stuck
pin, an open trace, a dried filter cap, a dirty trackball roller. You'd see what the fault does to
the game and at the probe points, without touching a real board. It's for training, and for
reproducing a real cabinet's fault before pulling the cabinet apart.

## Where it stands, honestly

The repository's wiki marks phases 0 to 9 complete. A review on 2026-11-09 found that most of the
faults never reached the running game. MAME's Centipede driver doesn't use MAME's netlist solver,
so the pin faults on the sync generator and the address decoder, and the bad-RAM-cell faults, only
ever ran in standalone netlist test harnesses. The interface could show a changed waveform while
the game played on untouched.

| What | Reaches the running game? |
|---|---|
| A stuck RAM cell, set from the MAME plugin | yes |
| Pin faults on the sync generator and address decoder | no: the netlist test harness only |
| CRT effects | a picture overlay only; the game logic is untouched |
| Power supply, trackball, audio and coin models | not verified |
| The desktop app (Linux only) | no run from a fresh checkout recorded yet |

## What's next

A new plan (v0.3) moves faults to the emulated bus and device interfaces inside MAME, and a fault
only counts once a headless test shows it changes the running game (the picture, RAM, sound or
inputs) the way the real fault does. It also plans a native app for Windows and Linux, and a
cabinet pack format so other people can add games. None of that has started yet.

The repository is the reference:
[install guide](https://github.com/digitalunconciousness/arcade-cabinet-simulator/blob/main/docs/INSTALL.md),
[the wiki](https://github.com/digitalunconciousness/arcade-cabinet-simulator/tree/main/wiki).

## What you bring

A Centipede ROM set you own. No ROMs, manuals or board scans ship with the simulator, and none
appear on this site. MAME is pinned to one upstream release (mame0289), and every release's notes
say which.
