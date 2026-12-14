+++
title = "GATBOX ↔ tracker integration plan"
date = 2026-09-29
projects = ["gatbox", "cabcrawl"]
modules = ["hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "LED soldering and repo merge plan" chat and
`claude/gatbox-tracker-integration-plan.md`.*
- Goals (the owner): GATBOX keeps its own repo and dashboard; it takes readings and opens maintenance orders; readings
  reach the tracker, with graphs, when the network comes up; each app works alone, and both together; least workload,
  most professional approach.
- Audited both repos (GATBOX `0963a4f`, tracker `d902034`). DECIDED: two apps, two repos, joined by a **versioned sync
  contract (v1)**. GATBOX pushes through a new stdlib `gatbox-sync` service; the tracker gains an `/api/v1/` blueprint;
  each runs standalone when unconfigured. Phased roadmap 0-6 and a Claude Code prompt.
- FOUND: 16 machines get different IDs in the two apps (all the pinballs, Satan's Hollow, Q*bert, Bucky O'Hare),
  because the tracker's roster importer ignores the roster's `slug`. The tracker had a Python venv committed (removing
  it from git would delete the live environment on the next pull, so the cut-over needs an order). GATBOX's privacy
  hook existed only on the Pi.
