"""tools/check_content.py: every pass and fail case in the plan's "Checks", on synthetic entries."""
from __future__ import annotations

import io
import contextlib
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import check_content as cc  # noqa: E402
from helpers import GOOD_LOG, GOOD_REPAIR, Site, jpeg, png, tiff_with_gps  # noqa: E402

REPAIR = "content/repairs/widget-wars-no-sound/index.md"
LOG = "content/log/2026-12-01-widget-bench/index.md"


class Base(unittest.TestCase):
    def setUp(self) -> None:
        self.site = Site()
        self.site.write(REPAIR, GOOD_REPAIR)
        self.site.write(LOG, GOOD_LOG)

    def tearDown(self) -> None:
        self.site.close()

    def run_check(self, built: pathlib.Path | None = None, ci: bool = False,
                  patterns: pathlib.Path | None | bool = True) -> cc.Report:
        pat = self.site.patterns if patterns is True else (patterns or None)
        if patterns is False:
            # No --patterns and none found: point the lookup at an empty home.
            import os
            old = os.environ.get("HOME")
            os.environ["HOME"] = str(self.site.root / "nohome")
            try:
                return cc.run(self.site.root, built, None, ci)
            finally:
                if old is not None:
                    os.environ["HOME"] = old
        return cc.run(self.site.root, built, pat, ci)

    def assertClean(self, rep: cc.Report) -> None:
        self.assertEqual(rep.findings, [])

    def assertFinding(self, rep: cc.Report, *needles: str) -> str:
        for f in rep.findings:
            if all(n in f for n in needles):
                return f
        self.fail(f"no finding with {needles!r} in {rep.findings!r}")

    def repair(self, old: str, new: str) -> None:
        p = self.site.root / REPAIR
        t = p.read_text()
        self.assertIn(old, t)
        p.write_text(t.replace(old, new, 1))

    def log(self, old: str, new: str) -> None:
        p = self.site.root / LOG
        t = p.read_text()
        self.assertIn(old, t)
        p.write_text(t.replace(old, new, 1))


class TheRepoItself(unittest.TestCase):
    def test_the_checkout_passes_in_ci_mode(self):
        rep = cc.run(cc.ROOT, None, None, True)
        self.assertEqual(rep.findings, [])
        self.assertTrue(any("skipped" in n for n in rep.notes))

    def test_the_fixture_entries_pass(self):
        site = Site()
        try:
            import shutil
            shutil.copytree(cc.ROOT / "tests" / "fixtures" / "site" / "content", site.root / "content",
                            dirs_exist_ok=True)
            self.assertEqual(cc.run(site.root, None, site.patterns, False).findings, [])
        finally:
            site.close()


class Fields(Base):
    def test_good_entries_pass(self):
        self.assertClean(self.run_check())

    def test_a_repair_needs_its_fields(self):
        self.repair('symptom = "No sound."\n', "")
        self.assertFinding(self.run_check(), REPAIR, "needs symptom")

    def test_a_full_repair_needs_cause_fix_and_tip(self):
        self.repair('fix = "Reflowed it."\n', "")
        self.assertFinding(self.run_check(), "full repair entry needs fix")

    def test_a_note_repair_may_skip_them(self):
        self.repair('depth = "full"', 'depth = "note"')
        self.repair('fix = "Reflowed it."\n', "")
        self.assertClean(self.run_check())

    def test_a_date_must_be_a_real_date(self):
        self.repair("date = 2026-11-20", 'date = "last Tuesday"')
        self.assertFinding(self.run_check(), "real TOML date")

    def test_an_impossible_date_is_not_toml(self):
        self.repair("date = 2026-11-20", "date = 2026-13-40")
        self.assertFinding(self.run_check(), "not valid TOML")

    def test_lastmod_before_date(self):
        self.repair("lastmod = 2026-11-22", "lastmod = 2026-11-01")
        self.assertFinding(self.run_check(), "lastmod is before date")

    def test_status_from_the_fixed_list(self):
        self.repair('status = "fixed"', 'status = "sorted"')
        self.assertFinding(self.run_check(), "status must be one of")

    def test_depth_from_the_fixed_list(self):
        self.repair('depth = "full"', 'depth = "deep"')
        self.assertFinding(self.run_check(), "depth must be one of")

    def test_a_repair_needs_games_or_equipment(self):
        self.repair('games = ["Widget Wars"]\n', "")
        self.assertFinding(self.run_check(), "needs games or equipment")

    def test_equipment_instead_of_games_passes(self):
        self.repair('games = ["Widget Wars"]', 'equipment = ["Example Token Counter"]')
        self.assertClean(self.run_check())

    def test_a_list_field_must_be_a_list(self):
        self.repair('games = ["Widget Wars"]', 'games = "Widget Wars"')
        self.assertFinding(self.run_check(), "games must be a list of strings")

    def test_a_safety_key_from_the_list(self):
        self.repair("safety = []", 'safety = ["lava"]')
        self.assertFinding(self.run_check(), "safety key 'lava'")


