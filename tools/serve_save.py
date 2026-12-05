"""Local helper for tools/shots.html: serves the site folder and saves rendered
images POSTed to /save/<name>.webp into assets/renders/. Dev use only."""
import http.server
import os
import re
import sys

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8767
ROOT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets', 'renders')


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_POST(self):
        m = re.fullmatch(r'/save/([a-z0-9-]+\.(?:webp|jpg|png))', self.path)
        if not m:
            self.send_error(400)
            return
        n = int(self.headers.get('Content-Length', 0))
        if n <= 0 or n > 8_000_000:
            self.send_error(413)
            return
        data = self.rfile.read(n)
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, m.group(1)), 'wb') as f:
            f.write(data)
        self.send_response(204)
        self.end_headers()


http.server.ThreadingHTTPServer(('127.0.0.1', PORT), Handler).serve_forever()
