"""The family's shared files (RULES §4), owned by GATBOX: the agent rules, the privacy check and its
hook, and the antislop skills. Each copy here matches its CHECKSUMS, and is byte-identical to any
GATBOX checkout found beside this one (or at /opt/refs/, or $GATBOX_CHECKOUT)."""
from __future__ import annotations

import filecmp
import hashlib
import os
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def gatbox() -> pathlib.Path | None:
    cands = [os.environ.get("GATBOX_CHECKOUT", ""), str(ROOT.parent / "Gatbox"), str(ROOT.parent / "gatbox"),
             "/opt/refs/Gatbox", "/opt/refs/gatbox"]
    for c in cands:
        if c and (pathlib.Path(c) / "docs" / "agents" / "RULES.md").is_file():
            return pathlib.Path(c)
    return None


def listed(checksums: pathlib.Path) -> dict[str, str]:
    out = {}
    for ln in checksums.read_text().splitlines():
        if ln.strip() and not ln.startswith("#"):
            h, name = ln.split(None, 1)
            out[name.strip()] = h
    return out


class OwnCopies(unittest.TestCase):
    def test_rules_match_checksums(self):
        d = ROOT / "docs" / "agents"
        for name, h in listed(d / "CHECKSUMS").items():
            self.assertEqual(hashlib.sha256((d / name).read_bytes()).hexdigest(), h, name)

    def test_rules_name_this_repository(self):
        text = (ROOT / "docs" / "agents" / "RULES.md").read_text()
        self.assertIn("| gdd-site |", text)

    def test_antislop_matches_checksums(self):
        sk = ROOT / ".claude" / "skills"
        files = listed(ROOT / "docs" / "antislop" / "CHECKSUMS")
        self.assertEqual(len(files), len([p for p in sk.rglob("*") if p.is_file()]))
        for name, h in files.items():
            self.assertEqual(hashlib.sha256((sk / name).read_bytes()).hexdigest(), h, name)

    def test_claude_md_sends_a_session_to_the_rules(self):
        text = (ROOT / "CLAUDE.md").read_text()
        self.assertIn("docs/agents/RULES.md", text)
        self.assertIn("DESIGN.md", text)

    def test_the_hooks_are_executable(self):
        for p in ("scripts/privacy_check.sh", ".githooks/pre-push", ".githooks/pre-commit"):
            self.assertTrue(os.access(ROOT / p, os.X_OK), p)


@unittest.skipIf(gatbox() is None, "no GATBOX checkout beside this one")
class SameAsGatbox(unittest.TestCase):
    def setUp(self):
        self.g = gatbox()

    def same(self, rel: str):
        self.assertTrue(filecmp.cmp(ROOT / rel, self.g / rel, shallow=False), f"{rel} differs from GATBOX's")

    def test_rules(self):
        self.same("docs/agents/RULES.md")
        self.same("docs/agents/CHECKSUMS")

    def test_privacy_check_and_hook(self):
        self.same("scripts/privacy_check.sh")
        self.same(".githooks/pre-push")

    def test_antislop(self):
        for p in (self.g / "docs" / "antislop").iterdir():
            self.same(f"docs/antislop/{p.name}")
        for p in (self.g / ".claude" / "skills").rglob("*"):
            if p.is_file() and p.relative_to(self.g / ".claude" / "skills").parts[0].startswith("antislop"):
                self.same(str(p.relative_to(self.g)))


if __name__ == "__main__":
    unittest.main()