class Drafts(Base):
    def test_owner_ok_false_needs_draft(self):
        self.repair("owner_ok = true", "owner_ok = false")
        self.assertFinding(self.run_check(), "draft must stay true")

    def test_owner_ok_false_as_a_draft_passes(self):
        self.repair("owner_ok = true", "owner_ok = false")
        self.repair("draft = false", "draft = true")
        self.assertClean(self.run_check())

    def test_a_missing_owner_ok_counts_as_no(self):
        self.repair("owner_ok = true\n", "")
        self.assertFinding(self.run_check(), "draft must stay true")

    def test_a_fill_marker_in_a_published_entry(self):
        self.repair('fix = "Reflowed it."', 'fix = "[fill: what was done]"')
        self.assertFinding(self.run_check(), "[fill marker")

    def test_a_fill_marker_in_a_toml_comment_counts(self):
        self.repair('year = 1990', 'year = 1990  # [fill: check the year]')
        self.assertFinding(self.run_check(), "[fill marker")

    def test_a_fill_marker_in_a_draft_passes(self):
        self.repair('fix = "Reflowed it."', 'fix = "[fill: what was done]"')
        self.repair("draft = false", "draft = true")
        self.assertClean(self.run_check())

    def set_crt_review(self, value: str) -> None:
        f = self.site.root / "data" / "safety.toml"
        t = f.read_text()
        crt = t.index("[crt-hv]")
        start = t.index("owner_reviewed = ", crt)
        end = t.index("\n", start)
        f.write_text(t[:start] + f"owner_reviewed = {value}" + t[end:])

    def test_an_unreviewed_banner_keeps_an_entry_a_draft(self):
        self.repair("safety = []", 'safety = ["crt-hv"]')
        self.set_crt_review("false")
        self.assertFinding(self.run_check(), "isn't reviewed by the owner")
        self.repair("draft = false", "draft = true")
        self.assertClean(self.run_check())

    def test_a_reviewed_banner_may_be_published(self):
        self.repair("safety = []", 'safety = ["crt-hv"]')
        self.set_crt_review("true")
        self.assertClean(self.run_check())


class ProjectsAndModules(Base):
    def test_a_log_entry_needs_a_project(self):
        self.log('projects = ["gatbox"]\n', "")
        self.assertFinding(self.run_check(), LOG, "needs projects")

    def test_an_unknown_project(self):
        self.log('projects = ["gatbox"]', 'projects = ["gatbox", "rocket"]')
        self.assertFinding(self.run_check(), "project 'rocket'")

    def test_an_unknown_module(self):
        self.log('modules = ["rail"]', 'modules = ["teleporter"]')
        self.assertFinding(self.run_check(), "module 'teleporter'")

    def test_a_module_of_a_project_the_entry_does_not_list(self):
        self.log('modules = ["rail"]', 'modules = ["sim-crt"]')
        self.assertFinding(self.run_check(), "belongs to project 'simulator'")

    def test_listing_both_projects_fixes_it(self):
        self.log('modules = ["rail"]', 'modules = ["sim-crt"]')
        self.log('projects = ["gatbox"]', 'projects = ["gatbox", "simulator"]')
        self.assertClean(self.run_check())

    def test_a_module_whose_name_is_still_fill(self):
        with open(self.site.root / "data" / "modules.toml", "a") as f:
            f.write('\n[widget-lamp]\nname = "[fill] widget lamp"\nproject = "gatbox"\nstatus = "planned"\n')
        self.log('modules = ["rail"]', 'modules = ["widget-lamp"]')
        self.assertFinding(self.run_check(), "[fill] name")

    def test_a_log_folder_starts_with_its_date(self):
        self.log("date = 2026-12-01", "date = 2026-12-02")
        self.assertFinding(self.run_check(), "folder starts with its date")

    def test_a_repairs_link_must_exist(self):
        self.log('repairs = ["repairs/widget-wars-no-sound"]', 'repairs = ["repairs/gone"]')
        self.assertFinding(self.run_check(), "'repairs/gone' is not an entry")


