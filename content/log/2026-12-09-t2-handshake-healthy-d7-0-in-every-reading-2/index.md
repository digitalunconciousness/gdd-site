+++
title = "T2: handshake healthy, D7 = 0 in every reading"
date = 2026-12-09
projects = ["raf", "gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Capture 20261209_123359, 24 MHz, 250 ms: D0 /WR (pin 19), D1 /CS (pin 2), D2 /RD (pin 1), D3 /INTR (pin 18), D4 D7 (pin 9). Guns held still, one hard right and one hard left.
- One cycle, timed from /WR going high, the same in all 56 cycles (measured on this board): /RD goes high at -29 us; /WR goes high at 0 and a reading starts; /INTR drops at +29.5 us (28.0-31.3); /RD goes low at +77 us and /INTR resets 0.17 us later; /WR goes low at +109 us. Datasheet: conversion 30 us typical, 40 us max (TI SNAS523D); INTR reset 400 ns max (ADC0844 datasheet).
- /CS solid LOW. /WR high for 107.8-109.9 us, /RD high for 105.6-107.2 us.
- D7 is LOW whenever U2 drives it. It only goes high while /RD is high, about 0.7 us after the outputs switch off, which is the CPU board's 4.7K pull-up on a floating line. D7 = 0 in all 56 readings, and the line isn't shorted.
- With one gun hard each way, one X reading should have had D7 = 1. None did. The readings are stuck low.
- It fits the symptom: MAME's T2 driver marks both guns' X axes PORT_REVERSE and leaves Y normal, so a raw 0 on every channel shows as X 255, Y 0. A break in the data path would read 255 through the pull-ups and show the other way round. That assumes the test screen shows the game's processed values.
- gatbox-logic's verdict for this file is invalid: /WR and /CS were clipped opposite to its preset.
- Corrects 2026-12-04: U2 is converting; its results just don't change. Corrects 2026-12-07: /RD goes high before each /WR rise, so /INTR drops normally.
- Two suspects: U2's converter, or U1 and its two 10K strap resistors setting the wrong mode. Datasheet Table 1 (p. 10): the game's single-ended mode needs MA3 low and MA2 high. Per p. 9, in other modes a "+" input below the "-" input reads all zeros, so a bad U1 can look like a dead U2.
- DECIDED: one more capture on U2 pins 11-19 to split U1 from U2.
- NEXT: that capture, guns at opposite corners (Gun 1 up-left, Gun 2 down-right) so both X and Y readings should differ.
