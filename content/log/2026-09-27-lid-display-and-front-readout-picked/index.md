+++
title = "Lid display and front readout picked"
date = 2026-09-27
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Best e-ink display" chat.*
- Lid status panel: **Waveshare 4.26" e-Paper HAT** (800×480, SSD1677). E-ink can't do live readings (partial-refresh
  limits and forced full refreshes); colour e-ink is out entirely. Use Waveshare's own code with gpiozero/lgpio.
- For live readings: a 1.28" round GC9A01 LCD on raw SPI was suggested.
- Front readout: **Adafruit #878**, the 0.56" 4-digit 7-segment with an I2C backpack, VCR/hi-fi style. Bought in red.
  I2C runs fine at 100 kHz over 30-50 cm inside the box; a PCA9615 extender if it ever needs more.
