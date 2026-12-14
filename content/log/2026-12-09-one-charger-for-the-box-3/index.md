+++
title = "One charger for the box"
date = 2026-12-09
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "USB-C power cord compatibility" chat.*
- A multi-port USB charger (60 W total) to cut the cords. It works, within limits: the Pi gets 5 V 3 A (there's no 5 V 5 A
  USB profile), fine while the heavy loads hang off the MEGA4.
- Wiring: C1 to the Pi, C2 empty, C3 to the MEGA4's power input, the USB-A ports to the screen and small 5 V loads. The
  dock keeps its 12 V brick.
- Checks: `vcgencmd pmic_read_adc EXT5V_V` at least 4.8 V under load, `vcgencmd get_throttled` 0x0. Don't hot-plug while
  running; the charger has no safety listing, so don't leave it unattended.
