#!/usr/bin/env python3
"""The content check: what an entry must hold, and what must never reach the site.

    python3 tools/check_content.py                       # the checkout's content/ and data/
    python3 tools/check_content.py --built public/       # also the built site's text
    python3 tools/check_content.py --patterns FILE       # the owner's patterns from FILE
    python3 tools/check_content.py --ci                  # no owner patterns here: skip them, say so
    python3 tools/check_content.py --root DIR            # another checkout (the tests' fixtures)

Runs in the pre-commit hook, in CI and on the web container before each publish. A finding is
printed as `path:line: what`; a privacy finding names the pattern's number, never the pattern or
the text it matched. Exit status 1 on any finding. Standard library only.

The rules are in docs/plans/2026-12-13-gdd-site.md ("Checks") and in CLAUDE.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import os
import pathlib
import re
import struct
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent

STATUSES = ("open", "diagnosed", "waiting-parts", "partial", "fixed")
DEPTHS = ("note", "full")
MODULE_STATUSES = ("built", "partial", "planned")
PROJECT_STATUSES = ("active", "paused", "done")
LIST_FIELDS = ("games", "equipment", "makers", "hardware", "boards", "chips", "safety", "tools",
               "related", "projects", "modules", "repairs")
REPAIR_REQUIRED = ("title", "date", "status", "depth", "owner_ok", "draft", "symptom")
REPAIR_FULL_REQUIRED = ("root_cause", "fix", "next_tech")
LOG_REQUIRED = ("title", "date", "projects")
MAX_BYTES = 5 * 1024 * 1024
# Refused outright in content and static files: manuals, ROM images and dumps, disk images, and
# the formats a dump or a ROM set travels in. The family's privacy check refuses most of these at
# push time too; this catches them at commit time, with a reason.
REFUSED_EXT = {
    ".pdf": "a PDF (manuals and reports stay out of git; a GATBOX report goes in as its PNG and CSV)",
    ".heic": "HEIC (convert to JPEG or PNG first)", ".heif": "HEIF (convert to JPEG or PNG first)",
}
for _e in ("bin", "rom", "hex", "ihx", "s19", "s28", "s37", "srec", "mot", "zip", "7z", "rar"):
    REFUSED_EXT["." + _e] = "a ROM image, a dump or an archive (dumps are listed by SHA-1, never published)"
for _e in ("img", "iso", "dd", "raw", "e01", "chd", "vhd", "vhdx", "vmdk", "qcow2"):
    REFUSED_EXT["." + _e] = "a disk image"
CHIP_POSITION_EXT = re.compile(r"\.(u|ic)[0-9]+$", re.I)
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff")
TEXT_EXT = (".md", ".toml", ".txt", ".csv", ".json", ".html", ".xml", ".css", ".js", ".svg", ".yml",
            ".yaml", ".log")
FILL = "[fill"


class Report:
    def __init__(self) -> None:
        self.findings: list[str] = []
        self.notes: list[str] = []

    def add(self, path: pathlib.Path | str, line: int | None, msg: str) -> None:
        where = f"{path}:{line}" if line else f"{path}"
        self.findings.append(f"{where}: {msg}")

    def note(self, msg: str) -> None:
        self.notes.append(msg)


# --- front matter --------------------------------------------------------------------------

def split_front_matter(text: str) -> tuple[str, int] | None:
    """The TOML between the opening and closing +++ lines, and the closing line's number."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "+++":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "+++":
            return "\n".join(lines[1:i]), i + 1
    return None


def key_line(text: str, key: str) -> int | None:
    m = re.search(rf"^\s*{re.escape(key)}\s*=", text, re.M)
    return text.count("\n", 0, m.start()) + 1 if m else None


def as_date(v: object) -> dt.date | None:
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    return None


# --- the fixed lists -----------------------------------------------------------------------

