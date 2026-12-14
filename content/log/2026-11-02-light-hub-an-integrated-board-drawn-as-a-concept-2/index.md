+++
title = "Light hub: an integrated board, drawn as a concept"
date = 2026-11-02
projects = ["gatbox"]
modules = ["hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from `claude/gatbox-lighthub-concept.md`.*
- Concept only: the perfboard hub is the build. KiCad 7 format, 55 parts, A3 sheet in six blocks.
- Versus the perfboard: a 2×20 IDC header; a discrete MT3608 (22 µH, SS34, 19.1k/1k = 12.06 V); PCA9685PW chips with
  address jumpers; the HT16K33 at 5 V with a BSS138 level shifter; all seven ULN channels (2 rings + 5 spare 12 V outputs);
  a 500 mA polyfuse on the Pi's 5 V; a Qwiic port for pods.
- One PCA9685 (0x40) drives the ULN inputs; the other (0x41) sinks panel LEDs open-drain. HT16K33 at 0x71, away from the
  PCA9685 All Call address.
- Before any layout: check the HT16K33 pinout against Holtek's drawing, the address-diode direction, run ERC, and the boost
  loop and inductor rating.
