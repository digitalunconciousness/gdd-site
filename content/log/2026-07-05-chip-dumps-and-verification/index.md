+++
title = "Chip dumps and verification"
date = 2026-07-05
projects = ["segasonic"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
*From the SegaSonic project's journal; dated from the chat it came from.*

Dumped all five socketed program-side chips on an XGecu T48 with minipro. Lessons paid for
in bad reads:

- The FireMinipro Qt GUI produced wrong-device errors and eventually crashed the machine
  with a kernel OOM mid-read. Abandoned it; the minipro **CLI** has been reliable since.
- IC8 and IC17 (both 27C1024) got physically transposed between read attempts. Sticker
  verification (786C = IC8, 787C = IC17) plus physical marking on the chips is now standard
  practice before any socket goes hot.
- Poor ZIF seating produced dumps with data lines D1–D6 stuck high. Reseat and re-verify
  until consecutive reads match.

Final verified dumps: IC17 `ca8a12cf`, IC8 `fc4b7a25` (both differ from MAME's stock
program CRCs, as expected for patched images); IC9 `2db66fd2`, IC18 `65b06c25`, IC36
`0fe7422e` — the last three **byte-identical** to the MAME originals, ruling out the
"corrupt data ROM" theory that circulates in the threads.
