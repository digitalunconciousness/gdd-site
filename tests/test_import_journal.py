"""tools/import_journal.py on a synthetic journal (Widget Wars, example.com): headings, tags, drafts,
same-day folders, the privacy edits, duplicates, angle brackets, and refusing to write."""
from __future__ import annotations

import contextlib
import io
import pathlib
import shutil
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import import_journal as ij  # noqa: E402

BACKLOG = """\
# A synthetic backlog

Notes before the journal are not entries.

## 2026-01-01: not an entry, above the marker

# Journal

## 2026-03-01: Widget Wars bench test
- Pat Customerson's catch: the rail log showed a sag on the meter. The UT61E agreed.
- Placeholder path: /srv/<machine>/x and `code <kept>`.

## 2026-03-01: Widget cabinet second look [cabcrawl]
*Reconstructed 2026-12-13 from the synthetic repository's history.*
- Coin door work.

## 2026-03-02 (later) — The probe case *(reconstructed)* [GATBOX, cabcrawl]
- A probe on the bench, and another probe.

## 2026-03-03: A side job for example.com [side job]
- Not for the log.

## 2026-03-04: The hotspot at 192.0.2.1 [ShiftLedger]
- Pat Customerson. said so.
"""

GATBOX_FILE = """\
## 2026-03-01 — Widget Wars bench test
- Pat Customerson's catch: the rail log showed a sag on the meter. The UT61E agreed.

## 2026-03-05: Only in GATBOX
- A staged entry the backlog lacks.
"""


