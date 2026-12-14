+++
title = "Box v2, the next enclosure phase (plan, lid rev f, dovetail ladder)"
date = 2026-12-08
projects = ["gatbox"]
modules = ["rail", "t48", "scanner", "disk", "hub", "enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- What started it: box v1's screen broke away from the lid at the carrier studs. The Pi's top USB 3 port is broken, so the
  MEGA4 and the hub HAT have to live inside the box. A pile of cords needs a home on the box. Lighting is coming. The scanner
  pod should slide on without screws.
- The owner's calls:
  - Pods drop onto **vertical dovetails**. This replaces the 2026-10-23 Picatinny rails.
  - Cords live in a **cord pod** (right) and a **drawer** under the core.
  - Homes for the power bricks, USB + HDMI cables, the analyzer and its hooks, the 4 TB store, the T48, and maybe the dock.
  - She thinks the MEGA4 has 3 ports on a long edge and 1 on a short edge (photo to confirm).
- Approach ("v1.5"): keep the box v1 base, which didn't fail. Add a 36 mm plinth under it (drawer, front panel with ARM / MARK
  and a front USB-A, MEGA4 + HAT stacked in a hub bay, the 4 TB store, rear I/O), bolt-on dovetail rails, a taller scanner
  pod, a cord pod with the umbilical trench and the Pi-window recess, and a rear hood over the Pi's USB window that braces
  the MEGA4 jumper. Rig about 321 W × 197 D × 140 H. Base v2 waits for ASA.
- USB plan: the MEGA4 is the inside bus (T48, store, PL-2303, front USB-A); the HAT is the rear I/O (scanner, dock, CF,
  spare). The Pi carries the MEGA4 on the good USB 3 port via a flexible extension, and the HAT and the touch on USB 2. The
  top USB 3 stays empty.
- **Lid rev f** (`gatbox-mule-3.scad`): the four carrier bosses become columns tied full height into the divider and the
  back wall, each with a 3 mm flare at the skin. The fix points are unchanged, so the printed carrier, screen and screws
  carry over. Sweep 0–104.9 and chk_carrier / panel / plug are empty; 108° hits the stop. The BASE echoes are unchanged.
- **Dovetail ladder** (`gatbox-dovetail-coupons.scad`): neck 9, head 13, 4 out, 0.6 reveal, roof 0.5 over the rail top,
  sockets at 0.15 / 0.25 / 0.35 / 0.45. chk_all is empty; -0.05 interferes.
- **Blockout** (`gatbox-box-v2-blockout.scad`): chk_plinth, chk_drawer (0 / 40 / 80), chk_pods, chk_lid and chk_recess are
  empty; the ctl_rail and ctl_store controls hit. The plinth went 30 → 36 because the ARM / MARK nuts have to clear the
  undercut (16 mm fits; 19 mm just; 22 mm doesn't go there).
- Next: print the ladder and lid rev f. Then the MEGA4 / HAT / button / analyzer / brick measurements and a photo of the
  lid break, and after that the plinth as print geometry.

### Same day, afternoon: the MEGA4 and the HAT
- The owner's photo settles the MEGA4: 3 ports on one long edge, 1 on a short edge, the upstream plug on the other short edge
  beside the 3-port corner, USB-C on the opposite long edge.
- MEGA4 in the plinth: back-left, long axis front to back, **upside down** on four 10 mm bosses. Its 3 ports face the
  store (4 TB store, front USB-A, rear USB 3 jack for the dock), the upstream goes out the back into a plinth-level wing of
  the hood, the USB-C takes a right-angle cable, and the 4th port faces the drawer (blocked). chk_m4 is empty. The optional
  floor screw moved from (100, 176) to (100, 188): it hit the rear plug.
- The owner asked about putting the HAT on the Pi's GPIO. Proposed instead: the v1 cavity's back, the hub bay box v1 already
  has. Outside ports and the upstream go through v1's 3-opening mouth, the T48 comes in through the divider pass-through, and
  the PL-2303 is in the same cavity. On the Pi it would need a riser of about 16–19 mm over the Active Cooler, would cover
  half the cooler and push the tray and the T48 up about 10, and would share the header with the lighthub's ribbon.
  chk_hat (vs everything v1 printed in the cavity, the D02 head, the brick and the coil) is empty; 2 mm taller hits the
  head.
- The dock moves to the MEGA4, so imaging is no longer capped by USB 2. There's no spare port with everything plugged in.
- Waiting on: The owner's call on the HAT, a top-down HAT photo (which edges have its ports, where its underside micro-USB
  is, whether the header passes the pins through), and calipers on the MEGA4's port centres before the plinth prints.
