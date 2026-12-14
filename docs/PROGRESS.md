# Progress

The plan: `docs/plans/2026-12-13-gdd-site.md` and `docs/plans/2026-12-13-gdd-site-projects.md`. One phase at
a time, each with a design note and the owner's OK first.

| Phase | What | State |
|---|---|---|
| S0 ⏸ | The GitHub repository; the web container (Caddy, the gdd user and folders, the patterns, the tunnel's ingress rule) | the owner's; Check 1 and Check 2 not pasted yet |
| S1 | Skeleton: Hugo, the theme, the checks, the deploy, CI, the family's files | built locally 2026-12-13; not pushed (the repository doesn't exist yet) |
| S2 | Journal import | not started |
| S3 | Repair seed, the simulator's overview and faults | not started |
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
