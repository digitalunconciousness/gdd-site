#!/usr/bin/env python3
"""Import the GATBOX journal backlog into content/log/, once (S2 of docs/plans/2026-12-13-gdd-site.md).

    python3 tools/import_journal.py --backlog FILE [--journal-dir DIR] --root OUT
        [--edits FILE] [--patterns FILE] [--all-drafts] [--write]

- The backlog is one file of `## YYYY-MM-DD: title [tags]` entries after a `# Journal` heading. GATBOX's
  `docs/journal/journal-entry-*.md` (with `--journal-dir`) adds the entries whose dates the backlog lacks;
  an entry there whose date the backlog has is reported as a likely duplicate and not written.
- Each entry becomes `content/log/<date>-<slug>/index.md` (same day: `-2`, `-3`), its body copied as
  written. Front matter: title (tags and "(reconstructed)" taken off), date, projects (from the tag map),
  modules (proposed from keywords), repairs = [], imported = true, reconstructed, and draft = true for a
  reconstructed entry (the backlog asks for them to be checked before publishing).
- `--edits FILE`: `regex<TAB>replacement` lines, applied to titles and bodies, kept outside the repository
  (they name what they replace). A replacement that starts a sentence is capitalised.
- `--patterns FILE`: the owner's patterns. With them, nothing is written while any line still matches; the
  report names the entry and the pattern's number only.
- `--all-drafts`: every entry is a draft, reconstructed or not (a project journal pasted for review).
- Without `--write` it is a dry run: it prints the report and writes nothing.

Standard library only. The sources stay outside the repository (privacy.conf forbids `import/`).
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import pathlib
import re
import sys
import unicodedata

HEADING = re.compile(r"^## (\d{4}-\d{2}-\d{2})(?: \([^)]*\))?(?::| —) (.*?)\s*$", re.M)
TAG = re.compile(r"\s*\[([^\]]+)\]\s*$")
RECON_TITLE = re.compile(r"\s*\*?\(reconstructed\)\*?", re.I)

# Backlog tags to project keys (decided by the owner, 2026-12-14). A tag mapped to None is left out
# of the log; `side job` becomes a repair draft in S3 instead.
TAG_PROJECTS: dict[str, list[str] | None] = {
    "": ["gatbox"], "gatbox": ["gatbox"], "catbox": ["gatbox"], "ender 3": ["gatbox"],
    "gdd site": ["gatbox"], "ask-hub": ["gatbox"], "simulator": ["simulator"],
    "cabcrawl": ["cabcrawl"], "arcadetech tracker": ["tracker"], "shiftledger": ["shiftledger"],
    "tapehouse": ["tapehouse"], "segasonic": ["segasonic"], "multicade": ["multicade"],
    "raf": ["raf"],
    "side job": None,
}
TAG_MODULES = {"ask-hub": ["ask"]}

# Module keywords, matched case-insensitively on the title and body. A module is proposed when its
# keywords hit the title, or the body at least twice, and only for a project the entry lists.
MODULE_WORDS: dict[str, list[str]] = {
    "rail": [r"rail log", r"raillog", r"UT61E", r"\bD02\b", r"PL-2303", r"rail report", r"\bmeter\b"],
    "t48": [r"\bT48\b", r"EPROM", r"minipro", r"\bburn", r"\bdump"],
    "dash": [r"dashboard", r"\b7[\"″]", r"kiosk", r"touch screen", r"on.screen keyboard"],
    "manuals": [r"\bmanuals?\b", r"\bLIBRARY\b"],
    "scanner": [r"scanner", r"EY-H2", r"barcode", r"\bQR\b"],
    "logic": [r"logic analy[sz]er", r"\bLOGIC\b", r"sigrok", r"gatbox-logic", r"fx2lafw"],
    "disk": [r"disk imag", r"\bCF card", r"\bIDE\b", r"\bdock\b", r"image store", r"\bRESTORE\b", r"\bCHD\b"],
    "hub": [r"\bhub\b", r"gatbox-sync", r"\bcontract\b", r"integration"],
    "enclosure": [r"enclosure", r"\bMule\b", r"Monolith", r"\bhull\b", r"\.scad\b", r"\bhinge", r"\blid\b"],
    "scope": [r"\bscope\b", r"Scopy"],
    "bus-driver": [r"bus driver"],
    "lights": [r"\bLEDs?\b"],
    "probe": [r"\bprobe\b"],
    "power": [r"\bbuck\b", r"RTC", r"power supply", r"\bPSU\b"],
    "ask": [r"\bASK\b"],
    "supergun": [r"supergun"],
}


@dataclasses.dataclass
class Entry:
    date: str
    title: str
    tags: list[str]
    body: str
    source: str
    projects: list[str] = dataclasses.field(default_factory=list)
    modules: list[str] = dataclasses.field(default_factory=list)
    reconstructed: bool = False
    draft: bool = False
    folder: str = ""
    left_out: str = ""
    held: list[str] = dataclasses.field(default_factory=list)


def split_entries(text: str, source: str, start_marker: str | None = "\n# Journal\n") -> list[Entry]:
    if start_marker and start_marker in text:
        text = text[text.index(start_marker):]
    heads = list(HEADING.finditer(text))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        title = m.group(2)
        tags: list[str] = []
        tm = TAG.search(title)
        if tm:
            tags = [t.strip() for t in tm.group(1).split(",")]
            title = title[:tm.start()]
        recon = bool(RECON_TITLE.search(title))
        title = re.sub(r"\s{2,}", " ", RECON_TITLE.sub("", title)).strip()
        body = text[m.end():end].strip("\n").rstrip() + "\n"
        first = next((ln for ln in body.splitlines() if ln.strip()), "")
        recon = recon or bool(re.match(r"^[*_]Reconstructed\b", first.strip()))
        out.append(Entry(m.group(1), title, tags, body, source, reconstructed=recon))
    return out


def map_projects(e: Entry, modules: dict) -> None:
    keys: list[str] = []
    for t in (e.tags or [""]):
        mapped = TAG_PROJECTS.get(t.lower())
        if mapped is None and t.lower() in TAG_PROJECTS:
            e.left_out = f"tag [{t}]: left out of the log by the owner's decision"
            return
        if mapped is None:
            e.left_out = f"tag [{t}] has no project"
            return
        keys += [k for k in mapped if k not in keys]
        for mod in TAG_MODULES.get(t.lower(), []):
            if mod not in e.modules:
                e.modules.append(mod)
    e.projects = keys
    for key, words in MODULE_WORDS.items():
        if key in e.modules or modules.get(key, {}).get("project") not in keys:
            continue
        rx = re.compile("|".join(words), re.I)
        if rx.search(e.title) or len(rx.findall(e.body)) >= 2:
            if "[fill" in str(modules.get(key, {}).get("name", "")):
                e.held.append(key)  # its name is the owner's to write; tagged once it has one
            else:
                e.modules.append(key)


def same_entry(e: Entry, others: list[Entry]) -> Entry | None:
    """The backlog entry this one repeats: the same date, and a close title or a close start of
    the text. The backlog copied GATBOX's saved entries as written, only re-headed."""
    import difflib
    def norm(s: str) -> str:
        return re.sub(r"\W+", " ", s.lower()).strip()
    for o in others:
        if o.date != e.date:
            continue
        t = difflib.SequenceMatcher(None, norm(e.title), norm(o.title)).ratio()
        b = difflib.SequenceMatcher(None, norm(e.body)[:800], norm(o.body)[:800]).ratio()
        if t >= 0.6 or b >= 0.6:
            return o
    return None


