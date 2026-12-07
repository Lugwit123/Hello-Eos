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
# 这个仓库是**普通 git 库**，不是 rez 包：`serve.py` 和 `site/` 都在根目录。
# eos clone 下来后会生成 `999.0/package.py`，但源码仍在仓库根 —— 所以这里按
# `__file__` 同级找 `site/`，不依赖任何 rez 目录约定。
SITE = Path(__file__).resolve().parent / "site"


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