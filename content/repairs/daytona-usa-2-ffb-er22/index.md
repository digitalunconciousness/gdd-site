+++
title = "Daytona USA 2: weak force feedback, Er 22"
date = 2026-07-15
lastmod = 2026-12-13
status = "partial"
depth = "note"
from_memory = false
owner_ok = true
draft = false
games = ["Daytona USA 2"]
makers = ["Sega"]
year = 1998
hardware = ["Sega Model 3"]
boards = ["FFB drive board", "Servo amp board"]
chips = []
safety = ["powered-board"]
symptom = "After a steering pot swap, steering read correctly in test but force feedback was dead and the drive board showed Er 22."
root_cause = "Not found. Cleaning the servo amp board brought force feedback back, but what actually fixed it is unknown. The board has two heat-marked power parts."
fix = "Cleaned the servo amp board. FFB is back but sometimes weak; the boot test still shows Er 22, as far as we know, and the game boots anyway."
next_tech = "With steering reading correctly in test and Er 22 on the drive board, look at the servo amp board first."
tools = []
related = []
+++

## How it was diagnosed

- Force feedback on this cabinet uses two boards: the drive board, a logic board with the 7-segment display where Er 22 shows, and a separate servo amp board that drives the motor. A forum case with the same symptom traced Er 22 to the servo amp board.
- Sega part numbers from that research, not yet read off this cabinet's stickers: drive board 838-13481, servo amp board 838-12912-01. The servo amp's silkscreen reads KPC-7094V-0, a PCB fab number.
- On the servo amp board, two wedge-shaped power parts showed heat marks. They haven't been identified or tested yet.

## Fix so far

Cleaned the servo amp board. The wheel has force feedback again but is sometimes weaker than it should be. The boot test still shows an error, Er 22 as far as we know, and the game boots past it. Not much has been done on it since.

## Still open

Whether the heat-marked parts are failing, and what the boot error is now.
