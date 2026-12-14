+++
title = "Arcade Tracker restructured into an app package"
date = 2026-03-25
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl repository's commit history.*
- Security helpers hardened (paths, IPs, redirects) with regression tests.
- The code moved into an `app/` package with an app factory and extensions.
- 05-03/04: the password hash column widened for scrypt; Copilot setup instructions.
