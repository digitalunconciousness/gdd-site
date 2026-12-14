+++
title = "Work plan for the warehouse, home and Friday 2026-12-04"
date = 2026-12-02
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02).*
- Next items, in order: GitHub backup and Super Tank test; hide the non-arcade systems (C64, Old-Towers and the rest) through a config file tracked in the repo; a restore test in a VM from the v44 image, with deploy.sh taking a target; an exit label reading "EXIT GAME: HOLD P1 START + PRESS P2 START"; Featured rotation as a user service with a timer loop and a check at boot, which never kills a running game and skips and logs missing ROMs; the leaderboard pieces offline (scores.json schema, scoreboard.html, and .hi to hi2txt to scores.json).
- The cab-side part also checks which MAME version v44 ships, whether the cab has Java (that decides where hi2txt runs), and how v44 stores custom collections and hides systems.
- Checked 2026-12-14 in Batocera 44's build files: standalone MAME 0.289 (GroovyMAME gm0289) and libretro MAME 0.289 (lrmame0289). A non-merged set needs to match that version.
- Later, at home or on a fast connection: the ROM library from the homelab (current non-merged MAME matching v44, plus FBNeo), ScreenScraper video for a curated set of games, and a check that .hi files save in current MAME. At the bar: the scoreboard Pi and Postgres, Enforce Security plus an SSH key recheck, and kiosk lockdown last.
- DECIDED: get through items 1 to 6 starting that day, cab-side work first and the rest at home, then deploy on Friday 2026-12-04.
- NEXT: the cab-side part. No result recorded for any of it, or for Friday's deploy.
