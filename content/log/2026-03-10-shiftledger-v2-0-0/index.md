+++
title = "ShiftLedger v2.0.0"
date = 2026-03-10
projects = ["shiftledger"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the shiftledger repository's commit history and README.*
- **ShiftLedger** is a self-hosted, multi-user shift earnings tracker: shifts (hourly rate × hours plus tips), jobs and
  employers, a dashboard with period comparisons and a day-of-week heatmap, trend charts, goals, tax estimates, and
  PDF/CSV export. Node.js/Express and SQLite, built to run in a Proxmox LXC behind a Cloudflare Tunnel.
- First commit is **v2.0.0, multi-user**: auth, jobs, templates, goals, overtime and tax tracking, dark and light themes,
  an installable PWA, keyboard shortcuts, PDF/CSV export, soft delete. Built with Warp's Oz agent (co-author on the
  commit). Issues opened the same day for a security hardening pass and mobile site upgrades.
- 03-13: edit and delete jobs; configurable pay week, pay periods, a paycheck estimator and tax config; tips paid in cash
  or on the paycheck, per job.
