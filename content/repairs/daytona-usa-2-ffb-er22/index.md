+++
title = "Daytona USA 2: weak force feedback, Er 22"
date = 2026-07-15
lastmod = 2026-12-13
status = "partial"
depth = "note"
from_memory = false
owner_ok = true
draft = true
games = ["Daytona USA 2"]
makers = ["Sega"]
year = 1998
hardware = ["Sega Model 3"]
boards = ["FFB drive board", "Servo amp board"]
chips = []
safety = ["powered-board"]
symptom = "After a steering pot swap, steering read correctly in test but force feedback was dead and the drive board showed Er 22."
root_cause = "Not confirmed. The servo amp board had two heat-marked power parts."
fix = "Cleaned the servo amp board. FFB is back but sometimes weak; the boot test still errors and the game boots anyway."
next_tech = "With steering reading correctly in test and Er 22 on the drive board, look at the servo amp board first."
tools = ["[fill]"]
related = []
+++

## How it was diagnosed

- Force feedback on this cabinet uses two boards: the drive board, a logic board with the 7-segment display where Er 22 shows, and a separate servo amp board that drives the motor. A forum case with the same symptom traced Er 22 to the servo amp board.
- Sega part numbers from that research, not yet read off this cabinet's stickers: drive board 838-13481, servo amp board 838-12912-01. The servo amp's silkscreen reads KPC-7094V-0, a PCB fab number.
- On the servo amp board, two wedge-shaped power parts showed heat marks. [fill: their designators and part numbers; were they tested?]

## Fix so far

Cleaned the servo amp board. The wheel has force feedback again but is sometimes weaker than it should be. The boot test still shows an error [fill: still Er 22?], and the game boots past it.

## Still open

Whether the heat-marked parts are failing, and what the boot error is now.
