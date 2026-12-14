+++
title = "Panel wiring faults found with jstest"
date = 2026-06-10
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "MAME multicab keyboard control setup" (2026-06-10).*
*Dated from the chat's last update.*
- A P1 input read on at rest: that switch was wired to its NC terminal. Moved it to NO.
- P1 buttons 2, 3 and 5 seemed dead in Primal Rage. jstest readout, the same on both players, in MK numbering (bottom row 1-2-3, top row 4-5-6): 1=3, 2=2, 3=4, 4=0, 5=1, 6=5, start=7, coin=6. Nothing was dead. Primal Rage uses only four buttons, and my rows were flipped: Ultimarc's convention puts SW1-3 on the top row, and my bottom row was on SW1-3.
- Swapped the rows at the screw terminals on both sides (bottom row to SW4-6, top row to SW1-3).
- After the swap, P2 read 1 = 0 and 4, 2 = 1, 3 = 5, 4 = 3, 5 = 2, 6 = 0 and 4. Buttons 1 and 6 were bridged where their wires land on 2SW3 and 2SW4, which sit next to each other on the strip. Separated them, and jstest looked right after that.
- After the rewire, ES wouldn't confirm into a game because the wizard's mapping was from the old wiring. The fix at the time was to redo the wizard, with a USB keyboard to drive the menus.
- DECIDED: none recorded.
- NEXT: redo the ES wizard.
