# Savyy website

Open `index.html` in a browser, or through a local web server:

    cd webbbbb
    python3 tools/live.py

It opens http://127.0.0.1:8000 in your browser and reloads the page by itself whenever you save a file. Press Ctrl+C in the Terminal to stop it. It needs nothing but Python 3, and it serves the hero video the way Safari needs.

- `index.html` - the live site (v9: Design D "Glass": dark frosted-glass studio look with a full-screen reel hero, scroll-straightening campaign showcase, format marquee, scroll-lit statement, work carousel, services, sticky five-step process, proof facts, client logo wall, FAQ and the brief form). `design-d.html` is the same design.
- `design-a.html`, `design-b.html`, `design-c.html`, `design-d.html` - alternative design directions (A Atelier: light gallery; B Spectrum: bold Indigo; C Journal: serif magazine; D Glass: dark frosted-glass studio with scroll-driven motion). With the preview server running, open http://127.0.0.1:8000/design-a.html (or -b, -c, -d). They share `assets/savyy.js`.
- `assets/` - logo, favicons, and `renders/` (the 11 service and work images)
- `tools/live.py` - local preview server with live reload (see above)
- `tools/shots.html` + `tools/serve_save.py` - re-render the images: run `python3 tools/serve_save.py 8767 .` and open http://localhost:8767/tools/shots.html (dev only, not part of the site)
- `reference-teardown.md` - notes from the three reference agency sites
- `backups/` - earlier versions: v1 flat, v2 3D, v3 photoreal, v4 photoreal 3D scroll film (needs a local server: it loads three.js from a CDN), v5 light long-scroll, v6 portfolio deck, v7 playful Emblematica-style, v8 premium editorial

Contact: hello.savyy@gmail.com, +91 72948 10237. Placeholders still to replace: social links (#), the six fictional sample brands. There are no testimonials or client logos yet: add real ones when you have them. The brief form opens the visitor's email app with the brief filled in; it doesn't send on its own.
Published version: https://claude.ai/artifact/GZ5SoHsyZUh7kqbEDCnyAB
