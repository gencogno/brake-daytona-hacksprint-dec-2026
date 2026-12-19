"""Static server for the Decelerator that disables browser caching (so updates show immediately)."""
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCache(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, max-age=0")
        super().end_headers()


os.chdir(os.path.dirname(os.path.abspath(__file__)))
ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8001"))), NoCache).serve_forever()
