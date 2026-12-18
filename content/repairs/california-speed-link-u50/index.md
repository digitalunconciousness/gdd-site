+++
title = "California Speed: the pair won't link (a 200 MHz U50)"
date = 2026-12-04
lastmod = 2026-12-18
status = "diagnosed"
depth = "full"
from_memory = false
owner_ok = true
draft = false
games = ["California Speed"]
makers = ["Atari Games"]
year = 1998
hardware = ["Midway Seattle"]
boards = []
chips = ["EPM7032"]
safety = []
symptom = "The two California Speed cabinets have never linked."
root_cause = "Mismatched U50 speed PLDs. California Speed needs 150 MHz; one board's U50 runs it at 200."
fix = "Put an A-21859 in the 200 MHz board's U50 socket with a PLCC extractor. Not done yet."
next_tech = "U50 sets a Seattle board's CPU speed, not DIPs or jumpers. Read the label on U50 before linking two boards."
tools = ["PLCC extractor (planned)"]
related = ["repairs/california-speed-texture-corruption"]
[[parts]]
ref = "U50 (150 MHz board)"
part = "A-21859"
note = "Label \"Seattle A-21859 U50 (c)1997 Midway\", no speed marked: 150 MHz. Altera EPM7032 (EPM7032LC44-10 per a collector), PLCC44, socketed."
[[parts]]
ref = "U50 (200 MHz board)"
part = "A-22139"
note = "Label \"SEATTLE 200 U50 A-22139 (c)1998 MIDWAY\": 200 MHz. Wanted by Vapor TRX, Hyperdrive and Mace owners, so it's trade bait."
[[parts]]
ref = "U50 substitute"
part = "ATF1502AS-10JU44"
note = "Only with the A-21859 logic copied into it: it ships blank, and no public dump of the A-21859 has been found (checked 2026-12-14)."
[[sources]]
title = "KLOV California Speed linking thread (an owner who tried 200 MHz got the same failure)"
+++

## How it was diagnosed

1. Found that U50, the socketed Altera EPM7032 PLD (PLCC44) near the middle of the board, sets the Seattle board's CPU speed.
2. Read both U50 labels from photos: one board has an A-21859 (150 MHz), the other an A-22139 marked "SEATTLE 200" (200 MHz). Which board is in which cabinet isn't recorded.
3. California Speed needs 150 MHz. Seattle boards exist at 144, 150, 192 and 200 MHz. Per collectors, Blitz, Blitz 99, Blitz 2000, CarnEvil and California Speed are 150 MHz games; Hyperdrive, Mace and Vapor TRX are 200.

## Fix

Swap an A-21859 into the 200 MHz board. A dead board is a fine donor, since the chip is socketed. The 200-rated CPU runs fine at 150.

## Options looked at (2026-12-04)

- A blank ATF1502AS-10JU44 (about $3.36): right package and voltage, but someone has to read the logic out of a good A-21859 with a programmer that supports the EPM7032 (Midway may have read-protected it), convert the .pof with Microchip's POF2JED, and program it over JTAG (Microchip's ATDH1150USB cable, $92.89 at DigiKey). That means pulling the only good 150 chip and hoping it reads.
- No A-21859 for sale on its own. Working Seattle boards seen: Blitz 2000 Gold with CF at $300, then $250 before it sold; Blitz with SSD $449.95 on eBay; Blitz 99 with its drive $275.
- Trade the spare A-22139 for an A-21859 first; then a dead Blitz or CarnEvil board if nobody bites in a week or two. No result yet.

## For the next tech

Donor sources are any California Speed, NFL Blitz, Blitz 99 or 2000, or CarnEvil board, dead or alive. Going up to 200 MHz also needs a 200-rated CPU.
