+++
title = "SegaSonic the Hedgehog, IC17 part 3: a week on the real board, and the first full clear"
date = 2026-12-28
lastmod = 2026-12-30
status = "partial"
depth = "full"
from_memory = false
owner_ok = true
draft = false
projects = ["segasonic"]
games = ["SegaSonic the Hedgehog"]
makers = ["Sega"]
year = 1993
hardware = ["Sega System 32"]
boards = ["Sega System 32 ROM board, Japan Rev.C"]
chips = ["27C1024", "27C020"]
safety = []
symptom = "Freezes on the frame it was rendering after a failed or finished game. See part 1 for the cause."
root_cause = "Conversion code never clears the cleared-levels counter at new game."
fix = "The repaired IC17 from part 2. Status: **the board has been on since Dec 21. On Dec 28 it got the good ending, went through the credits and name entry, and the new game after it started with no freeze. A public test comes before we call it fixed.**"
next_tech = "Before you blame a repair for a bad run, check the controls. Our first run after a week on ended badly because of a sticky trackball, not the board."
tools = []
related = ["repairs/segasonic-ic17-part-1-the-diagnosis", "repairs/segasonic-ic17-part-2-the-burn"]
[[parts]]
ref = "IC17"
part = "AM27C1024-150DC"
note = "The repaired chip from part 2."
[[parts]]
ref = "IC9"
part = "original"
note = "The original EPR-15780C. Its pin was bent, not broken off, and we saved it."
[[parts]]
ref = "IC8, IC18"
part = "original"
note = "Stay original."
+++

**Status: first full clear on the real board, on Dec 28. A public test comes before we call it fixed.**
[Part 1](/repairs/segasonic-ic17-part-1-the-diagnosis/) was the diagnosis and the 20 byte patch to IC17. [Part 2](/repairs/segasonic-ic17-part-2-the-burn/) was the burn and the first power-on on Dec 21. This part is the board test.

**Want to fix your own board? The patch file and the steps are in [the how-to](/repairs/segasonic-ic17-how-to/).**

## A week on

We got the board running on Monday, Dec 21, and left the cab on. A week later, on Dec 28, we came in and it was still running. Everything worked.

## The bad ending first

The first run on Dec 28 was on the board as it had been all week, with no power cycle. It ended on the bad ending. That wasn't the board: one of the trackballs was sticky, and some of it was operator error.

We turned the cab off, cleaned the trackballs with isopropyl alcohol and turned it back on.

## The good ending, then a new game

The next run got the good ending, and we went through the credits and name entry. Then a new game started and played normally, with no freeze.

That new game is the point of this whole series. Before the fix, the game after the ending is where the board locked up. This time it didn't. We got it on video.

That's the first full clear on the real board with the repaired IC17.

## IC9

In part 2 we thought the original IC9 (EPR-15780C) had a pin broken off, so I burned a new AMD chip to replace it. The pin turned out to be just bent up, and we were able to save the original. The original IC9 was in the board for this test, not the new chip. IC8 and IC18 are original too, and IC17 is the repaired chip.

## Credit

The conversion on this board is Apocalypse's 2018 System 32 desuicide, which lets the game run without its original security chip. Our fix is one missing step on top of that work. We're not the first to run SegaSonic without the chip.

## What's next

One clear isn't acceptance. Next is a public test, with players on it, and we won't call it fixed before that.

For the next tech: when a run ends badly on a cab that's been on for days, check the controls before you blame the board or the repair. A sticky trackball can lose a run on its own.
