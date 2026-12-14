+++
title = "California Speed: texture corruption and boot loops"
date = 2026-11-25
lastmod = 2026-12-14
status = "open"
depth = "note"
from_memory = false
owner_ok = true
draft = true
games = ["California Speed"]
makers = ["Atari Games"]
year = 1998
hardware = ["Midway Seattle"]
boards = []
chips = []
safety = []
symptom = "Random texture corruption on the cars, license plate and HUD bar; track scenery stays clean. Clears only on reboot. Occasional boot loops. Never seen straight from boot."
root_cause = "Not found yet. CF card and power supply ruled out."
fix = "None yet. DRAM and the graphics side are next."
next_tech = "A working twin cabinet is the best test fixture: swap one part at a time and see whether the fault follows the part or stays with the machine."
tools = ["GATBOX rail logger"]
related = ["repairs/california-speed-link-u50"]
+++

## The setup

Two California Speed cabinets side by side. Cab A has the fault; cab B is a working twin.

## Ruled out

- The CF card: swapped cards between the two cabinets. The glitches stayed with cab A.
- The power supply: GATBOX's rail logger showed solid readings, with no droop.
- Power, by meter (2026-12-04): +5 V read high, not low: 5.20 V at the card and 5.14 V at the Vcc test point near C58, both over the manual's 4.90 to 5.10 V (p. 3-2). The supply was trimmed so C58 reads 5.00 V, and the texture RAM supply then read 5.00 V too.
- Heat: clean cold boots and garbling once warm made a heat fault in the TMU or texture RAM the suspect on 2026-12-04. That was wrong (the owner's correction, 2026-12-14). What the fault is isn't found yet.

## The board

Seattle CPU board: R5000 CPU, Galileo GT64010, 3dfx FBI with 2 MB frame buffer, one 3dfx TMU with 4 MB texture memory, DCS sound, Midway I/O ASIC. [fill: Board A or Board B]

## What the manual gives (no text layer, read by OCR)

- +5 V 4.90 to 5.10 V, adjustable at the supply; +12 V 11.5 to 12.5 V; -5 V -4.75 to -5.25 V (p. 3-2).
- CPU board LEDs (p. 3-9): LED 7/8/9 (+12 V, -5 V, +5 V) solid is normal, blinking is a power fault; LED 2 and 3 blinking is a reset loop; LED 1 (HDD) solid means the drive locked up; LED 5 (I/O) blinking is an I/O ASIC fault. S2 near battery B1 is CPU reset.
- Holding TEST at power-on skips the boot tests and attract. Working RAM (Full) takes about 45 s and tests main RAM, not texture RAM. There's no texture RAM test.

## Still on the list

- DRAM and the graphics side (3dfx Voodoo).
- Watch the LEDs through a reset; swap CPU boards between the cabinets.
- Don't pry a well-bonded heatsink: it can tear pins. The Galileo has to make solid contact or the board won't boot. A donor board must match the original's CPU speed (see the link fault).
- From earlier: the cab-side Molex for the CF adapter (that adapter's pins had been bent) was checked and looks fine. [fill: the IDE cable, checked?]
