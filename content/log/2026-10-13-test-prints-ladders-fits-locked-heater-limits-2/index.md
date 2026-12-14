+++
title = "Test prints: ladders, fits locked, heater limits"
date = 2026-10-13
projects = ["gatbox"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from `claude/gatbox-test-prints-2026-10-13.md`.*
- A 14-part pack with a print order, since some parts wait on the hole-ladder results. The 3 mm ladder v2 has 3.3-3.6 mm
  holes (v1's 2.9-3.2 all printed too tight for a 3.11 mm LED).
- Heater-safe settings: 230 °C, fan 30-40%, overhang and bridge fan 40%. 10-15: the heater needs about 76% just to hold
  230. 10-16: root cause of the E1 halts is the 40 W heater running out of capacity at 235 in a cold room (a 5 h log with
  power pegged 52% of the time). Fix: a 50-60 W cartridge and a PID autotune.
- 10-16 results: Mk III hinge and snap feel good. **Fits locked:** `led_hole` 5.2, `groove_hole` 3.6, `pip_hole_d` 5.2.
  Holes print about 0.5 mm small on this printer. The black plate (front coupon, light-box insert, jewel socket) printed;
  dry fits right. No chrome bezels: bare 5.2 pip holes.
