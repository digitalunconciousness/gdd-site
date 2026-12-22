+++
title = "T2: U2 pinout confirmed from MAME source"
date = 2026-12-07
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- The datasheet PDFs keep the DIP diagram as an image, so a text read can't reach it. MAME's adc0844.h has the 20-pin pinout in a comment, and it matches the map we'd been using and the meter readings. On 2026-12-09 it also matched Figure 2 (20-pin PDIP, p. 2) of the TI datasheet.
- U2 pinout: 1 /RD, 2 /CS, 3-6 CH1-CH4, 7 AGND, 8 VREF, 9 DB7, 10 DGND, 11 DB6, 12 DB5, 13 DB4, 14 DB3/MA3, 15 DB2/MA2, 16 DB1/MA1, 17 DB0/MA0, 18 /INTR, 19 /WR, 20 VCC.
- Quick check before clipping: pin 2 (/CS) beeps to pin 10, since /CS is grounded on this board.
- Corrects 2026-09-22: the gun inputs are pins 3-6, and pin 7 is analog ground, not an input.
- Corrects 2026-12-06: with /CS grounded and /RD resting low, U2 drives its data pins nearly all the time, so the 2026-12-04 meter result stands. The result byte isn't changing.
- Expected /INTR to look flat because /RD low holds it reset. Wrong; see 2026-12-09.
- Decided: clip map CH0 /CS pin 2, CH1 /WR pin 19, CH2 /RD pin 1, CH3 /INTR pin 18, CH4 D7 pin 9, CH5/CH6 ADA0/ADA1 (U64 pins 16/17 or P3 pins 4/3), ground pin 10.
- Next: capture. There's room for only one to four hooks on U2 at a time.
