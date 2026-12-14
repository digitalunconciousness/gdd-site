+++
title = "Multicade rebuilt on Batocera 44, as a repo"
date = 2026-11-30
projects = ["multicade"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the multicade repository's commit history and CLAUDE.md. The repository is private.*
- The barcade's multicade cabinet (a small HP mini PC, the cab's own 4:3 monitor at 1600×1200 over VGA, an Ultimarc I-PAC2)
  was re-flashed to Batocera 44 and its whole config moved into a git repo, mirroring `/userdata`. A deploy script
  restores it to the cab, so a re-flash comes back in one command (the runbook isn't tested on a fresh flash yet).
- FOUND: Batocera 44 doesn't auto-match this I-PAC2, so it fell back to one virtual keyboard and no joysticks. FIXED with
  the repo's own keyboardToPads file (2 players plus hotkeys).
- Panel test with `evtest` and `jstest`: the coin switches were wired normally-closed (latched "held"); a stray lead
  and a bad switch on P1 right; P2 right chattered until that switch was rewired NC → NO. All clean on retest.
- FOUND: the controller wizard keeps only the last player saved, because both pads share one GUID. The input map is
  kept by hand in the repo.
