+++
title = "The front readout and a 12 V buck arrive"
date = 2026-10-05
projects = ["gatbox"]
modules = ["power"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "LED display and buck converter setup" chat.*
- Received: the Adafruit #878 (unassembled kit) and a YRDZXG 12/24 V → 5 V 5 A USB-C buck, for running the Pi off a game's
  12 V rail when there's nowhere else to plug in.
- Corrected: the #878 is 7-segment, not 14: numbers and a few codes (Err, Lo, Hi), not words like FAIL.
- Buck notes: `usb_max_current_enable=1`, a 5 A cable, check its output before the Pi goes on it, fuse the tap, watch
  for noise and sag, and no clean shutdown when the game powers off.
