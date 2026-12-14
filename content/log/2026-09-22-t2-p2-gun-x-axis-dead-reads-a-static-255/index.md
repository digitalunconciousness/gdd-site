+++
title = "T2 P2 gun X axis dead, reads a static 255"
date = 2026-09-22
projects = ["raf"]
modules = []
repairs = []
imported = true
reconstructed = false
draft = true
+++
*Dated from the chat's last update.*
*Reconstructed 2026-12-14 from chat "Terminator 2 arcade gun repair" (2026-09-22).*
- Terminator 2 at the barcade. The P2 gun aims up and down only, no left or right.
- Done before this session: P2 pot replaced, no change. A coin had been wedged in the bridge rectifier and blew a fuse; the fuse was replaced with a 7A, still no aim. Lots of gunk (probably booze or soda) on the driver board with the fuses.
- Test menu: P2 X sits at 255 and never moves. It dropped to 254 for a moment while we were soldering wires to the pot, so the pot wire does reach the ADC.
- The guns plug into the Coil/Lamp Driver board, and the gun ADC is U2 (ADC0844) on that board.
- Per a KLOV thread on T2 fuse ratings (not the manual), the rectifier fuse is F4, 7A slow-blow, on the +20 V supply for the recoil solenoids and flash lamps. It doesn't feed the pots, so the fuse swap couldn't fix aim.
- Resistance checks from the board to the pot looked fine. Powered voltage checks not taken yet.
- These notes put the ADC's four inputs on U2 pins 4-7. That was wrong; see 2026-12-07.
- DECIDED: none recorded.
- NEXT: with the game on, meter the X pot (outer lugs about 5 V, X ground lug to Y ground lug 0 V, wiper should swing). Then the P2 +5 V pin at the driver board header to split connector from board. 1k-to-ground injection test at the pot, then the header pin, then the U2 pin. Swap the P1/P2 gun plugs. Pull the board and clean it (distilled water, then 99% IPA, dry overnight). No result recorded.
