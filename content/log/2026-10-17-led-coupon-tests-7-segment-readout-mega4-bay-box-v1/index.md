+++
title = "LED coupon tests, 7-segment readout, MEGA4 bay, box v1"
date = 2026-10-17
projects = ["gatbox"]
modules = ["rail", "t48", "scanner", "enclosure", "lights"]
repairs = []
imported = true
reconstructed = false
+++
### Coupon LED tests (5 V through 560 Ω)
- Groove (1.4 strip, 3 × white 3 mm): segments at the bridges. **Kept as a look.** Hull rule: a bridge midway
  between every pair of groove LEDs (12 mm pitch), 1.4 strip.
- Pip: **option b**, bare 5 mm LED pushed into the 5.2 front hole, dome proud, rim as the stop.
- Bargraph + lens: three clean cells, little leak; green brighter (PWM balance later).
- Jewel: liked as is. Fits all good. Front profile closed.

### 7-segment readout (Adafruit #878), calipers
Face 50.21 × 18.97, depth 14.08 assembled, backpack 26.69 × 18.97.
- First placed on the garage front (jog moved up). **Superseded the same day:** no jog wheel bought, and the owner
  wants it on the core. The core's 78 strip is restacked instead.
- **Core front, bottom to top:** grooves | bargraph z 41 | readout z 60 | pips z 74 | parting line. Stack centre
  line x 130.36 (5 left of the strip centre). **Thumb notch moves to x 164** (base and lid).
- **Pips are one row at z 74 on every module** (core LOG/NET/ALM at 17 pitch, garage PWR/VID, scanner SCAN/MACH).
- Readout window 47.21 × 15.97 through a 1.5 skin, display in a pocket from inside; its bay in the light box opens
  into the tray, so it gets a printed cover box there.
- **Jog wheel optional** (`jog_on = false`). If it comes back it sits at z 90 (z 74 is the pip row; chk_pips).
- The coupon file pins the tested front (pips z 45, bargraph z 58): its STLs are unchanged, and the coupon results
  (fits, lens, bleed, pip option b) carry over to the new heights.
- Wiring: 4 wires to the Pi's I2C. Power it from **3.3 V** (Adafruit: red backpacks run at 3.3 V; its 10 k
  pull-ups go to VCC, so the bus stays at 3.3 V with the PCA9685s on it). Clear the PCA9685s' ALLCALL (0x70).
- Checks EMPTY with negative controls: chk_seg (vs core, pip + bargraph LEDs, thumb notch), chk_pips.

### MEGA4 (UUGear, 85 × 56 × 9, upstream USB-A plug 7 proud)
- **Bay at the back of the under-meter cavity**, long edge along X, board on 3 mm bosses (z 7), port edge set
  25 back from the back wall: plugs stay inside the profile, and the D02 brick reaches a port from inside.
- The bay's mouth (x 6.7–89.7, z 6–22) replaces the Mk III D02 slot. The D02 → Pi external jog is gone.
- Short USB 3 jumper from the MEGA4 upstream out of the mouth and into the Pi's USB 3 port.
- Cavity re-placed: D02 head unchanged (now clears the shelf bay, widened 4); PL-2303 brick to the front-left
  corner; stowage posts y 66 / 90; coil centre y 78.
- Checks EMPTY with negative controls: chk_seg, chk_mega4, chk_cavity; existing checks still EMPTY.
- View `base_plan` = plan cut at the shelf underside.

### Open
- MEGA4 port edge and hole pattern are assumed (ports on a long edge, Pi 4 pattern). Check on the board; if the
  ports are on a short edge it turns 90° and the cavity layout gets re-placed.
- MEGA4 5 V feed (USB-C) for anything past the Pi's 1.6 A USB budget: route from the garage's power inlet.
- Readout retention (clamp bar on two bosses above / below) and the I2C wire route: hull time.
- Under the tray in front of the Pi is still free: about 78 × 88 × 26.

### Box v1: "a box now" (no e-ink, no MEGA4, no arming buttons yet)
The owner wants the pile of wires in a box with what she owns now: Pi 5, UT61E + D02 + PL-2303 brick, 7" (C) in the lid,
**EY-H2 scanner**, **T48**. Front: **LED-ready holes** (all light openings cut, left empty). Heater stays as is for
now: low-and-slow PETG (228 °C, 5 mm³/s max volumetric, fan 15-35 %).
- New `gatbox-core-v1.scad` (print geometry on the Monolith blockout + rev d hinge/snap from mule-3):
  base, shelf plate (z 33-37, D02 bay), tray plate (on rails at deck_z, GPIO slot), open-top scanner pod
  (2 × M2.5 into heat-sets pressed into the core's left wall from outside), hinge pin (rev c1 spec), and a
  pi_corner coupon (back-right corner, floor to tray rails) to set the Pi in before the long print.
- `gatbox-mule-3.scad` **rev e**: lid tub = the Monolith lid section; thumb notch x 164. Lid from
  `part="tub_print"`, carrier unchanged. Hinge/snap coupons 03-06 rebuild identical.
- T48 (105 × 65 × 35) rides on the tray; chk_tray includes it against the readout keep-out.
- No garage yet: screen HDMI + touch USB loop outside on the right; Pi power at the right-wall window. Brick USB
  goes through the divider pass-through to the Pi inside; scanner USB to the back window. All 4 Pi USB-A ports
  spoken for (brick, scanner, touch, T48 when used).
- Checks EMPTY: chk_sweep (0-104°), chk_pi, chk_meter, chk_cavity, chk_tray, chk_plates, chk_pod. Controls fail
  as they should: pod gun_W 64, pi_W 60, m_W 88, seg_cab 40, chk_stop at 108°.
- Pack `gatbox-box-v1-2026-10-17` (8 STLs in print pose, all watertight; rebuild.sh verified from a clean copy).
  Estimate ~0.8 kg black PETG, 55-70 h; base alone ~a day. Print sheet: claude/gatbox-box-v1-print-sheet.md.

#### Open (box v1)
- First real test of the heater on a long run: print 00 pi_corner first at the same profile. If the base dies
  partway, split it front/back with a bolted joint.
- Lid snaps/pins proven in PETG only; PLA fallback would be stiffer.