class Importer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = pathlib.Path(self.tmp.name)
        self.root = t / "site"
        (self.root / "content" / "log").mkdir(parents=True)
        shutil.copytree(ROOT / "data", self.root / "data")
        (self.root / ".githooks").mkdir()
        (self.root / ".githooks" / "privacy.conf").write_text("")
        self.backlog = t / "backlog.txt"
        self.backlog.write_text(BACKLOG)
        self.jdir = t / "journal"
        self.jdir.mkdir()
        (self.jdir / "journal-entry-2026-03-01.md").write_text(GATBOX_FILE)
        self.edits = t / "edits.tsv"
        self.edits.write_text("# synthetic\nPat Customerson\tthe owner\n\\b192\\.0\\.2\\.1\\b\tits hotspot address\n")
        self.patterns = t / "patterns"
        self.patterns.write_text("Customerson\n192\\.0\\.2\\.1\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_import(self, *extra) -> tuple[int, str]:
        args = ["--backlog", str(self.backlog), "--journal-dir", str(self.jdir), "--root", str(self.root),
                "--edits", str(self.edits), "--patterns", str(self.patterns), *extra]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ij.main(args)
        return rc, buf.getvalue()

    def entry(self, folder: str) -> str:
        return (self.root / "content" / "log" / folder / "index.md").read_text()

    def test_headings_both_separators_and_a_word_between(self):
        es = ij.split_entries(BACKLOG, "b")
        self.assertEqual([e.date for e in es], ["2026-03-01", "2026-03-01", "2026-03-02", "2026-03-03", "2026-03-04"])
        self.assertEqual(es[2].title, "The probe case")
        self.assertEqual(es[2].tags, ["GATBOX", "cabcrawl"])

    def test_nothing_above_the_journal_marker(self):
        self.assertNotIn("not an entry", " ".join(e.title for e in ij.split_entries(BACKLOG, "b")))

    def test_reconstructed_by_first_line_or_title(self):
        es = ij.split_entries(BACKLOG, "b")
        self.assertEqual([e.reconstructed for e in es], [False, True, True, False, False])

    def test_dry_run_writes_nothing(self):
        rc, out = self.run_import()
        self.assertEqual(rc, 0)
        self.assertIn("dry run", out)
        self.assertEqual(list((self.root / "content" / "log").iterdir()), [])

    def test_write(self):
        rc, out = self.run_import("--write")
        self.assertEqual(rc, 0, out)
        folders = sorted(p.name for p in (self.root / "content" / "log").iterdir())
        self.assertEqual(folders, ["2026-03-01-widget-cabinet-second-look-2", "2026-03-01-widget-wars-bench-test",
                                   "2026-03-02-the-probe-case", "2026-03-04-the-hotspot-at-its-hotspot-address",
                                   "2026-03-05-only-in-gatbox"])
        first = self.entry("2026-03-01-widget-wars-bench-test")
        self.assertIn('projects = ["gatbox"]', first)
        self.assertIn("rail", first.split("+++")[1])
        self.assertIn("reconstructed = false", first)
        self.assertNotIn("draft", first.split("+++")[1])
        second = self.entry("2026-03-01-widget-cabinet-second-look-2")
        self.assertIn('projects = ["cabcrawl"]', second)
        self.assertIn("draft = true", second)
        third = self.entry("2026-03-02-the-probe-case")
        self.assertIn('projects = ["gatbox", "cabcrawl"]', third)

    def test_all_drafts_makes_every_entry_a_draft(self):
        rc, out = self.run_import("--write", "--all-drafts")
        self.assertEqual(rc, 0, out)
        first = self.entry("2026-03-01-widget-wars-bench-test")
        self.assertIn("reconstructed = false", first)
        self.assertIn("draft = true", first.split("+++")[1])
        self.assertIn("5 drafts", out)

    def test_the_raf_tag_maps_to_its_project(self):
        e = ij.split_entries("# Journal\n## 2026-03-06: A gun fix [RAF, GATBOX]\n- x\n", "b")[0]
        ij.map_projects(e, {})
        self.assertEqual(e.projects, ["raf", "gatbox"])

    def test_the_privacy_edits_and_capitals(self):
        self.run_import("--write")
        first = self.entry("2026-03-01-widget-wars-bench-test")
        self.assertIn("- The owner's catch", first)
        self.assertNotIn("Customerson", first)
        last = self.entry("2026-03-04-the-hotspot-at-its-hotspot-address")
        self.assertIn('title = "The hotspot at its hotspot address"', last)
        self.assertIn("- The owner. said so.", last)

    def test_a_tag_left_out_by_decision(self):
        rc, out = self.run_import()
        self.assertIn("[side job]", out)
        self.assertNotIn("example.com", " ".join(p.name for p in (self.root / "content" / "log").iterdir()))

    def test_a_gatbox_entry_the_backlog_has_is_a_duplicate(self):
        rc, out = self.run_import()
        self.assertIn("1 entries added, 1 likely duplicates skipped", out)

    def test_angle_brackets_outside_code_are_escaped(self):
        self.run_import("--write")
        first = self.entry("2026-03-01-widget-wars-bench-test")
        self.assertIn("/srv/&lt;machine>/x", first)
        self.assertIn("`code <kept>`", first)

    def test_a_module_without_a_name_is_held(self):
        mods = self.root / "data" / "modules.toml"
        mods.write_text(mods.read_text().replace('name = "Probe: leave-behind rail loggers"', 'name = "[fill] probe"'))
        rc, out = self.run_import("--write")
        self.assertIn("held: 2026-03-02-the-probe-case: probe", out)
        self.assertIn("modules = []", self.entry("2026-03-02-the-probe-case"))

    def test_a_remaining_privacy_match_blocks_the_write(self):
        self.edits.write_text("# no edits\n")
        rc, out = self.run_import("--write")
        self.assertEqual(rc, 1)
        self.assertIn("owner pattern #1", out)
        self.assertNotIn("Customerson", out)
        self.assertEqual(list((self.root / "content" / "log").iterdir()), [])

    def test_an_existing_folder_is_never_overwritten(self):
        d = self.root / "content" / "log" / "2026-03-02-the-probe-case"
        d.mkdir()
        (d / "index.md").write_text("mine")
        rc, out = self.run_import("--write")
        self.assertEqual(rc, 1)
        self.assertEqual((d / "index.md").read_text(), "mine")

    def test_the_imported_entries_pass_the_content_check(self):
        self.run_import("--write")
        import check_content as cc
        rep = cc.run(self.root, None, self.patterns, False)
        self.assertEqual(rep.findings, [])


if __name__ == "__main__":
    unittest.main()
