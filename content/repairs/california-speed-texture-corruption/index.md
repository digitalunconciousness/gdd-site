+++
title = "California Speed: texture corruption and boot loops"
date = 2026-11-25
lastmod = 2026-12-13
status = "open"
depth = "note"
from_memory = false
owner_ok = true
draft = true
games = ["California Speed"]
makers = ["Atari Games"]
year = 1996
hardware = ["Midway Seattle"]
boards = []
chips = []
safety = []
symptom = "Random texture corruption on the cars, license plate and HUD bar; track scenery stays clean. Clears only on reboot. Occasional boot loops. Never seen straight from boot."
root_cause = "Not found yet. CF card and power supply ruled out."
fix = "None yet. DRAM and the graphics side are next."
next_tech = "A working twin cabinet is the best test fixture: swap one part at a time and see whether the fault follows the part or stays with the machine."
tools = ["[fill]"]
related = []
+++

## The setup

Two California Speed cabinets side by side. Cab A has the fault; cab B is a working twin.

## Ruled out

- The CF card: swapped cards between the two cabinets. The glitches stayed with cab A.
- The power supply: it reads steady. [fill: how it was checked: meter, GATBOX rail log or probe, and the readings]

## Still on the list

- DRAM and the graphics side (3dfx Voodoo). [fill]
- From earlier: the cab-side Molex for the CF adapter (that adapter's pins had been bent) and the IDE cable. [fill: checked?]