class Lists:
    def __init__(self, root: pathlib.Path, rep: Report) -> None:
        self.projects: dict = {}
        self.modules: dict = {}
        self.safety: dict = {}
        self.canonical: set[str] = set()
        self.alias_to: dict[str, str] = {}
        data = root / "data"
        for name in ("projects", "modules", "safety", "chip_aliases"):
            p = data / f"{name}.toml"
            try:
                setattr(self, f"_{name}", tomllib.loads(p.read_text(encoding="utf-8")))
            except FileNotFoundError:
                rep.add(p.relative_to(root), None, "missing")
                setattr(self, f"_{name}", {})
            except tomllib.TOMLDecodeError as e:
                rep.add(p.relative_to(root), None, f"not valid TOML: {e}")
                setattr(self, f"_{name}", {})
        self.projects = self._projects
        self.modules = self._modules
        self.safety = self._safety
        for key, p in self.projects.items():
            if p.get("status") not in PROJECT_STATUSES:
                rep.add("data/projects.toml", None, f"[{key}] status must be one of {', '.join(PROJECT_STATUSES)}")
            for f in ("name", "summary", "license"):  # repo may be empty: a private project
                if not p.get(f):
                    rep.add("data/projects.toml", None, f"[{key}] needs {f}")
        for key, m in self.modules.items():
            if m.get("project") not in self.projects:
                rep.add("data/modules.toml", None, f"[{key}] project {m.get('project')!r} is not in data/projects.toml")
            if m.get("status") not in MODULE_STATUSES:
                rep.add("data/modules.toml", None, f"[{key}] status must be one of {', '.join(MODULE_STATUSES)}")
            if not m.get("name"):
                rep.add("data/modules.toml", None, f"[{key}] needs a name")
        for key, b in self.safety.items():
            if not isinstance(b.get("owner_reviewed"), bool):
                rep.add("data/safety.toml", None, f"[{key}] needs owner_reviewed = true or false")
            if not b.get("title") or not b.get("text"):
                rep.add("data/safety.toml", None, f"[{key}] needs a title and a text")
        for canon, aliases in self._chip_aliases.get("canonical", {}).items():
            self.canonical.add(canon)
            for a in aliases:
                self.alias_to[a] = canon


# --- entries -------------------------------------------------------------------------------

def kind_of(rel: pathlib.PurePosixPath) -> str | None:
    parts = rel.parts
    if len(parts) == 4 and parts[0] == "content" and parts[3] == "index.md":
        if parts[1] == "repairs":
            return "repair"
        if parts[1] == "log":
            return "log"
    return None


