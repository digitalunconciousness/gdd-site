+++
title = "Space Invaders Deluxe: stuck on Balloon Bomber"
date = 2026-11-27
lastmod = 2026-12-14
status = "open"
depth = "note"
from_memory = false
owner_ok = false
draft = true
games = ["Space Invaders Deluxe"]
makers = ["Midway"]
# year = [fill]
hardware = []
boards = ["Braze Invaders Multigame (SIM)"]
chips = []
safety = []
symptom = "Boots into Balloon Bomber instead of Deluxe. None of the buttons seem to work, and none of them change the game."
root_cause = "[fill: not found]"
fix = "[fill: none recorded]"
next_tech = "Coin up first: a credit with dead buttons points at the panel's shared ground or a loose plug; no credit points at the edge connector or the input chips."
tools = []
related = []
+++

## The setup

A Midway upright Space Invaders Deluxe on the original L-shaped boardset, with a Braze Technologies "Invaders Multigame" (SIM) daughterboard in the 8080 CPU socket. 8 in 1: Space Invaders, Space Invaders Deluxe, Jatre Specter, Lunar Rescue, Space Laser, Balloon Bomber, Galaxy Wars, Super Earth Invasion. Deluxe's title screen reads "Space Invaders Part II"; that's normal.

## How it was diagnosed

1. Identified the Braze SIM board from a photo of the logic board.
2. Tried P1 START + P2 START to open the menu. No button changed the game. [fill: in attract or during a game]

Likely cause, not confirmed: someone opened the menu from the control panel and picked Balloon Bomber, and the kit kept it across power cycles.

## Checks lined up, quickest first

1. Watch attract for 30 s to see whether the board has crashed.
2. Power off for 10 s and read the Braze power-up diagnostics.
3. Drop a coin (see the next-tech line).
4. Press P1 START + P2 START during a game, not in attract: a RetroBlast review of the kit opens the menu that way.
5. Start a game with each start button alone, to find a dead switch.

## For the next tech

Braze's product page documents the menu (P1 START + P2 START), free play, high-score save, power-up diagnostics, on-screen settings and a test mode. It doesn't document a menu lock or a default-game setting (checked 2026-12-14).
