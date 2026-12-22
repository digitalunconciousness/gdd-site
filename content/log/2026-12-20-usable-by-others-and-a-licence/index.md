+++
title = "Usable by others, and a licence"
date = 2026-12-20
projects = ["gatbox", "cabcrawl", "tracker"]
modules = []
repairs = []
+++
I asked for a comparison of my apps against four hosted products for arcade and pinball operators.
The short version: they're ahead on money and routes, with partner splits, counted cash, several
venues, QR problem reports from players and messages to people outside the staff. Mine are ahead at
the machine and the bench. None of theirs can be self-hosted.

That turned into a design note covering all three apps (GATBOX,
`docs/superpowers/specs/2026-12-20-usable-by-others.md`):

- All three should work for whoever needs them in their niche, not only the barcade and the side
  business.
- Cabcrawl gets locations, so a chain or a route operator can use it. It also gets player labels
  beside the coin-door label, which stays exactly as it is.
- The copyright holder on all of it is Greybard Diagnostic and Design.

Then the licence. I wanted the one that does the most to stop somebody taking the code and hosting a
paid copy with no credit. That's the AGPL plus a credit term under its section 7(b). Anyone can use
it, change it and host it, but every copy keeps the credit to Greybard Diagnostic and Design with a
link back. Anyone who runs a changed copy as a service also has to share their source. On Dec 21 I
picked "version 3 or any later version". The only other contributors are AI agents, so there was
nobody else to ask.

Claude built it in all three repositories: LICENSE and NOTICE, a one-line header on every source
file, the credit on GATBOX's About card and in both apps' footers, and tests that fail when a file or
the credit goes missing. Cabcrawl was already AGPL and picked up the credit term. The Tracker had
been "all rights reserved", and GATBOX had no licence at all.

Next: merging all of it.
