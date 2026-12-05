# Savyy website

Open `index.html` through a local web server (the 3D film loads three.js from a CDN, which browsers block on `file://`):

    cd ~/Desktop/Savyy_Website
    python3 -m http.server 8766

Then visit http://localhost:8766

- `index.html` - the live site (v4: photoreal 3D scroll film, full motion, no grain)
- `assets/` - logo, favicons, and `renders/` (the 11 service and work images)
- `tools/shots.html` + `tools/serve_save.py` - re-render the images: run `python3 tools/serve_save.py 8767 .` and open http://localhost:8767/tools/shots.html (dev only, not part of the site)
- `reference-teardown.md` - notes from the three reference agency sites
- `backups/` - earlier versions: v1 flat, v2 3D, v3 photoreal before the extra motion

Placeholders still to replace: hello@savyy.example, social links (#), the six fictional sample brands. The brief form builds text to copy; it doesn't send.
Published version: https://claude.ai/artifact/GZ5SoHsyZUh7kqbEDCnyAB
