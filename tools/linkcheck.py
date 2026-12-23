#!/usr/bin/env python3
"""The internal link check over a built site: every link, image, script and stylesheet that
points inside the site resolves to a file, and every #fragment to an id on its page.

    python3 tools/linkcheck.py public/ [--base https://gdd.greybardserver.com/]

Links to other hosts are not fetched (the build runs without them). Standard library only.
"""
from __future__ import annotations

import argparse
import html.parser
import pathlib
import sys
import urllib.parse

ATTRS = {"a": "href", "link": "href", "script": "src", "img": "src", "source": "src", "iframe": "src"}
# Served by the web server, not the build: deploy/Caddyfile passes these to the homelab's Umami
# (docs/plans/2026-12-23-umami.md). Exact paths only; anything else under /stats/ is still checked.
PROXIED = {"/stats/script.js"}


class Page(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[int, str]] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for key in ("id", "name"):
            if d.get(key) and (key == "id" or tag == "a"):
                self.ids.add(d[key])
        want = ATTRS.get(tag)
        if want and d.get(want):
            self.links.append((self.getpos()[0], d[want]))
        if tag == "img" and d.get("srcset"):
            for part in d["srcset"].split(","):
                if part.strip():
                    self.links.append((self.getpos()[0], part.strip().split()[0]))


def target_file(site: pathlib.Path, path: str) -> pathlib.Path | None:
    p = (site / urllib.parse.unquote(path).lstrip("/")).resolve()
    if site.resolve() not in p.parents and p != site.resolve():
        return None
    if p.is_dir():
        p = p / "index.html"
    return p if p.is_file() else None


def check(site: pathlib.Path, base: str) -> list[str]:
    base_url = urllib.parse.urlsplit(base)
    parsed: dict[pathlib.Path, Page] = {}

    def page_of(f: pathlib.Path) -> Page:
        if f not in parsed:
            pg = Page()
            pg.feed(f.read_text(encoding="utf-8", errors="replace"))
            parsed[f] = pg
        return parsed[f]

    problems = []
    for f in sorted(site.rglob("*.html")):
        rel_dir = "/" + f.parent.relative_to(site).as_posix().strip(".") + "/"
        rel_dir = rel_dir.replace("//", "/")
        for line, link in page_of(f).links:
            u = urllib.parse.urlsplit(link)
            if u.scheme in ("mailto", "tel", "data", "javascript"):
                if u.scheme == "javascript":
                    problems.append(f"{f.relative_to(site)}:{line}: javascript: link")
                continue
            if u.scheme or u.netloc:
                if u.netloc != base_url.netloc:
                    continue  # another host: not fetched here
                path = u.path or "/"
            else:
                path = urllib.parse.urljoin(rel_dir, u.path) if u.path else "/" + f.relative_to(site).as_posix()
            if path in PROXIED:
                continue
            target = target_file(site, path)
            if target is None:
                problems.append(f"{f.relative_to(site)}:{line}: {link} does not exist")
                continue
            if u.fragment and target.suffix == ".html" and u.fragment not in page_of(target).ids:
                problems.append(f"{f.relative_to(site)}:{line}: {link}: no id {u.fragment!r} on that page")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Internal link check over a built site.")
    ap.add_argument("site", type=pathlib.Path)
    ap.add_argument("--base", default="https://gdd.greybardserver.com/")
    args = ap.parse_args(argv)
    problems = check(args.site, args.base)
    for p in problems:
        print(f"  {p}")
    if problems:
        print(f"link check: {len(problems)} broken")
        return 1
    print(f"link check: clean ({len(list(args.site.rglob('*.html')))} pages)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
