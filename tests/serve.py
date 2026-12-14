#!/usr/bin/env python3
"""Serve a built site locally with the same headers as deploy/Caddyfile, so the screenshots and
the search check run under the real Content-Security-Policy.

    python3 tests/serve.py DIR [PORT]
"""
from __future__ import annotations

import functools
import http.server
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def caddy_headers() -> dict[str, str]:
    """The security_headers snippet of deploy/Caddyfile, read from the file so the two can't drift."""
    text = (ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")
    block = re.search(r"\(security_headers\) \{\n\theader \{\n(.*?)\n\t\}", text, re.S).group(1)
    out = {}
    for ln in block.splitlines():
        m = re.match(r'\s*([A-Za-z-]+) "(.*)"\s*$', ln)
        if m:
            out[m.group(1)] = m.group(2)
    return out


class Handler(http.server.SimpleHTTPRequestHandler):
    extra = caddy_headers()

    def end_headers(self):
        for k, v in self.extra.items():
            self.send_header(k, v)
        super().end_headers()

    def log_message(self, *a):
        pass


def main() -> None:
    site = sys.argv[1]
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 8471
    Handler.extensions_map[".wasm"] = "application/wasm"
    Handler.extensions_map[".pagefind"] = "application/octet-stream"
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Handler, directory=site))
    srv.serve_forever()


if __name__ == "__main__":
    main()
