+++
title = "gatbox-probe: two leave-behind rail loggers"
date = 2026-11-11
projects = ["gatbox"]
modules = ["rail", "probe"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "ESP32 uses for Gatbox" chat, `claude/gatbox-probe-plan.md` and
`claude/gatbox-record-probe.html`.*
- 11-10: three ESP32s came in (Elegoo ESP-WROOM-32, USB-C). She and her partner want small probes to leave in a machine:
  a tiny Mule. The third ESP32 is for a cactus waterer.
- DECIDED: units GDD-PRB/01 and /02. +5 V and +12 V only, an INA226 per rail (0x40, 0x41), a DS3231 clock, a microSD
  card; the same CSV as gatbox-raillog, so the existing report opens it. Custom firmware, synced through GATBOX, its own
  access point as fallback.
- Protection: a 0.5 A fast fuse on +12 V, 1 kΩ on the +5 V sense, ground never fused. A fixed 5 V buck off-board. Pull JP1
  before plugging in USB.
- Phases P0-P5 and a Claude Code prompt; a 10-page design record and a perfboard build sheet.