class Chips(Base):
    def test_a_marking_points_at_its_canonical_name(self):
        self.repair('chips = ["ADC0844"]', 'chips = ["ADC0844CCN"]')
        f = self.assertFinding(self.run_check(), "is a marking")
        self.assertIn("'ADC0844'", f)

    def test_an_unknown_chip_gets_the_closest_match(self):
        self.repair('chips = ["ADC0844"]', 'chips = ["ADC0845"]')
        f = self.assertFinding(self.run_check(), "not in data/chip_aliases.toml")
        self.assertIn("closest: 'ADC0844'", f)

    def test_a_canonical_name_passes(self):
        self.repair('chips = ["ADC0844"]', 'chips = ["ADC0844", "74HCT244"]')
        self.assertClean(self.run_check())


class Files(Base):
    BUNDLE = "content/repairs/widget-wars-no-sound/"

    def test_refused_extensions(self):
        for name, why in (("manual.pdf", "a PDF"), ("u12.bin", "ROM image"), ("prog.hex", "ROM image"),
                          ("set.zip", "archive"), ("drive.img", "disk image"), ("cf.chd", "disk image"),
                          ("photo.heic", "HEIC")):
            with self.subTest(name=name):
                p = self.site.write(self.BUNDLE + name, b"x")
                self.assertFinding(self.run_check(), name, why)
                p.unlink()

    def test_a_chip_position_dump_name(self):
        self.site.write(self.BUNDLE + "program.u12", b"x")
        self.assertFinding(self.run_check(), "program.u12", "chip dump")

    def test_a_file_over_5_mb(self):
        self.site.write(self.BUNDLE + "rail.csv", b"0" * (5 * 1024 * 1024 + 1))
        self.assertFinding(self.run_check(), "rail.csv", "over 5 MB")

    def test_a_jpeg_with_gps(self):
        self.site.write(self.BUNDLE + "board.jpg", jpeg(tiff_with_gps(2)))
        self.assertFinding(self.run_check(), "board.jpg", "GPS EXIF")

    def test_a_jpeg_with_an_empty_gps_block_passes(self):
        self.site.write(self.BUNDLE + "board.jpg", jpeg(tiff_with_gps(0)))
        self.assertClean(self.run_check())

    def test_a_jpeg_without_exif_passes(self):
        self.site.write(self.BUNDLE + "board.jpg", jpeg(None))
        self.assertClean(self.run_check())

    def test_a_png_with_gps(self):
        self.site.write(self.BUNDLE + "plot.png", png(tiff_with_gps(1)))
        self.assertFinding(self.run_check(), "plot.png", "GPS EXIF")

    def test_a_plain_png_passes(self):
        self.site.write(self.BUNDLE + "plot.png", png(None))
        self.assertClean(self.run_check())

    def test_a_record_file_passes(self):
        self.site.write(self.BUNDLE + "rail_20261120_010203.csv", "iso_time,epoch,value,unit\n")
        self.assertClean(self.run_check())


