+++
title = "Tracker integration phase 0: a real deploy path"
date = 2026-10-01
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl repository's commit history.*
- 07-09 (earlier): roster JSON import and QR-label / USB-scanner support (PR #5); 07-13: a one-way Postgres sync to
  the homelab for backup and reporting; 09-30: the Nextcloud sync journal stopped being tracked.
- 10-01: pinned SQLAlchemy and psycopg2, the Pi-only dependencies split out, a real deploy path and a test suite;
  three live bugs found and fixed; `deploy/RUNBOOK.md` with the routine deploy and the one-time cut-over.
- 10-02: the database's UTF8 conversion spans two hosts; no CDN assets and one Content-Security-Policy; the whole
  floor's labels print in one pass. **Phase 2: the hub accepts what GATBOX measures.**
