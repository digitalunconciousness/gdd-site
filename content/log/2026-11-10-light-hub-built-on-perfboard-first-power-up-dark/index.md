+++
title = "Light hub built on perfboard; first power-up dark"
date = 2026-11-10
projects = ["gatbox"]
modules = ["hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "PCA9685 lighting and arming system" chat and
`claude/gatbox-lighthub-perfboard-asbuilt.md`. The bring-up result isn't recorded.*
- The design: two PCA9685s (0x40, 0x41) on a GPIO T-board, the #878 moved to 0x71, ARM and MARK rings at 12 V through a
  ULN2003A and an MT3608 trimmed to 12.0 V. ARM on GPIO22, MARK on GPIO23.
- She drew it in KiCad to learn schematic capture. Review caught notes taken for connections, the boost output taken from
  the switch node instead of OUT+, floating address and OE pins, wrong footprints. A corrected schematic was rebuilt from
  KiCad's own symbols and checked by netlist.
- The 26 × 31 perfboard as built was mapped from photos of both sides: the ULN2003A went in upside down (pin 1 at P23),
  stray solder blobs on unused pads to wick before wiring.
- First power-up: no lights, no switch response. A fault-hunt plan (hole map by meter, switches alone, rings without the
  PCA, then the I2C bus) and a solder-side coordinate map, since everything was soldered on the unlettered side.
