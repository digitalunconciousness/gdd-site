+++
title = "ShiftLedger: mobile app phase 1, security first pass"
date = 2026-03-17
projects = ["shiftledger"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the shiftledger repository's commit history.*
- 03-15/16: goal history (a full year of weeks or months), preset tax profiles for common filing statuses (2025 IRS
  rates), `[` / `]` to cycle views, mobile site upgrades (responsive CSS, accessibility). Much of this came in as
  Copilot agent pull requests, with repo-wide Copilot instructions added.
- 03-17: a React Native / Expo mobile app, phase 1 MVP: sign-in and shift management. An in-memory rate limiter on the
  auth endpoints. Project board and sprint plan written up (PROJECT_MANAGEMENT.md, Phase 5 deployment tasks).
- 03-23: shifts isolated per user on web and mobile; the security first pass, recorded in `Security-Upgrades.md`:
  scrypt passwords with a random salt, HMAC-signed HttpOnly cookies, mobile bearer tokens stored only as SHA-256
  hashes, Zod validation on every write, prepared statements, rate limits (sign-in 20 per 15 min, API 120 per min), a
  100 KB body cap, security headers and a health endpoint. A March 2026 dependency audit found no CVEs.
