+++
title = "Terminator 2: both guns dead"
date = 2026-12-09
lastmod = 2026-12-13
status = "waiting-parts"
depth = "full"
from_memory = false
owner_ok = true
draft = true
games = ["Terminator 2"]
makers = ["Midway"]
year = 1991
hardware = ["Midway Y-Unit"]
boards = ["Coil Lamp Driver A-14915"]
chips = ["ADC0844"]
safety = ["powered-board"]
symptom = "Both guns died at the same moment. Both read X = 255, Y = 0."
root_cause = "U2, the ADC0844 that reads all four gun pots, returns 0x00 on every channel. Suspected drink spill."
fix = "Spill cleaned. New ADC0844CCN on order; U2 is socketed."
next_tech = "Probe ground on U2 pin 10 (DGND), not AGND, and clean any spill before fitting the new chip."
tools = ["meter", "logic analyzer (gatbox-logic, 24 MHz)"]
related = []
[[parts]]
ref = "U2"
part = "ADC0844CCN"
note = "Obsolete; DigiKey lists a Rochester Electronics substitute. Worth a spare."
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

## Fix

- Done: the spill cleaned.
- Waiting: a new ADC0844CCN. When it arrives: power off, ground yourself (the datasheet warns of limited ESD protection), fit it with the notch matching the socket, run gun calibration from the test menu and check both guns track. Optional: a 4 MHz sweep capture on the data pins; the readings should rise and fall as each gun moves.

## For the next tech

- Probe ground: U2 pin 10 (DGND), or U1 pin 10 / U5 pin 7. Not AGND (pin 7) and not a coil or lamp ground.
- On this board /CS is tied to ground, INTR goes nowhere, and /WR and /RD rest low.
- Label clips as you hook them. One capture here had every clip one pin off from its label.
- This board also carries lamp and coil voltages, so a liquid bridge near U2 can put more than 5 V on its pins. Clean a spill before the new chip goes in.

## Files

- [fill: Dec 9 captures (.sr) and board photos]
