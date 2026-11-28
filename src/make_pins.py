#!/usr/bin/env python3
"""Render photo-based Pinterest pins (1000x1500 PNG) from the article
cover photos in photos.py. Run after build.py:

    python3 src/build.py && python3 src/make_pins.py

Needs Pillow (see requirements.txt). If fonts differ on the build
machine it falls back through a list of common serif/sans fonts.
"""
import base64
import io
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from content import ARTICLES  # noqa: E402
from photos import PHOTOS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PINS = ROOT / "site" / "pins"
DOMAIN = "nookwise-home.netlify.app"
INK = (23, 20, 31)
CREAM = (251, 247, 241)
ACCENTS = [(255, 107, 74), (124, 92, 255), (25, 199, 154)]

SERIF = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
]
SANS = [
    "/usr/share/fonts/truetype/noto/NotoSans-ExtraBold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(paths, size, pil):
    for p in paths:
        if Path(p).exists():
            return pil.truetype(p, size)
    return pil.load_default()


def cover_for(slug, pil_image):
    raw = base64.b64decode(PHOTOS[slug])
    im = pil_image.open(io.BytesIO(raw)).convert("RGB")
    # centre-crop the 1600x1000 cover to the 2:3 pin ratio
    w, h = im.size
    nw = int(h * 2 / 3)
    x = (w - nw) // 2
    return im.crop((x, 0, x + nw, h)).resize((1000, 1500), pil_image.LANCZOS)


def make_pin(article, variant, headline):
    from PIL import Image, ImageDraw, ImageFont

    im = cover_for(article["slug"], Image)
    d = ImageDraw.Draw(im, "RGBA")
    kicker = (article["tag"] + " · small spaces").upper()
    fk = font(SANS, 34, ImageFont)
    lines = textwrap.wrap(headline, width=16)
    size = 92 if len(lines) <= 3 else 80
    fh = font(SERIF, size, ImageFont)
    line_h = int(size * 1.12)
    panel_h = 150 + len(lines) * line_h + 40
    top = variant % 2 == 1  # alternate panel position like the SVG pins
    y0 = 1500 - panel_h - 60 if top else 60
    d.rounded_rectangle([50, y0, 950, y0 + panel_h], radius=44, fill=INK + (242,))
    d.text((500, y0 + 62), kicker, font=fk, fill=ACCENTS[variant % 3], anchor="mm")
    y = y0 + 118
    for ln in lines:
        d.text((500, y), ln, font=fh, fill=(255, 255, 255), anchor="ma")
        y += line_h
    # domain pill
    fp = font(SANS, 30, ImageFont)
    tw = d.textlength(DOMAIN, font=fp)
    cx = 500
    py = 60 if top else 1500 - 60 - 64
    d.rounded_rectangle([cx - tw / 2 - 34, py, cx + tw / 2 + 34, py + 64], radius=32, fill=INK + (242,))
    d.text((cx, py + 32), DOMAIN, font=fp, fill=(255, 255, 255), anchor="mm")
    out = PINS / f"{article['slug']}-{variant + 1}.png"
    im.save(out, "PNG", optimize=True)
    print("pin:", out.name)


if __name__ == "__main__":
    PINS.mkdir(parents=True, exist_ok=True)
    for a in ARTICLES:
        for v, headline in enumerate(a["pins"]):
            make_pin(a, v, headline)
