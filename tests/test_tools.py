"""tools/fetch_pins.py and tools/linkcheck.py."""
from __future__ import annotations

import hashlib
import io
import pathlib
import sys
import tarfile
import tempfile
import tomllib
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))

import fetch_pins  # noqa: E402
import linkcheck  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


class Pins(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.t = pathlib.Path(self.tmp.name)
        self.cache = self.t / "cache"
        self.file = self.t / "thing.bin"
        self.file.write_bytes(b"pinned bytes")
        self.url = self.file.as_uri()
        self.sha = hashlib.sha256(b"pinned bytes").hexdigest()

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_matching_file_is_kept_by_its_hash(self):
        self.assertEqual(fetch_pins.fetch(self.url, self.sha, self.cache), b"pinned bytes")
        self.assertTrue((self.cache / self.sha).is_file())

    def test_a_second_fetch_comes_from_the_cache(self):
        fetch_pins.fetch(self.url, self.sha, self.cache)
        self.file.unlink()
        self.assertEqual(fetch_pins.fetch(self.url, self.sha, self.cache), b"pinned bytes")

    def test_a_wrong_hash_is_refused_and_not_kept(self):
        with self.assertRaises(fetch_pins.PinError):
            fetch_pins.fetch(self.url, "0" * 64, self.cache)
        self.assertFalse((self.cache / ("0" * 64)).exists())

    def test_a_damaged_cache_entry_is_fetched_again(self):
        self.cache.mkdir()
        (self.cache / self.sha).write_bytes(b"tampered")
        self.assertEqual(fetch_pins.fetch(self.url, self.sha, self.cache), b"pinned bytes")

    def test_the_member_is_extracted_executable(self):
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w:gz") as tar:
            info = tarfile.TarInfo("hugo")
            data = b"#!/bin/sh\n"
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
        dest = self.t / ".bin" / "hugo"
        fetch_pins.extract_member(buf.getvalue(), "hugo", dest)
        self.assertEqual(dest.read_bytes(), b"#!/bin/sh\n")
        self.assertTrue(dest.stat().st_mode & 0o100)

    def test_pins_toml_names_the_planned_versions(self):
        pins = tomllib.loads((ROOT / "tools" / "pins.toml").read_text())
        self.assertEqual(pins["hugo"]["version"], "0.172.2")
        self.assertEqual(pins["hugo"]["sha256"], "8f27e562529248dad36756f6f21a9b9564bf0bfa0e6e1c7157c35c8469e32980")
        self.assertEqual(pins["pagefind"]["version"], "1.6.0")
        self.assertEqual(pins["pagefind"]["sha256"], "004d40c9a644c995dadc42b8031196c6f17e7a6dacf9a6c15c63286dd6ead5f2")
        for f in pins["fonts"]["file"]:
            self.assertRegex(f["sha256"], r"^[0-9a-f]{64}$")


class Links(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.site = pathlib.Path(self.tmp.name)
        (self.site / "log").mkdir()
        (self.site / "index.html").write_text('<a href="/log/">log</a><a href="/log/#top">top</a>'
                                              '<a href="https://gdd.greybardserver.com/log/">abs</a>'
                                              '<a href="https://example.com/x">other host</a>')
        (self.site / "log" / "index.html").write_text('<h1 id="top">Log</h1><a href="../">home</a>')

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_good_site_passes(self):
        self.assertEqual(linkcheck.check(self.site, "https://gdd.greybardserver.com/"), [])

    def test_a_missing_page(self):
        (self.site / "log" / "index.html").write_text('<h1 id="top">Log</h1><a href="/repairs/">r</a>')
        problems = linkcheck.check(self.site, "https://gdd.greybardserver.com/")
        self.assertTrue(any("/repairs/ does not exist" in p for p in problems), problems)

    def test_a_missing_fragment(self):
        (self.site / "index.html").write_text('<a href="/log/#bottom">x</a>')
        problems = linkcheck.check(self.site, "https://gdd.greybardserver.com/")
        self.assertTrue(any("no id 'bottom'" in p for p in problems), problems)

    def test_a_missing_image(self):
        (self.site / "index.html").write_text('<img src="/img/none.png" alt="">')
        self.assertTrue(linkcheck.check(self.site, "https://gdd.greybardserver.com/"))

    def test_the_umami_script_is_served_by_caddy_not_the_build(self):
        # deploy/Caddyfile proxies /stats/script.js to Umami, so no build has that file.
        (self.site / "index.html").write_text('<script defer src="/stats/script.js"></script>')
        self.assertEqual(linkcheck.check(self.site, "https://gdd.greybardserver.com/"), [])
        caddy = (pathlib.Path(__file__).resolve().parent.parent / "deploy" / "Caddyfile").read_text()
        for path in linkcheck.PROXIED:
            self.assertIn(path, caddy)

    def test_only_the_proxied_path_is_skipped(self):
        (self.site / "index.html").write_text('<script defer src="/stats/other.js"></script>')
        self.assertTrue(linkcheck.check(self.site, "https://gdd.greybardserver.com/"))


if __name__ == "__main__":
    unittest.main()
