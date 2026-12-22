+++
title = "GATBOX: ordered a USB logic analyzer for the T2 job"
date = 2026-12-04
projects = ["raf", "gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Couldn't find a logic probe locally or with fast shipping (the Elenco LP-560 was the pick). Went with an 8-channel 24 MHz FX2 USB logic analyzer instead: it runs in sigrok/PulseView, which is already in the GATBOX software plan, and it watches several pins at once.
- Bought the hiBCTR 24 MHz 8-channel analyzer. Its listing says it works with sigrok PulseView.
- Specs for this class of FX2 clone, to check against the unit (sigrok wiki; SparkFun TOL-18627): inputs to 5.25 V max, high at 2.0 V or more, low at 0.8 V or less, over 100 kohm and 5 pF, software trigger only, no on-board memory, fx2lafw firmware loaded on connect. On some units the GND pin next to input 6 isn't ground (SparkFun).
- Wrote two docs: a logic analyzer module spec for GATBOX (titled "CATBOX: Logic Analyzer Module") and a T2 probe checklist. Module plan: inside the case on its own switched hub port (uhubctl), 2x5 front-panel probe header, PulseView and sigrok-cli on the Pi 5. Parts in that doc: analyzer ordered; mini grabber test hooks to buy; 3M 20-pin DIP clip (923704, about $46) and the 2x5 header and ribbon optional.
- A correction we made before the first capture (exact day not recorded, between Dec 4 and Dec 6): don't use 4 MHz for the T2 handshake. INTR resets within 400 ns max (ADC0844 datasheet) and a conversion takes up to 40 us, so 4 MHz (a sample every 250 ns) can miss a strobe. Use 12-24 MHz with a short window. I also wanted U2's pin numbers from the datasheet diagram, not a secondary source. Both docs were updated to match.
- Decided: analyzer over a logic probe; bought the hiBCTR.
- Next: bring it up, then capture on T2. Open module decisions: mount inside or keep as a dongle in the lid; input protection on the front-panel channels; which hub port; a pulser to finish wanted feature 5; keep it after the M2K arrives or move to a DSLogic-class analyzer.
