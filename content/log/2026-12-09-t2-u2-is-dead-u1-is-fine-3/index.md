+++
title = "T2: U2 is dead, U1 is fine"
date = 2026-12-09
projects = ["raf", "gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- Space allowed four hooks per capture. Took two still and two swept captures; the sweeps were what we wanted.
- 20261209_132802 (250 ms, still) and 20261209_132915 (sweeping; 2 s requested, 0.82 s received): D0 /WR (19), D1 D6 (11), D2 D4 (13), D3 D2/MA2 (15). MA2 = 1 before every /WR rise. D6, D4 and D2 = 0 in all 56 + 178 readings.
- 20261209_133207 (sweeping; 2 s requested, 1.89 s received): labeled D0 D5 (12), D1 D3/MA3 (14), D2 D1/MA1 (16), D3 D0/MA0 (17), but the clips weren't where the labels say. The waveforms only make sense as D0 pin 17, D1 pin 12, D2 pin 14, D3 pin 16. Read that way: MA3 = 0 every cycle, MA1/MA0 step 00, 01, 10, 11 through each burst (CH1-CH4). D5, D3, D1, D0 = 0 in all 416 readings. Even read as labeled, a wrong mode would still give some non-zero readings during a sweep, and none showed up.
- 20261209_133122 was blank. Disregarded.
- U1 drives the MA lines while /WR is low and lets go when /WR goes high.
- Every bit D0-D7 is 0 in every reading, all four channels, guns still or moving (650 readings checked across 13:28-13:32). Mode and channel are right, VREF to AGND is 5.13 V, the gun inputs are there. U2's converter is dead.
- 2 s at 24 MHz overran the host ("host fell behind the analyzer").
- Decided: replace U2; U1 stays. Capture settings from here: handshake timing at 24 MHz for 250-500 ms; gun sweeps on data bits at 2-4 MHz for 5 s or more (each reading sits on the data pins about 32 us, so 4 MHz still gives over 100 samples).
- Next: order the ADC0844CCN.
