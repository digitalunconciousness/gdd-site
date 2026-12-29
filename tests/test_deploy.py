"""deploy/gdd-deploy against a temporary git repository: a passing commit publishes and swaps
current, a failing one leaves current alone and isn't retried, and five releases are kept.

The repository's commits carry stub tools/fetch_pins.py and tools/build.py, so the deploy's own
logic runs for real (the mirror, the export, the swap, the pruning) without Hugo or the network.
"""
from __future__ import annotations

import http.server
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEPLOY = ROOT / "deploy" / "gdd-deploy"

STUB_FETCH = "import sys\nsys.exit(0)\n"
STUB_BUILD = """\
import argparse, pathlib, sys
ap = argparse.ArgumentParser()
ap.add_argument("--root"); ap.add_argument("--out"); ap.add_argument("--patterns")
a = ap.parse_args()
root = pathlib.Path(a.root)
assert pathlib.Path(a.patterns).is_file()
if (root / "FAIL").exists():
    print("content check: 1 finding(s)")
    sys.exit(1)
out = pathlib.Path(a.out)
out.mkdir(parents=True)
(out / "index.html").write_text((root / "VERSION").read_text())
"""


def git(*args, cwd):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.com",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.com", TZ="UTC")
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True, env=env).stdout.strip()


class Deploy(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="gdd-deploy-test-")
        t = pathlib.Path(self.tmp.name)
        self.work = t / "work"
        self.origin = t / "origin.git"
        self.srv = t / "srv"
        self.state = t / "state"
        self.patterns = t / "patterns.local"
        self.patterns.write_text("synthetic\n")
        git("init", "-q", "--bare", "-b", "main", str(self.origin), cwd=t)
        git("init", "-q", "-b", "main", str(self.work), cwd=t)
        (self.work / "tools").mkdir()
        (self.work / "tools" / "fetch_pins.py").write_text(STUB_FETCH)
        (self.work / "tools" / "build.py").write_text(STUB_BUILD)
        git("remote", "add", "origin", str(self.origin), cwd=self.work)
        self.env = dict(os.environ, GDD_REPO=str(self.origin), GDD_ROOT=str(self.srv),
                        GDD_STATE=str(self.state), GDD_CACHE=str(t / "cache"),
                        GDD_PATTERNS=str(self.patterns), GDD_KEEP="5")

    def tearDown(self):
        self.tmp.cleanup()

    def commit(self, version: str, fail: bool = False) -> str:
        (self.work / "VERSION").write_text(version)
        f = self.work / "FAIL"
        if fail:
            f.write_text("x")
        elif f.exists():
            f.unlink()
        git("add", "-A", cwd=self.work)
        git("commit", "-q", "-m", version, cwd=self.work)
        git("push", "-q", "origin", "main", cwd=self.work)
        return git("rev-parse", "HEAD", cwd=self.work)

    def deploy(self, *args) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(DEPLOY), *args], env=self.env, capture_output=True, text=True)

    def current(self) -> str | None:
        p = self.srv / "current"
        return pathlib.Path(os.readlink(p)).name if p.is_symlink() else None

    def served(self) -> str:
        return (self.srv / "current" / "index.html").read_text()

    def test_a_passing_commit_publishes_and_swaps_current(self):
        sha = self.commit("v1")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.current(), sha)
        self.assertEqual(self.served(), "v1")
        self.assertIn("published", r.stdout)
        self.assertFalse(os.path.isabs(os.readlink(self.srv / "current")))
        r = self.deploy()
        self.assertIn("already published", r.stdout)

    def test_a_failing_commit_leaves_current_alone(self):
        good = self.commit("v1")
        self.deploy()
        bad = self.commit("v2", fail=True)
        r = self.deploy()
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.current(), good)
        self.assertEqual(self.served(), "v1")
        self.assertFalse((self.srv / "releases" / bad).exists())
        self.assertIn("step failed: build and checks", r.stdout)
        r = self.deploy()
        self.assertEqual(r.returncode, 0)
        self.assertIn("failed before", r.stdout)
        fixed = self.commit("v3")
        r = self.deploy()
        self.assertEqual(self.current(), fixed)
        self.assertFalse((self.state / "failed").exists())

    def test_five_releases_are_kept(self):
        shas = []
        for i in range(7):
            shas.append(self.commit(f"v{i}"))
            r = self.deploy()
            self.assertEqual(r.returncode, 0, r.stdout)
            # mtimes one second apart, so "newest" is unambiguous
            os.utime(self.srv / "releases" / shas[-1], (1_000_000 + i, 1_000_000 + i))
        kept = sorted(p.name for p in (self.srv / "releases").iterdir() if not p.name.startswith("."))
        self.assertEqual(kept, sorted(shas[-5:]))
        self.assertEqual(self.current(), shas[-1])

    def test_no_patterns_file_publishes_nothing(self):
        self.commit("v1")
        self.patterns.unlink()
        r = self.deploy()
        self.assertEqual(r.returncode, 1)
        self.assertIsNone(self.current())
        self.assertIn("nothing is published unchecked", r.stdout)

    def test_the_commit_is_exported_without_git(self):
        (self.work / "tools" / "build.py").write_text(STUB_BUILD.replace(
            'if (root / "FAIL").exists():', 'if (root / ".git").exists() or (root / "FAIL").exists():'))
        sha = self.commit("v1")
        self.assertEqual(self.deploy().returncode, 0)
        self.assertEqual(self.current(), sha)

    def test_status(self):
        sha = self.commit("v1")
        self.deploy()
        r = self.deploy("--status")
        self.assertIn(f"current:  {sha}", r.stdout)


