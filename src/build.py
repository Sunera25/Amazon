#!/usr/bin/env python3
"""Static site generator for Nookwise.

    python3 src/build.py           # build HTML, covers, pin SVGs into site/
    python3 src/build.py --pins    # also render pin PNGs with headless Chrome

Edit CONFIG below, then rebuild. Output goes to ../site/.
"""
import html
import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import base64  # noqa: E402

from art import cover_svg, pin_svg  # noqa: E402
from shop_art import SHOP_ART  # noqa: E402
from shop_photos import SHOP_PHOTOS  # noqa: E402
from pick_photos import PICK_PHOTOS  # noqa: E402
from pick_photos_extra import PICK_PHOTOS_EXTRA  # noqa: E402
PICK_PHOTOS.update(PICK_PHOTOS_EXTRA)
from content import ARTICLES  # noqa: E402
from photos import PHOTOS  # noqa: E402

# ------------------------------------------------------------------ CONFIG
CONFIG = dict(
    name="Nookwise",
    tagline="Small-space organisation that actually fits",
    url="https://nookwise-home.netlify.app",  # live URL (no "amazon" in it)
    domain="nookwise-home.netlify.app",
    author="Sunera Sandaruwan",
    author_bio="I'm Sunera, a writer based in Sri Lanka. I live in a small home, measure everything twice, and write the practical small-space organisation guides I couldn't find online.",
    country="Sri Lanka",
    email="sunerasandaruwan1@gmail.com",
    pinterest="https://www.pinterest.com/nookwise_home/",  # Nookwise Pinterest profile (renamed from @maisie_rowan 2026-12-17); footer link + schema sameAs
    pinterest_verify="cd75d300c18ae5cb00976d172fecc410",  # Pinterest "claim website" meta tag value
    form_endpoint="",  # e.g. a Formspree URL; empty = show a "please email" message
    newsletter_endpoint="",  # your email-list provider's form action
    analytics=True,  # Google Analytics; named in the privacy policy
    ga_id="G-N07WZRG5KQ",  # Google Analytics 4 measurement ID
    indexnow_key="f0b8869427034b3faa0d29fd6b0473c2",  # IndexNow (Bing/Yandex instant indexing); key file written by build_seo
)
AMAZON_LINE = "As an Amazon Associate I earn from qualifying purchases."
# --------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
e = html.escape

ICON = dict(
    arrow='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    ext='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/></svg>',
    theme='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    menu='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
    info='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 11v6M12 7.5v.5" stroke-linecap="round"/></svg>',
    home='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"><path d="M4 11l8-7 8 7v9H4z"/><path d="M10 20v-5h4v5"/></svg>',
    ruler='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="2" y="8" width="20" height="8" rx="2"/><path d="M6 8v3M10 8v4M14 8v3M18 8v4"/></svg>',
    key='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3"/></svg>',
    eye='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
    leaf='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15z"/><path d="M5 19l8-8"/></svg>',
)

NAV = [("index.html", "Home"), ("articles.html", "Articles"), ("shop.html", "Shop"), ("about.html", "About"), ("contact.html", "Contact")]


