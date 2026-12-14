+++
title = "Shop hub planned"
date = 2026-10-07
projects = ["tracker"]
modules = []
repairs = []
imported = true
reconstructed = true
draft = false
+++
*Reconstructed 2026-12-13 from the "Side hustle shop management system" chat, `claude/shop-hub-plan.md` and the
ArcadeTech-Tracker repository's first commits.*
- Her game-tech partner landed outside repair work that could become a side business. Asked whether to build it into
  GATBOX.
- DECIDED: a third system, the **shop hub**: its own app and LXC on the homelab, PostgreSQL (its own database and role
  beside the tracker's), logins for both partners, Oklahoma, no card payments for now (payments recorded by hand). The
  tracker stays the barcade's alone.
- GATBOX gains generic multi-hub support (`hubs.d`, no hub names in code), so readings go to whichever hub owns the
  machine.
- The spec covers customers and sites, estimates, work orders in complaint / cause / correction form, invoices with
  labor always separate from parts (Oklahoma taxes parts, not separately stated labor), printed documents, a stock
  ledger, purchasing, mileage, and an 8-phase build. Tax and business-structure questions go to a CPA.
- Same day: the repo set up (plan, rules, progress, privacy check), an all-rights-reserved licence on a public repo, and
  the first session logged before moving to cloud sessions. The business name is **ArcadeTech Tracker**; inside the
  code it's still `shop-hub`.
