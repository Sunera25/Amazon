# Nookwise: small-space organisation site

The Pinterest → your site → Amazon "bridge" site from the guide, built for niche #1 (small-home organisation).

```
src/        generator (edit here)
  build.py    CONFIG (name, domain, your name, email…) + page templates
  content.py  articles and product picks
  art.py      original SVG illustrations (fallback covers, Pin sources)
  photos.py   article cover photos, base64 WebP (keeps the repo text-only)
  make_pins.py  renders photo-based 1000×1500 Pin PNGs from the covers
site/       built output (Netlify publishes this folder)
  pins/       1000×1500 Pin images (PNG + SVG), three per article
```

Deployed on Netlify from this repo (`netlify.toml`): build runs
`python3 src/build.py` then `python3 src/make_pins.py`, publish dir `site`.
Contact and newsletter forms are wired to Netlify Forms.

## Edit and rebuild locally

```bash
python3 src/build.py && python3 src/make_pins.py
```

Preview locally:

```bash
python3 -m http.server 8417 --directory site
```

## Still to do
1. Write 6–11 more original articles in `content.py` (the guide asks for 10–15, 1,200+ words). Ideas: under-sink, bathroom, small entryway, dorm, balcony storage, pantry, kids' rooms (written for parents).
2. Create the Pinterest account, claim the site, and set `CONFIG["pinterest"]` plus the `p:domain_verify` value in `CONFIG["pinterest_verify"]`. Open Graph and Article meta are already in every post for Rich Pins.
3. Pin the images in `site/pins/` (different images, spaced days apart). Note: the PNG copies committed under `site/pins/` are regenerated on every Netlify build; don't hand-edit them.
4. **Only after Amazon approval**, paste each SiteStripe link into its `pick(..., link="https://amzn.to/...")`. The "Check price on Amazon" button appears automatically with `rel="sponsored nofollow"`. At the same time, update the disclosure page: the site is not yet an Associates participant, and the disclosure says so honestly.
5. If you add analytics or a newsletter tool, name it in the privacy policy (`build.py`) and set `analytics=True`.

Already handled: real author name and live URL in CONFIG, honest pre-approval disclosure wording, working Netlify forms (no demo stubs), original cover photos, no prices, no star ratings, no Amazon images, sitemap.xml and robots.txt.
