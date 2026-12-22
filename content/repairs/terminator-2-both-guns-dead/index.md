+++
title = "Terminator 2: both guns dead"
date = 2026-12-09
lastmod = 2026-12-22
status = "partial"
depth = "full"
from_memory = false
owner_ok = true
draft = false
games = ["Terminator 2"]
makers = ["Midway"]
year = 1991
hardware = ["Midway Y-Unit"]
boards = ["Coil Lamp Driver A-14915"]
chips = ["ADC0844", "74HCT244", "74HCT14", "74ALS574", "74HC541"]
safety = ["powered-board"]
symptom = "Both guns died at the same moment. Both read X = 255, Y = 0."
root_cause = "U2, the ADC0844 that reads all four gun pots, returns 0x00 on every channel. Suspected drink spill."
fix = "Spill cleaned. New National ADC0844CCN fitted in U2 (socketed) on Dec 21. Both guns track in calibration and a short play test went fine. Back on the floor for a public test; not called fixed until it holds up."
next_tech = "Probe ground on U2 pin 10 (DGND), not AGND, clean any spill before fitting the new chip, and check both rows of pins are in the socket before power."
tools = ["meter", "logic analyzer (gatbox-logic, 24 MHz)"]
related = ["repairs/terminator-2-p2-gun-x-axis", "repairs/terminator-2-u95-boot-check"]
[[parts]]
ref = "U2"
part = "ADC0844CCN"
note = "Fitted Dec 21: a National ADC0844CCN. Obsolete; DigiKey lists a Rochester Electronics substitute. Worth a spare."
[[sources]]
title = "TI ADC0844/ADC0848 datasheet, SNAS523D (Rev. D, March 2013)"
url = "https://www.ti.com/lit/gpn/adc0848"
[[sources]]
title = "MAME T2 driver (midyunit.cpp) and ADC0844 device (adc0844.h)"
url = "https://github.com/mamedev/mame/blob/master/src/devices/machine/adc0844.h"
[[sources]]
title = "Terminator 2 manual, p. 2-10 (Coil Lamp Driver assembly drawing)"
+++

## Why those numbers point at the ADC

MAME's T2 driver reverses both guns' X axes and leaves Y alone. A raw 0 on every ADC channel therefore shows up as X = 255, Y = 0 on both guns. A break in the data path to the CPU would read 255 instead (the CPU board has 4.7K pull-ups on those lines), which would show the other way round. So the ADC itself was handing back zeros.

## How it was diagnosed

1. One chip reads both guns: the pots feed P5 on the Coil Lamp Driver board and go to U2, an ADC0844, four channels for Gun 1 X/Y and Gun 2 X/Y.
2. Meter: VREF to AGND measured 5.13 V. The pot supply and all four gun signals are present at U2.
3. Logic analyzer on U2 at 24 MHz (gatbox-logic): /WR and /RD arrive with the right timing. U1 (74HCT244) puts the right setting on MA0-MA3 every cycle: single-ended mode, stepping CH1 to CH4. Each conversion finishes in about 29.5 µs (datasheet: 30 µs typical) and is read every cycle, four per video frame.
4. Every data bit, D0 to D7, was 0 in every reading: more than 650 readings across all four channels, with the guns held still and swept.
5. Verdict: U2's converter is dead. U1, the command path and the data path are fine.

### The readings along the way

- Dec 2, meter: U2 pin 19 (/WR) and pin 1 (/RD) about 0.1 V; P3-2 (-ADWR) 4.9 V; continuity from P3 to U64 pins 16 to 19 good on all four. Read that day as the CPU not pulling the lines low; withdrawn on Dec 4.
- Dec 4, Calibrate Guns screen: U64 (74ALS574, CPU board) pin 20 5.18 V, pin 10 about 40 mV, pin 1 (output enable) 0.01 V, pins 18 and 19 5.06 V. With P3 unplugged, pins 18 and 19 settled at 3.7 V, a normal 74ALS high. The lines rest high by design, and U64 and the P3 cable are good.
- Dec 4: U2 VCC (20) to DGND (10) 5.13 V; pins 3 to 6 sweep with the guns. Data pins 9, 11, 12 and 13 don't change on the meter.
- Dec 7: U2's pinout confirmed from MAME's adc0844.h, and later from Figure 2 of the TI datasheet.
- Dec 9, one pin at a time: /WR and /RD each show a burst of 4 pulses every 18.3 ms, once per video frame.
- Dec 9, five-pin capture: handshake timing normal; D7 = 0 in all 56 readings with one gun hard left and one hard right.
- Dec 9, four-pin captures: MA3 = 0, MA2 = 1, MA1/MA0 step through CH1 to CH4; every data bit 0 in every reading, guns still or swept.

