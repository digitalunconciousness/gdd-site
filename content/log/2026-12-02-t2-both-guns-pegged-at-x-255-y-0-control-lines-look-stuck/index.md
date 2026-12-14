+++
title = "T2 both guns pegged at X 255, Y 0: control lines look stuck"
date = 2026-12-02
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Both guns died at the same moment. Both read X = 255, Y = 0. We'd already narrowed it down to the control chip.
- Traced the path from the T2 manual schematics (pp. 3-23 to 3-25, cabinet wiring 3-27): gun pots to P5 on the Coil Lamp Driver board (A-14915), into U2 (ADC0844). /WR and /RD come from CPU U64 (74ALS574) through CPU J9 and the 6-pin P3 cable to U5 (74HCT14 inverters), then U2. U1 (74HCT244) puts the channel select on U2's MA lines. Data goes back out P4 to CPU J12. Pots and VREF run from +5P through a 1 A fuse (F3 by elimination); DS1 lights when +5P is up.
- P3 map: pin 4 ADA0 Brn-Gry (U64 pin 16), pin 3 ADA1 Brn-Wht (U64 pin 17), pin 2 -ADWR Vio-Wht (U64 pin 18), pin 6 -ADRD Vio-Gry (U64 pin 19).
- Meter: U2 pin 19 (WR) about 0.1 V, U2 pin 1 (RD) about 0.1 V, P3-2 (-ADWR) 4.9 V. Continuity P3 to U64 pins 16-19 good on all four.
- Theory that day: the CPU side wasn't pulling -ADWR/-ADRD low, so the driver board pull-ups held them high and U2 never got told to convert. It came from a low-resolution schematic scan. Withdrawn 2026-12-04.
- The manual's troubleshooting table ties F3 to the lamps, coils and LEDs, but the schematic puts the 1 A fuse on +5P. The two disagree; left as found.
- DECIDED: none recorded.
- NEXT (Friday): U64 power, output enable and pins 18/19 on the Calibrate Guns screen.
