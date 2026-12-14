+++
title = "Freeze matched to the known conversion-set bug; spares chosen"
date = 2026-07-02
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from chat "Segasonic arcade cabinet EEPROM identification" (2026-07-02).*
- Board boots and plays, then freezes or resets after a player beats the game. Settings EEPROM is a 93C46; IC8, IC9, IC17, IC18 and IC36 are socketed 27C-series UV EPROMs, the rest are MPR mask ROMs.
- The symptom matches community reports of a level-clear bug in the decrypted SegaSonic conversion set: an Arcade-Projects owner reburned the ROMs onto fresh chips and kept the bug, and a December 2024 Arcade-Museum report describes daily freezes/resets on location. Stock MAME doesn't show it because it emulates the FD1149 instead of running the hand patch.
- DogP's analysis in the Arcade-Museum thread searched for the `65C4[R25]` store signature and estimated 2–3 patch points still missing. No corrected set found anywhere.
- Pulled `sonic_level_load_protection` from MAME's segas32_m.cpp. On any write to CLEARED_LEVELS (0x20E5C4) it sets CURRENT_LEVEL (0x20F06E) to 0x0007 when the count is 0, otherwise reads it from the level-order table in program ROM (documented then as 0x263A; corrected 2026-07-13), and zeroes the status words 0x20F0BC/0x20F0BE. It is the only protection handler `sonic` installs: one write handler, no read or vblank hook.
- Recalled an earlier symptom from a couple of months back: the game sometimes started on a level other than the first, seemingly at random, and it seemed to fix itself with time.
- DECIDED: keep the board's own chips out of the first test burns. Blank stock: 3× AM27C1024-150DC (windowed ceramic, IC8/IC17 plus one spare) and 2× AM27C020-120DC (spares for IC9/IC18/IC36). Plastic OTP AM27C1024-55PC dropped because patch work needs erasable parts. Set this up as a documented project with a reference doc.
- NEXT: MAME debugger setup, a source for the decrypted set, and chip dumps once the T48 arrives.
