+++
title = "MEGA4 ordered; one 5 V bus for the bench"
date = 2026-10-09
projects = ["gatbox"]
modules = ["hub", "power"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "MEGA4 ordered" and "Arcade power supply selection" chats.*
- MEGA4: the bundled U-adapter is for the Pi 4 and misses the Pi 5 by about 2 mm, so a USB 3 extension. Its USB-C input is
  5 V only (no PD); the P1 header can take a 5 V buck instead. Call `uhubctl` from gatbox-web rather than running UUGear's
  web UI on :8000. Calipers on the hub before it goes in the SCAD.
- Bench power: a shared 5 V bus fed by a Mean Well RT-125B from the wall and the YRDZXG buck from a game's 12 V, joined
  through OR-ing diodes so neither backfeeds. 5.0-5.2 V for JAMMA boards, at least 5.1 V at the Pi, sized 8-10 A. The hub
  and screen hang off the bus, not the Pi's USB ports.
