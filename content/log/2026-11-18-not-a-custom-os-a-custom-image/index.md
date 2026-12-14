+++
title = "Not a custom OS: a custom image"
date = 2026-11-18
projects = ["gatbox"]
modules = ["t48"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Custom OS for gatbox" chat. No decision recorded.*
- Writing an OS would mean rewriting Linux's drivers, and bus timing already lives in bare-metal firmware where it belongs.
- CORRECTED mid-chat: pi-gen (arm64, Trixie), not rpi-image-gen, because the Pi keeps its desktop.
- Plan: a `stage-gatbox` after stage 4; the bootstrap gains an `--image` mode; hardware- and user-specific steps (EEPROM,
  groups, kiosk, hotspot password) move to first boot; minipro prebuilt as a .deb; private data (roster, MAME set list,
  manuals) never in the image.
- Estimate: a golden image in an evening, a pi-gen image in 1-2 weekends, product grade 2-4 more. Recommended: the golden
  image now as a backup.
