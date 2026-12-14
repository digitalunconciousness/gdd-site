+++
title = "rev c2: chirality fix (evening)"
date = 2026-08-19
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- BUG FOUND (the owner's catch): rev b's 90° Pi rotation went the
  wrong way. With USB/eth on −X it placed HDMI on −Y, which is
  the MIRROR of a real Pi 5. Invariant: h × u = +z, where u =
  USB/eth edge normal, h = HDMI edge normal. Verified against
  the rev a print (u=(0,−1,0), h=(−1,0,0) → +z, correct).
  rev c1 gave −z. Correct answer for u=(−1,0,0) is h=(0,+1,0).
- FIXED: HDMI/USB-C window → +Y. GPIO now faces −Y.
- CONSEQUENCE: +Y carries permanently-plugged HDMI (7" panel +
  switch), and the open door hangs down its hinge wall — so
  HINGE moved to −Y, snaps to +Y. Door now opens away from all
  cabling. Implemented as a single y_mirror() wrap, so the door
  is the same part printed mirrored.
- Vents left +Y (they landed inside the new window): intakes to
  the −X end low, web to sill = 4.0 (rev a's tear was a ZERO
  web); exhaust to +Y east, 6 columns × 2 rows, clear of the
  x130 shelf boss. All six verified cutting through.
- Only the HULL changed. Stale STLs purged from outputs.
- STILL OPEN: D02 drop-test on the printed shelf.
