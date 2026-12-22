+++
title = "The site's skeleton"
date = 2026-12-13
projects = ["gatbox"]
modules = []
repairs = []
+++
The site's first phase (S1): the skeleton, with no imported entries yet. From here on the GATBOX
journal lives here, next to the repair log.

What Claude built:

- Hugo 0.172.2 and Pagefind 1.6.0, each pinned by version and sha256. A build downloads each file
  once, refuses it if the hash is wrong, and keeps it under its hash.
- The site's own theme on the house colours: the violet background, magenta, cyan and lime, Chakra
  Petch for headings and Share Tech Mono for everything else. No third-party theme and no
  framework. Every page works with JavaScript off, except search.
- Index pages for games, equipment, makers, hardware, boards, chips, modules and projects. Search
  for a chip number and you land on one page with every entry that touched it.
- A repair page in three layers. Status and safety first. Then the symptom, the cause, the fix and
  a tip for the next tech. Then the diagnosis in order, and last the parts, sources and files.
- A content check. It refuses an entry that's missing its fields, a published entry that still has
  a gap to fill in, a repair published without the machine owner's OK, a safety banner I haven't
  reviewed, a chip name it doesn't know, a photo with GPS data, and any manual, ROM, dump or disk
  image.
- A deploy that builds `main` on the web server every five minutes. It only publishes a build that
  passes every check, and it keeps the last five releases for a rollback.

Checked: the unit tests (content check, tools, deploy, contrast), a build with made-up Widget Wars
entries, and search filtering them at phone and desktop widths under the site's Content Security
Policy.

Not checked yet: CI on GitHub, and the deploy on the real web server. Both come after the first
merge.

One snag: Pagefind's search box draws its icons from `data:` URLs, and the site's policy refuses
those. The site serves two small SVGs of its own instead.
