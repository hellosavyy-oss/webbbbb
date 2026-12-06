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


## Personal portfolio (PDF)

`portfolio-pdf/Rohit-Portfolio.pdf` is a 13-page 16:9 portfolio (client servicing and social media strategy): hero, about, experience, skills, numbered project sections, testimonials, supporting documents and contact. Every word is real text, so it can be imported into Canva and edited there; the grey dashed boxes are where photos, logos, campaign visuals and documents go, and the 00 result tiles are for real figures.

`portfolio-pdf/portfolio.html` is its source. To rebuild the PDF after editing it, open it in Chrome and print to PDF (custom size 1280 x 720 px, no margins, background graphics on).
