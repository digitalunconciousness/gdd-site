+++
title = "Desktop themes, CI on every push, tagged releases"
date = 2026-11-21
projects = ["cabcrawl", "tracker"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl and ArcadeTech-Tracker commit histories.*
- Desktop looks chosen per user, **Synthwave** the default; the Ledger look's green and amber pass WCAG AA.
- CI runs on every push and pull request again, and weekly, with page screenshots; the shop hub adds CodeQL and compares
  its siblings.
- A `v*` tag that passes CI becomes a GitHub release, and `deploy.sh` can deploy a tag.
- 11-22 / 12-07: Cabcrawl's schema check fixed for a single-row table written with its own id.
