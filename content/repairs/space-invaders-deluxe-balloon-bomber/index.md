+++
title = "Space Invaders Deluxe: stuck on Balloon Bomber"
date = 2026-11-27
lastmod = 2026-12-14
status = "fixed"
depth = "note"
from_memory = false
owner_ok = true
draft = false
games = ["Space Invaders Deluxe"]
makers = ["Midway"]
hardware = []
boards = ["Braze Invaders Multigame (SIM)"]
chips = []
safety = []
symptom = "Boots into Balloon Bomber instead of Deluxe. None of the buttons seem to work, and none of them change the game."
root_cause = "Most likely a customer who knew the multigame menu switched it to Balloon Bomber and didn't switch it back. Not confirmed."
fix = "Held P1 START + P2 START at power-on to get into the kit's menu. Moving around the menu didn't work, but a button press there put it back on Deluxe, and it has stayed there since."
next_tech = "Hold P1 START + P2 START while it boots to get into the multigame's menu. If the buttons really are dead, coin up first: a credit with dead buttons points at the panel's shared ground or a loose plug, and no credit points at the edge connector or the input chips."
tools = []
related = []
+++

## The setup

A Midway upright Space Invaders Deluxe on the original L-shaped boardset, with a Braze Technologies "Invaders Multigame" (SIM) daughterboard in the 8080 CPU socket. 8 in 1: Space Invaders, Space Invaders Deluxe, Jatre Specter, Lunar Rescue, Space Laser, Balloon Bomber, Galaxy Wars, Super Earth Invasion. Deluxe's title screen reads "Space Invaders Part II"; that's normal.

## How it was fixed

1. Identified the Braze SIM board from a photo of the logic board.
2. P1 START + P2 START with the game running changed nothing.
3. Holding P1 START + P2 START while it booted got into the kit's menu. Moving around in it didn't work (probably a press of the button that starts the selected game), but the game came back as Deluxe, and it hasn't changed since.

The likely cause is a customer who knew the menu: they switched games and didn't switch back. How to pick a game in the menu on purpose hasn't been tried since.

## For the next tech

- Hold P1 START + P2 START at power-on for the menu. A RetroBlast review of the kit opens it during a game, which didn't work here.
- If the buttons really are dead, coin up first: a credit with dead buttons points at the panel's shared ground or a loose plug, and no credit points at the edge connector or the input chips.
- Braze's product page documents the menu, free play, high-score save, power-up diagnostics, on-screen settings and a test mode. It doesn't document a menu lock or a default-game setting (checked 2026-12-14), so a customer who knows the combo can change the game again.
