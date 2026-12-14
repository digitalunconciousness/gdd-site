+++
title = "Terminator 2: P2 gun X axis dead"
date = 2026-09-22
lastmod = 2026-12-14
status = "fixed"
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
root_cause = "A bad ground in the P2 gun, near the barrel."
fix = "Soldered the ground to the pot. The P1 bomb button was replaced in the same session, getting the cab ready for the floor."
next_tech = "A gun axis stuck at one value with a good pot: check the ground inside the gun first, near the barrel, before going into the board."
tools = ["meter"]
related = ["repairs/terminator-2-both-guns-dead", "repairs/terminator-2-u95-boot-check"]
[[parts]]
ref = "P2 X pot"
part = "5K pot, long shaft"
note = "Nothing special. Replaced before this session; it didn't change the fault, which was the ground."
[[parts]]
ref = "P1 bomb button"
part = "Standard pushbutton"
note = "Nothing special. Replaced in the same session."
[[parts]]
ref = "F4"
part = "7 A slow-blow"
note = "Per a KLOV thread on T2 fuse ratings, not the manual [fill: confirm against the manual]. It feeds the +20 V recoil solenoids and flash lamps, not the pots."
+++

## How it was diagnosed

1. Before the session: the P2 pot was replaced, with no change. A coin had been wedged in the bridge rectifier and blew a fuse; the fuse was replaced with a 7 A, still no aim.
2. Test menu: P2 X frozen at 255. It dropped to 254 for a moment while wires were being soldered to the pot, so the pot wire does reach the ADC.
3. Resistance from the board to the pot looked fine. Powered voltages not taken yet.

## Fix

The fault was a bad ground in the P2 gun, near the barrel. We soldered the ground to the pot, and X read again. In the same session the P1 bomb button was replaced. This was the work that got the cab ready to go out to the floor. (The fix is from the owner's account, 2026-12-14.)

The December fault, where both guns read X = 255, Y = 0, is a different one with the same look: it came after the cab was on the floor, and after customer contact. See the related page.

## For the next tech

- Lots of gunk (probably booze or soda) on the driver board with the fuses. Clean it before chasing the fault.
- The September notes put the ADC inputs on U2 pins 4 to 7. The confirmed pinout is pins 3 to 6, with pin 7 analog ground.
