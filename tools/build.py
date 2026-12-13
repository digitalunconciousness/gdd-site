#!/usr/bin/env python3
"""Build the site the way CI and the web container both do, stopping at the first failure:

    1. the content check (content/ and data/; the owner's patterns unless --ci)
    2. hugo --minify --panicOnWarning
    3. pagefind --site
    4. the internal link check
    5. the content check again, over the built site's text (skipped with --ci)

    python3 tools/build.py --out DIR [--patterns FILE | --ci] [--fixtures] [--drafts]

--fixtures builds with the synthetic Widget Wars entries in tests/fixtures/site/ added (for the
tests and the screenshots; never published). --drafts includes drafts (hugo -D), for review only.
Needs .bin/hugo and .bin/pagefind from tools/fetch_pins.py. Standard library only.
"""
from __future__ import annotations

import argparse
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def step(name: str, cmd: list[str], cwd: pathlib.Path) -> None:
    print(f"== {name}", flush=True)
    r = subprocess.run(cmd, cwd=cwd)
    if r.returncode != 0:
        raise SystemExit(f"build: {name} failed (exit {r.returncode})")


def build(root: pathlib.Path, out: pathlib.Path, patterns: pathlib.Path | None, ci: bool,
          fixtures: bool, drafts: bool, bindir: pathlib.Path) -> None:
    py = sys.executable
    privacy = ["--ci"] if ci else (["--patterns", str(patterns)] if patterns else [])
    with tempfile.TemporaryDirectory(prefix="gdd-build-") as tmp:
        src = root
        if fixtures:
            # A copy of the checkout's content with the fixtures added, so nothing is written
            # into the checkout itself.
            src = pathlib.Path(tmp) / "src"
            shutil.copytree(root, src, ignore=shutil.ignore_patterns(".git", "public", "resources",
                                                                    ".bin", "__pycache__"))
            shutil.copytree(root / "tests" / "fixtures" / "site" / "content", src / "content",
                            dirs_exist_ok=True)
        step("content check", [py, str(root / "tools" / "check_content.py"), "--root", str(src), *privacy], root)
        if out.exists():
            shutil.rmtree(out)
        hugo = [str(bindir / "hugo"), "--source", str(src), "--destination", str(out),
                "--minify", "--panicOnWarning", "--cleanDestinationDir", "--noBuildLock"]
        if drafts:
            hugo.append("--buildDrafts")
        step("hugo", hugo, src)
        step("pagefind", [str(bindir / "pagefind"), "--site", str(out)], src)
        step("link check", [py, str(root / "tools" / "linkcheck.py"), str(out)], root)
        if not ci:
            step("privacy scan of the built site",
                 [py, str(root / "tools" / "check_content.py"), "--root", str(src), "--built", str(out), *privacy], root)
    print("build: done")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Build and check the site.")
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--root", type=pathlib.Path, default=ROOT)
    ap.add_argument("--patterns", type=pathlib.Path)
    ap.add_argument("--ci", action="store_true")
    ap.add_argument("--fixtures", action="store_true")
    ap.add_argument("--drafts", action="store_true")
    ap.add_argument("--bin", type=pathlib.Path, default=None, help="where hugo and pagefind are (default: <root>/.bin)")
    args = ap.parse_args(argv)
    root = args.root.resolve()
    build(root, args.out.resolve(), args.patterns, args.ci, args.fixtures, args.drafts,
          (args.bin or root / ".bin").resolve())
    return 0


if __name__ == "__main__":
    sys.exit(main())
