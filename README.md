# gdd-site

The Greybard Diagnostic and Design website: an arcade repair log, written up for the next tech, and the
build log of [GATBOX](https://github.com/digitalunconciousness/Gatbox) and the
[cabinet fault simulator](https://github.com/digitalunconciousness/arcade-cabinet-simulator).

It is a static site: Markdown entries with TOML front matter, built by a pinned Hugo and indexed by a
pinned Pagefind. It sets no cookies, stores nothing in the browser and loads nothing from another site.
Visits are counted by a self-hosted Umami, whose script and endpoint are served from the site's own
address (`docs/plans/2026-12-23-umami.md`). Every page works without JavaScript except search.

## Build it

Needs Python 3.11 or newer, git, and `woff2` (`apt install woff2`).

```sh
python3 tools/fetch_pins.py                     # Hugo, Pagefind and the fonts, each sha256-checked
python3 tools/build.py --out /tmp/site --ci     # content check, Hugo, Pagefind, link check
python3 tests/serve.py /tmp/site                # http://127.0.0.1:8471/
python3 -m unittest discover -s tests
```

`--ci` skips the owner's privacy patterns, which exist only on the owner's machines.

## How it's published

Changes arrive as pull requests. A web container pulls `main`, builds it, and publishes only a build that
passes every check (`deploy/README.md`).

## What's in it

- `content/log/`: the build journal, one dated entry per folder.
- `content/repairs/`: one entry per fault.
- `data/`: the fixed lists entries pick from (projects, modules, safety banners, chip names).
- `docs/plans/`: the design notes the site was built from.

## Licence

The code and the write-ups don't have a licence yet. The fonts are under the SIL Open Font License, and
their licence texts are served with them.
