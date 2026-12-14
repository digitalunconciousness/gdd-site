+++
title = "Repo audit, hot-fixes, rebrand propagation, consumer-sale docs"
date = 2026-07-11
projects = ["gatbox"]
modules = ["rail"]
repairs = []
imported = true
reconstructed = false
+++
- Full audit of all ten project files against settled decisions.
- **FIXED:** `gatbox-pi3-starter.md` — killed the false "Pi 5 GPIO are 5V-tolerant"
  claim (no Pi is); rewrote the DMM section around the real UT-D02 → PL-2303 →
  `uni-t-ut61e-ser` serial path (old text described the UT-D04 HID cable).
- **FIXED:** `CLAUDE.md` rewritten — P2 Pro (USB UVC) replaces MLX90640/I2C as the
  thermal target, MEGA4 named, bus-driver added as second firmware target, GPIO
  rule corrected, roster slug rule added.
- **FIXED:** Rebrand propagated to companions — `gatbox-terminal.html`,
  `gatbox_stick_injector.cpp`, `gatbox-barcade-roster.json` (meta.unit → GDD-GAT/01).
- **ADDED:** Stable `slug` on all 96 roster entries (pinball prefixed `pin-`) —
  QR codes are now rename-proof. Point the maintenance app at slugs.
- **NEW DOCS:** this journal; `gatbox-manufacturing-plan.md` (Campaign Edition,
  everything-certified build); `gatbox-pitch.html` (Crowd Supply pre-launch draft).
- DECIDED: InfiRay P2 Pro is the thermal camera **when purchased** — no interim I2C sensor.
- DECIDED: current purchases logged above; T48 moved to planned per today's status.
- NEXT: Rev C punch list below; floor checks next barcade shift.
