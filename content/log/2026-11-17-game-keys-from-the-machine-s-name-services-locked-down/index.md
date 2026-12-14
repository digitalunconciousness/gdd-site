+++
title = "Game keys from the machine's name; services locked down"
date = 2026-11-17
projects = ["cabcrawl", "tracker"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl and ArcadeTech-Tracker commit histories.*
- A new machine (or machine asset, in the shop hub) gets its game-library key from its model or name.
- The shop hub's device-token page says where a hub's token goes now that GATBOX talks to several hubs.
- Both apps' systemd units hardened: more of the kernel out of reach, no capabilities; the shop hub's backup and
  restore-drill jobs sandboxed, and the app limited in which address families it can use.
