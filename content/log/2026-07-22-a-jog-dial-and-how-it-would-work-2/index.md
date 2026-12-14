+++
title = "A jog dial, and how it would work"
date = 2026-07-22
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Rotating bezel dial integration" chat.*
- Wanted: a round dial like a camcorder remote's. Jog (a free-spinning encoder, step by step) and shuttle (a spring-return
  ring, speed by angle) are two mechanisms on one axis.
- Use on GATBOX: scrubbing through captures first; then roster navigation, scaler settings, stepping memory addresses.
- Path: an EC11 detented encoder with push switch (passive contacts, 3.3V-safe, gpiozero `RotaryEncoder` + `Button`);
  an AS5600 magnetic encoder for a custom bezel later; a ShuttleXpress as the off-the-shelf shortcut.
- (It became the garage's jog wheel on 2026-09-26, then optional on 2026-10-17.)
