+++
title = "Cal Speed: +5 V trimmed to 5.00 V, power ruled out"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "California Speed boot loop" (2026-12-04).*
- Supply trimmed so C58 reads 5.00 V. Texture RAM supply also reads 5.00 V, so the RAM is 5 V parts with no drop to them.
- Clean power plus clean cold boots means a heat fault in the texture section: the TMU, one texture RAM chip, or a cracked joint between them that opens as the board warms. The resets are most likely the 3dfx section hanging hot and the watchdog resetting the CPU (not confirmed).
- DECIDED: power is ruled out, at least while cold. Chase heat.
- NEXT: hair dryer from cold, one chip at a time for 30-60 s with a cardboard shield: TMU first, then each texture RAM chip. Freeze spray to confirm (textures may only reload on a track change, so keep it cold and press S2). Feel the TMU heatsink right after power-off. A small fan on the graphics section as a test and a stopgap. If a RAM chip, read its part number and replace it; if the TMU, reflow its pins before calling it dead; if the heatsink, reseat it. Board swap or a 150 MHz donor board if the heat test is inconclusive. No result recorded.
