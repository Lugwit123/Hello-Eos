# -*- coding: utf-8 -*-
"""Serve the eos intro page on a single port.

Zero dependencies: only the standard library, so the rez package needs nothing but
python itself. `python -m http.server` would work too, but this prints the URL and
takes --port/--host without extra flags.
"""
from __future__ import annotations

import argparse
import http.server
import os
import socketserver
import sys
from pathlib import Path

DEFAULT_PORT = 8777
# `src/serve.py` → 包根 → `site/`。包根在 clone 下来之后位置不定（rez 也可能把它
# 挂到别的路径），所以按 `__file__` 往上推，不写死。
SITE = Path(__file__).resolve().parent.parent / "site"


class Handler(http.server.SimpleHTTPRequestHandler):
    """Static files from `site/`, plus a small health endpoint for scripts."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(SITE), **kwargs)

    def do_GET(self) -> None:
        if self.path in ("/health", "/healthz"):
            body = b'{"ok":true}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, fmt: str, *args) -> None:
        # Keep the console readable: one line per request, no timestamps.
        sys.stderr.write("  %s\n" % (fmt % args))


def main() -> int:
    ap = argparse.ArgumentParser(description="eos intro static site")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=int(os.environ.get("EOS_INTRO_PORT", DEFAULT_PORT)))
    args = ap.parse_args()

    if not SITE.is_dir():
        print(f"site/ not found next to this script: {SITE}", file=sys.stderr)
        return 1

    socketserver.TCPServer.allow_reuse_address = True
    try:
        with socketserver.TCPServer((args.host, args.port), Handler) as httpd:
            print(f"eos intro -> http://{args.host}:{args.port}/", flush=True)
            print("Ctrl-C to stop", flush=True)
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped", flush=True)
    except OSError as exc:
        print(f"cannot bind {args.host}:{args.port} - {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())