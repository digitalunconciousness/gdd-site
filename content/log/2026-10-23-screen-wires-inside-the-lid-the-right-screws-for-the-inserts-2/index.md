+++
title = "Screen wires inside the lid; the right screws for the inserts"
date = 2026-10-23
projects = ["gatbox"]
modules = ["enclosure"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Internalizing wires on prototype" and "Screws for heat inserts" chats.*
- The working box's screen cables loop outside the lid round the hinge, a pinch and snag risk. Plan: a pass-through near
  the hinge axis, an FPC ribbon HDMI kit, and a soldered four-wire touch lead from the panel's pads (5V, GND, D+, D−),
  with the panel's 5 V from the main rail and only GND/D+/D− to the Pi. HDMI has no pads, so it stays a ribbon.
- On a plain USB-C buck the Pi can't negotiate PD and caps USB at 600 mA: set `usb_max_current_enable=1` or
  `PSU_MAX_CURRENT=5000`.
- Screws wouldn't thread into the installed inserts. Suspects: self-tapping screws sold as M2.5 machine screws (pointed
  tip, coarse pitch), PETG squeezed into the insert bore, a crooked insert, or a screw bottoming out. For the Pi, M2.5 × 6
  (or 5) instead of × 8. Rule: boss hole depth = screw length − clamped thickness + 0.5. Inserts go in narrow end first.
