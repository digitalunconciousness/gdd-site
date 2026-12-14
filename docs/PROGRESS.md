# Progress

The plan: `docs/plans/2026-12-13-gdd-site.md` and `docs/plans/2026-12-13-gdd-site-projects.md`. One phase at
a time, each with a design note and the owner's OK first.

| Phase | What | State |
|---|---|---|
| S0 ⏸ | The GitHub repository; the web container (Caddy, the gdd user and folders, the patterns, the tunnel) | done 2026-12-14 (below); Check 2 not pasted yet |
| S1 | Skeleton: Hugo, the theme, the checks, the deploy, CI, the family's files | merged 2026-12-14 (#1); installed on the web container; the first publish not confirmed yet |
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

## S0 and the install, 2026-12-14 (the owner's run, relayed by the planning session)

- An unprivileged Debian 13 LXC with nesting on. Caddy was trixie's own 2.6.2 at first; the README now
  installs it from trixie-backports. The gdd user, `/srv/gdd/releases/placeholder` with `current` on
  it, and `/etc/gdd/patterns.local` (root:gdd 0640, 7 patterns; the dry run's content check was clean).
- **The tunnel changed from the plan:** the existing tunnel is dashboard-managed and ignores a local
  ingress rule, so the site has its own locally managed tunnel inside the web container
  (`deploy/README.md`, "The tunnel"). The deploy unit can't read its credentials.
- **Caddy is restarted, not reloaded:** with `admin off`, Debian's reload fails.
- The first deploy pass exited 0: the mirror cloned, main at `1b7559c`, the pinned binaries checked.
  The rest of its journal, `gdd-deploy --status`, the timer and Check 2 are still to be pasted.
- **Before S2:** the owner's patterns files (the container's, the owner's machine's, and the cloud
  environment's) need their name, address, network, venue and customer lines filled in. The journal
  import's dry run waits for that.
