"""No-store static server so the board and the site always show the files as they are.

    python serve.py     then open http://127.0.0.1:8795/board/index.html
"""
import functools
import http.server
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


class _Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()
http.server.ThreadingHTTPServer(("127.0.0.1", 8795),
    functools.partial(_Handler, directory=ROOT)).serve_forever()
