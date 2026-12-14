+++
title = "The screen: Waveshare 7\" HDMI LCD (C)"
date = 2026-07-24
projects = ["gatbox"]
modules = ["dash"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Best gatbox screen on Amazon" chat.*
- Requirements already fixed: 7", HDMI, IPS, capacitive, 1024×600, USB touch with no driver. DSI and SPI panels are out
  because they break the live board-video path (GBS-Control → 2-in/1-out HDMI switch → panel).
- Surveyed six. Pick: **Waveshare 7inch HDMI LCD (C)**. Alternates: SunFounder 7" (7.75 mm, the thinnest) and ELECROW
  RC070S (the budget one). Ruled out: ROADOM (5 V 3 A, reported flicker).
- To check before committing: sync on generic HDMI sources (720p and 1080p from the scaler). Feed the panel from a 5 V
  rail, not the Pi's USB, where possible.
- (The config.txt video recipe from this survey turned out to do nothing on the Pi 5: see 2026-09-23.)
