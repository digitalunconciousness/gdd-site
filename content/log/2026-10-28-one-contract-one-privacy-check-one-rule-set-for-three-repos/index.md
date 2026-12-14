+++
title = "One contract, one privacy check, one rule set for three repos"
date = 2026-10-28
projects = ["gatbox", "cabcrawl", "tracker"]
modules = ["hub"]
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the cabcrawl and ArcadeTech-Tracker commit histories.*
- **Contract v1 now belongs to GATBOX.** Cabcrawl and the shop hub each vendor its edition; Cabcrawl's roster now sends
  each machine's `model_key`.
- One privacy check and one set of agent rules shared by GATBOX, Cabcrawl and the shop hub. Cabcrawl gains a pre-push
  privacy check.
- Cabcrawl: work-order photos only for signed-in users; uploads archived beside each deploy's database dump.
- Shop hub (Phase 10): GATBOX devices act as a chosen user and the audit log names the device; the restore drill checks
  every job photo against its hash and thumbnail.
