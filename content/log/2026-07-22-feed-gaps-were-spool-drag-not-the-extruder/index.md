+++
title = "Feed gaps were spool drag, not the extruder"
date = 2026-07-22
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Fixing filament feed issues with Bowden tube" chat.*
- Symptom: random extrusion gaps mid-print, no gear slip, cleared by pushing the filament by hand.
- Ruled out heat creep (random timing) and clogs (cleared too easily). The aluminium extruder arm was already fitted.
- Found: prints only succeeded while the spool was turned by hand. A cardboard-bore spool on a bare steel rod with a
  washer drags harder as dust builds up, more than the Bowden extruder can pull.
- Fix: a free-spinning sleeve now; a printed 608-bearing spool holder for good. Spin test: flick the spool and it
  should coast.
