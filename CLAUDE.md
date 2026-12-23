# gdd-site: context for Claude sessions

**Read `docs/agents/RULES.md` first.** It is the one set of agent rules for GATBOX, cabcrawl, the tech
tracker and this repository. GATBOX owns it and this copy is vendored byte-identical. It wins where this
file disagrees, except on this repository's own facts and the hard rules below. Then read `DESIGN.md`
(the look), `docs/VOICE.md` (how the owner writes, for the site and PRs) and, for any UI, copy or
code-comment work, the antislop skills in `.claude/skills/` (RULES §5: the mode is during).

The plan is `docs/plans/2026-12-13-gdd-site.md`, with `docs/plans/2026-12-13-gdd-site-projects.md` beside
it. Where the plan and what you find disagree, stop and tell the owner. Progress: `docs/PROGRESS.md`.

## What this is

The Greybard Diagnostic and Design website: the owner's arcade repair log, and the build journal of
GATBOX and the cabinet fault simulator (the journal lives here from S2 on). A static site built with
Hugo and indexed by Pagefind. The address is the one in `hugo.toml`'s `baseURL`, and only there. The web
container builds and publishes `main` itself (`deploy/`); GitHub never reaches the homelab.

## Commands

```sh
git config core.hooksPath .githooks          # once per clone: pre-commit (content check), pre-push (privacy check)
python3 tools/fetch_pins.py                  # .bin/hugo, .bin/pagefind, static/fonts/ (sha256-checked; needs apt's woff2)
python3 -m unittest discover -s tests        # the tests
python3 tools/check_content.py               # the content check (the owner's patterns; --ci skips them)
python3 tools/build.py --out /tmp/site       # the whole build as the container runs it
python3 tools/build.py --out /tmp/site --fixtures --drafts   # with the synthetic entries and drafts, for review
python3 tests/serve.py /tmp/site             # serve it with deploy/Caddyfile's headers (CSP included)
scripts/privacy_check.sh origin/main..HEAD   # the family's privacy check, before every push
```

## Layout

`hugo.toml` · `layouts/` (our own theme: plain HTML templates, no third-party theme) · `static/css/site.css`
· `static/js/search.js` (the only script of ours, on /search/ only) · `content/` (`log/<YYYY-MM-DD>-<slug>/`,
`repairs/<slug>/`, each a page bundle) · `data/` (projects, modules, safety, chip_aliases: the fixed lists)
· `archetypes/` · `tools/` (Python standard library only) · `tests/` (unittest; synthetic fixtures in
`tests/fixtures/`) · `deploy/` (Caddyfile, gdd-deploy, units; installed by the owner by hand) · `docs/`.

## Content rules (the content check enforces them)

- Front matter is TOML (`+++`). A repair needs title, date, status, depth, owner_ok, draft, symptom, and
  games or equipment; a full one also root_cause, fix and next_tech. A log entry needs title, date and
  projects; its folder starts with its date.
- **`owner_ok = false` keeps `draft = true`. Never set `owner_ok` yourself:** it is the machine owner's OK,
  given to the site's owner. Two standing answers from the site's owner (2026-12-14): a machine the bar owns
  has a blanket OK, so its repairs get `owner_ok = true`; every repair given up to 2026-12-14 has her OK. For
  any other machine (a customer's, a side job), ask her and leave it `false` until she answers.
- A published entry has no `[fill` marker anywhere in the file, uses no module whose name is still
  `[fill]`, and uses no safety banner with `owner_reviewed = false`.
- **Banner text lives only in `data/safety.toml`.** Never invent a safety claim; drafts go to the owner.
- Chips use canonical names (`data/chip_aliases.toml`); the full marking stays in `[[parts]]`.
- Files in a bundle: no PDF, ROM, dump, disk image or archive; no HEIC; nothing over 5 MB; no GPS EXIF
  (strip with `exiftool -gps:all= FILE`). GATBOX records go in as CSV, PNG, JSON or `.sr`.
- Privacy: the owner's patterns (the family's one file) over content, data and the built site. A finding
  names the pattern's number and the place, never the text.

## Hard rules

1. **Public repository.** Never commit venue, employer or customer names; addresses; hostnames other
   than the site's own; IPs, container IDs, tunnel IDs, tokens; the owner's name or username; the privacy
   patterns; ROMs, dumps, disk images, manuals or manual scans. Photos only with GPS EXIF stripped.
2. **Pinned binaries only:** Hugo (standard edition) and Pagefind release files, sha256-checked
   (`tools/pins.toml`). No npm, no Node, no third-party theme. A version bump is a PR.
3. **`tools/` is Python's standard library only** (tomllib). apt before pip; no venv without asking.
4. **The theme is ours:** plain HTML, CSS and minimal plain JS on the house tokens, fonts served by the
   site. No browser storage, cookies or third-party requests. The only analytics is the owner's
   self-hosted Umami (`docs/plans/2026-12-23-umami.md`): its tracker and endpoint come from the site's
   own address, the CSP stays `'self'`, and its address stays out of the repository. No other.
5. **Every page works with JavaScript off except search,** which says so.
6. **Copy and UI go through antislop.** No marketing words, no em dashes in what we write.
7. **The family's rules:** nothing personal in git; the privacy check before every push; commit as
   digitalunconciousness with the noreply address and `TZ=UTC git commit`; never push to main, merge or
   deploy; never change a host (write ⏸ commands with ‹placeholders› instead).
8. **One phase at a time** (S1 to S5): a design note and the owner's OK first (RULES §3); at the end, the
   phase's journal entry as `content/log/<YYYY-MM-DD>-<slug>/index.md`, and `docs/PROGRESS.md`.

## Frozen (RULES §2.9)

Published URLs (`/log/<folder>/`, `/repairs/<slug>/`, the taxonomy pages, the feeds) keep working once
published. The front matter fields keep their meaning; a new field is optional.