# A build that writes one page per line of PAGES and a sitemap listing them, like Hugo's.
STUB_BUILD_PAGES = """\
import argparse, pathlib
ap = argparse.ArgumentParser()
ap.add_argument("--root"); ap.add_argument("--out"); ap.add_argument("--patterns")
a = ap.parse_args()
root, out = pathlib.Path(a.root), pathlib.Path(a.out)
out.mkdir(parents=True)
locs = []
for line in (root / "PAGES").read_text().splitlines():
    path, text = line.split(" ", 1)
    f = out / path.lstrip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)
    locs.append(f"<url><loc>https://gdd.example.test{path}</loc></url>")
(out / "sitemap.xml").write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(locs) + "</urlset>")
"""

KEY = "0123456789abcdef0123456789abcdef"


class Catcher(http.server.BaseHTTPRequestHandler):
    posts: list = []
    status = 200

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        Catcher.posts.append(json.loads(body))
        self.send_response(Catcher.status)
        self.end_headers()

    def log_message(self, *a):
        pass


class IndexNow(Deploy):
    """After a publish, the pages that changed go to IndexNow; the ping never decides the publish."""

    def setUp(self):
        super().setUp()
        (self.work / "tools" / "build.py").write_text(STUB_BUILD_PAGES)
        self.keyfile = pathlib.Path(self.tmp.name) / "indexnow.key"
        self.keyfile.write_text(KEY + "\n")
        Catcher.posts, Catcher.status = [], 200
        self.server = http.server.HTTPServer(("127.0.0.1", 0), Catcher)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.env.update(GDD_INDEXNOW_KEY=str(self.keyfile),
                        GDD_INDEXNOW_ENDPOINT=f"http://127.0.0.1:{self.server.server_port}/indexnow")

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        super().tearDown()

    def pages(self, *lines: str) -> str:
        (self.work / "PAGES").write_text("\n".join(lines) + "\n")
        return self.commit("v")

    def test_the_first_publish_sends_every_page_and_serves_the_key(self):
        self.pages("/ home", "/log/a/ entry a")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual((self.srv / "current" / f"{KEY}.txt").read_text(), KEY)
        self.assertEqual(len(Catcher.posts), 1)
        post = Catcher.posts[0]
        self.assertEqual(post["host"], "gdd.example.test")
        self.assertEqual(post["key"], KEY)
        self.assertEqual(post["keyLocation"], f"https://gdd.example.test/{KEY}.txt")
        self.assertEqual(sorted(post["urlList"]), ["https://gdd.example.test/", "https://gdd.example.test/log/a/"])

    def test_a_later_publish_sends_only_new_changed_and_removed_pages(self):
        self.pages("/ home", "/log/a/ entry a", "/log/b/ entry b")
        self.deploy()
        self.pages("/ home", "/log/a/ entry a, edited", "/log/c/ entry c")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(sorted(Catcher.posts[-1]["urlList"]), [
            "https://gdd.example.test/log/a/", "https://gdd.example.test/log/b/",
            "https://gdd.example.test/log/c/"])

    def test_no_key_file_means_no_ping_and_no_key_page(self):
        self.keyfile.unlink()
        sha = self.pages("/ home")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(self.current(), sha)
        self.assertEqual(Catcher.posts, [])
        self.assertEqual([p.name for p in (self.srv / "current").glob("*.txt")], [])

    def test_a_bad_key_is_not_used(self):
        self.keyfile.write_text("short\n")
        self.pages("/ home")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(Catcher.posts, [])
        self.assertIn("no ping", r.stdout)

    def test_a_refused_or_unreachable_ping_still_publishes(self):
        Catcher.status = 403
        sha = self.pages("/ home")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(self.current(), sha)
        self.assertIn("refused with 403", r.stdout)
        self.env["GDD_INDEXNOW_ENDPOINT"] = "http://127.0.0.1:9/indexnow"
        sha = self.pages("/ home, edited")
        r = self.deploy()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(self.current(), sha)
        self.assertIn("published anyway", r.stdout)

    def test_indexnow_all_sends_every_page_of_the_published_release(self):
        self.keyfile.unlink()
        self.pages("/ home", "/log/a/ entry a")
        self.deploy()
        self.keyfile.write_text(KEY)
        r = self.deploy("--indexnow-all")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(len(Catcher.posts[-1]["urlList"]), 2)
        self.assertTrue((self.srv / "current" / f"{KEY}.txt").is_file())

    def test_the_key_page_is_world_readable_under_a_tight_umask(self):
        # A run by hand from a root shell that still has umask 027 must not leave Caddy a 0640 file.
        self.pages("/ home")
        r = subprocess.run([sys.executable, str(DEPLOY)], env=self.env, capture_output=True, text=True,
                           preexec_fn=lambda: os.umask(0o027))
        self.assertEqual(r.returncode, 0, r.stdout)
        keypage = self.srv / "current" / f"{KEY}.txt"
        self.assertEqual(keypage.stat().st_mode & 0o777, 0o644)
        keypage.chmod(0o600)
        r = subprocess.run([sys.executable, str(DEPLOY), "--indexnow-all"], env=self.env, capture_output=True,
                           text=True, preexec_fn=lambda: os.umask(0o027))
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(keypage.stat().st_mode & 0o777, 0o644)

    # The parent class's tests use the one-page stub build; they're not repeated here.
    test_a_passing_commit_publishes_and_swaps_current = None
    test_a_failing_commit_leaves_current_alone = None
    test_five_releases_are_kept = None
    test_no_patterns_file_publishes_nothing = None
    test_the_commit_is_exported_without_git = None
    test_status = None


if __name__ == "__main__":
    unittest.main()
