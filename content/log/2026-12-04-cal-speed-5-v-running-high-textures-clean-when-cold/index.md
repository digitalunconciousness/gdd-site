+++
title = "Cal Speed: +5 V running high, textures clean when cold"
date = 2026-12-04
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "California Speed boot loop" (2026-12-04).*
- +5 V with the game running after a cold start: 5.20 V at the card, 5.14 V at the Vcc test point near C58. Both over the manual's 5.10 V limit (p. 3-2). The rail runs high, not low.
- After sitting powered off it boots straight up with clean textures. The graphics go bad fairly quickly once it's warm; the failures show up at the end of the day.
- Ripple check: the manual says to read the DC rail on the 2 V AC range and that any reading means the supply is unstable. A multimeter undercounts switching ripple at tens of kHz, so a low reading doesn't fully clear the supply; a scope or the twin is the better comparison. No ripple reading recorded.
- This corrects the 2026-12-02 entry: the textures aren't garbled every boot (the Dec 2 photos were taken while it was failing, so warm), and a sagging 5 V doesn't fit a rail that reads high.
- DECIDED: turn the supply down.
- NEXT: trim C58 to about 5.00-5.05 V and measure across a bypass cap next to a texture RAM chip.
