+++
title = "KiCad plan for the Centipede net map"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Importing centipede arcade board into KiCAD" (2026-07-13).*
*Dated from the chat's last update.*
- Asked whether a KiCad schematic of the Centipede board already exists. None found; the repro scene makes JAMMA adapters and multicarts, not full logic boards. Source to transcribe from: the Atari DP-182-01 schematic package (Centipede/Millipede/Missile Command) and a separate 600 dpi Centipede scan, both raster PDFs on the Internet Archive.
- Key finding: KiCad's simulator is ngspice, which can't run a 6502 executing ROM code plus a POKEY. So KiCad is the net map (what connects to what) and MAME's `centiped` driver stays the engine. Pipeline: Atari schematic, KiCad capture, netlist export, behavioral fault layer over MAME, symptom output.
- Symbol libraries: Alarm-Siren `6502-kicad-library` (add `65xx-library.kicad_sym` directly; the chat said the PCM zip threw `metadata.json` errors for some people on KiCad 9/10). sjgray `cbm-kicad-lib`: `CBM.lib` has the 2114, the 2316/2332/2364 ROMs and the 6502; `CBM-STEVE.lib` has 27C512-type EPROMs. Both are legacy `.lib`, so accept KiCad's migration to `.kicad_sym`. 74-series, passives and the edge connector come from KiCad's built-in libraries.
- Hand-made symbols needed: POKEY C012294, 40 pins, footprint `Package_DIP:DIP-40_W15.24mm` (0.6 in. DIP-40, per the chat's datasheet search, not checked here); DP8212 I/O chip.
- Install on Arch: `pacman -S kicad kicad-library kicad-library-3d`. KiCad at the time: 10.0.4 with ngspice 46. Export the KiCad XML netlist for parsing, or SPICE `.cir` for any analog sub-circuit. No PCB layout needed unless geometry should drive the Blender model.
- Alternative for my exact board revision: dev-lab `pcb-retrace`, which traces nets from top and bottom photos and exports `.net`, `.cir` and `.kicad_sch`.
- Fault-library seeds from the Lakeside Arcade Centipede repair logs: 32V line stuck high in the vertical sync circuit slices the screen horizontally; bad ROM, no boot; failing POKEY, mushrooms come down on one side only. `historicalsource/centipede` (the original game source) for modeling ROM-bit faults down to the routine.
- Got the clone command for `cbm-kicad-lib` (HTTPS and SSH).
- Decided: KiCad is the net map only and MAME is the functional engine (the pipeline in the project doc).
- Next: capture the sheets, build the POKEY symbol (Claude offered a pin map), export the netlist. No result recorded.
- Checked 2026-12-14: latest KiCad stable is 10.0.8 (released 2026-10-30) and 10.0.9 RC1 is out. Couldn't re-read the Alarm-Siren README, so its KiCad 10 support is unchecked.
