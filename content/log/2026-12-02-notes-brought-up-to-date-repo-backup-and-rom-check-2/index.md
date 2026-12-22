+++
title = "Notes brought up to date; repo backup and ROM check"
date = 2026-12-02
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02).*
- Updated the project docs and notes to the v44 state: no ipac service, the override YAML, the 0/1/5/3/2/4 map, no wizard, the exit combo and the token rule, no cron. "Flash debounce" and "replace direction switches" came off the to-do list because they weren't on my list. The chat asked whether debounce was still pending; no answer recorded.
- The repo had no remote yet. My Forgejo was down, so the plan is a private GitHub repo now, after grepping the full history for secrets, with Forgejo added later as a second push URL.
- ROM check on the cab: /userdata/roms/fbneo held only _info.txt; /userdata/roms/mame held _info.txt and a mame2003 folder. Batocera's own source ships an empty mame2003 folder skeleton (cfg, hi, nvram and others; checked 2026-12-14), so that folder alone doesn't mean ROMs are present.
- Stopgap for the token test: Super Tank from the MAME team's free downloads. Its license is non-commercial, so it's a bench test only and has to come off before the cab goes into service.
- Decided: private GitHub remote first, Forgejo later.
- Next: push; Super Tank test. No result recorded.
