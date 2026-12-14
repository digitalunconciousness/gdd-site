+++
title = "Terminator 2: P2 gun X axis dead"
date = 2026-09-22
lastmod = 2026-12-14
status = "open"
depth = "note"
from_memory = false
owner_ok = false
draft = true
games = ["Terminator 2"]
makers = ["Midway"]
year = 1991
hardware = ["Midway Y-Unit"]
boards = ["Coil Lamp Driver A-14915"]
chips = ["ADC0844"]
safety = ["powered-board"]
symptom = "The P2 gun aims up and down only. Test menu P2 X sits at 255 (254 for a moment while the pot wires were being soldered)."
root_cause = "[fill: not found; an open X-pot ground or a bridge to +5 V were the leading suspects]"
fix = "[fill: none recorded]"
next_tech = "Clean the drink residue off the driver board before anything else, then take powered voltages at the pot."
tools = ["meter"]
related = ["repairs/terminator-2-both-guns-dead", "repairs/terminator-2-u95-boot-check"]
[[parts]]
ref = "P2 X pot"
part = "[fill: part number]"
note = "Already replaced before this session; no change."
[[parts]]
ref = "F4"
part = "7 A slow-blow"
note = "Per a KLOV thread on T2 fuse ratings, not the manual [fill: confirm against the manual]. It feeds the +20 V recoil solenoids and flash lamps, not the pots."
+++

## How it was diagnosed

1. Before the session: the P2 pot was replaced, with no change. A coin had been wedged in the bridge rectifier and blew a fuse; the fuse was replaced with a 7 A, still no aim.
2. Test menu: P2 X frozen at 255. It dropped to 254 for a moment while wires were being soldered to the pot, so the pot wire does reach the ADC.
3. Resistance from the board to the pot looked fine. Powered voltages not taken yet.

## Next

With the game on, meter the X pot: outer lugs about 5 V, X ground lug to Y ground lug 0 V, and the wiper should swing. Then the P2 +5 V pin at the driver board header, to split the connector from the board. A 1k-to-ground injection test at the pot, then the header pin, then the U2 pin. Swap the P1 and P2 gun plugs. Pull the board and clean it (distilled water, then 99% IPA, dry overnight).

## For the next tech

- Lots of gunk (probably booze or soda) on the driver board with the fuses. Clean it before chasing the fault.
- The September notes put the ADC inputs on U2 pins 4 to 7. The confirmed pinout is pins 3 to 6, with pin 7 analog ground.
- [fill: whether this fault was fixed before both guns failed in December]
