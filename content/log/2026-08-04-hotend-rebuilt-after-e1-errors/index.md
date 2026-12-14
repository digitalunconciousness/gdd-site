+++
title = "Hotend rebuilt after E1 errors"
date = 2026-08-04
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Getting started with DMM and Raspberry Pi projects" chat. Dated by the chat's last
update; it ran from mid-July.*
- Printing the Mule parts turned into a printer repair: small-part warping from the cooling fan on short layers, a
  0.777 mm bed swing concentrated at one corner, a mushroomed PTFE plug from a gap at the tube-to-nozzle joint, and clogs
  from charred PLA left after a PLA→PETG change.
- A complete hotend kit was bought. Then: a loose grub screw on the heater cartridge gave E1 thermal errors around
  230 °C, and a loose heater terminal with stray strands shut the printer down on the new assembly's first heat test.
- Z offset re-dialled after the nozzle swap (−0.85 → −0.95, then fresh for the new assembly).
- The Pi tray v2 printed in PETG, confirming the rebuild. LEARNED: one part per plate after repeated mixed-plate
  cascades; ironing off on every prototype.