def check_entry(root: pathlib.Path, path: pathlib.Path, lists: Lists, rep: Report,
                content_pages: set[str]) -> None:
    rel = path.relative_to(root)
    kind = kind_of(pathlib.PurePosixPath(rel.as_posix()))
    text = path.read_text(encoding="utf-8")
    fm = split_front_matter(text)
    if fm is None:
        if kind:
            rep.add(rel, 1, "no TOML front matter (+++ lines)")
        return
    try:
        meta = tomllib.loads(fm[0])
    except tomllib.TOMLDecodeError as e:
        rep.add(rel, None, f"front matter is not valid TOML: {e}")
        return
    if kind is None:
        return  # a section or page: only the privacy and file checks apply

    def bad(key: str, msg: str) -> None:
        rep.add(rel, key_line(text, key), msg)

    for k in LIST_FIELDS:
        if k in meta and not (isinstance(meta[k], list) and all(isinstance(x, str) for x in meta[k])):
            bad(k, f"{k} must be a list of strings")
            meta[k] = []

    required = REPAIR_REQUIRED if kind == "repair" else LOG_REQUIRED
    for k in required:
        if k not in meta or meta[k] in ("", None, []):
            rep.add(rel, None, f"a {kind} entry needs {k}")
    if kind == "repair" and meta.get("depth") == "full":
        for k in REPAIR_FULL_REQUIRED:
            if not meta.get(k):
                rep.add(rel, None, f"a full repair entry needs {k} (or depth = \"note\")")

    date = as_date(meta.get("date"))
    if "date" in meta and date is None:
        bad("date", "date must be a real TOML date, such as 2026-12-09")
    if "lastmod" in meta:
        lm = as_date(meta["lastmod"])
        if lm is None:
            bad("lastmod", "lastmod must be a real TOML date")
        elif date and lm < date:
            bad("lastmod", "lastmod is before date")
    if kind == "log" and date:
        folder = rel.parts[2]
        if not folder.startswith(date.isoformat() + "-"):
            rep.add(rel, None, f"a log entry's folder starts with its date: {date.isoformat()}-<slug>")

    draft = meta.get("draft", False)
    if not isinstance(draft, bool):
        bad("draft", "draft must be true or false")
    for k in ("owner_ok", "from_memory", "imported"):
        if k in meta and not isinstance(meta[k], bool):
            bad(k, f"{k} must be true or false")
    if kind == "repair" and meta.get("owner_ok") is not True and draft is not True:
        bad("draft", "owner_ok is not true, so draft must stay true")
    if "owner_ok" in meta and meta["owner_ok"] is not True and draft is not True:
        if kind != "repair":
            bad("draft", "owner_ok is false, so draft must stay true")

    if kind == "repair":
        if meta.get("status") not in STATUSES:
            bad("status", f"status must be one of {', '.join(STATUSES)}")
        if meta.get("depth") not in DEPTHS:
            bad("depth", f"depth must be one of {', '.join(DEPTHS)}")
        if not meta.get("games") and not meta.get("equipment"):
            rep.add(rel, None, "a repair entry needs games or equipment")
        if "year" in meta and not (isinstance(meta["year"], int) and 1970 <= meta["year"] <= 2100):
            bad("year", "year must be a four-digit number")
        for i, part in enumerate(meta.get("parts", []) or []):
            if not isinstance(part, dict) or not part.get("part"):
                rep.add(rel, None, f"[[parts]] number {i + 1} needs part")
        for i, src in enumerate(meta.get("sources", []) or []):
            if not isinstance(src, dict) or not src.get("title"):
                rep.add(rel, None, f"[[sources]] number {i + 1} needs title")

    projects = meta.get("projects", [])
    for p in projects:
        if p not in lists.projects:
            bad("projects", f"project {p!r} is not in data/projects.toml")
    for m in meta.get("modules", []):
        mod = lists.modules.get(m)
        if mod is None:
            bad("modules", f"module {m!r} is not in data/modules.toml")
        elif mod.get("project") not in projects:
            bad("modules", f"module {m!r} belongs to project {mod.get('project')!r}, which this entry doesn't list")
        elif draft is False and FILL in str(mod.get("name", "")):
            bad("modules", f"module {m!r} still has a [fill] name in data/modules.toml")
    for s in meta.get("safety", []):
        banner = lists.safety.get(s)
        if banner is None:
            bad("safety", f"safety key {s!r} is not in data/safety.toml")
        elif draft is False and banner.get("owner_reviewed") is not True:
            bad("safety", f"the {s!r} banner isn't reviewed by the owner yet (data/safety.toml), so this entry stays a draft")
    for c in meta.get("chips", []):
        if c in lists.canonical:
            continue
        if c in lists.alias_to:
            bad("chips", f"chip {c!r} is a marking: use {lists.alias_to[c]!r} here and keep the marking in [[parts]]")
            continue
        near = difflib.get_close_matches(c.upper(), sorted(lists.canonical | set(lists.alias_to)), n=1, cutoff=0.5)
        hint = f" (closest: {lists.alias_to.get(near[0], near[0])!r})" if near else ""
        bad("chips", f"chip {c!r} is not in data/chip_aliases.toml{hint}")
    for k in ("repairs", "related"):
        for ref in meta.get(k, []):
            key = ref.strip("/")
            if key not in content_pages:
                bad(k, f"{k}: {ref!r} is not an entry in content/")

    if draft is False and FILL in text:
        line = next(i + 1 for i, ln in enumerate(text.split("\n")) if FILL in ln)
        rep.add(rel, line, "a published entry (draft = false) still has a [fill marker")


# --- privacy -------------------------------------------------------------------------------

def find_patterns(root: pathlib.Path, explicit: pathlib.Path | None) -> pathlib.Path | None:
    if explicit:
        return explicit
    for p in (root / ".githooks" / "patterns.local",
              pathlib.Path(os.path.expanduser("~/.config/gatbox-family/patterns.local"))):
        if p.is_file():
            return p
    return None


def load_patterns(path: pathlib.Path, rep: Report) -> list[tuple[int, re.Pattern]]:
    out = []
    n = 0
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        n += 1
        try:
            out.append((n, re.compile(ln)))
        except re.error:
            rep.add("owner patterns", None, f"pattern #{n} is not a valid regex here: fix the patterns file")
    return out


