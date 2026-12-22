+++
title = "Burn profiles for the SegaSonic chips"
date = 2026-12-18
projects = ["gatbox", "segasonic"]
modules = ["t48"]
repairs = ["repairs/segasonic-ic17-part-2-the-burn"]
+++
The profiles behind the SegaSonic burns. The burns themselves are in
[part 2 of the repair](/repairs/segasonic-ic17-part-2-the-burn/).

- IC9 (EPR-15780C) has a leg broken off, so we're putting in a new AM27C020, burned from the
  known-good image. That image matches MAME's list, which is right for this board: the conversion
  leaves IC9 stock.
- IC17 sits in the T48 with no adapter (we read that with `minipro -d`), and its byte order comes
  from our IC8 read, so the profile says `as-read`.
- The first IC17 profile expected MAME's stock chip. This board is a desuicide conversion, so the
  stock image would have been the wrong one. I caught it in the runbook before anything was burned,
  and the profile expects the SHA-256 of our repaired image now. A tool that refuses anything that
  doesn't match is only as good as what you tell it to match.
- IC8 has bent pins, so I gave it a profile too, expecting our own read of the conversion's IC8. It
  went in as IC18 first, because that's what I asked for. I meant IC8, and the IC18 profile is
  gone.
- Claude wrote a runbook for the laptop agent that drives the Pi over SSH: the IC8 read, then the
  IC9 and IC17 burns, one step and one check at a time.
