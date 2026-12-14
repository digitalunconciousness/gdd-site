+++
title = "Mule build campaign, through early August (catch-up bucket; re-date freely)"
date = 2026-07-14
projects = ["gatbox"]
modules = ["rail", "t48", "enclosure"]
repairs = []
imported = true
reconstructed = false
+++
- 2026-07-14 caliper session: UT61E holstered 186.83×86.36×43.50 (6.8 mm
  over published spec); T48 106.78×67.60×36.20 → flat-stow gate passed by
  ~30 mm, stow bet retired.
- Rev C SCAD written same day. Topology change: ALL cabling external via
  two port windows; T48 rides as passive cargo; no deck pass-through slot;
  mains never enters the box.
- Print campaign P1→P4 run: pi_tray, cradle_a, deck, body all printed.
- Pi tray: printed standoffs sheared → M2.5 heat-set inserts, coupon-first
  (~3.2 mm pilot). Bosses-in-tension > plastic-in-bending, confirmed.
- Rail logger FIRST FLIGHT: 600 s capture to rail5v.csv, full chain
  UT61E → UT-D02 → PL2303 → sigrok-cli confirmed end-to-end.
  `gatbox-raillog.sh` + systemd unit + `gatbox-rail-report.py` built.
- FIXED (Pi): ModemManager purged (was hijacking ttyUSB0);
  PSU_MAX_CURRENT=5000 in EEPROM + usb_max_current_enable=1 for non-PD supply.
- Daytona USA 2 FFB: Er22 on drive board 838-13481 w/ steering input good →
  servo motor drive board 838-12912-01 (KPC-7094V-0); two heat-damaged
  output transistors visible — documented typical failure for this family.
- DECIDED (sourcing): Adafruit #3350 16 mm RGB momentary ×arming buttons
  (RGB mandatory for magenta/cyan/lime); NKK SK12BG30 gold keylock via
  Digi-Key; 6 V ring class, transistor-driven from 5 V rail. One Digi-Key
  cart + one Adafruit order.
- DECIDED (screen): Waveshare 7" HDMI LCD (C) 1024×600 — HDMI mandatory
  (GBS-Control feeds live board video); validate generic-source sync.
- DECIDED (bench PSU): staged plan — RT-125A now / RT-125B + Korad KA3010P
  sweet spot / Siglent SPD3303X-E premium. Adjustable current limit is the
  non-negotiable feature.
