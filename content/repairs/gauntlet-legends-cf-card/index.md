+++
title = "Gauntlet Legends: freezing, new CF card"
date = 2026-11-12
lastmod = 2026-12-13
status = "fixed"
depth = "note"
from_memory = false
owner_ok = true
draft = false
games = ["Gauntlet Legends"]
makers = ["Atari Games"]
year = 1998
hardware = ["Midway Vegas"]
boards = []
chips = []
safety = []
symptom = "The game froze during attract mode, always at the same spot. Never at boot or during play."
root_cause = "The CF card. The freezes stopped once it was replaced."
fix = "Imaged the original card, wrote the image to a new card and verified it. Weekend freeze test, then back on the floor, running clean since."
next_tech = "Use conv=nocreat on every dd write: a mistyped device name otherwise becomes a regular file in /dev and dd reports success."
tools = ["CF-to-IDE adapter", "IDE/SATA USB dock (XinTop XT-U33502)", "dd", "sha256sum"]
related = []
+++

## Fix

1. Hashed the original card twice; the two hashes matched.
2. Imaged it, wrote the image to a new card and checked the new card against the image.
3. The game's own disk and file checks passed. Registered users and player progress matched after the swap.
4. Left it running over a weekend to test for the freeze, then back on the floor. Running clean since.

## For the next tech

- `dd` pointed at a device that doesn't exist (a placeholder like `/dev/sdX` left in a pasted command) doesn't fail. It creates a regular file in `/dev`, fills it, and reports success. Use `conv=nocreat` on every write, and write placeholders as `‹X›` so they can't run.
- This card's first sector was all zeros, so "sector 0 isn't blank" is no proof of a good read. Check for data further in.
