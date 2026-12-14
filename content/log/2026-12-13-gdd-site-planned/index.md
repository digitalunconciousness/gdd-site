+++
title = "GDD site planned: the journal moves to the web"
date = 2026-12-13
projects = ["gatbox"]
modules = []
repairs = []
imported = false
+++

- Planned the GDD site at gdd.greybardserver.com. It holds the GATBOX build log, the repair log and, later, the build guides. From now on it is the journal: gatbox-journal.md gets imported once, then frozen with a pointer.
- Self-hosted: a small LXC on the homelab serves the built files through the existing tunnel. Hugo builds it and Pagefind adds search with filters by game, maker, hardware, board and chip. Both are pinned single binaries; no npm.
- Repair entries carry structured fields (symptom, cause, fix, parts, a tip for the next tech) and a status: open, diagnosed, waiting on parts, partial or fixed. Every chip, board and game gets an index page.
- Repairs stay drafts until the machine's owner OKs publishing.
- Went through the repair backlog: eight entries drafted, from T2's dead gun ADC to a seized token counter motor. Gauntlet Legends' new CF card is on the floor and running clean. California Speed is still open: CF card and power supply ruled out, DRAM and graphics next.
- The site covers the cabinet fault simulator too: an overview, its faults beside the real repairs, and its own log.
- Next: the homelab LXC, the site skeleton, then the journal import.
