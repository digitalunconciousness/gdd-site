+++
title = "Scope widened to the whole cabinet"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Arcade board fault simulation program" (2026-07-13).*
*Dated from the chat's last update.*
- Said I want to emulate the entire cabinet and break it virtually, both to track down the fault in a real machine and for a random-fault practice mode. For Centipede: the screen, the boards, the coin mechs, the lights.
- Approach (Claude): netlist only the PCB. Everything else gets a behavioral model with named fault states. A "cabinet bus" carries power rails (AC, +5V, +12V, sometimes -5V), signal lines (video, sync, audio, trackball quadrature, buttons, coin pulses) and mechanical events. The rail list is generic, not from a Centipede manual.
- Peripheral fault lists: Wells-Gardner 19K6100 CRT with 8-10 named categories done as BGFX shaders; PSU chain (transformer, bridge, filter caps, regulators); the 4.5 in. Atari trackball as two optical encoders (dead opto, dirty roller, seized bearing, failed quadrature phase, encoder cap); coin mech state machine; Fire, Start1 and Start2; marquee fluorescent and ballast; audio amp and speaker; harness opens, shorts and high-resistance pins.
- Training mode: JSON scenarios with backstory and diagnosis path, realism weighting, scoring by probe order, hints, multi-fault cases.
- Estimate: add 6-9 months, about 12-18 months total.
- DECIDED: go cabinet-first (I asked for the plan rewritten that way). Centipede stays first because we just did a major refit of its board and have data from it.
- NEXT: the cabinet-first plan, plus a read on porting other machines such as Area 51.
