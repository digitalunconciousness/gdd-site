+++
title = "GATBOX named and documented; master guide and terminal mockup"
date = 2026-07-15
projects = ["gatbox"]
modules = ["rail"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Kat Box CyberDeck" chat. The journal dates the rename decision to June; this is when
the files were rebranded.*
- GATBOX: the Atari C.A.T. it succeeds, the Spanish *gato*, and the supergun at its heart. Unit tag GDD-GAT/01.
- Written: `gatbox-master-guide.html` (15 sections, purchase tracker, SVG schematics, phased plan, BOM),
  `gatbox-terminal.html` (dashboard mockup), `gatbox_stick_injector.cpp` (Pico USB-host → JAMMA controls),
  `gatbox-pi5-starter.md`, and a CLAUDE.md. Every file rebranded from CATBOX / GBX-CAT.
- CORRECTION carried into every file: Pi 5 GPIO is 3.3V only, never 5V-tolerant.
- Hardware picks in the guide: UT61E original (ES51922) + UT-D02, InfiRay P2 Pro, UUGear MEGA4, MAK Strike V3, GBS-Control,
  ADALM2000, a CC/CV buck for the board's own 5V.
