+++
title = "T2: U2 is already socketed, likely a drink spill"
date = 2026-12-09
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- U2 is already in a socket. The manual's parts list doesn't show one, and the notes from Dec 2 to Dec 9 assumed it was soldered in. This corrects them.
- We think booze bridged pins and killed it. This board also carries lamp and coil drive voltages, so a liquid bridge near U2 can put more than 5 V on its pins.
- Datasheet (p. 2): limited ESD protection, 800 V human-body model.
- DECIDED: order an ADC0844CCN plus a spare. TI's part is obsolete; DigiKey lists a Rochester Electronics substitute. No socket needed.
- NEXT: pull U2, inspect the socket, the old chip's legs, the solder side, U1, the nearby resistor packs and P5 for sticky film, white or green crust or dark legs. Clean with a little distilled water, then 90-99% IPA and a soft brush; dry completely. Free test: clean the old chip, reseat it, run a 4 MHz sweep; still all zeros means it's dead. When the new chip comes: fit it, calibrate guns, run a 4 MHz sweep and watch the readings rise and fall. No result recorded.
