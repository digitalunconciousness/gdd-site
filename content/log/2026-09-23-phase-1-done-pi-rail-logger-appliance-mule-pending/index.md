+++
title = "PHASE 1 DONE: Pi rail logger appliance (Mule pending)"
date = 2026-09-23
projects = ["gatbox"]
modules = ["rail", "t48", "enclosure", "power"]
repairs = []
imported = true
reconstructed = false
+++
- Pi 5 re-flashed fresh: Raspberry Pi OS Trixie 64-bit **Desktop**. Full upgrade done.
- `gatbox-bootstrap.sh` (one script, safe to re-run, leaves the desktop alone) takes a fresh
  Trixie card to a finished rail recorder. Run **on the Pi by Claude Code** (first use of
  Claude Code on the Pi; it keeps its own notes in `~/gatbox/BRINGUP.md` + `~/gatbox/CLAUDE.md`).
  Bench-tested end to end: **working.**
  - packages: sigrok-cli, python3-matplotlib, rsync, git
  - ModemManager purged (it hijacked ttyUSB0 before); brltty purged, or masked if a desktop
    package depends on it
  - groups dialout/plugdev/gpio/i2c/spi/video; I2C + SPI enabled
  - power fix re-applied to the fresh card: `PSU_MAX_CURRENT=5000` (EEPROM) +
    `usb_max_current_enable=1` (config.txt)
  - udev: any Prolific (VID 067b) adapter → **`/dev/gatbox-dmm`**, a stable name
  - `gatbox-raillog.service` (logger) · `gatbox-status` (health check; `-f` = live) ·
    `gatbox-rail-report` (analysis) · menu launcher **Accessories → GATBOX Rail Monitor** ·
    persistent journal
  - optional fallback hotspot **GATBOX** (Pi at its hotspot address) if no known Wi-Fi ~60 s after
    boot (`GATBOX_AP_PSK=...`; `=off` removes it)
- Logger v2 vs the July version: a session file is created only when the first reading
  arrives (no empty files while the meter is off); CSV gains `uptime_s` (monotonic) and a
  `# clock=` line; waits ≤90 s for NTP before the first session; "no readings" warnings
  rate-limited; ACT LED blinks ~1 Hz while logging and is handed back on stop.
  Report v2: defaults to the newest session, flags CLOCK STEPS, durations counted in sample
  periods, still reads the July 5-column CSVs.
- DECIDED: the Pi **keeps the desktop** (no console boot).
- DECIDED: in the cabinet the Pi runs on its **own USB-C supply on an always-on outlet**
  (never the cabinet PSU), sits on something non-conductive, and the D02 optical link is the
  **only** Pi↔cabinet connection. Leads clip at the board's power input (JAMMA +5V 3/C,
  GND 1/A), not at the PSU.
- KNOWN GAP: no RTC battery → a boot with no network gets a stale wall clock. Durations stay
  right (uptime_s). Fix: RTC battery, then re-run with `GATBOX_RTC_BATTERY=1`
  (ML2020 only — never trickle-charge a CR2032). *(SUPERSEDED 09-26/28: a primary-cell holder
  went in instead; `GATBOX_RTC_BATTERY` is gone and the bootstrap refuses it; charging stays off.)*
- CORRECTION logged: the screen report's `hdmi_group`/`hdmi_mode`/`hdmi_cvt` recipe does
  nothing on the Pi 5, because KMS ignores config.txt video settings. See starter §8.
- CORRECTED (2026-09-24): hardware lists. Nothing on the planned list has been bought
  except the screen, a **Waveshare 7inch HDMI LCD (C)** (confirmed from the box). M2K, MAK
  Strike V3, GBS-Control and MEGA4 are all still planned; earlier notes had them as owned.
- NEXT: first overnight cabinet log + morning report; rev d Mule reprint; Phase 2 software
  that needs only owned hardware (minipro rebuild, display, gpiozero, dashboard).