class Privacy(Base):
    def test_a_synthetic_customer_is_found_by_place_only(self):
        self.repair("Body.", "Pat Customerson brought the board in.")
        rep = self.run_check()
        f = self.assertFinding(rep, REPAIR, "owner pattern #1")
        joined = "\n".join(rep.findings + rep.notes)
        self.assertNotIn("Customerson", joined)
        line = (self.site.root / REPAIR).read_text().split("\n").index("Pat Customerson brought the board in.") + 1
        self.assertIn(f":{line}:", f)

    def test_data_files_are_scanned(self):
        self.site.edit_data("projects.toml", 'name = "GATBOX"', 'name = "GATBOX for Pat Customerson"')
        self.assertFinding(self.run_check(), "data/projects.toml", "owner pattern #1")

    def test_a_file_name_is_scanned(self):
        self.site.write("content/repairs/widget-wars-no-sound/pat-customerson.txt", "x")
        self.site.write("content/repairs/widget-wars-no-sound/Pat Customerson.txt", "x")
        self.assertFinding(self.run_check(), "in the file name")

    def test_the_built_site_is_scanned(self):
        built = self.site.root / "public"
        (built / "log").mkdir(parents=True)
        (built / "log" / "index.html").write_text("<p>ok</p>\n<p>Pat Customerson</p>\n")
        self.assertFinding(self.run_check(built=built), "public/log/index.html:2", "owner pattern #1")

    def test_no_patterns_file_fails(self):
        self.assertFinding(self.run_check(patterns=False), "MISSING")

    def test_ci_mode_skips_and_says_so(self):
        self.repair("Body.", "Pat Customerson brought the board in.")
        rep = self.run_check(ci=True, patterns=None)
        self.assertClean(rep)
        self.assertTrue(any("skipped" in n for n in rep.notes))

    def test_the_allowed_hostname_passes_and_its_neighbours_do_not(self):
        # privacy.conf here allows only the site's own name; with a synthetic pattern for a
        # synthetic domain the same rules are checked through cut_allowed() directly.
        allow = [cc.re.compile(r"wars\.widgetcorp\.test")]
        pat = cc.re.compile(r"widgetcorp\.test")
        passes = ["see wars.widgetcorp.test", "https://wars.widgetcorp.test/log/",
                  "at wars.widgetcorp.test.", "(wars.widgetcorp.test)"]
        refused = ["files.widgetcorp.test", "xwars.widgetcorp.test", "wars.widgetcorp.test.example",
                   "wars.widgetcorp.test and files.widgetcorp.test", "a-wars.widgetcorp.test"]
        for t in passes:
            with self.subTest(t=t):
                self.assertIsNone(pat.search(cc.cut_allowed(t, allow)))
        for t in refused:
            with self.subTest(t=t):
                self.assertIsNotNone(pat.search(cc.cut_allowed(t, allow)))

    def test_a_too_wide_allow_never_clears_a_line(self):
        allow = [cc.re.compile(r".*")]
        pat = cc.re.compile(r"widgetcorp\.test")
        self.assertIsNotNone(pat.search(cc.cut_allowed("wars.widgetcorp.test files.widgetcorp.test", allow)))

    def test_without_an_allow_line_the_name_is_caught(self):
        pat = cc.re.compile(r"widgetcorp\.test")
        self.assertIsNotNone(pat.search(cc.cut_allowed("wars.widgetcorp.test", [])))

    def test_the_allow_line_is_read_from_privacy_conf(self):
        conf = self.site.root / ".githooks" / "privacy.conf"
        conf.write_text("allow=wars\\.widgetcorp\\.test\n")
        self.repair("Body.", "Published at https://wars.widgetcorp.test/ only.")
        self.assertClean(self.run_check())
        self.repair("Published at", "Published at files.widgetcorp.test and")
        self.assertFinding(self.run_check(), "owner pattern #2")

    def test_the_count_line_reports_allow_settings(self):
        rep = self.run_check()
        self.assertTrue(any("1 allow= setting(s)" in n for n in rep.notes))


class Cli(unittest.TestCase):
    def test_exit_status(self):
        site = Site()
        try:
            site.write(REPAIR, GOOD_REPAIR.replace('status = "fixed"', 'status = "nope"'))
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = cc.main(["--root", str(site.root), "--patterns", str(site.patterns)])
            self.assertEqual(rc, 1)
            self.assertIn("1 finding(s)", buf.getvalue())
        finally:
            site.close()


if __name__ == "__main__":
    unittest.main()
