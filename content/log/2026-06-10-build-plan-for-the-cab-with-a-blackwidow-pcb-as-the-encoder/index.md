+++
title = "Build plan for the cab, with a BlackWidow PCB as the encoder"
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
- Starting point: a cheap mini PC running Batocera, with the control panel hardwired into the switch matrix of an old Razer BlackWidow Chroma V2 keyboard PCB. Batocera saw it as a keyboard, and any plugged-in controller took over P1. No network at the warehouse.
- What the cab should do: 5 to 10 MAME games rotated monthly; customers see only the games while staff keep backend access; a carousel with a thumbnail and a short gameplay loop; token in to play; Start1 + Start2 back to the menu; high scores captured and shown top 5 with initials on a bar TV.
- Plan written and saved for offline use as `multicade-build-plan.md`: Phase 1 pin the panel as P1/P2, 2 curate games, 2.5 monthly rotation, 3 theme and video snaps, 4 coin input and exit combo, then run it for a day, 5 kiosk lockdown, 6 hiscore capture, 7 scoreboard TV.
- Leaderboard design from this plan: mame2003-plus writes .hi files to /userdata/saves/mame2003-plus/hi/ with no setup; current MAME needs the hiscore plugin and a matching hiscore.dat in /userdata/bios/mame/plugins/hiscore/; hi2txt (Java) turns .hi files into RANK|SCORE|NAME rows; a script builds scores.json (top N per game) every 5 minutes; a Pi 4/5 in kiosk Chromium shows a single-file scoreboard.html (Press Start 2P font, scanlines) that polls every 30 seconds.
- Nothing decided on record for the overall plan.
- Next: Phase 1.
