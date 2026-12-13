"""deploy/gdd-deploy against a temporary git repository: a passing commit publishes and swaps
current, a failing one leaves current alone and isn't retried, and five releases are kept.

The repository's commits carry stub tools/fetch_pins.py and tools/build.py, so the deploy's own
logic runs for real (the mirror, the export, the swap, the pruning) without Hugo or the network.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import tempfile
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


if __name__ == "__main__":
    unittest.main()
