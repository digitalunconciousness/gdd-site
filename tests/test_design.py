"""The look and the server's headers: the token colour pairs the stylesheet uses for text meet WCAG
AA, the tokens are the house ones, and the Caddyfile sends the plan's headers."""
from __future__ import annotations

import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))

CSS = (ROOT / "static" / "css" / "site.css").read_text()
HOUSE = {"bg": "#150a28", "bg2": "#1f0f3d", "panel": "#1f1240", "border": "#3d1e6b",
         "magenta": "#ff2e9f", "cyan": "#7dfaff", "lime": "#5ef2b0", "red": "#ff4d6d",
         "amber": "#ffb74d", "text": "#ece3ff", "dim": "#9080b0"}


def luminance(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = out
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


class Tokens(unittest.TestCase):
    def test_the_stylesheet_defines_the_house_tokens(self):
        for name, value in HOUSE.items():
            with self.subTest(name=name):
                self.assertRegex(CSS, rf"--{name}:\s*{value};")

    def test_text_pairs_meet_wcag_aa(self):
        # Every foreground used for text, on every background it sits on. Normal text: 4.5:1.
        fg = ("text", "dim", "cyan", "magenta", "lime", "amber", "red")
        bg = ("bg", "bg2", "panel")
        for f in fg:
            for b in bg:
                with self.subTest(fg=f, bg=b):
                    self.assertGreaterEqual(contrast(HOUSE[f], HOUSE[b]), 4.5,
                                            f"{f} on {b} is {contrast(HOUSE[f], HOUSE[b]):.2f}:1")

    def test_long_strings_wrap_inside_the_repair_box(self):
        # A SHA-256 in a repair's Fix ran past the box on desktop (the owner, 2026-12-23): a grid
        # column with a plain 1fr grows to its longest unbroken string.
        self.assertRegex(CSS, r"\.facts \{[^}]*grid-template-columns: minmax\(0, 1fr\)")
        self.assertIn("grid-template-columns: 17ch minmax(0, 1fr);", CSS)
        self.assertRegex(CSS, r"\.facts dd \{[^}]*overflow-wrap: anywhere")
        self.assertRegex(CSS, r":not\(pre\) > code \{[^}]*overflow-wrap: anywhere")

    def test_focus_is_never_removed(self):
        self.assertNotRegex(CSS, r"outline:\s*(none|0)\b")
        self.assertIn(":focus-visible", CSS)

    def test_no_browser_storage_or_cookies_in_our_script(self):
        js = (ROOT / "static" / "js" / "search.js").read_text()
        for word in ("localStorage", "sessionStorage", "indexedDB", "document.cookie", "fetch(", "http"):
            self.assertNotIn(word, js)

    def test_no_third_party_requests_in_layouts(self):
        for p in (ROOT / "layouts").rglob("*.html"):
            text = p.read_text()
            # A plain link is fine; anything the browser loads by itself is not.
            for m in re.finditer(r'(?:\bsrc="|<link\b[^>]*\bhref=")(https?://[^"]+)"', text):
                with self.subTest(file=p.name, url=m.group(1)):
                    self.fail("a layout loads from another host")
            self.assertNotIn("fonts.googleapis", text)


class Headers(unittest.TestCase):
    CSP = ("default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; style-src 'self'; "
           "img-src 'self'; font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'none'; "
           "form-action 'none'; frame-ancestors 'none'")

    def test_the_caddyfile_sends_the_plans_headers(self):
        import serve
        h = serve.caddy_headers()
        self.assertEqual(h["Content-Security-Policy"], self.CSP)
        self.assertEqual(h["X-Content-Type-Options"], "nosniff")
        self.assertEqual(h["Referrer-Policy"], "no-referrer")
        self.assertEqual(h["Permissions-Policy"], "camera=(), microphone=(), geolocation=()")

    def test_every_response_says_no_transform(self):
        # Cloudflare leaves a no-transform response alone: no injected analytics beacon.
        text = (ROOT / "deploy" / "Caddyfile").read_text()
        lines = [ln for ln in text.splitlines() if "Cache-Control" in ln and not ln.strip().startswith("#")]
        self.assertGreaterEqual(len(lines), 4)
        for ln in lines:
            with self.subTest(line=ln.strip()):
                self.assertIn("no-transform", ln)
        self.assertIn("@pages not path /pagefind/* /fonts/*", text)

    def test_the_error_route_sends_the_security_headers(self):
        text = (ROOT / "deploy" / "Caddyfile").read_text()
        errors = text[text.index("handle_errors {"):]
        self.assertIn("import security_headers", errors)
        self.assertEqual(text.count("import security_headers"), 2)

    def test_caddy_serves_current_without_tls(self):
        text = (ROOT / "deploy" / "Caddyfile").read_text()
        self.assertIn("auto_https off", text)
        self.assertIn("root * /srv/gdd/current", text)
        self.assertIn(":80 {", text)

    def test_the_deploy_cannot_read_the_tunnels_credentials(self):
        unit = (ROOT / "deploy" / "gdd-deploy.service").read_text()
        self.assertIn("InaccessiblePaths=-/etc/cloudflared", unit)
        self.assertIn("ProtectHome=yes", unit)

    def test_caddy_is_restarted_not_reloaded(self):
        # admin off in the Caddyfile: Debian's reload goes through the admin API and fails.
        self.assertIn("admin off", (ROOT / "deploy" / "Caddyfile").read_text())
        readme = (ROOT / "deploy" / "README.md").read_text()
        self.assertNotIn("systemctl reload caddy\n", readme.replace("`systemctl reload caddy` fails", ""))
        self.assertIn("systemctl restart caddy", readme)

    def test_readme_commands_name_the_full_path(self):
        readme = (ROOT / "deploy" / "README.md").read_text()
        import re
        bare = [ln for ln in readme.splitlines() if re.match(r"^gdd-deploy\b", ln.strip())]
        self.assertEqual(bare, [])

    def test_markdown_tables_scroll_in_their_own_box(self):
        hook = (ROOT / "layouts" / "_markup" / "render-table.html").read_text()
        self.assertIn('<div class="table-wrap">', hook)
        self.assertNotIn("style=", hook)  # the CSP forbids inline styles

    def test_hugos_privacy_embeds_are_all_disabled(self):
        import tomllib
        cfg = tomllib.loads((ROOT / "hugo.toml").read_text())
        self.assertTrue(cfg["privacy"])
        for name, section in cfg["privacy"].items():
            with self.subTest(name=name):
                self.assertIs(section.get("disable"), True)


class BusinessName(unittest.TestCase):
    """The business is Greybard Diagnostic and Design, with no s on Diagnostic (the owner, 2026-12-14)."""
    NAME = "Greybard Diagnostic and Design"
    WRONG = "Greybard Diagnostic" + "s"
    TEXT = {".md", ".html", ".toml", ".py", ".txt", ".json", ".xml", ".css", ".js", ".sh"}
    SKIP = {".git", ".bin", "public", "resources", "node_modules"}

    def test_the_site_title_is_the_business_name(self):
        hugo = (ROOT / "hugo.toml").read_text()
        self.assertRegex(hugo, rf'(?m)^title = "{self.NAME}"$')

    def test_no_file_spells_it_diagnostics(self):
        found = []
        for path in ROOT.rglob("*"):
            rel = path.relative_to(ROOT)
            if rel.parts and rel.parts[0] in self.SKIP:
                continue
            if path.is_file() and path.suffix in self.TEXT:
                if self.WRONG in path.read_text(errors="ignore"):
                    found.append(str(rel))
        self.assertEqual(found, [])


class Profiles(unittest.TestCase):
    """GDD's public profiles: follow links on every page, and schema.org sameAs on the home page."""
    # The platforms whose public profile pages may be listed. Anything else, an invite link or a
    # host of our own, is refused here before it reaches the repository.
    HOSTS = {"www.youtube.com", "www.facebook.com", "www.instagram.com", "www.threads.com", "bsky.app",
             "www.tiktok.com"}
    # An invite is a follow link, never a profile: only these hosts, and never in sameAs.
    INVITE_HOSTS = {"discord.gg"}

    def profiles(self):
        import tomllib
        return tomllib.loads((ROOT / "hugo.toml").read_text())["params"]["profiles"]

    def test_the_profiles_are_public_https_pages_on_known_platforms(self):
        from urllib.parse import urlsplit
        profiles = self.profiles()
        self.assertTrue(profiles)
        urls = [p["url"] for p in profiles]
        self.assertEqual(len(urls), len(set(urls)))
        for p in profiles:
            with self.subTest(url=p["url"]):
                self.assertTrue(p["name"])
                parts = urlsplit(p["url"])
                self.assertEqual(parts.scheme, "https")
                self.assertIn(parts.hostname, self.INVITE_HOSTS if p.get("invite") else self.HOSTS)
                self.assertEqual((parts.query, parts.fragment), ("", ""))

    def test_where_the_partials_are_used(self):
        head = (ROOT / "layouts" / "_partials" / "head.html").read_text()
        self.assertIn('{{ if .IsHome }}{{ partial "organization.html" . }}{{ end }}', head)
        part = (ROOT / "layouts" / "_partials" / "organization.html").read_text()
        self.assertIn('<script type="application/ld+json">', part)
        self.assertIn('"sameAs"', part)
        footer = (ROOT / "layouts" / "_partials" / "footer.html").read_text()
        self.assertIn('{{ if not .IsHome }}{{ partial "follow.html" . }}{{ end }}', footer)
        self.assertIn('{{ partial "follow.html" . }}', (ROOT / "layouts" / "home.html").read_text())

    def test_follow_links_are_touch_targets(self):
        self.assertRegex(CSS, r"\.follow a \{[^}]*min-height: 44px")

    @unittest.skipUnless((ROOT / ".bin" / "hugo").exists(), "no .bin/hugo (tools/fetch_pins.py)")
    def test_the_built_site(self):
        import json
        import subprocess
        import tempfile
        import tomllib
        cfg = tomllib.loads((ROOT / "hugo.toml").read_text())
        profiles = cfg["params"]["profiles"]
        urls = [p["url"] for p in profiles]
        same = [p["url"] for p in profiles if not p.get("invite")]
        self.assertLess(len(same), len(urls))  # the Discord invite is a follow link only
        with tempfile.TemporaryDirectory(prefix="gdd-profiles-") as out:
            subprocess.run([str(ROOT / ".bin" / "hugo"), "--source", str(ROOT), "--destination", out,
                            "--minify", "--quiet", "--noBuildLock"], check=True)
            home = (pathlib.Path(out) / "index.html").read_text()
            blocks = re.findall(r'<script type="?application/ld\+json"?>(.*?)</script>', home, re.S)
            self.assertEqual(len(blocks), 1)
            org = json.loads(blocks[0])
            self.assertEqual(org["@type"], "Organization")
            self.assertEqual(org["name"], "Greybard Diagnostic and Design")
            self.assertEqual(org["url"], cfg["baseURL"])
            self.assertEqual(org["sameAs"], same)
            about = (pathlib.Path(out) / "about" / "index.html").read_text()
            self.assertNotIn("application/ld+json", about)
            for name, page in (("home", home), ("about", about)):
                with self.subTest(page=name):
                    self.assertEqual(page.count('class="follow"'), 1)
                    for url in urls:
                        self.assertIn(url, page)


if __name__ == "__main__":
    unittest.main()
