+++
title = "Cal Speed: car and HUD textures garbled, resets in attract"
date = 2026-12-02
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "California Speed boot loop" (2026-12-04).*
- Twin California Speed set (Atari, 1998, Seattle hardware). One cabinet started with occasional glitches and boot loops that a reset cleared. Then it would boot, pass power-on tests and reset a few frames into attract.
- Garbled: every car (player and AI) and the HUD strip along the bottom (gauges, scanner bar). Clean: track, buildings, sky, logo and URL text.
- Swapped CF cards between the twins and the glitches stayed with this cabinet. Drive ruled out.
- The manual PDF had no text layer, so I OCR'd it. From it: +5 V 4.90-5.10 V adjustable at the supply, +12 V 11.5-12.5 V, -5 V -4.75 to -5.25 V (p. 3-2). CPU board LEDs (p. 3-9): LED 7/8/9 (+12 V, -5 V, +5 V) solid is normal, blinking is a power fault; LED 2 and 3 blinking is a reset loop; LED 1 (HDD) solid means the drive locked up; LED 5 (I/O) blinking is an I/O ASIC fault. S2 near battery B1 is CPU reset. Holding TEST at power-on skips the boot tests and attract. Working RAM (Full) takes about 45 s and tests main RAM, not texture RAM. There's no texture RAM test.
- Board: R5000 CPU, Galileo GT64010, 3dfx FBI with 2 MB frame buffer, one 3dfx TMU with 4 MB texture memory, DCS sound, Midway I/O ASIC. CPU, Galileo, FBI and TMU have heatsinks; their pins are fragile, and the Galileo has to make solid contact or the board won't boot.
- First read: the same textures garble every boot, which points at one area of texture memory (TMU, texture RAM or the joints between). The reset as attract starts drawing 3D could be a 5 V sag under load or a 3dfx hang tripping the watchdog. The photos showed the HUD strip garbled even on the title screen.
- DECIDED: none recorded.
- NEXT: watch the LEDs through a reset, measure +5 V at the board's power connector (DC, then AC for ripple), TEST at power-on and run the RAM test, swap CPU boards between the cabinets.
