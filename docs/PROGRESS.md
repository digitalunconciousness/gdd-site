# Progress

The plan: `docs/plans/2026-12-13-gdd-site.md` and `docs/plans/2026-12-13-gdd-site-projects.md`. One phase at
a time, each with a design note and the owner's OK first.

| Phase | What | State |
|---|---|---|
| S0 ⏸ | The GitHub repository; the web container (Caddy, the gdd user and folders, the patterns, the tunnel) | done 2026-12-14 (below) |
| S1 | Skeleton: Hugo, the theme, the checks, the deploy, CI, the family's files | merged 2026-12-14 (#1) and live; one ⏸ left (Cloudflare's injected analytics, below) |
| S2 | Journal import | built 2026-12-14 (146 entries, 88 of them drafts); PR open |
| S3 | Repair seed, the simulator's overview and faults | built 2026-12-14; PR open |
| S4 | Hand-off: GATBOX's journal rule points here | not started |
| S5 | Hand-off to the family-standards plan (F0) | not started |

## S1

Built 2026-12-13, on the S1 design note the owner OK'd in the planning session.

Done and checked locally:

- Hugo 0.172.2 and Pagefind 1.6.0 from `tools/pins.toml`. Both release files' sha256 match the plan.
- The theme, the routes in the plan, the taxonomies, the feeds, the search page under the plan's CSP.
- `tools/check_content.py`, `tools/fetch_pins.py`, `tools/linkcheck.py`, `tools/build.py`, with tests.
- `deploy/`: the Caddyfile, gdd-deploy, its unit and timer (scored with `systemd-analyze security --offline`),
  and the ⏸ install.
- The family's files: RULES (with the gdd-site row), the privacy check and hook, antislop.

Waiting on:

- **The repository** (S0 step 1). Then: push, open the PR, and the RULES PRs in GATBOX, cabcrawl and the
  tracker (GATBOX's CI checks out gdd-site, so they wait for it).
- **The allow= setting** in the family's privacy check: OK'd and built 2026-12-14 (GATBOX
  `docs/plans/2026-12-13-privacy-allow.md`), the same script in all four repositories. It lands with
  the GATBOX, cabcrawl and tracker PRs.
- **The fonts** are fetched at build time from one google/fonts commit, sha256-checked, and converted
  to woff2 with Debian's `woff2` (the owner's choice, 2026-12-14): Share Tech Mono's licence text
  carries an email address the family check refuses, so neither the fonts nor their licences are
  committed. The web container and CI install `woff2`.
- **The owner's review:** the four safety banner drafts in `data/safety.toml`, the `[fill]` module names
  in `data/modules.toml`, and the Mastodon handle for About.
- **After the merge:** the ⏸ install on the web container, the first publish, curl -sI, journalctl.
- **Not checked yet:** CI on GitHub; the unit on the real container.

## S0 and the install, 2026-12-14 (the owner's run, relayed by the planning session)

- An unprivileged Debian 13 LXC with nesting on. Caddy was trixie's own 2.6.2 at first; the README now
  installs it from trixie-backports. The gdd user, `/srv/gdd/releases/placeholder` with `current` on
  it, and `/etc/gdd/patterns.local` (root:gdd 0640, 7 patterns; the dry run's content check was clean).
- **The tunnel changed from the plan:** the existing tunnel is dashboard-managed and ignores a local
  ingress rule, so the site has its own locally managed tunnel inside the web container
  (`deploy/README.md`, "The tunnel"). The deploy unit can't read its credentials.
- **Caddy is restarted, not reloaded:** with `admin off`, Debian's reload fails.
- **The first publish, 03:51 UTC:** the mirror cloned, main at `1b7559c`, the pinned binaries and fonts
  checked, the content check clean with 7 patterns and the allow= setting, Hugo (26 pages), Pagefind
  (3 pages indexed), the link check (18 pages) and the built site's privacy scan clean, then
  "published 1b7559cce093". The timer's later passes say "already published".
- **The live check, 2026-12-14:** the public hostname sends the plan's five headers (CSP, nosniff,
  Referrer-Policy, Permissions-Policy). Every route answers 200 and a missing page the 404 page. In
  Chromium at 390 and 1280: no overflow, no browser storage or cookies, and search finds the S1 entry.
