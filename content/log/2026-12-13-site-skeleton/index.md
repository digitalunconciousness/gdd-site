+++
title = "The site's skeleton"
date = 2026-12-13
projects = ["gatbox"]
modules = []
repairs = []
+++
The GATBOX journal moves here from now on, beside the repair log. This entry is the site's first
phase (S1): the skeleton, with no imported entries yet.

What was built:

- Hugo 0.172.2 and Pagefind 1.6.0, each pinned by version and sha256. A build downloads each file
  once, refuses it if the hash is wrong, and keeps it under its hash.
- Our own theme on the house tokens: the violet ground, magenta, cyan and lime, Chakra Petch for
  headings and Share Tech Mono for everything else. No third-party theme, no framework. Every page
  works without JavaScript except search.
- Index pages for games, equipment, makers, hardware, boards, chips, modules and projects, so a
  search for a chip number lands on one page with every entry that touched it.
- A repair page in three layers: status and safety first, then the symptom, the cause, the fix and a
  tip for the next tech; then the diagnosis in order; then parts, sources and files.
- A content check that refuses an entry missing its fields, a published entry that still has a
  gap marked for filling in, a repair published without its machine owner's OK, an unreviewed safety banner, an
  unknown chip name, a photo with GPS data, and any manual, ROM, dump or disk image.
- A deploy that builds `main` on the web server every five minutes and publishes only a build that
  passes every check, keeping the last five releases for a rollback.

Checked: the unit tests (content check, tools, deploy, contrast), a build with synthetic Widget Wars
entries, and search filtering them at phone and desktop widths under the site's Content Security
Policy.

Not checked yet: CI on GitHub, and the deploy on the real web server. Both come after the first
merge.

Pagefind's search box draws its icons from `data:` URLs, which the site's policy refuses, so the
site serves two small SVGs of its own in their place.
