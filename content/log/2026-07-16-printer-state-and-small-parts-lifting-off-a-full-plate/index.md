+++
title = "Printer state, and small parts lifting off a full plate"
date = 2026-07-16
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from `CATBOX_PROJECT_CONTEXT.md` (2026-07-16).*
- The printer: Ender 3 Pro, Creality 4.2.7 board, self-compiled Marlin 2.1.x (2.1.2.5 config), CR Touch with a 5×5
  bilinear mesh, `M851 Z-0.85`, mesh loaded with `M420 S1` after `G28`, flow 1.025, OrcaSlicer, SD-card printing,
  Pronterface on Arch at 115200 for tethered calibration.
- Symptom: an overnight full plate of CATBOX parts: the big parts printed, the smallest ones on the lower half turned
  to spaghetti.
- Cause: not levelling. OrcaSlicer's cooling logic: tiny parts have short layer times, so the part fan runs near 100%,
  which breaks first-layer adhesion on parts with little bed contact. Same pattern as an earlier skee-ball coin-bracket
  prototype.
