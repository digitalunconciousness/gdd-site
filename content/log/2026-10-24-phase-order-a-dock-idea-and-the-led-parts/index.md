+++
title = "Phase order, a dock idea, and the LED parts"
date = 2026-10-24
projects = ["gatbox"]
modules = ["disk", "lights"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Build phases and LED hardware" chat.*
- Her order: LEDs → power → M2K → supergun. Added: a rails/dock phase before pod LEDs can work over I2C; a video-path phase
  (the MAK Strike's 15 kHz RGB over SCART needs a scaler to reach the HDMI panel); power split into box power and arming
  versus board power.
- Dock idea: spring pogo pins (Mill-Max 0906, 2 A) on one face, gold pads on the other, the same pin map on both sides of
  every module so a pod fits either way (the Joy-Con rail as precedent). About 10 positions. Open: wipe during drop-in,
  slot pitch, USB not chaining through pods, live contacts at the ends.
- LED parts: PCA9685 breakouts (not a HAT), VCC 3.3 V, V+ 5 V; check for 0x40 and 0x70 on arrival; drop the bulk cap on
  pod-mounted boards.
- CORRECTION: the #878's HT16K33 needs 4.5-5.5 V, not the 3.3 V given on 10-17. MARK moves off GPIO17 (to GPIO27 here; the
  as-built hub uses GPIO22 and GPIO23).
