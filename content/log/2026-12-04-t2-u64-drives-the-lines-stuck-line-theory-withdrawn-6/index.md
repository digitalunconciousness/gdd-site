+++
title = "T2: U64 drives the lines; stuck-line theory withdrawn"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Calibrate Guns screen, P3 plugged in: U64 pin 20 5.18 V, pin 10 about 40 mV, pin 1 (output enable) 0.01 V, pins 18 and 19 5.06 V each.
- P3 unplugged: pins 18 and 19 unstable at first, then a steady 3.7 V each. That's a normal 74ALS high, so U64 drives them high on purpose. The Calibrate Guns numbers changed with P3 unplugged but stayed frozen.
- This corrects the 2026-12-02 T2 entry: -ADWR and -ADRD rest high by design, and the 0.1 V on U2 pins 1 and 19 is their normal level after U5 inverts them. U64 and the P3 cable are good.
- DECIDED: leave U64 in.
- NEXT: the analog side at U2.
