+++
title = "TapeHouse MVP"
date = 2026-04-01
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the TapeHouse repository's commit history and README. The repository is private.*
- **TapeHouse** is a self-hosted media companion for Jellyfin and ErsatzTV: browse what's new and the full library,
  request media for admin review, request a Jellyfin account, and track VHS digitization. Rust (Axum, Tokio, Leptos)
  and PostgreSQL.
- A Cargo workspace: `tapehouse-server`, `-web`, `-db`, `-jobs` and `-config`, with Docker, a systemd unit and an
  installer for deployment.
- First day: sign-in, the admin queue, dashboard filters; security hardening; the request flow into the *arr stack;
  an approval-first request lifecycle with a history; library info from Jellyfin with optional OMDb details and watch
  links; full-library Jellyfin sync with an ErsatzTV XMLTV fallback; Jellyfin sign-in as a fallback, with optional
  automatic user provisioning; account requests that admins approve.
- 04-02: the VHS digitization queue fleshed out; database entries hardened.
