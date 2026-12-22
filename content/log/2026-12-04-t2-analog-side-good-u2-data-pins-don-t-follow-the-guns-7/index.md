+++
title = "T2: analog side good, U2 data pins don't follow the guns"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- DS1 appears lit (it's next to DS2 and not well labeled).
- U2 pin 8 (VREF) to pin 7: 5.13 V. Pin 20 to pin 10: 5.13 V. Pins 3-6 each move smoothly with the guns.
- U2 data pins 9, 11, 12 and 13 don't change on the meter when the guns move (voltages not recorded).
- Mapped the data path: U2 data pins through 470 ohm resistors, out P4 into CPU J12 (INPUT32-39), through 470 ohm series resistors (SR10, SR18, SR20, R46, R47, R48) with a 4.7K pull-up/filter network (SRC16), into CPU U103 (74HC541).
- Read that day as "U2 isn't converting." That was wrong; see 2026-12-09.
- Decided: need a tool that sees pulses. Rejected the CTA Tools 3031 "computer safe" probe: it's for car wiring, has no pulse detection, uses car-voltage thresholds and loads a logic line too much.
- Next: check for pulses on U2 pin 19 (WR) and pin 18 (INTR).
