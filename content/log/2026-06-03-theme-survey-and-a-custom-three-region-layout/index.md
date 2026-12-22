+++
title = "Theme survey and a custom three-region layout"
date = 2026-06-03
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = true
+++
*Reconstructed 2026-12-14 from chat "Battocera themes for barcade layout" (2026-06-03).*
*Dated from the chat's last update.*
- Looked at stock Batocera themes for a bar setting: Arcadeplanet, HyperMax V9 (just over 3 GB with all art), Art Book Next, Alekfull NX, Animatics-DX and Retrofix, compared on attract video, readability at a distance and how easily they take custom art.
- Our plan instead: a custom theme. A full-screen background drawn by a coworker, a list of the current games, and a box that plays the highlighted game's attract video. No box art, since it's arcade-only. Idle attract cycling when nobody is playing.
- How it maps to EmulationStation: an XML theme in /userdata/themes/&lt;name>/ with one system folder (arcade or mame), positions and sizes as 0.0 to 1.0 fractions of the screen, an `md_video` element with a start delay so fast scrolling doesn't strobe, the video screensaver (source: gamelist) for idle cycling, ScreenScraper for video snaps, and F5 in ES to reload the theme while tuning.
- Guidance for the artist: keep the left ~60% and right ~35% low-detail where the UI sits, with the detailed art around the borders and corners.
- Decided: custom arcade-only theme with background, game list and video preview panel, no box art.
- Next: get the artwork, then write the XML.
