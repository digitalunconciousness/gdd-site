+++
title = "Project doc written: layout, integrations, house rules"
date = 2026-07-13
projects = ["tapehouse"]
modules = []
repairs = []
imported = true
reconstructed = false
draft = true
+++
*From this project's doc "tapehouse-project.md" (created 2026-07-13).*
- Code: Cargo workspace at `/opt/tapehouse` with crates `tapehouse-server`, `tapehouse-web` (Leptos front end, `Leptos.toml`, `style/`), `tapehouse-db`, `tapehouse-jobs` (background sync jobs) and `tapehouse-config`, plus SQL `migrations/`. A Dockerfile and docker-compose file exist, but production runs bare in the LXC.
- Integrations, as recorded from config.toml: Jellyfin on port 8096 (`new_days = 30`, `jellyfin_auto_provision = true`), ErsatzTV on 8409 (enabled), Radarr 7878, Sonarr 8989, Lidarr 8686, Prowlarr disabled, OMDb on, JWT auth with a 24 hour lifetime, ntfy and gotify stubs present but off.
- VHS side: `digitized_path = /tank/media/Media/VHS` and `match_threshold = 0.75`, which fuzzy-matches digitized files to catalog entries.
- Capture chain as written in the doc: Hauppauge USB Live 2 into OBS at 720x480, 29.97 fps, Rec.601, then an FFmpeg VAAPI encode. gen-chapters.sh adds chapter markers so ErsatzTV can insert mid-roll filler. Some source tapes come from Internet Archive VHS collections, pulled with wget and the `ia` CLI.
- History: an older schema, `vhs_catalog` (tapes, digitizations, ersatztv_schedule), informed the design. Sync scripts in `/opt/media-sync/` also feed `media_catalog` from the arr stack, Jellyfin and ErsatzTV (M3U and XMLTV parsing).
- The app has its own email alias (address left out of this journal).
- Open item: `base_url` in config.toml once pointed at a different address than the one the container actually answered on. Marked in the doc to confirm and fix.
- Contradiction: the doc says the April ownership fix was `REASSIGN OWNED BY postgres TO <app_role>;`. The 2026-04-28 chat shows that command failing, with per-table `ALTER TABLE` doing the work. I've kept both as recorded; the chat has the actual psql output.
- Decided: anything created in `media_catalog` outside the app must be owned by the app role. Migrations are the source of truth for schema. Ask before dropping or altering tables in `media_catalog`, since other services sync into it. Secrets stay in config.toml and never get pasted into docs or chats. First debugging step is `journalctl -u tapehouse -f`.
- Next: confirm the container's current address and fix `base_url` if it's still wrong. The ErsatzTV guide sync item is still open.
