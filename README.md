# Nookwise: small-space organisation site

The Pinterest → your site → Amazon "bridge" site from the guide, built for niche #1 (small-home organisation).

```
src/        generator (edit here)
  build.py    CONFIG (name, domain, your name, email…) + page templates
  content.py  articles and product picks
  art.py      original SVG illustrations and Pin designs
site/       built output: upload this folder to your host
  pins/       1000×1500 Pin images (PNG + SVG), three per article
```

## Edit and rebuild

```bash
python3 src/build.py --pins
```

Preview locally:

```bash
python3 -m http.server 8417 --directory site
```

## Before you launch
1. In `src/build.py` → `CONFIG`: set your real `author` name, `url`/`domain`, `email`, `pinterest` URL. Keep "amazon" out of every name.
2. Write 6–11 more original articles in `content.py` (the guide asks for 10–15, 1,200+ words). Ideas: under-sink, bathroom, small entryway, dorm, balcony storage, pantry, kids' rooms (written for parents).
3. Claim the site on Pinterest and paste the `p:domain_verify` value into `CONFIG["pinterest_verify"]`. Open Graph and Article meta are already in every post for Rich Pins.
4. Pin the images in `site/pins/` (different images, spaced days apart).
5. **Only after Amazon approval**, paste each SiteStripe link into its `pick(..., link="https://amzn.to/...")`. The "Check price on Amazon" button appears automatically with `rel="sponsored nofollow"`.
6. If you add analytics or a newsletter tool, name it in the privacy policy (`build.py`) and set `analytics=True`.

Already handled: the verbatim Amazon sentence in the footer and at the top of every article, the disclosure/privacy/about/contact pages, no prices, no star ratings, no Amazon images, sitemap.xml and robots.txt.
