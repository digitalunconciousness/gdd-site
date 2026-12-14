+++
title = "TapeHouse: request progress, release picker, email"
date = 2026-04-28
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the TapeHouse repository's commit history.*
- 04-27: Jellyfin user import and a sync button.
- 04-28: password reset; in-app notification banners; Live TV links and a 24 h channel guide; request progress from
  qBittorrent (falling back to the *arr queue); an admin release picker with filters.
- 04-29: "already on the server" warnings and rejection reasons; an email queue with an SMTP worker, retry and backoff,
  and a weekly digest; user profiles; a provider layer for Jellyfin and the *arr apps with capability checks.
- 05-04: security headers on every response. No commits since.
