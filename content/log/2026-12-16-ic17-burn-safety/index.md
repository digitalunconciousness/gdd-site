+++
title = "IC17 burn safety"
date = 2026-12-16
projects = ["gatbox", "segasonic"]
modules = ["t48"]
repairs = ["repairs/segasonic-ic17-part-1-the-diagnosis"]
+++
Before a new IC17 went anywhere near the T48, I had Claude audit GATBOX's whole burn path against my
list: the T48 workflow, power, logging, safety and the dashboard. A plan first, no changes. My
answers to what it found: pin the T48 to firmware 00.1.32, refuse a burn when a hash doesn't match,
keep power manual, and build steps 1 to 5. Claude built them:

- Every image, every read and every read-back gets a SHA-256 now.
- minipro only gets the options gatbox-dump actually needs, and every chip job stops if the T48
  reports a firmware other than 00.1.32, or none at all.
- A burn needs a profile for its part: the part, the package, the adapter, the byte order, and the
  image the chip has to end up with. Anything that doesn't match is refused, and the chip has to
  read all 0xFF before the write starts. That goes for every chip now, not only IC17.
- Every job gets its own run folder with the operator, the board revision, the video time and
  notes, and I can add POWER-ON and WARM RESET events to it afterwards. New files in the archive
  are read-only.
- IC17's adapter and byte order were left blank on purpose. A dump of the original chip tells the
  byte order, and the adapter is however the chip sits in the T48. Until both were filled in, the
  dashboard refused the burn and said why, which is exactly its job.
- Power stays manual. I don't own an INA226, relays or the e-ink strip, so none of that went in.
  No system config changed.

Next: merge and install, read the firmware and the part off minipro on the Pi, dump the original
IC17, fill in the profile, then the first burn. Step 6, the procedure card and pinout on the
screen, waits for a datasheet.
