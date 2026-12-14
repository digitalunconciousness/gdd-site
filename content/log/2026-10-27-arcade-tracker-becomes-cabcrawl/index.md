+++
title = "Arcade Tracker becomes Cabcrawl"
date = 2026-10-27
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl repository's commit history and README.*
- Personal details removed from the current files; old root documents and scripts moved to `docs/history/`.
- Added CLAUDE.md (rules, commands, layout) and `docs/REDESIGN.md` (the design system, how to add a page).
- README rewritten: **Cabcrawl runs the arcade floor: machines, work orders, parts and the coin meters. GATBOX tests the
  board; Cabcrawl runs the floor.** CHANGELOG brought up to date. Docker rebuilt: waitress, PostgreSQL 17, an alerts
  container.
