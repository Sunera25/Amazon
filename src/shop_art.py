"""Original per-product illustrations for the shop category pages.

Drawn here in the site palette, one per pick, so the shop grid can show a
picture of each item type without using Amazon product photos.
"""

CORAL, VIOLET, MINT, SUN, INK, CREAM = "#ff6b4a", "#7c5cff", "#19c79a", "#ffc23d", "#17141f", "#fbf7f1"


def _wrap(k, a, b, inner):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" role="img">
<defs><linearGradient id="bg-{k}" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>
<rect width="800" height="600" fill="url(#bg-{k})"/>
<circle cx="90" cy="100" r="150" fill="#fff" opacity=".16"/>
<circle cx="730" cy="520" r="190" fill="#fff" opacity=".10"/>
{inner}</svg>"""


def _hanger(cx, cy, color, shirt):
    return f"""<g stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round">
<path d="M{cx} {cy-58} a14 14 0 1 1 14 14" fill="none"/>
<path d="M{cx+12} {cy-44} L{cx-95} {cy+38} Q{cx} {cy+16} {cx+95} {cy+38} Z" fill="{color}"/></g>
<path d="M{cx-88} {cy+30} L{cx-52} {cy+18} L{cx-52} {cy+150} L{cx+52} {cy+150} L{cx+52} {cy+18} L{cx+88} {cy+30} L{cx+40} {cy-6} Q{cx} {cy+10} {cx-40} {cy-6} Z" fill="{shirt}"/>"""


def hangers():
    inner = f"""<rect x="60" y="118" width="680" height="14" rx="7" fill="{INK}"/>
{_hanger(190, 210, VIOLET, CORAL)}
{_hanger(400, 210, INK, MINT)}
{_hanger(610, 210, VIOLET, SUN)}
<rect x="120" y="470" width="560" height="18" rx="9" fill="#fff" opacity=".5"/>"""
    return _wrap("hangers", "#ffd8c8", "#c9bcff", inner)


def double_rod():
    shirts = ""
    for i, c in enumerate([CORAL, SUN, VIOLET]):
        x = 430 + i * 105
        shirts += f'<path d="M{x} 330 l26 -10 26 10 -8 16 v104 h-36 v-104 Z" fill="{c}"/>'
    inner = f"""<rect x="70" y="90" width="12" height="430" fill="{INK}"/><rect x="718" y="90" width="12" height="430" fill="{INK}"/>
<rect x="60" y="128" width="680" height="13" rx="6" fill="{INK}"/>
<rect x="60" y="318" width="680" height="13" rx="6" fill="{INK}"/>
<path d="M150 141 q14 22 0 40 M150 181 l-52 14 10 22 v190 h84 v-190 l10 -22 -52 -14 Z" fill="{MINT}"/>
<path d="M268 141 q14 22 0 40 M268 181 l-48 13 9 20 v150 h78 v-150 l9 -20 -48 -13 Z" fill="{CORAL}"/>
{shirts}
<rect x="120" y="520" width="560" height="16" rx="8" fill="#fff" opacity=".5"/>"""
    return _wrap("rod", "#d8f3e7", "#ffe9b8", inner)


def dividers():
    stacks = ""
    for i, (x, c) in enumerate([(120, CORAL), (310, SUN), (500, MINT)]):
        for j in range(3):
            stacks += f'<rect x="{x}" y="{300 - j * 52}" width="150" height="42" rx="12" fill="{c}" opacity="{0.65 + j * 0.15}"/>'
        stacks += f'<rect x="{x + 168}" y="150" width="14" height="212" rx="7" fill="#bfe0ff" opacity=".75" stroke="#fff" stroke-width="3"/>'
    inner = f"""{stacks}
