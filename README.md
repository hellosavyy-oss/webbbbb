# Savyy website

Open `index.html` in a browser, or through a local web server:

    cd webbbbb
    python3 tools/live.py

It opens http://127.0.0.1:8000 in your browser and reloads the page by itself whenever you save a file. Press Ctrl+C in the Terminal to stop it. It needs nothing but Python 3, and it serves the hero video the way Safari needs.

- `index.html` - the live site (v7: playful agency style modelled on the Emblematica layout: stone hero with a floating collage of "y" mascots, stickers and renders; service ticker; word-by-word manifesto; sticky stacked service cards in Indigo, Coral, Spark Yellow, Mist and Night; sample work; method; "Let's ___ together" brief form; giant wordmark footer)
- `assets/` - logo, favicons, and `renders/` (the 11 service and work images)
- `tools/live.py` - local preview server with live reload (see above)
- `tools/shots.html` + `tools/serve_save.py` - re-render the images: run `python3 tools/serve_save.py 8767 .` and open http://localhost:8767/tools/shots.html (dev only, not part of the site)
- `reference-teardown.md` - notes from the three reference agency sites
- `backups/` - earlier versions: v1 flat, v2 3D, v3 photoreal, v4 photoreal 3D scroll film (needs a local server: it loads three.js from a CDN), v5 light long-scroll, v6 portfolio deck

Placeholders still to replace: hello@savyy.example, social links (#), the six fictional sample brands. There are no testimonials or client logos yet: add real ones when you have them. The brief form opens the visitor's email app with the brief filled in; it doesn't send on its own.
Published version: https://claude.ai/artifact/GZ5SoHsyZUh7kqbEDCnyAB
