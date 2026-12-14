+++
title = "Tracker integration phase 4; overhaul prompt waits"
date = 2026-10-05
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl commit history and the "Arcade tracker app redesign" chat.*
- **Phase 4: the tracker draws what GATBOX measured.**
- Wrote a Claude Code prompt to overhaul the tracker (built on older models, "barely hanging on") to GATBOX's look and
  standards: GATBOX's real CSS tokens, characterization tests and baseline screenshots first, then page by page, CSRF
  everywhere, N+1 fixes, Flask-Migrate.
- DECIDED: the overhaul waits for Phase 4's exit test (an order opened on the 7" shows up in the tracker with its
  trace). The integration surfaces don't change: `/api/v1`, the contract schemas, and the Device / RailSession /
  Reading models.
