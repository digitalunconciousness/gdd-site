+++
title = "SegaSonic runs on the real board"
date = 2026-12-21
projects = ["segasonic"]
modules = []
repairs = ["repairs/segasonic-ic17-part-1-the-diagnosis", "repairs/segasonic-ic17-part-2-the-burn"]
+++
The first power-on of the SegaSonic board with the repaired IC17.

- We wired up the cab's power. The game had sound but no picture.
- With the original ROMs back in, nothing changed, so the new chips weren't the cause.
- We ran wires and found the screen sync wires weren't separated properly. Once they were, the
  game ran.
- With the repaired IC17 back in, we played through to the bad ending. The new game after it
  started and played normally. That's the path that froze before.
- Not acceptance yet: three cold power-ons, a full clear through the credits and name entry,
  repeated escapes without a reset, continues and extended play are still to do.

Next: a try at the full clear on Dec 23. Part 3 of the write-up goes up after acceptance.