- **One fault: Cloudflare injects its Web Analytics beacon** (static.cloudflareinsights.com) into
  pages served to browsers. The CSP blocks it, so it never runs, but each page logs a CSP error and
  the plan says no analytics. Fixed in the repository (PR "no-transform"): every response says
  `Cache-Control: ... no-transform`, which Cloudflare's docs say it won't modify. ⏸ Belt and braces in
  the dashboard: Web Analytics' automatic setup off for this hostname, or a Configuration Rule that
  disables RUM for it. The browser check is then run again.
- The same PR sends the security headers on 404s too: Caddy's error route had dropped them.
- **Before S2:** the owner's patterns files (the container's, the owner's machine's, and the cloud
  environment's) need their name, address, network, venue and customer lines filled in. The journal
  import's dry run waits for that.

## S2, 2026-12-14

- **Sources:** the owner's combined backlog (127 entries, 2025-10-26 to 2026-12-13, eight projects) and GATBOX's
  `docs/journal/` (20 entries the backlog lacked, 8 duplicates skipped). Both kept outside the repository.
- **Decided (the owner, 2026-12-14):** ShiftLedger, TapeHouse, SegaSonic and the multicade are featured projects
  (`data/projects.toml`; the private ones have no repository link). `[Ender 3]`, `[GDD site]` and `[ask-hub]` file
  under GATBOX; the side job becomes a repair draft in S3. The 88 reconstructed entries are drafts until the owner
  reads them. The owner's name becomes "the owner".
- **Written:** 146 entries, committed by month. 22 privacy edits; all 16 patterns clean after them.
- **Waiting on the owner:** names for the modules still marked `[fill]` (power, lights, probe, ask, supergun): 17
  entries are tagged once they have one. Reading the reconstructed drafts, a month at a time.

## S3, 2026-12-14

- **Repairs:** the owner's seven seed entries as written, then the owner's answers to their gaps as a second commit
  (the token counter dropped at the owner's word). The side-job consult from the backlog is an eighth, Tumble Pop, with
  `owner_ok = false` for the owner to set. All are drafts.
- **Still open in them:** the T2 captures (the owner sends the `.sr` files), the K7600's three (the owner checks the
  flyback), California Speed's IDE cable and its year (1996 in the entry; the game is from 1998), Killer Instinct's
  date. And the four safety banners in `data/safety.toml`, which need the owner's review before any entry using one
  publishes.
- **The simulator:** the overview replaces the stub; the faults page (from `boards/centipede/fault_map.json`) is a
  draft for review. No real repair matches a simulated fault yet.
- **The theme:** Markdown tables get the scrolling wrapper (a table render hook), and a table of four or more
  columns keeps a readable width; the repair page no longer adds a heading the entry already has.

## Visitor counts, 2026-12-23

- **The owner's call:** drop the plan's "no analytics" and count visits with a self-hosted Umami. The design
  note is `docs/plans/2026-12-23-umami.md`; Claude wrote it and the PR.
- **In the repository:** the tracker tag (`layouts/_partials/umami.html`, off while `params.umami.websiteID` is
  empty), the Caddyfile's two-path route to Umami, `deploy/umami/compose.yml`, the install steps in
  `deploy/README.md`, and the About page, footer, README, plan and CLAUDE.md wording. The CSP is unchanged.
- **Installed 2026-12-23** by the owner: Umami with its website entry, the Caddy drop-in and the new Caddyfile in the
  web container (the owner reported a 200 there). The website ID went into `hugo.toml` by the next PR.

## IndexNow, 2026-12-29

- **The owner's call:** ping Bing through IndexNow when pages change, since Bing hadn't crawled the site.
  The design note is `docs/plans/2026-12-29-indexnow.md`; Claude wrote it and the PR.
- **In the repository:** the ping in `deploy/gdd-deploy` (off until `/etc/gdd/indexnow.key` exists), its tests,
  and the install steps in `deploy/README.md`. The key itself is never committed.
