+++
title = "ROM images and the game library reach both hubs"
date = 2026-11-04
projects = ["cabcrawl", "tracker"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl and ArcadeTech-Tracker commit histories.*
- 11-03: antislop, a pinned copy of the shared agent skills, and a DESIGN.md in both. Contract C1 adds a `roms`
  capability: **ROM images from GATBOX** reach both hubs.
- 11-04: a read-only copy of the game library, its read side vendored from GATBOX.
- 11-05: the library settings are plain `KEY=value` lines; a machine page says when the archive has no game with its
  key; `pull_library --status` lists the game keys the machines name. Cabcrawl's machine page stops scrolling sideways on
  a phone.
