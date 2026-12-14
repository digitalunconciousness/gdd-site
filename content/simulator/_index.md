+++
title = "Simulator"
empty = "The list of simulated faults is still being written."
+++
The Arcade Cabinet Fault Simulator runs a Centipede cabinet in MAME and lets you break it. The
board's logic runs as netlists inside MAME, and the parts around it (power supply, monitor,
trackball, coin mech and audio) run as behavioural models. A fault can go on any pin the
simulator has instrumented, and the cabinet reacts the way a real one would: a rolling picture,
a collapsed screen, chips answering at the wrong address.

It's for two things: training, so a tech can learn what each fault looks like with nothing at
stake, and narrowing down a fault on a real cabinet, by reproducing the symptom and seeing which
faults give it.

## Where it stands

| Phases | What | Status |
|---|---|---|
| 1, 2, 5, 5.5 | Fault devices, the sync generator, the address decoder, RAM cell faults | complete |
| 3, 3.5 | The cabinet bus and the bridge to MAME | complete |
| 4, 6 | Power supply, trackball, coin mech, audio, the monitor and CRT effects | complete |
| 7, 8 | The cabinet UI, training mode, board packages | complete |
| 9 | The desktop app and its releases | marked complete; no run from a fresh checkout recorded yet |
| 10, 11, 12 | The 3D cabinet, the repair-training loop, physical parts | planned |

Until a release has been installed from scratch and that run recorded, nothing here says the
desktop app works. The project's own docs are the reference: the
[install guide](https://github.com/digitalunconciousness/arcade-cabinet-simulator/blob/main/docs/INSTALL.md)
and [the wiki](https://github.com/digitalunconciousness/arcade-cabinet-simulator/tree/main/wiki).

## What you bring

A Centipede ROM set you own. No ROMs, manuals or board scans ship with the simulator, and none
appear on this site. MAME itself is pinned to one upstream release (mame0289), and every
release's notes say which.
