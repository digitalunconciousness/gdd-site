+++
title = "Mule Mk II cut (gatbox-mule-2.scad)"
date = 2026-08-13
projects = ["gatbox"]
modules = ["rail", "enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- MEASURED: Pi 5 board underside → Active Cooler top = 14.98 mm.
  Rev C's pi_h=30 was padded fiction; the stack drops 9 mm.
- DECIDED: D02 stays resident. Meter flips — display/D02 end
  over storage (+X), jacks over the Pi bay (−X). D02 head hangs
  through a shelf slot; service loop coils in storage, exits the
  side window, short external jog into USB-A. Side cover notched.
- DECIDED: flush spec. Rim 79.98, meter face 79.48 (0.5 sub-flush);
  thumb scallops both X ends; −X scallop doubles as lead exit.
- Mk II: 196.83 × 96.36 × 79.98. THREE parts (hull / shelf /
  latch finger). 4.0 walls throughout. Pi direct-mounts to floor
  bosses (M2.5 heat-sets); pi_tray, deck, cradle all retired.
- SUPERSEDED: Rev C body reprint + pi_tray print — cancelled.
- STILL GATING: cradle-jig numbers (nose undercut, shoulder
  height) → catch + finger. TODO(d02): verify slot vs clipped
  dongle before P1. Renders clean, bbox exact.
