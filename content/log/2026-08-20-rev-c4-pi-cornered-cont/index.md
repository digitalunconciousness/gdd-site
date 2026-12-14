+++
title = "rev c4: Pi cornered (cont.)"
date = 2026-08-20
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = false
+++
- BUG (the owner's catch): c3 CENTRED the board in Y → 16.18 mm
  from its port edge to the +Y wall. Plus the 4 mm wall = a
  20 mm tunnel; micro-HDMI/USB-C overmoulds bottom out on the
  OUTSIDE of the box. Ports would have been unusable.
- FIXED: pi_y0 = OY − wall − 56 − 3 → board y 33.36..89.36,
  3.00 off the +Y wall (same 3.00 that worked on rev a).
  29.36 free on −Y for GPIO ribbon + D02 run.
- KNOCK-ON: win_end_y0 was keyed to the board's −Y edge —
  correct while centred, wrong once cornered. Re-keyed to the
  HDMI edge: y = pi_y0 + 6, w = 50 → A 0..50, exactly rev a's
  window. Ends at the +Y fillet start, so no corner notch.
- Intakes shifted to y 34/47/60/73, all under the new footprint.
- +Y sill 8.0 → 6.5 as microSD insurance (SPECULATIVE — card
  edge unconfirmed on Pi 5).
- DRY-FIT BEFORE OVERNIGHT: micro-HDMI seating + microSD reach.
  Everything else in c4 derives from the validated rev a print.
