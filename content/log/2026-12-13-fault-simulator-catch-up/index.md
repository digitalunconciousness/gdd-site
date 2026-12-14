+++
title = "Fault simulator catch-up"
date = 2026-12-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the arcade-cabinet-simulator repository (README, wiki, commit history). Per the site's
projects plan, one catch-up entry with the phase table, no backdated entry per phase: the wiki's phase pages were all
added on 2026-04-30 and 2026-05-01, so the history can't date each phase.*
- What it is: a whole **Centipede** cabinet simulated inside MAME (board logic as netlists, behavioural models for the
  PSU, monitor, trackball, coin mech and audio), with faults injected anywhere, for training and for narrowing down a
  fault on a real cabinet. Commits ran from 2026-04-29 to 2026-06-15 and picked up again on 2026-12-13.
- Phases, as the wiki marks them:

  | Phase | What | Status |
  |---|---|---|
  | 0 | Bootstrap | complete |
  | 1 | Fault buffer device and preprocessor | complete |
  | 2 | Sync generator netlist | complete |
  | 3 / 3.5 | Cabinet bus and UI / MAME bridge | complete |
  | 4 | PSU and peripherals | complete |
  | 5 / 5.5 | Address decoder / RAM with cell-level faults | complete |
  | 6 | CRT, trackball and audio | complete |
  | 7 | Cabinet UI and training mode (vertical-slice demo) | complete |
  | 8 | Schematic board packages and training surfaces | complete |
  | 9 | Desktop app (Tauri), releases | complete per the wiki |
  | 10 | 3D cabinet digital twin | planned |
  | 11 | Interactive technician workflow | planned |
  | 12 | Physical prototype and parts plan | planned |

- CAVEAT: the wiki marks phase 9 complete, but a later commit says the desktop app wasn't showing MAME's output. A run
  from a fresh checkout, with its record kept, comes before any page or post points people at a release.
- Today (PR #1): MAME pinned to `mame0289` and named in every release; home paths and the personal author line out of
  the tracked files; build output and saved CI runs no longer tracked.
- NEXT: the newer MAME plugin the app talks to (it exists only locally), the privacy check and a licence, and a recorded
  run.
