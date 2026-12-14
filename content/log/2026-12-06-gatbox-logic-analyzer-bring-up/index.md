+++
title = "GATBOX: logic analyzer bring-up"
date = 2026-12-06
projects = ["raf", "gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Analyzer on the bench with gatbox-logic, my sigrok-cli front end with ADC0844 handshake PASS/FAIL checks. It saves each capture as a .sr file with a .json file.
- Test captures, 22:18-22:24: 22:18:55 D0 on ground, everything else high. 22:21:02 the Pi's 1 kHz test signal on D0, measured 1000.0 Hz. 22:23:19 I2C lines idle, both high. 22:24:25 an `i2cdetect` sweep at 100 kHz: 112 probes over 0x08-0x77, none answered (nothing on the bus). Analyzer and tool both work. The EXAMPLE files are gatbox-logic's synthetic samples.
- An unconnected input reads HIGH on this analyzer.
- T2 capture plan adjusted: the gatbox-logic ADC0844 preset expects /CS on CH0, /WR on CH1 and lines that rest HIGH. On T2 /CS is tied to ground (solid LOW is normal) and the meter says /WR and /RD rest LOW at the chip, so read the raw waveform before the verdicts.
- Also revised the 2026-12-04 meter result: data pins that don't change don't prove U2 is dead if its outputs are off most of the time. Reversed on 2026-12-07.
- DECIDED: 24 MHz, 250 ms per capture (12 MHz if 24 errors), one gun hard left then hard right, on the Calibrate Guns screen.
- NEXT: confirm U2's pinout before clipping.
