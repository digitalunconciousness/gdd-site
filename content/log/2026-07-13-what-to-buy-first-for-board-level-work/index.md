+++
title = "What to buy first for board-level work"
date = 2026-07-13
projects = ["gatbox"]
modules = ["rail", "t48", "logic", "scope"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "DIY oscilloscope for arcade machine diagnostics", "Affordable CRT rejuvenator
options" and "ADALM2000 capabilities and features" chats. Dated by the chats' last update; the first may have started
earlier.*
- Started from "can I build a laptop scope?". An audio-jack scope tops out around 20-96 kHz, far below arcade signals.
  The split that works: an FX2 USB logic analyzer with sigrok/PulseView for digital (about $15) and a Hantek 6022BE with
  OpenHantek for analog (about $85).
- For keeping a whole floor running on a tight budget, the cheap high-leverage tools come first: logic probe, LCR-T4
  component tester, dim-bulb tester, and a JAMMA bench rig.
- The **T48** is the highest-value missing tool: the MAME romset on the homelab is already a library of known-good dumps,
  so read a suspect EPROM, diff it against MAME, reburn with minipro.
- Method: compare against an identical working board, signal for signal.
- CRT rejuvenator: a used B&K Precision 470 or 467 (with the CR-23/24/31 adapters) is the value pick; a DIY heater-boost
  and cathode-clean guide was written, with the anode-discharge and isolation-transformer warnings.
- 07-15: the ADALM2000's place in the stack: 2-channel 100 MSPS scope, AWG, 16-channel logic, Scopy and libm2k. The UT61E
  stays the precision DC meter.
