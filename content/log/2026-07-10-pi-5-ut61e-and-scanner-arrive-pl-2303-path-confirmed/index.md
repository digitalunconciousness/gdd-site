+++
title = "Pi 5, UT61E and scanner arrive; PL-2303 path confirmed"
date = 2026-07-10
projects = ["gatbox"]
modules = ["rail", "scanner"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Getting started with Raspberry Pi 5 project" chat.*
- Arrived: Raspberry Pi 5 4GB, UNI-T UT61E, USB barcode/QR scanner.
- FIXED: the starter guide said the Pi 5's GPIO is 5V-tolerant. No Pi is; all GPIO is 3.3V. The ignition-key aux input
  needs a divider, opto or level shifter.
- New: `catbox-pi5-bringup.md` runbook and `catbox-scan.py` (QR → roster lookup, checked against the real roster: names
  slugified, no collisions across 95 machines).
- The meter cable is the **UT-D02** (RS-232), not the UT-D04: sigrok driver `uni-t-ut61e-ser`, `conn=/dev/ttyUSB0`. The
  CableCreation PL-2303 USB-DB9 adapter works (kernel `pl2303` driver; the counterfeit-chip block is Windows-only). If
  the meter reads nothing, turn on its PC-link mode.
