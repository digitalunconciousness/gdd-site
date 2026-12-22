+++
title = "GDD site planned: the journal moves to the web"
date = 2026-12-13
projects = ["gatbox"]
modules = []
repairs = []
imported = false
+++
I planned this site today. It holds the GATBOX build log and the repair log, and the build guides
later on. From now on it's the journal too: gatbox-journal.md gets imported once, then frozen with a
pointer to here.

- It's self-hosted. A small LXC on my homelab serves the built files through the tunnel I already
  run. Hugo builds it and Pagefind adds search, with filters by game, maker, hardware, board and
  chip. Both are single pinned binaries. No npm.
- A repair entry gets fields of its own: the symptom, the cause, the fix, the parts and a tip for
  the next tech. It also gets a status: open, diagnosed, waiting on parts, partial or fixed. Every
  chip, board and game gets an index page.
- A repair stays a draft until the machine's owner OKs it.
- I went through the repair backlog and drafted eight entries, from T2's dead gun ADC to a seized
  token counter motor. Gauntlet Legends' new CF card is on the floor and running clean. California
  Speed is still open: we've ruled out the CF card and the power supply, so DRAM and graphics are
  next.
- The cabinet fault simulator gets pages here too: an overview, its faults beside the real
  repairs, and its own log.

Next: the LXC, the site's skeleton, then the journal import.
