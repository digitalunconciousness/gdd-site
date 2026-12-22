+++
title = "Preload the whole library and rotate a Featured collection"
date = 2026-06-10
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "MAME multicab keyboard control setup" (2026-06-10).*
*Dated from the chat's last update.*
- Question: keep only this month's ROMs on the cab and swap them by USB stick, or load everything and change what's featured?
- Reasons for loading everything: the .hi files stay with each game, so scores survive when a game rotates back in; a rotation becomes a collection edit instead of a trip with a stick; the media work happens once.
- Automation designed: featured.json maps YYYY-MM to ROM basenames, with a "default" list as fallback; rotate-featured.sh rewrites /userdata/system/configs/emulationstation/collections/custom-Featured.cfg, keeps the last 6 copies as .bak.YYYYMMDD, logs to /userdata/system/logs/featured-rotation.log and restarts ES; a check in custom.sh at boot; cron at 05:00 on the 1st.
- Decided: preload the full library and rotate a visible Featured collection. Never rotate by swapping ROMs.
- Next: build it once the panel works. (Batocera 44 turned out to have no cron; see 2026-11-30.)
