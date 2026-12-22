+++
title = "Burn profiles for the SegaSonic chips"
date = 2026-12-18
projects = ["gatbox", "segasonic"]
modules = ["t48"]
repairs = ["repairs/segasonic-ic17-part-2-the-burn"]
+++
The profiles behind the SegaSonic burns. The burns themselves are in
[part 2 of the repair](/repairs/segasonic-ic17-part-2-the-burn/).

- IC9 (EPR-15780C) has a leg broken off, so it gets a new AM27C020, burned from the known-good
  image. That image matches MAME's list, which is right for this board: the conversion leaves IC9
  stock.
- IC17 sits in the T48 with no adapter (my `minipro -d` read), and its byte order comes from my IC8
  read, so the profile says `as-read`.
- The first IC17 profile expected MAME's stock chip. This board is a desuicide conversion, so the
  stock image would have been the wrong one, and I caught it in the runbook before anything was
  burned. The profile expects the SHA-256 of my repaired image now. A tool that refuses anything
  that doesn't match is only as good as what you tell it to match.
- IC8 has bent pins, so it got a profile too, expecting my own read of the conversion's IC8. It
  went in as IC18 first. It was IC8 all along, and the IC18 profile is gone.
- Claude wrote a runbook for the laptop agent that drives the Pi over SSH: the IC8 read, then the
  IC9 and IC17 burns, one step and one check at a time.
