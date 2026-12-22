+++
title = "Fresh Batocera flash; config from the laptop"
date = 2026-11-18
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Batocera config via laptop" (2026-11-18).*
- Flashed a fresh Batocera install to the cab's drive and asked whether we could plug the drive into the Arch laptop and do the config in a Claude Code session.
- Notes from that: a fresh image only gets its SHARE partition on the first boot, so boot it on the cab once first; SHARE is ext4 and everything on it is root-owned (use sudo, never chown); editing the mounted drive can't test anything; SSH from the laptop is better, with the mounted drive for bulk ROM copies; keep the configs in git and push them with rsync; turn on Enforce Security before the cab goes back on the bar network.
- Wrote CLAUDE.md for that session (paths, I-PAC2 facts, and rules: never work around debounce in software, back up a file before editing it, never use rsync --delete on /userdata, kiosk last) and saved it to the project.
- That version listed the monitor as undecided (4:3 replacement or 16:9), which conflicts with the 2026-09-09 entry. The notes were corrected on 2026-11-27.
- Decided: do the config work from the laptop in a Claude Code session guided by CLAUDE.md.
- Next: survey the new install. The flash wiped the old ipac and keyboardToPads services.
