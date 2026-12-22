+++
title = "Corner lifting after the plate change"
date = 2026-09-26
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Bottom right corner adhesion issue" chat. The outcome wasn't recorded.*
- Symptom: one corner of the part lifts in the first layers, wherever it sits on the bed. The plate cover had just been
  replaced and the levelling knobs tightened; the mesh was about a month old.
- Read: a fault that follows the part's corner points at cooling or drafts, not levelling. The new plate still
  invalidates the old mesh.
- Plan: wash the plate, heat-soak 10 min, tram the corners at temperature, `G29` + `M500`, `M420 S1 Z10` after `G28` in
  Orca's start G-code. In Orca: no fan for the first 3 layers, mouse ears, 20 mm/s first layer, 80 °C bed for PETG.
  Cardboard enclosure as a draft test; 2-3 mm corner radii in the SCAD later.
