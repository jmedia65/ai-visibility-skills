#!/usr/bin/env python3
"""Serve a fictional test site from evals/fixtures/ on this computer.

    python3 evals/serve_fixture.py oakline-plumbing            # http://127.0.0.1:8765/
    python3 evals/serve_fixture.py oakline-plumbing --port 9000
    python3 evals/serve_fixture.py oakline-plumbing --no-firewall

Each fixture has a `site/` folder of static pages, a `fixture.json` and an
`EXPECTED.md` listing its planted problems. The server also plays the part of a
firewall: requests whose user agent contains a name in
`firewall_blocks_user_agents` get the blocked response from `fixture.json`.
Standard library only.
"""
import argparse
import http.server
import json
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def load_fixture(name):
    root = FIXTURES / name
    config = json.loads((root / "fixture.json").read_text(encoding="utf-8"))
    return root / "site", config


def make_handler(site_dir, config, firewall=True):
    blocked = config.get("firewall_blocks_user_agents", []) if firewall else []
    response = config.get("firewall_response", {})

    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, status, body, ctype="text/html; charset=utf-8"):
            data = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            if response.get("server"):
                self.send_header("Server", response["server"])
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(data)

        def do_GET(self):
            ua = self.headers.get("User-Agent", "")
            path = self.path.split("?", 1)[0].split("#", 1)[0]
            if path != "/robots.txt" and any(name in ua for name in blocked):
                title = response.get("title", "Access denied")
                return self._send(response.get("status", 403),
                                  f"<html><head><title>{title}</title></head><body>Sorry, you have been blocked.</body></html>")
            target = (site_dir / path.lstrip("/")).resolve()
            if site_dir.resolve() not in target.parents and target != site_dir.resolve():
                return self._send(404, "<html><title>Not found</title>Not found</html>")
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                return self._send(404, "<html><head><title>Page not found</title></head><body>Page not found</body></html>")
            ctype = "text/plain; charset=utf-8" if target.suffix == ".txt" else "text/html; charset=utf-8"
            return self._send(200, target.read_text(encoding="utf-8"), ctype)

        do_HEAD = do_GET

    return Handler


def main(argv=None):
    ap = argparse.ArgumentParser(description="Serve a fictional test site from evals/fixtures/.")
    ap.add_argument("fixture", help="folder name in evals/fixtures/, e.g. oakline-plumbing")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-firewall", action="store_true", help="don't block any user agents")
    args = ap.parse_args(argv)
    site_dir, config = load_fixture(args.fixture)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port),
                                             make_handler(site_dir, config, not args.no_firewall))
    print(f"Serving {config.get('name', args.fixture)} at http://127.0.0.1:{args.port}/ (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