def head(title, desc, rel, canonical, og_type="website", image=None, extra=""):
    c = CONFIG
    img = f'{c["url"]}/{image}' if image else ""
    verify = f'<meta name="p:domain_verify" content="{e(c["pinterest_verify"])}">' if c["pinterest_verify"] else ""
    ga = ""
    if c["ga_id"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={c["ga_id"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}'
              f'gtag("js",new Date());gtag("config","{c["ga_id"]}");</script>')
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="impact-site-verification" content="0d66f6e2-52ba-4f72-ae7b-780ae755e717">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{c['url']}/{canonical}">
<meta property="og:site_name" content="{e(c['name'])}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{c['url']}/{canonical}">
{f'<meta property="og:image" content="{img}">' if img else ''}
<meta name="twitter:card" content="summary_large_image">
{verify}
{ga}
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Organization","@id":"{c['url']}/#org","name":"{e(c['name'])}","url":"{c['url']}/","description":"Renter-friendly small-space organisation guides for tiny kitchens, fridges, closets and laundry nooks.","founder":{{"@type":"Person","name":"{e(c['author'])}"}},"sameAs":["{c['pinterest']}"]}},{{"@type":"WebSite","@id":"{c['url']}/#website","url":"{c['url']}/","name":"{e(c['name'])}","publisher":{{"@id":"{c['url']}/#org"}}}}]}}</script>
{extra}
<meta name="theme-color" content="#fbf7f1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0f0d16" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{rel}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,400..700,0..100;1,9..144,400..700,0..100&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/css/style.css">
<script>try{{var t=localStorage.getItem("nw-theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<script src="{rel}assets/js/main.js" defer></script>
</head>"""


def header(rel, active, progress=False):
    links = "".join(
        f'<li><a href="{rel}{href}"{" aria-current=page" if href == active else ""}>{label}</a></li>'
        for href, label in NAV)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="cursor-glow" aria-hidden="true"></div>
{'<div class="progress" aria-hidden="true"></div>' if progress else ''}
<header class="site-header">
  <nav class="nav wrap" aria-label="Main">
    <a class="logo" href="{rel}index.html"><span class="logo-mark">{ICON['home']}</span>{CONFIG['name']}</a>
    <ul class="nav-links" id="nav-links">{links}</ul>
    <div class="nav-actions">
      <button class="icon-btn" data-theme-toggle aria-label="Toggle dark mode">{ICON['theme']}</button>
      <button class="icon-btn menu-btn" aria-label="Menu" aria-expanded="false" aria-controls="nav-links">{ICON['menu']}</button>
    </div>
  </nav>
</header>"""


def footer(rel):
    c = CONFIG
    arts = "".join(f'<li><a href="{rel}articles/{a["slug"]}.html">{e(a["short"])}</a></li>' for a in ARTICLES[:4])
    pin_li = f'<li><a href="{c["pinterest"]}" rel="noopener" target="_blank">Pinterest</a></li>' if c["pinterest"] else ""
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="logo" href="{rel}index.html"><span class="logo-mark">{ICON['home']}</span>{c['name']}</a>
        <p style="color:var(--ink-2);max-width:38ch;margin-top:14px">{e(c['tagline'])}. Honest, renter-friendly ideas for tiny kitchens, closets and laundry nooks.</p>
      </div>
      <div><h4>Read</h4><ul>{arts}</ul></div>
      <div><h4>Site</h4><ul>
        <li><a href="{rel}about.html">About</a></li>
        <li><a href="{rel}contact.html">Contact</a></li>
        <li><a href="{rel}affiliate-disclosure.html">Affiliate disclosure</a></li>
        <li><a href="{rel}privacy-policy.html">Privacy policy</a></li>
        {pin_li}
      </ul></div>
    </div>
    <div class="disclosure-line">
      <p style="margin:0">Some guides on this site may contain affiliate links, always disclosed at the top of the article. <a href="{rel}affiliate-disclosure.html">Learn more</a>.</p>
      <p style="margin:0">© <span data-year>{date.today().year}</span> {e(c['name'])}</p>
    </div>
  </div>
</footer>
</body>
</html>"""


def page(path, title, desc, body, active="", rel="", **kw):
    progress = kw.pop("progress", False)
    out = head(title, desc, rel, path, **kw) + header(rel, active, progress) + f'<main id="main">{body}</main>' + footer(rel)
    (OUT / path).parent.mkdir(parents=True, exist_ok=True)
    (OUT / path).write_text(out, encoding="utf-8")


def fmt_date(d):
    return date.fromisoformat(d).strftime("%-d %B %Y")


def card(a, rel, i=0, featured=False):
    return f"""<a class="card reveal{' featured' if featured else ''}" style="--i:{i};--c:{a['color']}" href="{rel}articles/{a['slug']}.html" data-tilt data-title="{e(a['title'].lower())}" data-tag="{e(a['tag'].lower())}" data-desc="{e(a['description'].lower())}" data-date="{a['date']}">
  <div class="card-media"><img src="{rel}assets/img/{a['slug']}.webp" alt="" loading="lazy" width="1600" height="1000"></div>
  <div class="card-body">
    <span class="tag">{a['tag']}</span>
    <h3>{e(a['title'])}</h3>
    <p>{e(a['description'])}</p>
    <span class="more">Read the guide {ICON['arrow']}</span>
  </div>
</a>"""


def blobs():
    return '<div class="blobs" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div>'


# ------------------------------------------------------------------ pages
def build_home():
    feats = card(ARTICLES[0], "", 0, featured=True) + "".join(card(a, "", i + 1) for i, a in enumerate(ARTICLES[1:]))
    topics = ["Tiny kitchens", "Fridge zones", "Laundry nooks", "Reach-in closets", "Renter-friendly", "No-drill storage", "Under-sink", "Seasonal swaps"]
    marquee = "".join(f"<span>{t}</span>" for t in topics * 2)
    body = f"""
<section class="hero">
  {blobs()}
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow reveal"><span class="dot"></span>New: the weekly fridge reset</span>
      <h1 data-split>Small home? <em>Big</em> calm.</h1>
      <p class="lede reveal" style="--i:3">Renter-friendly organisation ideas for tiny kitchens, closets and laundry nooks. Measured, honest, and nothing that costs you your deposit.</p>
      <div class="hero-ctas reveal" style="--i:4">
        <a class="btn btn-primary" href="articles.html" data-magnetic>Browse the guides {ICON['arrow']}</a>
        <a class="btn btn-ghost" href="about.html">How we choose</a>
      </div>
    </div>
    <div class="hero-photo reveal" style="--i:2">
      <img class="hero-slide active" src="assets/img/hero.webp" alt="A bright, organised tiny kitchen with clear jars and bins on open shelves" width="900" height="1080">
      <img class="hero-slide" src="assets/img/small-fridge-organization-ideas.webp" alt="An organised small fridge with clear bins" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-closet-organization-ideas.webp" alt="A tidy small closet with folded clothes and hangers" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/tiny-kitchen-organization-renters.webp" alt="A tiny kitchen with renter-friendly storage" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-laundry-room-organization.webp" alt="A small, organised laundry nook" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-bathroom-organization-ideas.webp" alt="A small, organised bathroom with over-toilet storage" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-entryway-organization-ideas.webp" alt="A tidy small entryway with a shoe cabinet and wall hooks" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-pantry-organization-ideas.webp" alt="A small pantry with clear containers and labelled baskets" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/under-bed-storage-ideas-small-bedrooms.webp" alt="Under-bed storage boxes sliding out from under a bed" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-home-office-desk-organization.webp" alt="A small tidy desk with a monitor riser and drawers" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-bedroom-organization-ideas.webp" alt="A small organised bedroom with a dresser and storage cubes" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/new-year-tidy-home-reset.webp" alt="A calm, tidy small home ready for the new year" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-living-room-organization-ideas.webp" alt="A small organised living room with a storage ottoman and baskets" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/under-sink-organization-ideas.webp" alt="An organised under-sink cabinet with sliding drawers around the pipes" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/studio-apartment-organization-ideas.webp" alt="An organised studio apartment with a shelving divider between bed and sofa zones" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/cleaning-supplies-storage-ideas.webp" alt="Cleaning supplies neatly organised on a door rack, wall rail and rolling cart" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/christmas-decoration-storage-ideas-small-homes.webp" alt="Christmas decorations packed into labelled clear bins with a wreath bag hanging on a closet door" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-linen-closet-organization-ideas.webp" alt="A tidy small linen closet with folded towels, sheet storage boxes and rolled towels" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/decluttering-small-home-checklist.webp" alt="A calm decluttered small living room with sorting bags and clear labelled storage bins" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/small-apartment-workout-storage-ideas.webp" alt="A tidy apartment workout corner with a rolled mat in a woven basket, a small gym rack and dumbbells" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/toy-storage-ideas-small-living-room.webp" alt="A tidy small living room with a neutral cube storage unit, woven toy basket and sofa" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/winter-clothes-storage-small-closet.webp" alt="A small closet with winter coats, sweater storage bins on a shelf and boots in a row" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/paper-mail-organization-small-home.webp" alt="A tidy entryway corner with a wall mail organiser, key hooks, stacked letter trays and a file box" width="900" height="1080" loading="lazy">
      <img class="hero-slide" src="assets/img/spice-storage-ideas-small-kitchen.webp" alt="A small kitchen cabinet and drawer with neatly organised spice jars in rows" width="900" height="1080" loading="lazy">
      <div class="hero-dots">
      <button class="hero-dot active" type="button" data-slide="0" aria-label="Show photo 1"></button>
      <button class="hero-dot" type="button" data-slide="1" aria-label="Show photo 2"></button>
      <button class="hero-dot" type="button" data-slide="2" aria-label="Show photo 3"></button>
      <button class="hero-dot" type="button" data-slide="3" aria-label="Show photo 4"></button>
      <button class="hero-dot" type="button" data-slide="4" aria-label="Show photo 5"></button>
      </div>
    </div>
  </div>
</section>

<script>
(function () {{
  const slides = [...document.querySelectorAll('.hero-slide')];
  const dots = [...document.querySelectorAll('.hero-dot')];
  if (!slides.length) return;
  let cur = 0, timer = null;
  function show(n) {{
    cur = (n + slides.length) % slides.length;
    slides.forEach((s, i) => s.classList.toggle('active', i === cur));
    dots.forEach((d, i) => d.classList.toggle('active', i === cur));
  }}
  function auto() {{ timer = setInterval(() => show(cur + 1), 4000); }}
  dots.forEach(d => d.addEventListener('click', () => {{ clearInterval(timer); show(+d.dataset.slide); auto(); }}));
  auto();
}})();
</script>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

<section class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="kicker">Why small spaces, why now</span><h2>Small-space searches are surging on Pinterest</h2></div>
      <p style="max-width:40ch;color:var(--ink-2);margin:0">People aren't renovating. They're looking for small, doable resets. That's what we write about.</p>
    </div>
    <div class="stats">
      <div class="stat reveal" style="--i:0;--c:var(--mint)"><div class="num" data-count="390" data-prefix="+" data-suffix="%">+390%</div><p>searches for small-space laundry room organisation</p></div>
      <div class="stat reveal" style="--i:1;--c:var(--coral)"><div class="num" data-count="375" data-prefix="+" data-suffix="%">+375%</div><p>searches for aesthetic fridge organisation</p></div>
      <div class="stat reveal" style="--i:2;--c:var(--violet)"><div class="num" data-count="175" data-prefix="+" data-suffix="%">+175%</div><p>interest in step-by-step cleaning lists by room</p></div>
    </div>
    <p class="source-note">Source: <a href="https://newsroom.pinterest.com/news/spring-trend-report-2026/" rel="noopener" target="_blank">Pinterest Spring Trend Report 2026</a>.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head reveal">
      <div><span class="kicker">Latest guides</span><h2>Start with the room that annoys you most</h2></div>
      <a class="btn btn-ghost" href="articles.html">All articles {ICON['arrow']}</a>
    </div>
    <div class="cards">{feats}</div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="section-head reveal"><div><span class="kicker">How we choose</span><h2>Useful beats pretty, every time</h2></div></div>
    <div class="bento">
      <div class="tile wide dark reveal" style="--i:0;--c:var(--sun)"><div class="ico">{ICON['ruler']}</div><h3>Measured for real small spaces</h3><p>Every guide starts with measurements: shelf clearance, gap width, door depth. Most organiser regret comes from a product that's a centimetre too big.</p></div>
      <div class="tile reveal" style="--i:1;--c:var(--mint)"><div class="ico">{ICON['key']}</div><h3>Renter-safe first</h3><p>No-drill and removable options come first. If something needs a screw, we say so.</p></div>
      <div class="tile reveal" style="--i:2;--c:var(--coral)"><div class="ico">{ICON['eye']}</div><h3>Who it's not for</h3><p>Every pick lists who should skip it. Honest beats hype.</p></div>
      <div class="tile wide reveal" style="--i:3;--c:var(--violet)"><div class="ico">{ICON['leaf']}</div><h3>Subtract before you add</h3><p>The cheapest storage is owning less. Every guide starts with a quick edit before suggesting anything to buy, and we never fake prices or ratings.</p></div>
    </div>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="cta-band reveal">
      <span class="kicker" style="color:var(--sun)">The Sunday reset</span>
      <h2>One small-space idea, every Sunday.</h2>
      <p>A short email with one doable project for the week. No spam; unsubscribe any time.</p>
      <form class="subscribe" name="newsletter" method="post" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="newsletter">
        <p class="skip" aria-hidden="true"><label>Don't fill this in <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label class="skip" for="nl-email">Email address</label>
        <input id="nl-email" type="email" name="email" placeholder="you@example.com" required autocomplete="email">
        <button class="btn" type="submit">Subscribe {ICON['arrow']}</button>
      </form>
      <p class="form-msg" role="status" aria-live="polite"></p>
    </div>
  </div>
</section>"""
    page("index.html", f"{CONFIG['name']}: {CONFIG['tagline']}",
         "Renter-friendly small-space organisation ideas for tiny kitchens, fridges, closets and laundry nooks.",
         body, active="index.html", image=f"assets/img/{ARTICLES[0]['slug']}.webp")


def build_articles_index():
    cards = "".join(card(a, "", i) for i, a in enumerate(ARTICLES))
    body = f"""
<section class="article-hero">{blobs()}
  <div class="wrap">
    <span class="kicker">Guides</span>
    <h1 data-split>Every guide, <em>one room</em> at a time.</h1>
    <p class="lede" style="color:var(--ink-2);max-width:52ch">Start with the space that annoys you most. Each guide is a plan you can finish in an afternoon.</p>
  </div>
</section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="articles-tools">
    <div class="articles-search">
      <label class="cat-label" for="articleSearch" style="margin-top:0">Search guides</label>
      <input id="articleSearch" class="articles-search-input" type="search" placeholder="Search by room, topic or keyword…" autocomplete="off">
    </div>
    <div class="articles-sort">
      <label class="cat-label" for="articleSort" style="margin-top:0">Sort by</label>
      <select id="articleSort" class="cat-select" style="margin-top:8px">
        <option value="newest" selected>Newest first</option>
        <option value="oldest">Oldest first</option>
        <option value="title">Title A–Z</option>
      </select>
    </div>
  </div>
  <p id="articlesCount" class="shop-count" role="status" aria-live="polite"></p>
  <div class="cards" id="articlesGrid">{cards}</div>
  <p id="articlesEmpty" class="articles-empty" hidden>No guides match your search. Try a room name like “kitchen” or “closet”.</p>
  <nav id="articlesPagination" class="articles-pagination" aria-label="Articles pages"></nav>
</div></section>
<script>
(function () {{
  const grid = document.getElementById('articlesGrid');
  const search = document.getElementById('articleSearch');
  const sort = document.getElementById('articleSort');
  const count = document.getElementById('articlesCount');
  const empty = document.getElementById('articlesEmpty');
  const pager = document.getElementById('articlesPagination');
  const cards = [...grid.querySelectorAll('.card')];
  const PER_PAGE = 9;
  let page = 1;
  function visible() {{
    const q = search.value.trim().toLowerCase();
    let list = cards.filter(c => !q || (c.dataset.title + ' ' + c.dataset.tag + ' ' + c.dataset.desc).includes(q));
    if (sort.value === 'newest') list.sort((a, b) => b.dataset.date.localeCompare(a.dataset.date) || a.dataset.title.localeCompare(b.dataset.title));
    else if (sort.value === 'oldest') list.sort((a, b) => a.dataset.date.localeCompare(b.dataset.date) || a.dataset.title.localeCompare(b.dataset.title));
    else list.sort((a, b) => a.dataset.title.localeCompare(b.dataset.title));
    return list;
  }}
  function render() {{
    const list = visible();
    const pages = Math.max(1, Math.ceil(list.length / PER_PAGE));
    if (page > pages) page = pages;
    const start = (page - 1) * PER_PAGE;
    const slice = list.slice(start, start + PER_PAGE);
    cards.forEach(c => {{ c.style.display = 'none'; }});
    slice.forEach(c => {{ c.style.display = ''; c.style.transitionDelay = '0s'; c.classList.add('in'); grid.appendChild(c); }});
    count.textContent = list.length ? 'Showing ' + (start + 1) + '–' + (start + slice.length) + ' of ' + list.length + (list.length === 1 ? ' article' : ' articles') : 'Showing 0 of 0 articles';
    empty.hidden = list.length !== 0;
    if (pages <= 1) {{ pager.innerHTML = ''; return; }}
    let html = '<button type="button" class="page-btn" data-page="' + (page - 1) + '"' + (page === 1 ? ' disabled' : '') + '>← Prev</button>';
    for (let i = 1; i <= pages; i++) html += '<button type="button" class="page-btn' + (i === page ? ' active' : '') + '" data-page="' + i + '"' + (i === page ? ' aria-current="page"' : '') + '>' + i + '</button>';
    html += '<button type="button" class="page-btn" data-page="' + (page + 1) + '"' + (page === pages ? ' disabled' : '') + '>Next →</button>';
    pager.innerHTML = html;
    pager.querySelectorAll('.page-btn').forEach(b => b.addEventListener('click', () => {{ page = +b.dataset.page; render(); grid.scrollIntoView({{ behavior: 'smooth', block: 'start' }}); }}));
  }}
  search.addEventListener('input', () => {{ page = 1; render(); }});
  sort.addEventListener('change', () => {{ page = 1; render(); }});
  render();
}})();
</script>"""
    page("articles.html", f"All guides · {CONFIG['name']}", "All small-space organisation guides.", body, active="articles.html")


SHOP_KEYS = ["hangers", "double-rod", "dividers", "bags", "door", "trays"]


def shop_card(p, media, i):
    btn = ""
    if p["link"]:
        btn = f'<a class="amz-btn" href="{e(p["link"])}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon {ICON["ext"]}</a>'
    return f"""<div class="shop-card reveal" style="--i:{i}">
  <div class="shop-media">{media}</div>
  <div class="shop-body">
    <span class="best">{e(p['best'])}</span>
    <h3>{e(p['name'])}</h3>
    <p>{e(p['why'])}</p>
    <p class="shop-for"><b>Great for</b> {e(p['yes'])}</p>
    {btn}
  </div>
</div>"""


SHOP_PAGES = [
    ("shop-closet.html", "small-closet-organization-ideas", "Closet", "closet organizers",
     "Shop the closet organizers from the Nookwise small closet guide: slim velvet hangers, a double hanging rod, shelf dividers, storage bags and drawer trays."),
    ("shop-fridge.html", "small-fridge-organization-ideas", "Fridge", "fridge organizers",
     "Shop the fridge organizers from the Nookwise small fridge guide: clear bins, door bins, a turntable, shelf liners, a can dispenser and labels."),
    ("shop-kitchen.html", "tiny-kitchen-organization-renters", "Kitchen", "kitchen organizers",
     "Shop the kitchen organizers from the Nookwise tiny kitchen guide: shelf risers, under-shelf baskets, a pan rack, a wall rail and an under-sink organizer."),
    ("shop-laundry.html", "small-laundry-room-organization", "Laundry", "laundry organizers",
     "Shop the laundry organizers from the Nookwise small laundry guide: an over-the-washer shelf, a slim rolling cart, a divided hamper, a drying rack and storage jars."),
    ("shop-bathroom.html", "small-bathroom-organization-ideas", "Bathroom", "bathroom organizers",
     "Shop the bathroom organizers from the Nookwise small bathroom guide: an over-toilet cabinet, shower caddies, no-drill shelves, a slim cabinet and a towel rack."),
    ("shop-entryway.html", "small-entryway-organization-ideas", "Entryway", "entryway organizers",
     "Shop the entryway organizers from the Nookwise small entryway guide: a slim shoe cabinet, wall hooks, a key and mail station, a shoe bench and an umbrella stand."),
    ("shop-pantry.html", "small-pantry-organization-ideas", "Pantry", "pantry organizers",
     "Shop the pantry organizers from the Nookwise small pantry guide: airtight containers, a tiered rack, a door organiser, a turntable, baskets and labels."),
    ("shop-underbed.html", "under-bed-storage-ideas-small-bedrooms", "Under-bed", "under-bed storage",
     "Shop the under-bed storage from the Nookwise under-bed guide: soft bags, vacuum bags, rolling frames, a shoe organiser, garment bags and a hard tote."),
    ("shop-desk.html", "small-home-office-desk-organization", "Desk", "desk organizers",
     "Shop the desk organizers from the Nookwise small desk guide: bamboo drawers, a monitor riser, wall files, drawer trays, paper trays and a cable box."),
    ("shop-bedroom.html", "small-bedroom-organization-ideas", "Bedroom", "bedroom organizers",
     "Shop the bedroom organizers from the Nookwise small bedroom guide: drawer dividers, a bedside caddy, a clip-on shelf, jewellery storage, cubes and a vanity spinner."),
    ("shop-living-room.html", "small-living-room-organization-ideas", "Living room", "living room organizers",
     "Shop the living room organizers from the Nookwise small living room guide: a storage ottoman, woven baskets, a sofa caddy, a blanket ladder, a C-shaped side table and under-sofa storage."),
    ("shop-under-sink.html", "under-sink-organization-ideas", "Under-sink", "under-sink organizers",
     "Shop the under-sink organizers from the Nookwise under-sink guide: sliding drawers, an expandable shelf that fits around pipes, clear stackable drawers, a door basket, spray bottle hangers and turntables."),
    ("shop-studio.html", "studio-apartment-organization-ideas", "Studio apartment", "studio apartment organizers",
     "Shop the studio apartment organizers from the Nookwise studio guide: a shelving room divider, a lift-top storage ottoman, an over-door organiser, a rolling cart, under-bed boxes and a pegboard."),
    ("shop-cleaning.html", "cleaning-supplies-storage-ideas", "Cleaning", "cleaning supplies organizers",
     "Shop the cleaning supplies organizers from the Nookwise cleaning storage guide: an over-door organiser, broom grippers, an under-sink sliding organiser, a rolling cart, a vacuum stand and a cleaning caddy."),
    ("shop-holiday-storage.html", "christmas-decoration-storage-ideas-small-homes", "Holiday storage", "Christmas decoration storage",
     "Shop the Christmas decoration storage from the Nookwise holiday storage guide: clear latching bins, a divided ornament box, light storage reels, a tree storage bag, a wreath bag and a gift wrap organiser."),
    ("shop-linen-closet.html", "small-linen-closet-organization-ideas", "Linen closet", "linen closet organizers",
     "Shop the linen closet organizers from the Nookwise linen closet guide: stackable shelf baskets, sheet storage boxes, a rolled towel rack, an over-door organiser, vacuum bags and acrylic shelf dividers."),
    ("shop-decluttering.html", "decluttering-small-home-checklist", "Decluttering", "decluttering organizers",
     "Shop the decluttering organizers from the Nookwise decluttering checklist: colour-coded sorting bags, clear latch bins, a label maker, rolling under-bed storage, drawer trays and a rattan cable box."),    ("shop-workout-storage.html", "small-apartment-workout-storage-ideas", "Workout storage", "workout storage organizers",
     "Shop the workout storage from the Nookwise home gym corner guide: a wall mat holder, a 3-tier gym rack with hooks, fabric resistance bands, a woven basket, adjustable dumbbells and a foldable mat."),
    ("shop-toy-storage.html", "toy-storage-ideas-small-living-room", "Toy storage", "toy storage organizers",
     "Shop the toy storage from the Nookwise small living room guide: a neutral cube unit with bins, a woven toy basket, clear stackable bins, a stuffed animal hammock, a rolling cart and a forward-facing book shelf."),
    ("shop-winter-clothes.html", "winter-clothes-storage-small-closet", "Winter clothes", "winter clothes storage organizers",
     "Shop the winter clothes storage from the Nookwise small closet guide: hanging vacuum bags, sweater bins with clear windows, a hanging boot rack, door pocket organiser, compression packing cubes and hanging shelves."),
    ("shop-paper-mail.html", "paper-mail-organization-small-home", "Paper & mail", "paper and mail organizers",
     "Shop the paper and mail organizers from the Nookwise guide: a wall mail organiser with key hooks, a vertical file sorter, an accordion file, a compact shredder, a document file box and stackable letter trays."),
    ("shop-spice-storage.html", "spice-storage-ideas-small-kitchen", "Spice storage", "spice storage organizers",
     "Shop the spice storage from the Nookwise small kitchen guide: an expandable tiered rack, an acrylic drawer insert, magnetic spice tins, uniform glass jars with labels, an over-door rack and a pull-out cabinet rack."),
]


def build_shop():
    """Category shop pages: a visual grid of the wired picks from each guide."""
    shop_dir = OUT / "assets" / "img" / "shop"
    shop_dir.mkdir(parents=True, exist_ok=True)
    for key in SHOP_KEYS:
        (shop_dir / f"{key}.svg").write_text(SHOP_ART[key](), encoding="utf-8")
        if key in SHOP_PHOTOS:
            (shop_dir / f"{key}.webp").write_bytes(base64.b64decode(SHOP_PHOTOS[key]))
    others = " · ".join(f'<a href="{f}">{e(n)} organizers</a>' for f, _, n, _, _ in SHOP_PAGES)
    for fname, slug, name, label, desc in SHOP_PAGES:
        a = next(x for x in ARTICLES if x["slug"] == slug)
        cards = ""
        for i, (k, p) in enumerate(a["picks"].items()):
            if slug == "small-closet-organization-ideas":
                key = SHOP_KEYS[i]
                if key in SHOP_PHOTOS:
                    media = f'<img src="assets/img/shop/{key}.webp" alt="Photo: {e(p["name"])}" loading="lazy" width="900" height="600">'
                else:
                    media = f'<img src="assets/img/shop/{key}.svg" alt="Illustration: {e(p["name"])}" loading="lazy" width="800" height="600">'
            else:
                media = f'<img src="assets/img/picks/{slug}-{k}.webp" alt="Photo: {e(p["name"])}" loading="lazy" width="900" height="600">'
            cards += shop_card(p, media, i)
        body = f"""
<section class="article-hero">{blobs()}
  <div class="wrap">
    <span class="kicker">Shop by category</span>
    <h1 data-split>{e(name)} <em>organizers</em></h1>
    <p class="lede" style="color:var(--ink-2);max-width:52ch">The exact products from our {e(name.lower())} guide, in one place. Prices aren't shown here because they change daily — each button shows the current price on Amazon.</p>
  </div>
</section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="disclosure-box">{ICON['info']}<p>This page contains affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. {AMAZON_LINE} <a href="affiliate-disclosure.html">Read the full disclosure</a>.</p></div>
  <div class="shop-grid">{cards}</div>
  <p style="margin-top:28px;color:var(--ink-2)">Photos are our own AI-generated images of each item type — you'll see the manufacturer's product photos on Amazon. Want the plan behind these picks? Read the full guide: <a href="articles/{a['slug']}.html">{e(a['title'])}</a>.</p>
  <p style="color:var(--ink-2)">More categories: {others}.</p>
</div></section>"""
        page(fname, f"Shop {label} · {CONFIG['name']}", desc,
             body, active="shop.html", image=f"assets/img/{a['slug']}.webp")


def render_pick(p, img=""):
    btn = ""
    if p["link"]:
        btn = f'<a class="amz-btn" href="{e(p["link"])}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon {ICON["ext"]}</a>'
    media = f'<div class="pick-media"><img src="{img}" alt="Photo: {e(p["name"])}" loading="lazy" width="900" height="600"></div>' if img else ""
    return f"""<div class="pick reveal">
  {media}
  <div class="pick-head"><span class="pick-num">{p['n']}</span><div><span class="best">{e(p['best'])}</span><h3>{e(p['name'])}</h3></div></div>
  <p>{e(p['why'])}</p>
  <div class="pick-grid"><div class="yes"><b>Great for</b>{e(p['yes'])}</div><div class="no"><b>Skip if</b>{e(p['no'])}</div></div>
  {btn}
</div>"""


def build_article(a):
    c = CONFIG
    rel = "../"
    url = f"{c['url']}/articles/{a['slug']}.html"
    toc = "".join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in a["sections"])
    if a["slug"] == "small-closet-organization-ideas":
        picks = {}
        for i, (k, v) in enumerate(a["picks"].items()):
            key = SHOP_KEYS[i]
            ext = "webp" if key in SHOP_PHOTOS else "svg"
            picks[k] = render_pick(v, f"{rel}assets/img/shop/{key}.{ext}")
    elif a["slug"] in PICK_PHOTOS:
        pp = PICK_PHOTOS[a["slug"]]
        picks = {k: (render_pick(v, f"{rel}assets/img/picks/{a['slug']}-{k}.webp") if k in pp else render_pick(v))
                 for k, v in a["picks"].items()}
    else:
        picks = {k: render_pick(v) for k, v in a["picks"].items()}
    sections = "".join(f'<h2 id="{sid}">{e(h)}</h2>' + body.format(**picks) for sid, h, body in a["sections"])
    pin_png = OUT / "pins" / f"{a['slug']}-1.png"
    pin_rel = f"pins/{a['slug']}-1.{'png' if pin_png.exists() else 'svg'}"
    pin_url = (f"https://www.pinterest.com/pin/create/button/?url={html.escape(url, quote=True)}"
               f"&media={c['url']}/{pin_rel}&description={html.escape(a['pins'][0], quote=True)}")
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": a["title"],
        "description": a["description"], "datePublished": a["date"], "dateModified": a["date"],
        "author": {"@type": "Person", "name": c["author"]},
        "publisher": {"@type": "Organization", "name": c["name"]},
        "image": f"{c['url']}/assets/img/{a['slug']}.webp", "mainEntityOfPage": url,
    })
    extra = f"""<meta property="article:published_time" content="{a['date']}">
<meta property="article:author" content="{e(c['author'])}">
<script type="application/ld+json">{ld}</script>"""
    body = f"""
<article>
<header class="article-hero">{blobs()}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{rel}index.html">Home</a> / <a href="{rel}articles.html">Guides</a> / {a['tag']}</nav>
    <span class="tag" style="--c:{a['color']}">{a['tag']}</span>
    <h1 data-split>{e(a['title'])}</h1>
    <div class="meta"><span class="avatar" aria-hidden="true"></span><span>By {e(c['author'])}</span><span>·</span><time datetime="{a['date']}">{fmt_date(a['date'])}</time><span>·</span><span>{a['minutes']} min read</span></div>
  </div>
</header>
<div class="wrap">
  <div class="article-cover reveal"><img src="{rel}assets/img/{a['slug']}.webp" alt="Photo: {e(a['short'])}" width="1600" height="1000"></div>
  <div class="article-layout">
    <aside class="toc" aria-label="On this page"><h4>On this page</h4><ol>{toc}</ol></aside>
    <div class="prose">
      <div class="disclosure-box">{ICON['info']}<p>{('This post contains affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. ' + AMAZON_LINE + ' ') if any(p['link'] for p in a['picks'].values()) else 'This post may contain affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. '}<a href="{rel}affiliate-disclosure.html">Read the full disclosure</a>.</p></div>
      {a['intro']}
      {sections}
      <div class="share">
        <span>Save it for later:</span>
        <a class="btn btn-primary" href="{pin_url}" target="_blank" rel="noopener">Save to Pinterest {ICON['arrow']}</a>
        <button class="btn btn-ghost" type="button" data-copy>Copy link</button>
      </div>
    </div>
  </div>
</div>
</article>
<section class="section"><div class="wrap">
  <div class="section-head reveal"><div><span class="kicker">Keep going</span><h2>More small-space guides</h2></div></div>
  <div class="cards">{''.join(card(o, rel, i) for i, o in enumerate(x for x in ARTICLES if x is not a))}</div>
</div></section>"""
    page(f"articles/{a['slug']}.html", f"{a['title']} · {c['name']}", a["description"], body,
         rel=rel, active="articles.html", og_type="article", image=f"assets/img/{a['slug']}.webp",
         extra=extra, progress=True)


def simple_page(path, title, desc, h1, inner, active=""):
    body = f"""<section class="page">{blobs()}<div class="wrap"><div class="prose">
<span class="kicker">{e(CONFIG['name'])}</span><h1 data-split>{h1}</h1>{inner}</div></div></section>"""
    page(path, f"{title} · {CONFIG['name']}", desc, body, active=active)


def build_static_pages():
    c = CONFIG
    simple_page("about.html", "About", f"About {c['name']} and how we choose what to recommend.", "Hi, I'm <em>" + e(c["author"]) + "</em>.", f"""
<p class="lede" style="font-size:1.2rem">{e(c['author_bio'])}</p>
<p>{e(c['name'])} started because every organisation idea I found online assumed a walk-in pantry and a spare room. I have neither. What I do have is a tape measure and a lot of opinions about bins.</p>
<h2>What you'll find here</h2>
<ul>
<li><strong>Room-by-room guides</strong> for tiny kitchens, fridges, closets, bathrooms and laundry nooks.</li>
<li><strong>Renter-friendly ideas first</strong>: no-drill, removable, take-it-with-you.</li>
<li><strong>Honest picks</strong> that always say who a product is <em>not</em> for.</li>
</ul>
<h2>How recommendations work</h2>
<p>I recommend product <em>types</em> based on fit, materials and how they work in a small space. I don't publish prices or star ratings, because they change constantly and you should see the current ones on the retailer's own page. When I link to a product, it may be an affiliate link. That never changes what I recommend. <a href="affiliate-disclosure.html">Read the full disclosure</a>.</p>
<h2>Say hello</h2>
<p>Questions, corrections or a tiny space you'd like help with? <a href="contact.html">Get in touch</a>. I read everything.</p>""", active="about.html")

    simple_page("contact.html", "Contact", f"Contact {c['name']}.", "Let's <em>talk</em> small spaces.", f"""
<p>Email me at <a href="mailto:{c['email']}">{c['email']}</a> or use the form below. I usually reply within a few days.</p>
<form class="form" name="contact" method="post" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="contact">
  <p class="skip" aria-hidden="true"><label>Don't fill this in <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
  <label>Name<input name="name" required autocomplete="name"></label>
  <label>Email<input type="email" name="email" required autocomplete="email"></label>
  <label>Message<textarea name="message" required></textarea></label>
  <button class="btn btn-primary" type="submit" style="justify-self:start">Send message {ICON['arrow']}</button>
  <p class="form-msg" role="status" aria-live="polite"></p>
</form>
<p style="font-size:.9rem;color:var(--muted)">I don't accept payment for coverage. Brand pitches are welcome, but they don't buy a recommendation.</p>""", active="contact.html")

    simple_page("affiliate-disclosure.html", "Affiliate disclosure", "How affiliate links work on this site.", "Affiliate <em>disclosure</em>", f"""
<p>{e(c['name'])} is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. As an Amazon Associate I earn from qualifying purchases. Articles that contain Amazon affiliate links carry that line at the top, before the first link. I may also join other affiliate programs, and will update this page when I do.</p>
<h2>In plain English</h2>
<ul>
<li>Some links on this site are affiliate links. If you click one and buy something, I may earn a small commission.</li>
<li><strong>It costs you nothing extra.</strong> The price is the same whether you use my link or not.</li>
<li>Commissions help pay for hosting and the time it takes to write these guides.</li>
<li>Recommendations are my own. I don't accept payment to include a product, and I'll always tell you who a product isn't right for.</li>
<li>Every article with affiliate links says so at the top, before the first link.</li>
</ul>
<h2>Prices and availability</h2>
<p>I don't show prices or ratings on this site. Product prices and availability are accurate as of the date and time indicated on the retailer's page and are subject to change. Always check the retailer's page before you buy.</p>
<h2>Pinterest</h2>
<p>Pins that promote content containing affiliate links are labelled as such. Pins link to articles on this website, not directly to retailers.</p>
<p>Questions? <a href="contact.html">Contact me</a>.</p>""")

    today = fmt_date(date.today().isoformat())
    simple_page("privacy-policy.html", "Privacy policy", "How this site handles your data and cookies.", "Privacy <em>policy</em>", f"""
<p><em>Last updated {today}.</em></p>
<p>This policy explains what information {e(c['name'])} ("I", "this site") collects, how it's used, and your choices. Questions go to <a href="mailto:{c['email']}">{c['email']}</a>.</p>
<h2>Information I collect</h2>
<ul>
<li><strong>Information you send me</strong>: your name, email and message when you use the contact form or email me, and your email address if you join the newsletter.</li>
<li><strong>Technical data</strong>: like most websites, the hosting provider automatically logs basic information such as IP address, browser type and pages visited, for security and to keep the site running.</li>
<li><strong>Preferences</strong>: this site stores your light or dark theme choice in your browser's local storage. It never leaves your device.</li>
</ul>
<h2>Cookies and third parties</h2>
<p>This site uses affiliate links, including links to Amazon. <strong>Amazon and other third parties may place and read cookies on your browser, or use web beacons, to collect information</strong> as a result of you clicking an affiliate link or using this site. They use it to attribute purchases and for their own purposes as described in their privacy policies.</p>
<ul>
<li><strong>Amazon</strong>: see Amazon's Privacy Notice and Cookies Notice on amazon.com.</li>
<li><strong>Pinterest</strong>: if you use a "Save to Pinterest" link, Pinterest's privacy policy applies on their site.</li>
<li><strong>Netlify</strong>: this site is hosted on Netlify, and the contact and newsletter forms are processed by Netlify Forms. Form submissions are stored there so I can read and reply to them.</li>
<li><strong>Google Fonts</strong>: fonts are loaded from Google's servers, which receive your IP address to deliver them.</li>
<li><strong>Analytics</strong>: {'this site uses Google Analytics to count visits and see which pages are popular. Google sets cookies and reports anonymous, aggregated statistics.' if c['analytics'] else "this site doesn't currently use analytics. If that changes, the tool will be named here before it's added."}</li>
</ul>
<h2>How I use information</h2>
<p>To reply to messages, send the newsletter you asked for, keep the site secure, and understand which guides are useful. I don't sell your personal information.</p>
<h2>Your choices</h2>
<ul>
<li>You can block or delete cookies in your browser settings. The site will still work.</li>
<li>Every newsletter email has an unsubscribe link.</li>
<li>You can ask me to access, correct or delete the personal information I hold about you by emailing {c['email']}. Depending on where you live (for example the UK/EU under GDPR, or California under the CCPA), you may have additional rights. I'll honour them.</li>
</ul>
<h2>Children</h2>
<p>This site is written for adults and isn't directed at children under 13. I don't knowingly collect their information.</p>
<h2>Changes</h2>
<p>I'll update this page if anything changes, and change the date at the top.</p>""")

    (OUT / "404.html").write_text(head("Not found", "Page not found", "/", "404.html") + header("/", "") + f"""
<main id="main"><section class="page" style="text-align:center">{blobs()}<div class="wrap">
<h1 data-split>This shelf is <em>empty</em>.</h1><p style="color:var(--ink-2)">The page you're looking for has moved or never existed.</p>
<a class="btn btn-primary" href="/index.html">Back home {ICON['arrow']}</a></div></section></main>""" + footer("/"), encoding="utf-8")


def build_assets():
    img = OUT / "assets" / "img"
    pins = OUT / "pins"
    img.mkdir(parents=True, exist_ok=True)
    pins.mkdir(parents=True, exist_ok=True)
    # Favicon = Pinterest profile mark (Modern 1 gradient house, chosen 2026-12-17)
    (img / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop stop-color="#ff6b4a"/><stop offset="1" stop-color="#7c5cff"/></linearGradient></defs>'
        '<rect width="64" height="64" rx="14" fill="url(#g)"/>'
        '<path d="M16 48V30l16-14 16 14v18" fill="none" stroke="#fbf7f1" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M27 48V38a5 5 0 0 1 10 0v10" fill="none" stroke="#fbf7f1" stroke-width="3.2" stroke-linecap="round"/>'
        '<circle cx="43.5" cy="22.5" r="2.6" fill="#ffc23d"/></svg>')
    picks_dir = img / "picks"
    picks_dir.mkdir(exist_ok=True)
    for slug, pp in PICK_PHOTOS.items():
        for k, b64 in pp.items():
            (picks_dir / f"{slug}-{k}.webp").write_bytes(base64.b64decode(b64))
    for a in ARTICLES:
        (img / f"{a['slug']}.svg").write_text(cover_svg(a["scene"], a["short"]))
        if a["slug"] in PHOTOS:
            (img / f"{a['slug']}.webp").write_bytes(base64.b64decode(PHOTOS[a["slug"]]))
        for v, headline in enumerate(a["pins"]):
            (pins / f"{a['slug']}-{v+1}.svg").write_text(
                pin_svg(a["scene"], a["tag"] + " · small spaces", headline, CONFIG["domain"], v))

    if "hero" in PHOTOS:
        (img / "hero.webp").write_bytes(base64.b64decode(PHOTOS["hero"]))


def render_pins_png():
    """Rasterise pins at 1000x1500 with headless Chrome so fonts render exactly."""
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        print("Chrome not found; skipping PNG pins.")
        return
    pins = OUT / "pins"
    tmp = ROOT / "src" / ".pinwrap.html"
    for svg in sorted(pins.glob("*.svg")):
        tmp.write_text(f"""<!doctype html><html><head>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Manrope:wght@700;800&display=block" rel="stylesheet">
<style>html,body{{margin:0;width:1000px;height:1500px;overflow:hidden}}svg{{display:block}}</style></head>
<body>{svg.read_text()}</body></html>""")
        png = svg.with_suffix(".png")
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=4000",
                        f"--screenshot={png}", "--window-size=1000,1500", tmp.as_uri()],
                       check=False, capture_output=True)
        print("pin:", png.name, "ok" if png.exists() else "FAILED")
    tmp.unlink(missing_ok=True)



SUBCATS = {
    "small-closet-organization-ideas": ["Hangers", "Closet rods", "Shelf dividers", "Storage bags", "Door organisers", "Drawer organisers"],
    "small-fridge-organization-ideas": ["Storage bins", "Door bins", "Turntables", "Shelf liners", "Can dispensers", "Labels"],
    "tiny-kitchen-organization-renters": ["Shelf risers", "Hanging baskets", "Pan and lid racks", "Wall rails", "Door organisers", "Under-sink organisers"],
    "small-laundry-room-organization": ["Over-washer shelves", "Rolling carts", "Hampers", "Drying racks", "Machine-top mats", "Storage jars"],
    "small-bathroom-organization-ideas": ["Over-toilet storage", "Shower caddies", "Adhesive shelves", "Slim cabinets", "Counter organisers", "Towel racks"],
    "small-entryway-organization-ideas": ["Shoe cabinets", "Coat racks", "Key & mail holders", "Shoe benches", "Shoe boxes", "Umbrella stands"],
    "small-pantry-organization-ideas": ["Airtight containers", "Tiered racks", "Door organisers", "Turntables", "Baskets", "Labels"],
    "under-bed-storage-ideas-small-bedrooms": ["Storage bags", "Vacuum bags", "Rolling storage", "Garment bags", "Shoe organisers", "Storage totes"],
    "small-home-office-desk-organization": ["Desktop drawers", "Cable boxes", "Monitor risers", "Wall files", "Drawer trays", "Paper trays"],
    "small-bedroom-organization-ideas": ["Drawer dividers", "Bedside caddies", "Jewellery organisers", "Storage cubes", "Vanity organisers", "Clip-on shelves"],
    "small-living-room-organization-ideas": ["Storage ottomans", "Storage baskets", "Sofa caddies", "Blanket ladders", "Side tables", "Under-sofa storage"],
    "under-sink-organization-ideas": ["Sliding drawers", "Expandable shelves", "Stackable drawers", "Door baskets", "Spray bottle holders", "Turntables"],
    "studio-apartment-organization-ideas": ["Room dividers", "Storage ottomans", "Door organisers", "Rolling carts", "Under-bed storage", "Pegboards"],
    "cleaning-supplies-storage-ideas": ["Door organisers", "Broom holders", "Under-sink organisers", "Rolling carts", "Vacuum stands", "Cleaning caddies"],
    "christmas-decoration-storage-ideas-small-homes": ["Storage bins", "Ornament boxes", "Light storage", "Tree bags", "Wreath bags", "Gift wrap organisers"],
    "small-linen-closet-organization-ideas": ["Shelf baskets", "Sheet storage boxes", "Towel racks", "Door organisers", "Vacuum bags", "Shelf dividers"],
    "decluttering-small-home-checklist": ["Sorting bags", "Storage bins", "Label makers", "Under-bed storage", "Drawer trays", "Cable boxes"],
    "small-apartment-workout-storage-ideas": ["Mat holders", "Gym racks", "Resistance bands", "Storage baskets", "Adjustable dumbbells", "Foldable mats"],
    "toy-storage-ideas-small-living-room": ["Cube storage", "Toy baskets", "Clear bins", "Stuffed animal hammocks", "Rolling carts", "Book shelves"],
    "winter-clothes-storage-small-closet": ["Hanging vacuum bags", "Sweater bins", "Boot racks", "Door pocket organisers", "Compression cubes", "Hanging shelves"],
    "paper-mail-organization-small-home": ["Mail organisers", "File sorters", "Accordion files", "Shredders", "File boxes", "Letter trays"],
    "spice-storage-ideas-small-kitchen": ["Tiered spice racks", "Drawer inserts", "Magnetic tins", "Spice jars", "Door spice racks", "Pull-out racks"],
}
SHOP_CATS = [("closet", "Closet", "small-closet-organization-ideas"),
             ("fridge", "Fridge", "small-fridge-organization-ideas"),
             ("kitchen", "Kitchen", "tiny-kitchen-organization-renters"),
             ("laundry", "Laundry", "small-laundry-room-organization"),
             ("bathroom", "Bathroom", "small-bathroom-organization-ideas"),
             ("entryway", "Entryway", "small-entryway-organization-ideas"),
             ("pantry", "Pantry", "small-pantry-organization-ideas"),
             ("underbed", "Under-bed", "under-bed-storage-ideas-small-bedrooms"),
             ("desk", "Desk", "small-home-office-desk-organization"),
             ("bedroom", "Bedroom", "small-bedroom-organization-ideas"),
             ("livingroom", "Living room", "small-living-room-organization-ideas"),
             ("undersink", "Under-sink", "under-sink-organization-ideas"),
             ("studio", "Studio apartment", "studio-apartment-organization-ideas"),
             ("cleaning", "Cleaning", "cleaning-supplies-storage-ideas"),
             ("holiday", "Holiday storage", "christmas-decoration-storage-ideas-small-homes"),
             ("linen", "Linen closet", "small-linen-closet-organization-ideas"),
             ("declutter", "Decluttering", "decluttering-small-home-checklist"),
             ("workout", "Workout storage", "small-apartment-workout-storage-ideas"),
             ("toys", "Toy storage", "toy-storage-ideas-small-living-room"),
             ("winter", "Winter clothes", "winter-clothes-storage-small-closet"),
             ("paper", "Paper & mail", "paper-mail-organization-small-home"),
             ("spices", "Spice storage", "spice-storage-ideas-small-kitchen")]


def build_shop_all():
    """One shop page: category dropdown + subcategory tick boxes (all ticked by default)."""
    cards = ""
    for cat, label, slug in SHOP_CATS:
        a = next(x for x in ARTICLES if x["slug"] == slug)
        for i, (k, p) in enumerate(a["picks"].items()):
            if slug == "small-closet-organization-ideas":
                key = SHOP_KEYS[i]
                if key in SHOP_PHOTOS:
                    media = f'<img src="assets/img/shop/{key}.webp" alt="Photo: {e(p["name"])}" loading="lazy" width="900" height="600">'
                else:
                    media = f'<img src="assets/img/shop/{key}.svg" alt="Illustration: {e(p["name"])}" loading="lazy" width="800" height="600">'
            else:
                media = f'<img src="assets/img/picks/{slug}-{k}.webp" alt="Photo: {e(p["name"])}" loading="lazy" width="900" height="600">'
            card_html = shop_card(p, media, i)
            card_html = card_html.replace('<div class="shop-card reveal"',
                                          f'<div class="shop-card reveal" data-cat="{cat}" data-sub="{e(SUBCATS[slug][i])}"', 1)
            cards += card_html
    options = '<option value="all">All categories</option>' + "".join(
        f'<option value="{c}">{l}</option>' for c, l, _ in SHOP_CATS)
    subs_json = json.dumps({c: SUBCATS[s] for c, _, s in SHOP_CATS})
    body = f"""
<section class="article-hero">{blobs()}
  <div class="wrap">
    <span class="kicker">Shop</span>
    <h1 data-split>Shop <em>organisers</em></h1>
    <p class="lede" style="color:var(--ink-2);max-width:56ch">Every product from our guides in one place. Choose a category from the dropdown, then tick the types you want on the right — everything is ticked by default. Prices aren't shown here because they change daily; each button shows the current price on Amazon.</p>
    <label class="cat-label" for="catSelect">Category</label>
    <select id="catSelect" class="cat-select">{options}</select>
  </div>
</section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="disclosure-box">{ICON['info']}<p>This page contains affiliate links. If you buy through them, I may earn a small commission at no extra cost to you. {AMAZON_LINE} <a href="affiliate-disclosure.html">Read the full disclosure</a>.</p></div>
  <div class="shop-layout">
    <aside class="filter-panel"><h3 style="margin-top:0">Types</h3><div id="subPanel"></div></aside>
    <div>
      <p id="shopCount" class="shop-count"></p>
      <div class="shop-grid" style="margin-top:10px">{cards}</div>
    </div>
  </div>
  <p style="margin-top:28px;color:var(--ink-2)">Photos are our own AI-generated images of each item type — you'll see the manufacturer's product photos on Amazon.</p>
</div></section>
<script>
const SUBS = {subs_json};
const CATNAMES = {{"closet": "Closet", "fridge": "Fridge", "kitchen": "Kitchen", "laundry": "Laundry"}};
const sel = document.getElementById('catSelect');
const panel = document.getElementById('subPanel');
const cards = [...document.querySelectorAll('.shop-card')];
const count = document.getElementById('shopCount');
function renderPanel() {{
  const layout = document.querySelector('.shop-layout');
  if (sel.value === 'all') {{ panel.innerHTML = ''; layout.classList.add('no-filter'); return; }}
  layout.classList.remove('no-filter');
  const cats = [sel.value];
  panel.innerHTML = cats.map(c => '<div class="sub-group"><h4>' + CATNAMES[c] + '</h4>' +
    SUBS[c].map(s => '<label class="sub-check"><input type="checkbox" data-cat="' + c + '" value="' + s + '" checked> ' + s + '</label>').join('') + '</div>').join('');
  panel.querySelectorAll('input').forEach(cb => cb.addEventListener('change', apply));
}}
function apply() {{
  const checked = new Set([...panel.querySelectorAll('input:checked')].map(cb => cb.dataset.cat + '|' + cb.value));
  let n = 0;
  cards.forEach(card => {{
    const show = (sel.value === 'all' || card.dataset.cat === sel.value) && (sel.value === 'all' || checked.has(card.dataset.cat + '|' + card.dataset.sub));
    card.style.display = show ? '' : 'none';
    if (show) n++;
  }});
  count.textContent = 'Showing ' + n + (n === 1 ? ' product' : ' products');
}}
sel.addEventListener('change', () => {{ renderPanel(); apply(); }});
renderPanel(); apply();
</script>"""
    page("shop.html", f"Shop organisers · {CONFIG['name']}",
         "Shop all Nookwise organisers in one place: closet, fridge, kitchen and laundry storage picks with a category dropdown and type filters.",
         body, active="shop.html", image="assets/img/hero.webp")


def build_seo():
    c = CONFIG
    latest = max(a["date"] for a in ARTICLES)
    entries = [(u, latest) for u in
               ["index.html", "articles.html", "shop.html", "about.html",
                "contact.html", "affiliate-disclosure.html",
                "privacy-policy.html"]]
    entries += [(fname, latest) for fname, *_ in SHOP_PAGES]
    entries += [(f"articles/{a['slug']}.html", a["date"]) for a in ARTICLES]
    sm = "".join(f"<url><loc>{c['url']}/{u}</loc><lastmod>{d}</lastmod></url>"
                 for u, d in entries)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {c['url']}/sitemap.xml\n")
    if c.get("indexnow_key"):
        (OUT / f"{c['indexnow_key']}.txt").write_text(c["indexnow_key"])


if __name__ == "__main__":
    build_assets()
    if "--pins" in sys.argv:
        render_pins_png()
    build_home()
    build_articles_index()
    build_shop()
    build_shop_all()
    for art in ARTICLES:
        build_article(art)
    build_static_pages()
    build_seo()
    print(f"Built {len(ARTICLES)} articles into {OUT}")
