+++
title = "The C.A.T.'s missing piece: an active bus driver"
date = 2026-07-10
projects = ["gatbox"]
modules = ["bus-driver"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Building a CPU-socket diagnostic pod" chat.*
- The Atari C.A.T. replaced the board's CPU through a socket pod and drove the bus itself: bus integrity, RAM march
  tests, ROM checksums, signature analysis. GATBOX already covers ROM checks (T48 + MAME hashes); **driving a dead
  board's bus** is the missing part.
- Concept: one shared RP2350B mainboard (Olimex PICO2-XL or Waveshare Core2350B, **A4 stepping** for the E9 GPIO
  erratum), 74LVC4245A transceivers for 3.3V ↔ 5V, 33-47 Ω series arrays, a DIP-40 plug on a short ribbon. Per-CPU pods
  become passive ~$10 adapter cards.
- Scope v1: DIP-40 6502 and Z80. 68000 needs an FPGA (iCE40UP5K) v2.
- NEXT: an itemized BOM with part numbers (still on the engineering queue).
