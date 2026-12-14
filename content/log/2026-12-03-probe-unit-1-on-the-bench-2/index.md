+++
title = "Probe unit 1 on the bench"
date = 2026-12-03
projects = ["gatbox"]
modules = ["probe"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "ESP32 uses for Gatbox" chat.*
- She caught that the INA226 boards have an 8-pad header (IN+ IN− VBS ALE SCL SDA GND VCC), which swaps the I2C order:
  crossover jumpers W19 and W20 added.
- The INA226 strip went in one column over; the layout was rerouted to the board as built rather than moving parts. The
  ESP32 is soldered direct, no socket.
- The build sheet went to per-jumper pages with routed paths, and wire colours by signal (black GND, red 5 V, yellow
  12 V, white 3V3, blue I2C and ALERT, green SPI and lid).
- FOUND: the +12 V bar is too short (S26-U26); it has to run R26-V26 with drops to R28 and V28. The right-angle J1
  headers aren't ordered yet.
