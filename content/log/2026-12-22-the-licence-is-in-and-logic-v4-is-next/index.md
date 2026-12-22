+++
title = "The licence is in, and LOGIC v4 is next"
date = 2026-12-22
projects = ["gatbox", "cabcrawl", "tracker", "segasonic"]
modules = ["logic", "dash", "t48"]
repairs = ["repairs/segasonic-ic17-part-2-the-burn"]
+++
Mostly a catch-up day. A week of work got done that the docs hadn't caught up with.

- The licence is in. I merged the PRs in all three repositories and deployed Cabcrawl and the
  Tracker, so their footers carry the credit and a link to the source. CI passed on every main
  branch afterwards.
- I checked these on the 7-inch screen: PRIVACY (with a test recording), LOGIC v3 on the Pi and the
  archive, WRITES, and the integrity sweep's line and tile. That also closed out LOGIC's first
  capture on the 7-inch, the import of the laptop captures, and the check that the analyzer's
  sticker labels match its inputs.
- SegaSonic: we burned IC9 and IC17 and the board runs
  ([part 2](/repairs/segasonic-ic17-part-2-the-burn/)). Acceptance comes next, with a full clear
  planned for Dec 23. IC8 stays original. I'm skipping step 6 of the burn-safety plan, the
  procedure card and pinout on the screen. The job got done without it.
- From the design note: player photos stay off, player reports wait for staff to confirm them, and
  the player-label switch is per location with an off switch per machine. The write-ups on this
  site stay under their own terms.
- The logic analyzer cost $19.99. CF cards go through the CF-to-IDE adapter on the dock for now,
  since the old reader has a broken pin.
- I approved LOGIC v4. The beginner side comes first: VCD and CSV export, a doc that says plainly
  what the tab can't do yet next to PulseView and Saleae Logic, a source for every limit, a next
  step for every failed check, and a build doc for the analyzer. Then the power side: HUNT, which
  captures over and over until something fails, triggers on more than one line, glitch search, and
  the known-good capture drawn faintly under the new one.
- We use the analyzer on boards in powered machines, so that's now the one exception to "nothing is
  wired from the cabinet to the Pi". The analyzer's ground clip is the Pi's ground, so it goes on
  the board's logic ground before any signal hook.
- PHILOSOPHY.md still said no licence had been chosen. Fixed.

Next: building LOGIC v4's first half, and a full clear on SegaSonic.