def slugify(title: str, limit: int = 60) -> str:
    s = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if len(s) > limit:
        s = s[:limit].rsplit("-", 1)[0]
    return s or "entry"


def assign_folders(entries: list[Entry]) -> None:
    seen: dict[str, int] = {}
    for e in entries:
        n = seen.get(e.date, 0) + 1
        seen[e.date] = n
        e.folder = f"{e.date}-{slugify(e.title)}" + (f"-{n}" if n > 1 else "")


def load_edits(path: pathlib.Path | None) -> list[tuple[re.Pattern, str]]:
    if not path:
        return []
    out = []
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        rx, _, rep = ln.partition("\t")
        out.append((re.compile(rx), rep))
    return out


def apply_edits(text: str, edits: list[tuple[re.Pattern, str]]) -> tuple[str, int]:
    count = 0

    def sub(rep: str):
        def f(m: re.Match) -> str:
            nonlocal count
            count += 1
            before = m.string[:m.start()]
            line_before = before.rsplit("\n", 1)[-1]
            bare = re.sub(r"[\s*_#>\-]+", "", line_before)
            sentence_start = bare == "" or re.search(r"[.!?:]\s*[*_]*\s*$", before) is not None
            return rep[:1].upper() + rep[1:] if sentence_start and rep[:1].islower() else rep
        return f

    for rx, rep in edits:
        text = rx.sub(sub(rep), text)
    return text, count


def escape_tags(body: str) -> tuple[str, int]:
    """`<word>` outside code is read as raw HTML, which Hugo drops (and --panicOnWarning refuses).
    Written as &lt;word> it shows exactly as typed. Code spans and fences are left alone."""
    out, fence, n = [], False, 0
    for line in body.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
        elif not fence:
            parts = re.split(r"(`[^`]*`)", line)
            for i in range(0, len(parts), 2):
                parts[i], k = re.subn(r"<(?=[A-Za-z/!])", "&lt;", parts[i])
                n += k
            line = "".join(parts)
        out.append(line)
    return "\n".join(out), n


def toml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)


