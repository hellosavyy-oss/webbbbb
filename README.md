# Savyy website

Open `index.html` in a browser, or through a local web server:

    cd webbbbb
    python3 -m http.server 8766

Then visit http://localhost:8766

- `index.html` - the live site (v7: playful agency style modelled on the Emblematica layout: stone hero with a floating collage of "y" mascots, stickers and renders; service ticker; word-by-word manifesto; sticky stacked service cards in Indigo, Coral, Spark Yellow, Mist and Night; sample work; method; "Let's ___ together" brief form; giant wordmark footer)
- `assets/` - logo, favicons, and `renders/` (the 11 service and work images)
- `tools/shots.html` + `tools/serve_save.py` - re-render the images: run `python3 tools/serve_save.py 8767 .` and open http://localhost:8767/tools/shots.html (dev only, not part of the site)
- `reference-teardown.md` - notes from the three reference agency sites
- `backups/` - earlier versions: v1 flat, v2 3D, v3 photoreal, v4 photoreal 3D scroll film (needs a local server: it loads three.js from a CDN), v5 light long-scroll, v6 portfolio deck

Placeholders still to replace: hello@savyy.example, social links (#), the six fictional sample brands. There are no testimonials or client logos yet: add real ones when you have them. The brief form opens the visitor's email app with the brief filled in; it doesn't send on its own.
Published version: https://claude.ai/artifact/GZ5SoHsyZUh7kqbEDCnyAB

## Personal portfolio

`portfolio/index.html` is a separate one-page personal portfolio (client servicing and social media strategy). Open it at http://localhost:8766/portfolio/

To edit it:
- In the browser: click "Edit page" in the footer (or add `?edit` to the address). Click any text to change it, add, remove or reorder projects, services and roles, and click the round avatar to upload a photo. Edits save in that browser. Click "Download page" and replace `portfolio/index.html` with the downloaded file to make them permanent.
- In code: everything on the page comes from the JSON block near the top of `portfolio/index.html` (profile, calendar, projects, services, steps, experience, contact).

Still to fill in: email, LinkedIn and phone, your start year at Red Dash Media, surname (if wanted) and a photo.
