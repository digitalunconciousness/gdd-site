+++
title = "Surveyed tools for component-level fault emulation"
date = 2026-07-13
projects = ["simulator"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Arcade board fault emulation" (2026-07-13).*
*Dated from the chat's last update.*
- Asked whether anything emulates a Centipede board at the component level, so I can break a chip leg or short a trace and see the fault on the output.
- Claude's survey: DICE emulates discrete-logic boards only (no CPU), last updated early 2014 at v0.9, with an SDL2/Qt5 fork and a libretro port. Centipede has a 6502, so DICE is out.
- MAME netlist/LLE: the chat said MAME runs Centipede's audio board at the netlist level, with CPU and video at the chip/register level. Driver source is `src/mame/atari/centiped.cpp`. (Corrected in the 2026-11-09 entry.)
- MAME debugger plus Lua: named as the most accessible path. Force stuck-at-0 or stuck-at-1 on data lines without recompiling (example given: a bad LS245 bus transceiver).
- MiSTer Centipede core (Verilog): could approximate gate-level faults by editing the HDL. Visual6502: transistor-level, but stops at the CPU die.
- Finding: nothing does this off the shelf for a CPU board. It would be a new project built on MAME, Lua and possibly MiSTer.
- DECIDED: none recorded.
- NEXT: none recorded.
