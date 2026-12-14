+++
title = "Tracker redesign and security steps"
date = 2026-10-25
projects = ["cabcrawl"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl repository's commit history.*
- 10-22: coin-door labels for managers only, in three print formats.
- 10-24: pages moved onto the new design: users and accounts, storage and backups, machine pages. A script to clear the
  history and keep the machines.
- 10-25: **licensed AGPL-3.0.** Security and robustness steps: the real visitor address behind the tunnel and limits on
  failed logins; the CSP without `'unsafe-inline'`; indexes on the queried columns; structured logs with request IDs;
  every setting checked once at startup; a dependency upgrade proposal for approval.
- 10-26: a home screen per role; forms refused through the tunnel ("Nothing was saved") fixed; the arcade's own name,
  logo and sign-in background as settings; ntfy alerts with the reason a send failed; plays first, token value second;
  a device allow-list and text limits on `/api/v1`.
