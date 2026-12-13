#!/usr/bin/env python3
"""Put the pinned binaries and fonts in place, each checked against tools/pins.toml.

    python3 tools/fetch_pins.py                 # .bin/hugo, .bin/pagefind, static/fonts/
    python3 tools/fetch_pins.py --cache DIR     # where downloads are kept (default
                                                # $XDG_CACHE_HOME/gdd-site or ~/.cache/gdd-site)

A download is kept under its sha256, so a second run is offline, and a file whose hash doesn't
match the pin is refused and never kept. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import os
import pathlib
import shutil
import subprocess
import sys
import tarfile
import tempfile
import tomllib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS_BASE = "https://raw.githubusercontent.com/google/fonts/{commit}/{path}"


class PinError(Exception):
    pass


def default_cache() -> pathlib.Path:
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    return pathlib.Path(base) / "gdd-site"


def fetch(url: str, sha256: str, cache: pathlib.Path) -> bytes:
    """The file at url, from the cache when it is there. Refused unless its sha256 is the pin."""
    sha256 = sha256.lower()
    cached = cache / sha256
    if cached.is_file():
        data = cached.read_bytes()
        if hashlib.sha256(data).hexdigest() == sha256:
            return data
        cached.unlink()  # a damaged cache entry is fetched again, never trusted
    with urllib.request.urlopen(url, timeout=120) as r:
        data = r.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha256:
        raise PinError(f"{url}: sha256 {got} is not the pinned {sha256}; not kept")
    cache.mkdir(parents=True, exist_ok=True)
    tmp = cached.with_suffix(".part")
    tmp.write_bytes(data)
    tmp.replace(cached)
    return data


def extract_member(archive: bytes, member: str, dest: pathlib.Path) -> None:
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        info = tar.getmember(member)
        if not info.isfile():
            raise PinError(f"{member} is not a regular file in its archive")
        src = tar.extractfile(info)
        assert src is not None
        dest.parent.mkdir(parents=True, exist_ok=True)
        tmp = dest.with_suffix(".part")
        tmp.write_bytes(src.read())
        tmp.chmod(0o755)
        tmp.replace(dest)


def to_woff2(ttf: bytes, dest: pathlib.Path) -> None:
    exe = shutil.which("woff2_compress")
    if not exe:
        raise PinError("woff2_compress not found: install Debian's woff2 package (apt install woff2)")
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / "font.ttf"
        src.write_bytes(ttf)
        subprocess.run([exe, str(src)], check=True, capture_output=True)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pathlib.Path(d) / "font.woff2", dest)


def run(pins_path: pathlib.Path, cache: pathlib.Path, root: pathlib.Path,
        fonts_base: str = FONTS_BASE) -> list[str]:
    pins = tomllib.loads(pins_path.read_text(encoding="utf-8"))
    done = []
    for name in ("hugo", "pagefind"):
        pin = pins[name]
        data = fetch(pin["url"], pin["sha256"], cache)
        extract_member(data, pin["member"], root / ".bin" / name)
        done.append(f"{name} {pin['version']}")
    fonts = pins["fonts"]
    for f in fonts["file"]:
        data = fetch(fonts_base.format(commit=fonts["commit"], path=f["path"]), f["sha256"], cache)
        dest = root / "static" / "fonts" / f["dest"]
        if dest.suffix == ".woff2":
            to_woff2(data, dest)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        done.append(f"font {f['dest']}")
    return done


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cache", type=pathlib.Path, default=default_cache())
    ap.add_argument("--root", type=pathlib.Path, default=ROOT, help="the checkout to fill")
    args = ap.parse_args(argv)
    try:
        for line in run(args.root / "tools" / "pins.toml", args.cache, args.root):
            print(f"  ok  {line}")
    except (PinError, OSError, KeyError, subprocess.CalledProcessError) as e:
        print(f"fetch_pins: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
