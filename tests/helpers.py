"""Shared helpers for the tests: a throwaway site root with the real data/ and synthetic entries."""
from __future__ import annotations

import pathlib
import shutil
import struct
import tempfile
import textwrap

ROOT = pathlib.Path(__file__).resolve().parent.parent

GOOD_REPAIR = """\
+++
title = "Widget Wars: no sound"
date = 2026-11-20
lastmod = 2026-11-22
status = "fixed"
depth = "full"
from_memory = false
owner_ok = true
draft = false
games = ["Widget Wars"]
makers = ["Example Amusements"]
year = 1990
chips = ["ADC0844"]
safety = []
symptom = "No sound."
root_cause = "A cracked joint."
fix = "Reflowed it."
next_tech = "Check the amplifier's supply first."
[[parts]]
ref = "U1"
part = "ADC0844CCN"
+++
Body.
"""

GOOD_LOG = """\
+++
title = "Widget bench"
date = 2026-12-01
projects = ["gatbox"]
modules = ["rail"]
repairs = ["repairs/widget-wars-no-sound"]
+++
Body.
"""


class Site:
    """A temporary checkout-shaped folder: data/ and .githooks/privacy.conf copied from the repo,
    content/ written by the test."""

    def __init__(self) -> None:
        self.tmp = tempfile.TemporaryDirectory(prefix="gdd-test-")
        self.root = pathlib.Path(self.tmp.name)
        shutil.copytree(ROOT / "data", self.root / "data")
        (self.root / ".githooks").mkdir()
        shutil.copy(ROOT / ".githooks" / "privacy.conf", self.root / ".githooks" / "privacy.conf")
        (self.root / "content").mkdir()
        self.patterns = self.root / "patterns.test"
        # A synthetic customer and a synthetic homelab domain, never real ones.
        self.patterns.write_text("# synthetic\nPat Customerson\nwidgetcorp\\.test\n")

    def write(self, rel: str, text: str | bytes) -> pathlib.Path:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(text, bytes):
            p.write_bytes(text)
        else:
            p.write_text(textwrap.dedent(text) if text.startswith("\n") else text)
        return p

    def edit_data(self, name: str, old: str, new: str) -> None:
        p = self.root / "data" / name
        t = p.read_text()
        assert old in t, old
        p.write_text(t.replace(old, new))

    def close(self) -> None:
        self.tmp.cleanup()


def tiff_with_gps(gps_entries: int = 1) -> bytes:
    """A little-endian TIFF block whose IFD0 points at a GPS IFD with gps_entries entries."""
    ifd0 = 8
    gps = ifd0 + 2 + 12 + 4
    out = b"II*\x00" + struct.pack("<I", ifd0)
    out += struct.pack("<H", 1) + struct.pack("<HHII", 0x8825, 4, 1, gps) + struct.pack("<I", 0)
    out += struct.pack("<H", gps_entries)
    for i in range(gps_entries):
        out += struct.pack("<HHII", 1 + i, 2, 2, 0)
    out += struct.pack("<I", 0)
    return out


def jpeg(exif_tiff: bytes | None) -> bytes:
    body = b"\xff\xd8"
    if exif_tiff is not None:
        seg = b"Exif\x00\x00" + exif_tiff
        body += b"\xff\xe1" + struct.pack(">H", len(seg) + 2) + seg
    return body + b"\xff\xd9"


def png(exif_tiff: bytes | None) -> bytes:
    import zlib
    sig = b"\x89PNG\r\n\x1a\n"

    def chunk(t: bytes, d: bytes) -> bytes:
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    out = sig + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
    if exif_tiff is not None:
        out += chunk(b"eXIf", exif_tiff)
    out += chunk(b"IDAT", zlib.compress(b"\x00\x00")) + chunk(b"IEND", b"")
    return out
