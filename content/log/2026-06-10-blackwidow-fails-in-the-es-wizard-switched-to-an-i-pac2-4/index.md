+++
title = "BlackWidow fails in the ES wizard; switched to an I-PAC2"
date = 2026-06-10
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "MAME multicab keyboard control setup" (2026-06-10).*
*Dated from the chat's last update.*
- In the ES controller wizard, on both pads, pressing the west button made the wizard skip ahead and assign it to start. Suspects: matrix ghosting on the keyboard PCB, or two buttons mapped to the same key in the YAML (check with jstest one button at a time). The PCB was replaced before it was pinned down.
- DECIDED: replace the BlackWidow PCB with an Ultimarc I-PAC2 (bought).
- NEXT: wire the I-PAC2.
