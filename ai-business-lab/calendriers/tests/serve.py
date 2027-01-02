#!/usr/bin/env python3
"""Sert site/ comme Cloudflare Pages : /de -> de.html (même si le dossier de/ existe), /x -> x.html, 404.html sinon.

    python3 tests/serve.py site 8765
"""
import http.server, os, sys

RACINE = os.path.abspath(sys.argv[1])
PORT = int(sys.argv[2])


class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map, **{".ics": "text/calendar; charset=utf-8", ".svg": "image/svg+xml"})

    def __init__(self, *a, **k):
        super().__init__(*a, directory=RACINE, **k)

    def translate_path(self, path):
        brut = path.split("?")[0].split("#")[0]
        p = super().translate_path(brut)
        if brut != "/" and os.path.isfile(p.rstrip("/") + ".html"):
            return p.rstrip("/") + ".html"
        if os.path.isdir(p) and brut != "/" and not os.path.isfile(os.path.join(p, "index.html")):
            return os.path.join(RACINE, "__absent__")
        return p

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            data = open(os.path.join(RACINE, "404.html"), "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            super().send_error(code, message, explain)

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