<rect x="80" y="362" width="640" height="20" rx="10" fill="{INK}"/>
<rect x="80" y="382" width="18" height="110" fill="{INK}"/><rect x="702" y="382" width="18" height="110" fill="{INK}"/>
<rect x="330" y="430" width="140" height="60" rx="14" fill="{VIOLET}"/>
<rect x="352" y="448" width="96" height="12" rx="6" fill="#fff" opacity=".8"/>"""
    return _wrap("dividers", "#ffe9b8", "#ffd8c8", inner)


def bags():
    one = ""
    for i, (x, c) in enumerate([(90, VIOLET), (300, CORAL), (510, MINT)]):
        one += f"""<g>
<rect x="{x}" y="230" width="200" height="230" rx="26" fill="{c}"/>
<rect x="{x}" y="230" width="200" height="46" rx="23" fill="{INK}" opacity=".18"/>
<rect x="{x + 35}" y="300" width="130" height="86" rx="14" fill="#fff" opacity=".55"/>
<path d="M{x + 65} 230 q35 -34 70 0" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>
<rect x="{x + 20}" y="412" width="160" height="12" rx="6" fill="#fff" opacity=".65"/></g>"""
    inner = f"""{one}
<rect x="110" y="492" width="580" height="16" rx="8" fill="#fff" opacity=".5"/>
<rect x="330" y="120" width="140" height="52" rx="26" fill="{SUN}"/>
<text x="400" y="154" text-anchor="middle" font-family="sans-serif" font-weight="800" font-size="24" fill="{INK}">6-PACK</text>"""
    return _wrap("bags", "#c9bcff", "#d8f3e7", inner)


def door():
    pockets = ""
    for r in range(3):
        for col in range(3):
            x, y = 235 + col * 118, 150 + r * 118
            pockets += f'<rect x="{x}" y="{y}" width="104" height="104" rx="14" fill="#bfe0ff" opacity=".5" stroke="#fff" stroke-width="4"/>'
    shoes = ""
    for i, c in enumerate([CORAL, VIOLET]):
        x = 250 + i * 118
        shoes += f'<path d="M{x} 452 q44 -6 62 22 l26 4 q14 3 12 16 q-2 12 -18 12 h-84 q-12 0 -12 -12 v-28 q0 -12 14 -14 Z" fill="{c}"/>'
    inner = f"""<rect x="200" y="60" width="400" height="500" rx="18" fill="{CREAM}"/>
<rect x="200" y="60" width="400" height="500" rx="18" fill="none" stroke="{INK}" stroke-width="8"/>
<path d="M330 60 q70 -44 140 0" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>
{pockets}{shoes}
<circle cx="352" cy="268" r="16" fill="{SUN}"/><circle cx="470" cy="268" r="16" fill="{MINT}"/>
<rect x="586" y="300" width="10" height="44" rx="5" fill="{INK}"/>"""
    return _wrap("door", "#ffd8c8", "#d8f3e7", inner)


def trays():
    cells = ""
    sizes = [(120, 170, 200, 130, CORAL), (340, 170, 150, 130, SUN), (510, 170, 170, 130, MINT),
             (120, 320, 200, 130, MINT), (340, 320, 150, 130, VIOLET), (510, 320, 170, 130, CORAL)]
    for x, y, w, h, c in sizes:
        cells += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" opacity=".88"/><rect x="{x + 16}" y="{y + 16}" width="{w - 32}" height="{h - 32}" rx="12" fill="{c}" opacity=".55"/>'
    socks = "".join(
        f'<path d="M{180 + i * 60} 380 q16 -20 30 0 l-4 26 q-12 10 -22 0 Z" fill="{INK}" opacity=".8"/>'
        for i in range(2))
    inner = f"""<rect x="80" y="130" width="640" height="360" rx="26" fill="#e8f4ff"/>
<rect x="80" y="130" width="640" height="360" rx="26" fill="none" stroke="{INK}" stroke-width="8"/>
{cells}{socks}
<rect x="330" y="508" width="140" height="18" rx="9" fill="{INK}"/>"""
    return _wrap("trays", "#d8f3e7", "#c9bcff", inner)


SHOP_ART = {
    "hangers": hangers,
    "double-rod": double_rod,
    "dividers": dividers,
    "bags": bags,
    "door": door,
    "trays": trays,
}