def load_allow(root: pathlib.Path) -> list[re.Pattern]:
    conf = root / ".githooks" / "privacy.conf"
    out = []
    if conf.is_file():
        for ln in conf.read_text(encoding="utf-8").splitlines():
            if ln.startswith("allow=") and len(ln) > 6:
                out.append(re.compile(ln[6:]))
    return out


_HOST = re.compile(r"[A-Za-z0-9.-]")
_HOST_AFTER = re.compile(r"[A-Za-z0-9-]")


def cut_allowed(text: str, allow: list[re.Pattern]) -> str:
    """Text with each allow= match cut out where it stands as a whole hostname (the family check's
    rule, GATBOX docs/plans/2026-12-13-privacy-allow.md): nothing hostname-like before it, nothing
    after it but a full stop that ends the name. A match containing whitespace is never cut."""
    for rx in allow:
        out, pos = [], 0
        while pos <= len(text):
            m = rx.search(text, pos)
            if not m or m.end() == m.start():
                break
            s, e = m.start(), m.end()
            before = text[s - 1] if s > 0 else ""
            after = text[e] if e < len(text) else ""
            after2 = text[e + 1] if e + 1 < len(text) else ""
            ok = (not re.search(r"\s", m.group(0))
                  and not (before and _HOST.match(before))
                  and not (after and _HOST_AFTER.match(after))
                  and not (after == "." and after2 and re.match(r"[A-Za-z0-9]", after2)))
            if ok:
                out.append(text[pos:s] + " ")
            else:
                out.append(text[pos:s + 1])
                e = s + 1
            pos = e
        out.append(text[pos:])
        text = "".join(out)
    return text


def scan_privacy(root: pathlib.Path, files: list[pathlib.Path], patterns, allow, rep: Report,
                 label_root: pathlib.Path | None = None) -> None:
    base = label_root or root
    for f in files:
        try:
            rel = f.relative_to(base)
        except ValueError:
            rel = f
        name = cut_allowed(rel.as_posix(), allow)
        for n, rx in patterns:
            if rx.search(name):
                rep.add(rel, None, f"owner pattern #{n} in the file name")
        if f.suffix.lower() not in TEXT_EXT:
            continue
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").split("\n")
        except OSError:
            continue
        for i, ln in enumerate(lines, 1):
            cut = cut_allowed(ln, allow)
            for n, rx in patterns:
                if rx.search(cut):
                    rep.add(rel, i, f"owner pattern #{n}")


# --- files ---------------------------------------------------------------------------------

def _tiff_has_gps(tiff: bytes) -> bool:
    """True when a TIFF/EXIF block's first IFD points at a GPS IFD holding any entries."""
    if len(tiff) < 8:
        return False
    order = {b"II": "<", b"MM": ">"}.get(tiff[:2])
    if order is None:
        return False
    try:
        (ifd,) = struct.unpack(order + "I", tiff[4:8])
        (count,) = struct.unpack(order + "H", tiff[ifd:ifd + 2])
        for i in range(count):
            off = ifd + 2 + 12 * i
            tag, _typ, _n, value = struct.unpack(order + "HHII", tiff[off:off + 12])
            if tag == 0x8825:  # GPSInfo
                (gcount,) = struct.unpack(order + "H", tiff[value:value + 2])
                return gcount > 0
    except struct.error:
        return True  # a block we can't read is treated as carrying GPS: strip it
    return False


