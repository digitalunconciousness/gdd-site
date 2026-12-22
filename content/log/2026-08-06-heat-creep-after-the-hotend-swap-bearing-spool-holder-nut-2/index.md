+++
title = "Heat creep after the hotend swap; bearing spool holder; nut scaling"
date = 2026-08-06
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Filament feeder troubleshooting" chat.*
- The hotend had been replaced the day before. A filament pull-out came out as a classic heat-creep plug (tapered, long
  stretched section): a gap at the PTFE-to-nozzle joint. A loose Bowden coupler at the top of the heatsink was the
  likely cause.
- Printed the 608-bearing spool holder (the 07-22 fix). The nut needed **105% X/Y scaling (not Z)** to thread, though a
  20 mm cube measured 9.9 mm on every side. Fully tightening the idler tensioner fixed feeding.
- Learned (this machine): full tensioner travel is correct, and nut threads want 5% X/Y whatever the cube says.
- Heavy under-extrusion on the Mule body traced to spool drag plus the loose coupler, not flow or e-steps.
- The 12 h PETG Mule body (Rev C) printed at 4 wall loops instead of the specified 6; reprints go at 6. The lead-wrap post
  snapped off with the supports, so the body reprinted again.