## Fix

- Done: the spill cleaned.
- Done, Dec 21: a new National ADC0844CCN in U2. U2 is socketed, so it was a straight swap: power off, ground yourself (the datasheet warns of limited ESD protection), notch to the notch. One of our photos from the swap shows the chip's bottom row of pins sitting outside the socket, and we reseated it.
- Done, Dec 21: we joined the start button's daisy-chained ground with a Wago connector.
- Checked, Dec 21: gun calibration from the test menu, and both guns track. A short play test went fine.
- Now: the cab is back on the floor for a public test, a few nights of players. This page will say how it held up.
- Not done: the optional 4 MHz sweep capture on the data pins, where the readings should rise and fall as each gun moves.

## For the next tech

- Probe ground: U2 pin 10 (DGND), or U1 pin 10 / U5 pin 7. Not AGND (pin 7) and not a coil or lamp ground.
- On this board /CS is tied to ground, INTR goes nowhere, and /WR and /RD rest low.
- Same look, different fault: in September the P2 gun's X axis was stuck at 255 from a bad ground inside the gun, fixed before the cab went to the floor. This one came after it was on the floor.
- Label clips as you hook them. One capture here had every clip one pin off from its label.
- /WR and /RD are latch bits 14 and 15 on U64, inverted by U5 (74HCT14). Channel select is latch bits 12 and 13 through U1; MA2 and MA3 are strapped with 10K resistors.
- P3 (CPU J9 to the driver board): pin 4 ADA0 Brn-Gry (U64 16), pin 3 ADA1 Brn-Wht (U64 17), pin 2 -ADWR Vio-Wht (U64 18), pin 6 -ADRD Vio-Gry (U64 19).
- Data path, bit: U2 pin / P4-J12 pin / U103 (74HC541, CPU board) pin: D7 9/10/2, D6 11/9/3, D5 12/8/4, D4 13/7/5, D3 14/6/6, D2 15/5/7, D1 16/4/8, D0 17/2/9.
- Never bridge U2 pins 7 and 8: that shorts the pot supply and can blow F3.
- Pot harness check: P5 unplugged, harness pins 10/11 to 1/2 should read about 1.25 kohm (four 5K pots in parallel). Near 0 means a shorted wire.
- Capture at 24 MHz for 250 to 500 ms for handshake timing, and 2 to 4 MHz for long gun sweeps. 2 s at 24 MHz overran the host.
- gatbox-logic's ADC0844 preset assumes /CS on CH0, /WR on CH1 and lines that rest high. On this board, read the waveform, not the verdict.
- The T2 probe checklist doc still says U2 isn't socketed. It is.
- After a socketed swap, look at both rows of pins before power. One of ours sat outside the socket on the first try.
- This board also carries lamp and coil voltages, so a liquid bridge near U2 can put more than 5 V on its pins. Clean a spill before the new chip goes in.

## The Dec 9 captures

Seven captures from gatbox-logic at 24 MHz, attached below as sigrok `.sr` files. Each one's `.json` file names the U2 pin on each channel. Trust the waveform over the labels: one capture had every clip one pin off.

- 12:22 and 12:24 (250 ms each): only one channel moved. /WR, /RD and /INTR never changed, so those clips likely weren't on yet.
- 12:33 (250 ms; /WR, /CS, /RD, /INTR and D7): 56 conversions, four per frame. Each finished 28 to 31 µs after /WR (datasheet: 30 µs typical, 40 µs max) and was read 45 to 50 µs after /INTR fell, so the CPU reads the ADC normally. /CS stayed low the whole time. D7 read 0 in all 56 readings.
- 13:28 and 13:29 (/WR, D6, D4 and D2/MA2): the guns still, then swept. The 13:29 capture asked for 2 s and got 0.82 s, because the host fell behind.
- 13:31 (2 s; D5, D3/MA3, D1/MA1 and D0/MA0): nothing moved, and D1 (pin 16) sat low the whole time. Either the reads paused or a clip slipped; which isn't known.
- 13:32, 45 s later (the same four pins): all four were moving again. It got 1.89 s of the 2 s asked for.
