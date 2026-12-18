+++
title = "Terminator 2: U95 fails the boot check"
date = 2026-09-22
lastmod = 2026-12-18
status = "open"
depth = "note"
from_memory = false
owner_ok = true
draft = false
games = ["Terminator 2"]
makers = ["Midway"]
year = 1991
hardware = ["Midway Y-Unit"]
boards = []
chips = []
safety = []
symptom = "The boot screen reports U95 as a bad ROM. The game still boots and plays normally."
root_cause = "Not looked into yet."
fix = "None yet. The game runs fine, so nothing has been done."
next_tech = "Reseat and clean U95 first. If it still fails, read it and check it with mame -romident before burning anything."
tools = []
related = ["repairs/terminator-2-p2-gun-x-axis"]
+++

Nothing done on it yet: the check shows at boot, but the game runs fine. U95 is a graphics ROM on the CPU board, so it has nothing to do with the gun faults. Another owner with a failing U95 (a KLOV thread) saw backgrounds in some scenes turn into vertical lines.

## Plan

1. Pull U95, clean the legs and the socket, reseat.
2. If it still fails, read it on the T48 and run `mame -romident` against the dump.
3. No match: burn a new chip for the revision on its label (not recorded yet). Don't copy the old chip. One owner did, then tried a dual-wipe socket, a 5 V adjustment and reseating, with no change.
4. A match: the problem is the socket or the board.
