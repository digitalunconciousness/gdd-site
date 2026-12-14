+++
title = "Project status as written in the project doc"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from project doc "arcade-fault-simulator-project.md" (2026-07-13).*
*Dated from the doc's creation date.*
- KiCad capture of the DP-182-01 board underway on KiCad 10 under Arch Linux. Custom symbols created for POKEY (C012294) and DP8212.
- Blender cabinet in progress, with every fault-prone or replaceable part as its own object.
- Interim paths explored: MAME Lua stuck-bit bus injection; the MiSTer Verilog core as a gate-level alternative, not chosen.
- Fault library sources: the Lakeside Arcade Centipede repair logs, `historicalsource/centipede`, dev-lab `pcb-retrace`.
- Why it exists: I'm the tech for about 80 machines at the barcade, with no diagnostic budget. It complements my MAME-as-known-good signature-analysis workflow (dump, verify against the MAME hash, probe the delta) and the CATBOX repair cyberdeck.
- Working preferences: Arch Linux, KiCad 10, MAME built from source, C++ for the MAME patch set, git. Keep the simulator core, IPC bridge and UI decoupled.
- Contradiction: the doc says to treat plan v0.1 as the baseline, but the same chat produced v0.2 to replace it, and v0.2 is the plan in the repo (per the 2026-11-09 review).
- DECIDED: MiSTer path not chosen; the three components stay decoupled; v0.1 sent to the EE collaborator for review.
- NEXT: none recorded beyond the open work above.
