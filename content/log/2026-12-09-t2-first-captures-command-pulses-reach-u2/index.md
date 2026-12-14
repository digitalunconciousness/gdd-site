+++
title = "T2: first captures, command pulses reach U2"
date = 2026-12-09
projects = ["raf", "gatbox"]
modules = ["logic"]
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Terminator 2 gun diagnosis" (2026-12-10).*
- One hook at a time, on D0 (labeled "This'n"), 24 MHz, 250 ms. Captures 20261209_122256 and 20261209_122406.
- Both rest LOW with bursts of 4 HIGH pulses about 187 us apart, one burst every 18.3 ms (about 54.6 Hz, once per video frame), 14 bursts per capture. HIGH widths 108.6 us and 105.5 us. They match /WR and /RD in the five-pin capture that followed.
- The game asks for four readings per frame and the pulses reach the chip. CPU side, U64, P3 and U5 cleared.
- DECIDED: none recorded.
- NEXT: D7 and the full handshake together.