def has_gps_exif(path: pathlib.Path) -> bool:
    data = path.read_bytes()
    suffix = path.suffix.lower()
    if suffix in (".jpg", ".jpeg"):
        i = 2
        while i + 4 <= len(data) and data[i] == 0xFF:
            marker = data[i + 1]
            if marker in (0xD9, 0xDA):  # end of image, start of scan: no more metadata
                break
            (length,) = struct.unpack(">H", data[i + 2:i + 4])
            seg = data[i + 4:i + 2 + length]
            if marker == 0xE1 and seg.startswith(b"Exif\x00\x00") and _tiff_has_gps(seg[6:]):
                return True
            i += 2 + length
        return False
    if suffix == ".png":
        i = 8
        while i + 8 <= len(data):
            (length,) = struct.unpack(">I", data[i:i + 4])
            ctype = data[i + 4:i + 8]
            if ctype == b"eXIf" and _tiff_has_gps(data[i + 8:i + 8 + length]):
                return True
            i += 12 + length
        return False
    if suffix == ".webp":
        i = 12
        while i + 8 <= len(data):
            ctype = data[i:i + 4]
            (length,) = struct.unpack("<I", data[i + 4:i + 8])
            body = data[i + 8:i + 8 + length]
            if ctype == b"EXIF":
                if body.startswith(b"Exif\x00\x00"):
                    body = body[6:]
                if _tiff_has_gps(body):
                    return True
            i += 8 + length + (length & 1)
        return False
    if suffix in (".tif", ".tiff"):
        return _tiff_has_gps(data)
    return False


def check_file(root: pathlib.Path, f: pathlib.Path, rep: Report) -> None:
    rel = f.relative_to(root)
    suffix = f.suffix.lower()
    if suffix in REFUSED_EXT:
        rep.add(rel, None, f"refused: {REFUSED_EXT[suffix]}")
        return
    if CHIP_POSITION_EXT.search(f.name):
        rep.add(rel, None, "refused: named like a chip dump (.u12, .ic7)")
        return
    if f.stat().st_size > MAX_BYTES:
        rep.add(rel, None, f"over 5 MB ({f.stat().st_size} bytes): resize it or leave it out")
    if suffix in IMAGE_EXT and has_gps_exif(f):
        rep.add(rel, None, "the image carries GPS EXIF: strip it (exiftool -gps:all= FILE) before committing")


# --- the run -------------------------------------------------------------------------------

def walk(d: pathlib.Path) -> list[pathlib.Path]:
    return sorted(p for p in d.rglob("*") if p.is_file()) if d.is_dir() else []


def run(root: pathlib.Path, built: pathlib.Path | None, patterns_path: pathlib.Path | None,
        ci: bool) -> Report:
    rep = Report()
    lists = Lists(root, rep)
    content = root / "content"
    content_files = walk(content)
    pages = set()
    for f in content_files:
        if f.name == "index.md":
            pages.add(f.parent.relative_to(content).as_posix())
    for f in content_files:
        if f.suffix == ".md":
            check_entry(root, f, lists, rep, pages)
    static_files = [f for f in walk(root / "static")
                    if not f.relative_to(root / "static").parts[0] in ("fonts", "pagefind")]
    for f in content_files + static_files:
        if f.suffix != ".md":
            check_file(root, f, rep)

    pat_file = find_patterns(root, patterns_path)
    if ci and patterns_path is None:
        rep.note("owner patterns: skipped (CI: the patterns are local-only; the pre-push hook and the publish check them)")
    elif pat_file is None:
        rep.add("owner patterns", None, "MISSING: no patterns file (.githooks/patterns.local or "
                "~/.config/gatbox-family/patterns.local). Nothing is checked without it.")
    else:
        patterns = load_patterns(pat_file, rep)
        if not patterns:
            rep.add("owner patterns", None, "EMPTY: the patterns file has no patterns in it")
        allow = load_allow(root)
        scan = content_files + walk(root / "data") + static_files
        scan_privacy(root, scan, patterns, allow, rep)
        if built is not None:
            scan_privacy(built, walk(built), patterns, allow, rep, label_root=built.parent)
        rep.note(f"owner patterns: {len(patterns)} loaded, {len(allow)} allow= setting(s)")
    return rep


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="The content check.")
    ap.add_argument("--root", type=pathlib.Path, default=ROOT)
    ap.add_argument("--built", type=pathlib.Path, help="the built site, to scan its text too")
    ap.add_argument("--patterns", type=pathlib.Path, help="the owner's patterns file")
    ap.add_argument("--ci", action="store_true", help="no owner patterns here: skip them")
    args = ap.parse_args(argv)
    rep = run(args.root.resolve(), args.built.resolve() if args.built else None,
              args.patterns, args.ci)
    for n in rep.notes:
        print(f"  {n}")
    for f in rep.findings:
        print(f"  {f}")
    if rep.findings:
        print(f"content check: {len(rep.findings)} finding(s)")
        return 1
    print("content check: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
