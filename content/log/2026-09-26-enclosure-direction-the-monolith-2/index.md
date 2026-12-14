+++
title = "Enclosure direction: the Monolith"
date = 2026-09-26
projects = ["gatbox"]
modules = ["scanner", "disk", "enclosure", "lights"]
repairs = []
imported = true
reconstructed = false
+++
- DECIDED (the owner): GATBOX stops being "a box that holds my tools". Direction = **Monolith**
  (PS2 / Xbox / GameCube, Arasaka black, one lit accent) with the period details: jewel status
  light, small display on the lid, jog dial, swappable faceplate.
- DECIDED (the owner): growth is **sideways only**: a fat-laptop core (A · Compass) plus pods (D · Rig).
  No expanding upward. TSTAK stays on the table for when the rig is TSTAK-sized.
- DECIDED (the owner): **square corners**, and pods at the core's **full closed height**, flush, so the
  rig reads as an extension, not saddlebags. **Half-depth pods**, two to a column, for smaller systems.
- DECIDED (the owner): the lights come from the box of **bare 5 mm single-colour LEDs** (no RGB).
- DRAWN: `gatbox-monolith-blockout.scad` (concept blockout on the Mk III numbers) +
  `gatbox-record-monolith.html` (design record).
  - One shared cross-section (`profile2d()`): every module is it extruded across X. 104.33 tall
    (rim 81 + lid 23.33), 8 × 45° front undercut, grooves at z 14/22/30 (22 = lit), parting V at
    z 81 carried across the pods, 3 × 45° top front chamfer.
  - Phase 2 rig = **scanner pod** (left, 71, EY-H2 under a flush flip door; replaces the left-wall
    holster) | **core** (Mk III, 178.36) | **garage** (right, 60, permanent).
    310.56 × 196.83 × 104.33 closed (113.33 with badge + feet).
  - Bay grid: full pod 196.83 deep, half 98.42; per slot 2 hook pockets (z 60) + a dock
    pass-through (z 20); a 25 × 3 alu splice bar per slot belongs to the pod, runs 60 under the
    neighbour, one thumbscrew from below. Pods keep the lid's snap-tongue zone clear
    (y 22–42, z 68–95, 3 deep).
  - The garage exists because of the screen cables: Mk III ran HDMI + micro-USB out the lid's
    right wall as an external loop, which a flush pod would trap. Now: 90° plugs at the panel,
    one bundle clipped along the lid wall in an open trench (26 wide, floor z 84, y 74 → back),
    diving into the garage ~10 mm from the hinge axis, so it barely changes length (~16 mm slack).
  - Front panel: 10-cell rail bargraph (3 yellow / 5 green / 2 red; the green five span the active
    window) + LOG/NET/ALM pips on the core; SCAN/MACH on the scanner pod; PWR/VID on the garage;
    lit groove across everything; jewel (G/Y/R) + 2.13" e-ink window on the diamond badge;
    EC11 jog wheel on the garage front (press = MARK); fold-flat bail on the back (carries
    briefcase-style, below the hinge line).
  - Moved the jog wheel off the core front: its EC11 would have sat inside the bargraph's light box.
  - LED drivers: **one PCA9685 per module**, I2C address = module ID (core 0x40, garage 0x41,
    scanner 0x42), VDD at 3.3 V, LEDs sink from 5 V in open-drain (MODE2 OUTDRV=0, INVRT=1).
    ~46 LEDs, ~0.3 A worst case on 5 V.
- CORRECTION: HT16K33 is out: it's specified for 4.5–5.5 V, so it can't run at 3.3 V, and at 5 V
  it pulls I2C above the Pi's 3.3 V. The ULN2803 isn't needed either: the PCA9685's outputs are
  5.5 V-tolerant, so blue/white/true-green LEDs run straight from 5 V.
- CHECKED (all EMPTY, each with a negative control that fails): umbilical swept 0–105° vs the
  garage; EY-H2 vs the scanner pod; lid + badge swept vs both pods; bail swept 0–90° vs the
  base/towers/lid and the opening lid vs the stowed bail; jog wheel vs its slot.
- MK III PICKS UP: base hull (not drawn yet) is born with the profile: square corners, front
  panel + 12 mm light box, hook pockets, dock pass-throughs, splice-bar floor bosses, bail blocks,
  feet. Lid tub rev e: square corners, 3 mm top front chamfer, badge fixings + jewel hole + e-ink
  slot, two umbilical clips. Carrier, hinge, snaps and the pending coupons are unchanged.
- OPEN: measure the EY-H2 head length (`gun_hh` 55 is a guess; the bay fits by 3 mm on it) ·
  hook pockets leave 1.5 mm of the meter-well wall (coupon, or flip hooks onto the core) ·
  blind-mate dock connector for chained pods (Phase 2 = pigtail) · sort the LED box by Vf.
- NEXT: front-corner coupon (40 mm slice of the profile: lit groove, one pip, three bargraph
  cells) → draw the base hull with the profile → lid tub rev e.
- REV (09-27): pips moved z 47 → 45 (a chrome bezel overlapped the bargraph recess by 0.5).
  LED hole ladder prints at **100% XY**, like the parts that carry the holes; the record had
  said 105%, which is the nut-thread rule only.
- COUPONS (09-27): `gatbox-monolith-coupons.scad` → LED hole ladder, front-corner coupon +
  light-box insert + lit strips + bargraph lens, jewel socket + cap, badge look test.
- LED KIT (09-27): EMGTMS Y&Z 300 pcs: 5 mm ×20 and 3 mm ×40 each of white, blue, green,
  yellow, red (kit card: W/B/G 3.0–3.2 V, Y/R 2.0–2.2 V). No amber, so **yellow replaces amber**
  everywhere (bargraph low end, LOG, jewel, VID, MACH). The **groove moves to 3 mm** (≈26 needed,
  only 20 of any 5 mm colour): white 3 mm, and the strip's filament sets the colour.
  Resistors at 5 mA: ≈560–620 Ω red/yellow, ≈390 Ω white/blue/green; balance brightness by eye
  (green/blue/white are much brighter). Insert groove holes → 3.1; added `led_ladder_3`.
