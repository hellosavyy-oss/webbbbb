#!/usr/bin/env python3
"""Local preview server with live reload. No installs needed (Python 3 only).

    python3 tools/live.py          # then open http://localhost:8000 in Safari
    python3 tools/live.py 9000     # pick another port

Every page reloads by itself a moment after you save any file in the site.
Video is served with byte ranges, which Safari needs to play it.
"""
import os
import re
import sys
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORT = next((int(a) for a in sys.argv[1:] if a.isdigit()), 8000)
SKIP = {".git", "backups", "node_modules", "__pycache__"}

SNIPPET = b"""<script>/* live reload: injected by tools/live.py, not part of the site */
(()=>{let v=null;setInterval(async()=>{try{const r=await fetch('/__live',{cache:'no-store'});const t=await r.text();
if(v&&t!==v)location.reload();v=t}catch(e){}},700)})();</script>"""


def version():
    """Newest modification time of any file in the site."""
    newest = 0.0
    for d, dirs, files in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".")]
        for f in files:
            try:
                newest = max(newest, os.stat(os.path.join(d, f)).st_mtime)
            except OSError:
                pass
    return str(newest)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, fmt, *args):
        if "/__live" not in (args[0] if args else ""):
            sys.stderr.write("  %s\n" % (fmt % args))

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/__live":
            body = version().encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        fs = self.translate_path(path)
        if os.path.isdir(fs):
            if not path.endswith("/"):
                return super().do_GET()  # redirect to add the slash
            fs = os.path.join(fs, "index.html")
        if fs.endswith((".html", ".htm")) and os.path.isfile(fs):
            with open(fs, "rb") as f:
                html = f.read()
            i = html.lower().rfind(b"</body>")
            html = html[:i] + SNIPPET + html[i:] if i != -1 else html + SNIPPET
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return
        rng = self.headers.get("Range")
        if rng and os.path.isfile(fs):
            return self.send_range(fs, rng)
        return super().do_GET()

    def send_range(self, fs, rng):
        size = os.path.getsize(fs)
        m = re.match(r"bytes=(\d*)-(\d*)$", rng.strip())
        if not m or (m[1] == "" and m[2] == ""):
            return super().do_GET()
        if m[1] == "":
            start, end = max(0, size - int(m[2])), size - 1
        else:
            start = int(m[1])
            end = min(int(m[2]), size - 1) if m[2] else size - 1
        if start >= size or start > end:
            self.send_response(416)
            self.send_header("Content-Range", "bytes */%d" % size)
            self.end_headers()
            return
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(fs))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", "bytes %d-%d/%d" % (start, end, size))
        self.send_header("Content-Length", str(end - start + 1))
        self.end_headers()
        with open(fs, "rb") as f:
            f.seek(start)
            left = end - start + 1
            while left > 0:
                chunk = f.read(min(65536, left))
                if not chunk:
                    break
                try:
                    self.wfile.write(chunk)
                except (BrokenPipeError, ConnectionResetError):
                    return
                left -= len(chunk)


if __name__ == "__main__":
    Handler.extensions_map.update({".webm": "video/webm", ".mp4": "video/mp4", ".svg": "image/svg+xml", ".webp": "image/webp"})
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = "http://localhost:%d/" % PORT
    print("Savyy preview: %s  (saves reload the page; Ctrl+C to stop)" % url)
    if "--no-open" not in sys.argv:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
