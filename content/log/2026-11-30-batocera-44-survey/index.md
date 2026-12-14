+++
title = "Batocera 44 survey"
date = 2026-11-30
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Bootable image not booting" (2026-12-02) and the project doc claude/CLAUDE.md.*
- No cron on v44: no crontab and no crond, not even as a busybox applet. Anything scheduled needs a user service on a timer.
- Present: rsync, batocera-settings-get and -set, keyboardToPads, evtest, jstest, python3.
- User services go in /userdata/system/services/ (it didn't exist yet; names may use letters, digits and underscores). `batocera-services enable|disable|start|stop|restart|status|list`; S99userservices starts enabled ones at boot. None were enabled.
- Restarting ES: `batocera-es-swissknife --restart` worked (it kills ES and the emulationstation-standalone loop relaunches it, so ES doesn't get to save). A full X and ES restart is `/etc/init.d/S31emulationstation restart` (not run yet).
- Running display tools from SSH needs `DISPLAY=:0 XAUTHORITY=/var/lib/.Xauthority`. Current mode 1600x1200.60.00; global.videomode, global.videooutput, global.ratio, global.bezel and es.resolution are all unset.
- DECIDED: none recorded.
- NEXT: panel config.
