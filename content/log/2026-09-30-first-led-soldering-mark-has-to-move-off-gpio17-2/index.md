+++
title = "First LED soldering; MARK has to move off GPIO17"
date = 2026-09-30
projects = ["gatbox"]
modules = ["enclosure", "lights"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "LED soldering and repo merge plan" and "Perf board circuit assembly" chats.*
- 09-29: LED wiring for the Monolith tests: red and yellow straight from GPIO through 330 Ω; blue, white and green through
  a 2N3904 from the 5 V pin. Resistor colour codes read off her kit.
- FOUND: the Waveshare 4.26" e-Paper HAT uses GPIO17 for reset, the pin BRINGUP had reserved for MARK. MARK has to move
  before any wiring. (The Phase 2 plan drives the Monolith's lights from PCA9685s over I2C, not GPIO.)
- 09-30: how perfboard works: isolated pads, your own traces (solder bridges, bare wire, hookup wire), GPIO → resistor →
  LED → GND, 330 Ω-1 kΩ from 3.3 V, continuity check before power.