def render(e: Entry) -> str:
    fm = [
        "+++",
        f"title = {toml_str(e.title)}",
        f"date = {e.date}",
        f"projects = {json.dumps(e.projects)}",
        f"modules = {json.dumps(e.modules)}",
        "repairs = []",
        "imported = true",
        f"reconstructed = {'true' if e.reconstructed else 'false'}",
    ]
    if e.reconstructed or e.draft:
        fm.append("draft = true")
    fm.append("+++")
    return "\n".join(fm) + "\n" + e.body


def load_patterns(path: pathlib.Path | None) -> list[tuple[int, re.Pattern]]:
    if not path:
        return []
    out, n = [], 0
    for ln in path.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        n += 1
        out.append((n, re.compile(ln)))
    return out


def run(args) -> int:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import check_content as cc  # the same allow= rule as the content check
    import tomllib

    root = args.root.resolve()
    modules = tomllib.loads((root / "data" / "modules.toml").read_text(encoding="utf-8"))
    entries = split_entries(args.backlog.read_text(encoding="utf-8"), "backlog")
    report: list[str] = [f"backlog: {len(entries)} entries"]
    dupes: list[str] = []
    if args.journal_dir:
        backlog = list(entries)
        extra = 0
        for f in sorted(args.journal_dir.glob("journal-entry-*.md")):
            for e in split_entries(f.read_text(encoding="utf-8"), f.name, start_marker=None):
                twin = same_entry(e, backlog)
                if twin:
                    dupes.append(f"{f.name} {e.date} = backlog {twin.date} {twin.title[:50]!r} (not written)")
                else:
                    entries.append(e)
                    extra += 1
        report.append(f"GATBOX docs/journal: {extra} entries added, {len(dupes)} likely duplicates skipped")
    entries.sort(key=lambda e: e.date)
    edits = load_edits(args.edits)
    edited = escaped = 0
    for e in entries:
        e.title, n1 = apply_edits(e.title, edits)
        e.body, n2 = apply_edits(e.body, edits)
        e.body, n3 = escape_tags(e.body)
        edited += n1 + n2
        escaped += n3
        map_projects(e, modules)
        e.draft = getattr(args, "all_drafts", False)
    kept = [e for e in entries if not e.left_out]
    assign_folders(kept)
    report.append(f"edits applied: {edited}; angle brackets written as &lt; so they show: {escaped}")
    report.append(f"written: {len(kept)} ({sum(e.reconstructed for e in kept)} reconstructed, "
                  f"{sum(e.reconstructed or e.draft for e in kept)} drafts); left out: "
                  + "; ".join(f"{e.date} {e.left_out}" for e in entries if e.left_out))

    patterns = load_patterns(args.patterns)
    allow = cc.load_allow(root)
    flagged = []
    for e in kept:
        for i, line in enumerate(render(e).split("\n"), 1):
            cut = cc.cut_allowed(line, allow)
            for num, rx in patterns:
                if rx.search(cut):
                    flagged.append(f"{e.folder}:{i}: owner pattern #{num}")
    report.append(f"privacy: {len(patterns)} patterns, {len(flagged)} flagged lines")
    held = [f"{e.folder}: {', '.join(e.held)}" for e in kept if e.held]
    report.append(f"module tags held until the module has a name: {len(held)}")
    report += [f"  held: {h}" for h in held]

    print("\n".join(report))
    for d in dupes:
        print(f"  duplicate: {d}")
    for f in flagged:
        print(f"  {f}")
    if args.table:
        print("\nfolder | projects | modules | reconstructed")
        for e in kept:
            print(f"{e.folder} | {','.join(e.projects)} | {','.join(e.modules) or '-'} | {'yes' if e.reconstructed else ''}")
    if flagged:
        print("import: NOT written: privacy findings above")
        return 1
    if args.write:
        log = root / "content" / "log"
        for e in kept:
            d = log / e.folder
            if d.exists():
                print(f"import: {d} exists; not overwritten")
                return 1
        for e in kept:
            d = log / e.folder
            d.mkdir(parents=True)
            (d / "index.md").write_text(render(e), encoding="utf-8")
        print(f"import: wrote {len(kept)} entries under {log}")
    else:
        print("import: dry run, nothing written")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Import the journal backlog into content/log/.")
    ap.add_argument("--backlog", type=pathlib.Path, required=True)
    ap.add_argument("--journal-dir", type=pathlib.Path)
    ap.add_argument("--root", type=pathlib.Path, required=True, help="the checkout to write into")
    ap.add_argument("--edits", type=pathlib.Path)
    ap.add_argument("--patterns", type=pathlib.Path)
    ap.add_argument("--table", action="store_true", help="print the project and module table")
    ap.add_argument("--all-drafts", action="store_true", help="write every entry as a draft")
    ap.add_argument("--write", action="store_true")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    sys.exit(main())
