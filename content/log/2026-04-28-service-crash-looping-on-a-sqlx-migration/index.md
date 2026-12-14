+++
title = "Service crash-looping on a SQLx migration"
date = 2026-04-28
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Tapehouse app access issue" (2026-07-13).*
- Symptom: the web UI wouldn't load. Firefox said it couldn't connect to the server on port 3000. The app runs as systemd unit `tapehouse` in its own Debian LXC on my Proxmox cluster and should listen on `0.0.0.0:3000`.
- Checks the chat laid out, in order: container running, anything listening on 3000 (`ss -tlnp | grep 3000`), then the service journal. What I pasted back is missing from the chat.
- The journal showed the service crash-looping, 237+ restarts. SQLx migration `20260402000000` was failing with `must be owner of table downloads`. The restart count and error are as quoted back in the chat's reply.
- Config was not at `/etc/tapehouse/config.toml`. It's `config.toml` in the workspace root, `/opt/tapehouse/config.toml`. The app connects to `media_catalog` on the shared Postgres container as its own role, written `<app_role>` in this journal.
- Server version off the psql banner: PostgreSQL 17.9 (Debian 17.9-0+deb13u1).
- Owner check, run as `postgres`: `SELECT tablename, tableowner FROM pg_tables WHERE schemaname = 'public' ORDER BY tableowner;` returned 27 rows.
- 18 tables owned by `postgres`: sources, ersatztv_channels, ersatztv_slots, sonarr_series, radarr_movies, lidarr_artists, lidarr_albums, collections, file_tags, tags, collection_files, jellyfin_items, sonarr_episodes, subtitles, plex_items, downloads, media_files, digitizations.
- 9 tables owned by the app role: ersatz_channels, ersatz_programs, users, media_requests, media_request_history, jellyfin_account_requests, _sqlx_migrations, tapehouse_jellyfin_items, vhs_tapes.
- How the 18 ended up owned by `postgres` isn't recorded. The chat guessed a manual migration run or a restore done as `postgres`.
- The date comes from the journal timestamps later in the same chat (03:01 UTC on 2026-04-28). The chat itself shows a last update of 2026-07-13.
- DECIDED: none recorded.
- NEXT: hand the 18 tables to the app role, restart, watch the journal.
