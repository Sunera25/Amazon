"""Original vector illustrations for article covers and Pinterest pins.

Every image on the site is drawn here, so there are no Amazon product
images and no stock licences to worry about.
"""

CORAL, VIOLET, MINT, SUN, INK, CREAM = "#ff6b4a", "#7c5cff", "#19c79a", "#ffc23d", "#17141f", "#fbf7f1"

DEFS = """
<defs>
  <linearGradient id="bg-{k}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/>
  </linearGradient>
  <filter id="soft-{k}" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="0" dy="24" stdDeviation="28" flood-color="#17141f" flood-opacity=".22"/>
  </filter>
</defs>"""


def _bg(k, a, b, w=1600, h=1000):
    return DEFS.format(k=k, a=a, b=b) + f"""
<rect width="{w}" height="{h}" fill="url(#bg-{k})"/>
<circle cx="{w*0.12}" cy="{h*0.18}" r="{h*0.32}" fill="#fff" opacity=".18"/>
<circle cx="{w*0.9}" cy="{h*0.85}" r="{h*0.42}" fill="#fff" opacity=".12"/>"""


def fridge(k="fridge"):
    """Open fridge with clear bins, turntable and egg tray."""
    bins = ""
    for i, (x, c) in enumerate([(0, CORAL), (170, MINT), (340, SUN)]):
        bins += f'<rect x="{560+x}" y="300" width="150" height="110" rx="16" fill="{c}" opacity=".85"/>' \
                f'<rect x="{560+x}" y="300" width="150" height="110" rx="16" fill="#fff" opacity=".35"/>' \
                f'<rect x="{585+x}" y="320" width="100" height="14" rx="7" fill="#fff" opacity=".8"/>'
    jars = "".join(
        f'<rect x="{580+i*95}" y="{470 + (i%2)*12}" width="70" height="{110-(i%2)*12}" rx="14" fill="{c}"/>'
        f'<rect x="{580+i*95}" y="{460 + (i%2)*12}" width="70" height="20" rx="6" fill="{INK}" opacity=".85"/>'
        for i, c in enumerate([VIOLET, CORAL, MINT, SUN, VIOLET]))
    eggs = "".join(f'<ellipse cx="{600+i*58}" cy="690" rx="22" ry="28" fill="#fff"/>' for i in range(8))
    return _bg(k, "#ffd8c8", "#c9bcff") + f"""
<g filter="url(#soft-{k})">
  <rect x="500" y="150" width="600" height="760" rx="48" fill="#fff"/>
  <rect x="530" y="180" width="540" height="700" rx="30" fill="#eef4ff"/>
  <rect x="1100" y="170" width="190" height="720" rx="40" fill="#f6f2ff" transform="skewY(-8) translate(0,160)"/>
</g>
<rect x="530" y="430" width="540" height="12" rx="6" fill="#dbe4f6"/>
<rect x="530" y="600" width="540" height="12" rx="6" fill="#dbe4f6"/>
<rect x="530" y="740" width="540" height="12" rx="6" fill="#dbe4f6"/>
{bins}{jars}
<rect x="565" y="650" width="480" height="80" rx="22" fill="#fff" stroke="#dbe4f6" stroke-width="4"/>
{eggs}
<ellipse cx="800" cy="840" rx="200" ry="26" fill="{VIOLET}" opacity=".35"/>
<rect x="640" y="770" width="60" height="70" rx="14" fill="{MINT}"/><rect x="730" y="760" width="60" height="80" rx="14" fill="{CORAL}"/>
<rect x="820" y="775" width="60" height="65" rx="14" fill="{SUN}"/><rect x="910" y="765" width="60" height="75" rx="14" fill="{VIOLET}"/>
<g transform="translate(1140 380) skewY(-8)">
  <rect x="0" y="40" width="120" height="16" rx="8" fill="#dbe4f6"/>
  <rect x="14" y="-40" width="34" height="80" rx="10" fill="{CORAL}"/><rect x="62" y="-60" width="40" height="100" rx="10" fill="{MINT}"/>
  <rect x="0" y="240" width="120" height="16" rx="8" fill="#dbe4f6"/>
  <rect x="16" y="150" width="36" height="90" rx="10" fill="{SUN}"/><rect x="66" y="170" width="36" height="70" rx="10" fill="{VIOLET}"/>
</g>"""


def laundry(k="laundry"):
    """Stacked-look washer nook with shelf, baskets and a pull-out rail."""
    baskets = "".join(
        f'<g transform="translate({480+i*230} 230)"><path d="M0 0h190l-18 130H18z" fill="{c}"/>'
        f'<path d="M0 0h190l-18 130H18z" fill="url(#weave-{k})" opacity=".35"/>'
        f'<rect x="-8" y="-12" width="206" height="22" rx="11" fill="{INK}" opacity=".85"/></g>'
        for i, c in enumerate([SUN, CORAL, MINT]))
    return _bg(k, "#c8f2e5", "#ffe1a8") + f"""
<defs><pattern id="weave-{k}" width="24" height="24" patternUnits="userSpaceOnUse">
<path d="M0 12h24M12 0v24" stroke="#fff" stroke-width="4"/></pattern></defs>
<rect x="420" y="380" width="760" height="18" rx="9" fill="{INK}" opacity=".85"/>
{baskets}
<g filter="url(#soft-{k})">
  <rect x="470" y="440" width="320" height="440" rx="36" fill="#fff"/>
  <rect x="810" y="440" width="320" height="440" rx="36" fill="#fff"/>
</g>
<rect x="500" y="470" width="260" height="54" rx="14" fill="#eef4ff"/>
<circle cx="720" cy="497" r="14" fill="{CORAL}"/><circle cx="680" cy="497" r="10" fill="{MINT}"/>
<circle cx="630" cy="690" r="120" fill="#e9f2ff" stroke="#c9d6ee" stroke-width="18"/>
<circle cx="630" cy="690" r="74" fill="{VIOLET}" opacity=".25"/>
<path d="M560 700c40-30 100 30 140-10" stroke="{VIOLET}" stroke-width="10" fill="none" stroke-linecap="round"/>
<rect x="840" y="470" width="260" height="54" rx="14" fill="#eef4ff"/>
<circle cx="1060" cy="497" r="14" fill="{SUN}"/>
<circle cx="970" cy="690" r="120" fill="#e9f2ff" stroke="#c9d6ee" stroke-width="18"/>
<circle cx="970" cy="690" r="74" fill="{MINT}" opacity=".3"/>
<rect x="1200" y="300" width="14" height="560" rx="7" fill="{INK}" opacity=".7"/>
<rect x="1200" y="300" width="200" height="14" rx="7" fill="{INK}" opacity=".7"/>
<path d="M1260 314v40l-40 40h80l-40-40" stroke="{INK}" stroke-width="6" fill="none"/>
<rect x="1222" y="394" width="76" height="150" rx="16" fill="{CORAL}"/>
<path d="M1350 314v40l-40 40h80l-40-40" stroke="{INK}" stroke-width="6" fill="none"/>
<rect x="1312" y="394" width="76" height="190" rx="16" fill="{VIOLET}"/>
<rect x="240" y="560" width="160" height="320" rx="22" fill="#fff" filter="url(#soft-{k})"/>
<rect x="262" y="590" width="116" height="70" rx="12" fill="{SUN}"/><rect x="262" y="680" width="116" height="70" rx="12" fill="{MINT}"/>
<rect x="262" y="770" width="116" height="80" rx="12" fill="{CORAL}"/>"""


def kitchen(k="kitchen"):
    """Rental-friendly kitchen wall: rail, hooks, floating shelf, pegboard."""
    utensils = ""
    for i, c in enumerate([CORAL, VIOLET, MINT, SUN, CORAL]):
        x = 470 + i * 90
        utensils += f'<path d="M{x} 280v30" stroke="{INK}" stroke-width="6"/>' \
                    f'<rect x="{x-9}" y="310" width="18" height="120" rx="9" fill="{c}"/>' \
                    f'<ellipse cx="{x}" cy="{445}" rx="{26 if i%2 else 20}" ry="30" fill="{c}"/>'
    jars = "".join(
        f'<rect x="{960+i*100}" y="{230-(i%3)*20}" width="80" height="{120+(i%3)*20}" rx="18" fill="#fff" opacity=".9"/>'
        f'<rect x="{968+i*100}" y="{290-(i%3)*10}" width="64" height="{60+(i%3)*10}" rx="12" fill="{c}"/>'
        f'<rect x="{960+i*100}" y="{220-(i%3)*20}" width="80" height="22" rx="8" fill="{INK}" opacity=".85"/>'
        for i, c in enumerate([SUN, CORAL, MINT, VIOLET]))
    pegs = "".join(f'<circle cx="{1000+(i%6)*56}" cy="{520+(i//6)*56}" r="7" fill="#d6cfc4"/>' for i in range(24))
    return _bg(k, "#ffe9b8", "#ffc6d0") + f"""
<rect x="420" y="268" width="500" height="16" rx="8" fill="{INK}" opacity=".85"/>
{utensils}
<g filter="url(#soft-{k})"><rect x="940" y="350" width="420" height="22" rx="11" fill="{INK}"/></g>
{jars}
<g filter="url(#soft-{k})"><rect x="960" y="480" width="360" height="260" rx="24" fill="#fff"/></g>
{pegs}
<rect x="1020" y="560" width="70" height="130" rx="14" fill="{MINT}"/>
<circle cx="1210" cy="610" r="56" fill="none" stroke="{CORAL}" stroke-width="16"/>
<g filter="url(#soft-{k})">
  <rect x="380" y="560" width="560" height="320" rx="30" fill="#fff"/>
</g>
<rect x="380" y="560" width="560" height="40" rx="20" fill="{VIOLET}"/>
<rect x="420" y="640" width="230" height="200" rx="18" fill="#f4efe8"/><rect x="670" y="640" width="230" height="200" rx="18" fill="#f4efe8"/>
<rect x="440" y="660" width="190" height="70" rx="12" fill="{SUN}"/><rect x="440" y="750" width="190" height="70" rx="12" fill="{CORAL}" opacity=".85"/>
<rect x="690" y="660" width="90" height="160" rx="12" fill="{MINT}"/><rect x="790" y="660" width="90" height="160" rx="12" fill="{VIOLET}" opacity=".7"/>
<rect x="200" y="740" width="150" height="140" rx="22" fill="{INK}" opacity=".85"/>
<path d="M230 740c0-60 90-60 90 0" stroke="{INK}" stroke-width="12" fill="none" opacity=".85"/>"""


def closet(k="closet"):
    """Small reach-in closet: slim hangers, shelf bins, over-door rack."""
    shirts = ""
    cols = [CORAL, SUN, MINT, VIOLET, "#ffffff", CORAL, MINT, VIOLET, SUN]
    for i, c in enumerate(cols):
        x = 520 + i * 64
        hgt = 260 + (i * 37) % 120
        shirts += f'<path d="M{x+22} 330q0-26 16-26" stroke="{INK}" stroke-width="5" fill="none"/>' \
                  f'<path d="M{x} 350l38-20 38 20v{hgt}h-76z" fill="{c}" stroke="{INK}" stroke-opacity=".08" stroke-width="3"/>'
    boxes = "".join(
        f'<rect x="{500+i*200}" y="180" width="170" height="100" rx="18" fill="{c}"/>'
        f'<rect x="{545+i*200}" y="215" width="80" height="18" rx="9" fill="#fff" opacity=".8"/>'
        for i, c in enumerate([VIOLET, MINT, CORAL]))
    shoes = "".join(
        f'<ellipse cx="{1250 + (i%2)*80}" cy="{400+(i//2)*110}" rx="34" ry="18" fill="{c}"/>'
        for i, c in enumerate([CORAL, CORAL, MINT, MINT, SUN, SUN, VIOLET, VIOLET]))
    return _bg(k, "#d6ccff", "#bff0df") + f"""
<g filter="url(#soft-{k})"><rect x="440" y="140" width="680" height="780" rx="40" fill="#fff"/></g>
<rect x="470" y="170" width="620" height="720" rx="24" fill="#f4efe8"/>
{boxes}
<rect x="470" y="290" width="620" height="12" rx="6" fill="#ddd4c6"/>
<rect x="480" y="318" width="600" height="10" rx="5" fill="{INK}" opacity=".75"/>
{shirts}
<rect x="500" y="770" width="560" height="100" rx="18" fill="#fff"/>
<rect x="520" y="790" width="160" height="60" rx="12" fill="{SUN}"/><rect x="700" y="790" width="160" height="60" rx="12" fill="{CORAL}" opacity=".8"/>
<rect x="880" y="790" width="160" height="60" rx="12" fill="{MINT}"/>
<g filter="url(#soft-{k})"><rect x="1190" y="320" width="200" height="500" rx="28" fill="#fff"/></g>
<rect x="1220" y="300" width="12" height="40" rx="6" fill="{INK}"/><rect x="1348" y="300" width="12" height="40" rx="6" fill="{INK}"/>
{shoes}"""


def bathroom(k="bathroom"):
    """Small bathroom: over-toilet cabinet, sink, mirror and towel."""
    bottles = "".join(
        f'<rect x="{600+i*72}" y="{330 - (i%2)*24}" width="46" height="{84 + (i%2)*24}" rx="12" fill="{c}"/>'
        f'<rect x="{612+i*72}" y="{312 - (i%2)*24}" width="22" height="18" rx="5" fill="{INK}" opacity=".8"/>'
        for i, c in enumerate([CORAL, MINT, SUN, VIOLET]))
    towels = "".join(
        f'<rect x="{880+i*86}" y="330" width="66" height="96" rx="12" fill="{c}" opacity=".9"/>'
        for i, c in enumerate([SUN, CORAL, MINT]))
    return _bg(k, "#cdeffd", "#d9f5e6") + f"""
<g filter="url(#soft-{k})">
  <rect x="520" y="140" width="560" height="300" rx="28" fill="#fff"/>
  <rect x="520" y="440" width="560" height="26" rx="10" fill="#dfe9f5"/>
</g>
<rect x="556" y="470" width="60" height="330" rx="14" fill="#c9d8ea"/>
<rect x="984" y="470" width="60" height="330" rx="14" fill="#c9d8ea"/>
<rect x="640" y="690" width="320" height="120" rx="26" fill="#fff"/>
<rect x="690" y="716" width="220" height="60" rx="20" fill="#eef4ff"/>
{bottles}{towels}
<circle cx="1240" cy="300" r="120" fill="#fff"/>
<circle cx="1240" cy="300" r="96" fill="#bfe6ff"/>
<rect x="1180" y="470" width="120" height="16" rx="8" fill="#dfe9f5"/>
<rect x="1204" y="500" width="30" height="90" rx="10" fill="{CORAL}"/>
<rect x="1248" y="500" width="30" height="90" rx="10" fill="{MINT}"/>
<rect x="300" y="560" width="130" height="240" rx="18" fill="{VIOLET}" opacity=".85"/>
<rect x="300" y="600" width="130" height="14" fill="#fff" opacity=".7"/>
<rect x="300" y="690" width="130" height="14" fill="#fff" opacity=".7"/>"""


def entryway(k="entryway"):
    """Narrow entryway: door, bench, shoe cabinet and wall hooks."""
    shoes = "".join(
        f'<path d="M{600+i*96} 806 q6 -26 34 -26 l44 0 q22 0 22 26 z" fill="{c}"/>'
        for i, c in enumerate([CORAL, VIOLET, MINT, SUN]))
    boxes = "".join(
        f'<rect x="{1010}" y="{560-i*86}" width="220" height="76" rx="12" fill="#fff" opacity=".92"/>'
        f'<rect x="{1030}" y="{584-i*86}" width="120" height="14" rx="7" fill="{c}"/>'
        for i, c in enumerate([MINT, SUN, CORAL]))
    hooks = "".join(
        f'<circle cx="{640+i*70}" cy="330" r="12" fill="{INK}"/>'
        f'<path d="M{640+i*70} 342 q0 44 -18 62" stroke="{INK}" stroke-width="10" fill="none" stroke-linecap="round"/>'
        for i in range(4))
    return _bg(k, "#ffe9c9", "#ffd2c2") + f"""
<g filter="url(#soft-{k})">
  <rect x="240" y="120" width="300" height="700" rx="20" fill="#fff"/>
  <rect x="272" y="152" width="236" height="300" rx="14" fill="#ffe1a8"/>
  <circle cx="486" cy="500" r="14" fill="{INK}"/>
</g>
<rect x="600" y="300" width="330" height="18" rx="9" fill="#fff"/>
{hooks}
<rect x="616" y="420" width="90" height="130" rx="16" fill="{CORAL}" opacity=".9"/>
<rect x="736" y="420" width="90" height="150" rx="16" fill="{VIOLET}" opacity=".9"/>
<g filter="url(#soft-{k})">
  <rect x="580" y="640" width="480" height="60" rx="16" fill="#fff"/>
  <rect x="600" y="700" width="440" height="110" rx="14" fill="#f6ead9"/>
</g>
{shoes}{boxes}
<rect x="1010" y="640" width="220" height="170" rx="14" fill="{SUN}" opacity=".55"/>"""


def pantry(k="pantry"):
    """Pantry shelves with jars, containers and baskets."""
    jars = "".join(
        f'<rect x="{520+i*88}" y="{300 - (i%3)*16}" width="64" height="{120 + (i%3)*16}" rx="12" fill="{c}"/>'
        f'<rect x="{520+i*88}" y="{286 - (i%3)*16}" width="64" height="18" rx="6" fill="{INK}" opacity=".85"/>'
        for i, c in enumerate([CORAL, MINT, SUN, VIOLET, CORAL, MINT]))
    cans = "".join(
        f'<rect x="{540+i*80}" y="520" width="58" height="86" rx="10" fill="{c}"/>'
        f'<rect x="{540+i*80}" y="520" width="58" height="16" rx="6" fill="#fff" opacity=".7"/>'
        for i, c in enumerate([SUN, VIOLET, CORAL, MINT, SUN, VIOLET]))
    return _bg(k, "#ffe9c9", "#d7f2e2") + f"""
<g filter="url(#soft-{k})">
  <rect x="480" y="180" width="640" height="560" rx="26" fill="#fff"/>
</g>
<rect x="500" y="420" width="600" height="22" rx="8" fill="#e8dcc8"/>
<rect x="500" y="612" width="600" height="22" rx="8" fill="#e8dcc8"/>
{jars}
{cans}
<rect x="1010" y="470" width="90" height="130" rx="14" fill="{SUN}"/>
<rect x="1024" y="446" width="62" height="24" rx="8" fill="{INK}" opacity=".8"/>"""


def underbed(k="underbed"):
    """Bed frame with storage boxes sliding underneath."""
    boxes = "".join(
        f'<rect x="{500+i*190}" y="640" width="170" height="96" rx="14" fill="{c}"/>'
        f'<rect x="{500+i*190}" y="640" width="170" height="26" rx="12" fill="#fff" opacity=".55"/>'
        f'<rect x="{566+i*190}" y="700" width="38" height="12" rx="6" fill="{INK}" opacity=".7"/>'
        for i, c in enumerate([CORAL, MINT, SUN]))
    pillows = "".join(
        f'<rect x="{560+i*220}" y="300" width="190" height="86" rx="30" fill="#fff"/>'
        for i in range(2))
    return _bg(k, "#dfe9ff", "#ffe3d3") + f"""
<rect x="440" y="560" width="720" height="80" rx="18" fill="#c9a37e"/>
<rect x="440" y="470" width="720" height="100" rx="20" fill="#fff"/>
{pillows}
<rect x="440" y="380" width="720" height="110" rx="22" fill="{VIOLET}" opacity=".85"/>
<rect x="470" y="736" width="34" height="90" rx="10" fill="#8a6844"/>
<rect x="1096" y="736" width="34" height="90" rx="10" fill="#8a6844"/>
{boxes}"""


def desk(k="desk"):
    """Small desk with monitor, drawers and a plant."""
    return _bg(k, "#e3f6ff", "#ffe9f2") + f"""
<g filter="url(#soft-{k})">
  <rect x="560" y="240" width="480" height="300" rx="18" fill="{INK}"/>
</g>
<rect x="584" y="264" width="432" height="252" rx="10" fill="#bfe8ff"/>
<rect x="700" y="330" width="200" height="26" rx="8" fill="#fff" opacity=".85"/>
<rect x="700" y="372" width="150" height="26" rx="8" fill="#fff" opacity=".6"/>
<rect x="700" y="414" width="180" height="26" rx="8" fill="#fff" opacity=".45"/>
<rect x="776" y="540" width="48" height="60" fill="{INK}"/>
<rect x="470" y="640" width="660" height="34" rx="10" fill="#c9a37e"/>
<rect x="500" y="674" width="30" height="120" fill="#8a6844"/>
<rect x="1070" y="674" width="30" height="120" fill="#8a6844"/>
<rect x="520" y="560" width="150" height="80" rx="12" fill="{CORAL}"/>
<rect x="536" y="584" width="118" height="12" rx="6" fill="#fff" opacity=".8"/>
<rect x="536" y="606" width="118" height="12" rx="6" fill="#fff" opacity=".55"/>
<rect x="950" y="548" width="90" height="92" rx="12" fill="{MINT}"/>
<circle cx="995" cy="520" r="34" fill="{SUN}"/>
<rect x="986" y="470" width="18" height="40" rx="8" fill="#3d9d74"/>"""


def bedroom(k="bedroom"):
    """Bedroom: dresser with drawers, bedside caddy and cubes."""
    drawers = "".join(
        f'<rect x="520" y="{250+i*110}" width="300" height="92" rx="14" fill="#fff"/>'
        f'<circle cx="670" cy="{296+i*110}" r="10" fill="{INK}" opacity=".7"/>'
        for i in range(3))
    cubes = "".join(
        f'<rect x="{900+(i%2)*104}" y="{250+(i//2)*104}" width="92" height="92" rx="12" fill="{c}"/>'
        for i, c in enumerate([CORAL, SUN, MINT, VIOLET]))
    return _bg(k, "#f3e8ff", "#ffe9d6") + f"""
<g filter="url(#soft-{k})">
  <rect x="490" y="220" width="360" height="380" rx="22" fill="#e8b07e"/>
</g>
{drawers}
{cubes}
<rect x="490" y="640" width="620" height="26" rx="10" fill="#c9a37e"/>
<rect x="540" y="700" width="120" height="70" rx="16" fill="{VIOLET}"/>
<rect x="690" y="700" width="120" height="70" rx="16" fill="{CORAL}"/>
<rect x="840" y="700" width="120" height="70" rx="16" fill="{MINT}"/>
<circle cx="1050" cy="660" r="30" fill="{SUN}"/>
"""


def home(k="home"):
    return f"""<rect width="1600" height="1000" fill="{_bg(k, '#fff3d6', '#ffe3c2')}"/>
<rect x="430" y="430" width="740" height="430" rx="18" fill="{CREAM}"/>
<path d="M380 450 L800 190 L1220 450 Z" fill="{SUN}"/>
<rect x="720" y="620" width="160" height="240" rx="12" fill="{CORAL}"/>
<circle cx="845" cy="745" r="11" fill="{CREAM}"/>
<rect x="500" y="520" width="130" height="130" rx="10" fill="{MINT}" opacity=".8"/>
<rect x="970" y="520" width="130" height="130" rx="10" fill="{VIOLET}" opacity=".75"/>
<rect x="560" y="300" width="480" height="34" rx="17" fill="{INK}" opacity=".14"/>
<circle cx="1330" cy="220" r="62" fill="{SUN}"/>
<rect x="180" y="830" width="1240" height="16" rx="8" fill="{INK}" opacity=".16"/>"""


def livingroom(k="livingroom"):
    """Living room: sofa, storage ottoman, baskets and blanket ladder."""
    rungs = "".join(
        f'<rect x="1180" y="{300+i*120}" width="220" height="18" rx="9" fill="#c9a37e"/>'
        f'<rect x="1210" y="{318+i*120}" width="160" height="86" rx="12" fill="{c}"/>'
        for i, c in enumerate([CORAL, MINT, VIOLET]))
    return _bg(k, "#e6f4ff", "#ffe9d6") + f"""
<g filter="url(#soft-{k})">
  <rect x="300" y="430" width="640" height="300" rx="36" fill="#7c5cff" opacity=".85"/>
</g>
<rect x="270" y="380" width="110" height="350" rx="36" fill="#6a4ae0"/>
<rect x="860" y="380" width="110" height="350" rx="36" fill="#6a4ae0"/>
<rect x="380" y="470" width="230" height="170" rx="24" fill="#8f73ff"/>
<rect x="630" y="470" width="230" height="170" rx="24" fill="#8f73ff"/>
<rect x="440" y="500" width="110" height="110" rx="20" fill="{SUN}"/>
<rect x="690" y="500" width="110" height="110" rx="20" fill="{CORAL}"/>
<rect x="470" y="770" width="300" height="90" rx="20" fill="#e8b07e"/>
<rect x="470" y="750" width="300" height="34" rx="16" fill="#c9a37e"/>
<path d="M180 860 L210 700 L330 700 L360 860 Z" fill="#d9a05b"/>
<rect x="205" y="660" width="130" height="60" rx="18" fill="{MINT}"/>
<rect x="1160" y="240" width="22" height="620" rx="11" fill="#c9a37e" transform="rotate(4 1171 550)"/>
<rect x="1400" y="240" width="22" height="620" rx="11" fill="#c9a37e" transform="rotate(4 1411 550)"/>
{rungs}
<circle cx="240" cy="240" r="54" fill="{SUN}"/>
"""


def undersink(k="undersink"):
    """Under-sink cabinet: pipes, sliding drawers and bottles."""
    bottles = "".join(
        f'<rect x="{x}" y="{y}" width="54" height="130" rx="14" fill="{c}"/>'
        f'<rect x="{x+14}" y="{y-26}" width="26" height="30" rx="6" fill="{INK}" opacity=".65"/>'
        for x, y, c in [(520, 640, CORAL), (600, 640, MINT), (680, 640, SUN),
                        (960, 470, VIOLET), (1040, 470, CORAL)])
    return _bg(k, "#e2f7ef", "#e6f4ff") + f"""
<g filter="url(#soft-{k})">
  <rect x="430" y="200" width="740" height="640" rx="24" fill="#ffffff"/>
</g>
<rect x="430" y="200" width="740" height="70" rx="24" fill="#c9d6e3"/>
<path d="M800 270 L800 470 Q800 540 870 540 L940 540" stroke="#9fb3c8" stroke-width="34" fill="none" stroke-linecap="round"/>
<rect x="480" y="600" width="330" height="180" rx="18" fill="{MINT}" opacity=".35"/>
<rect x="480" y="600" width="330" height="26" rx="13" fill="{MINT}"/>
<rect x="920" y="440" width="220" height="160" rx="18" fill="{VIOLET}" opacity=".3"/>
<rect x="920" y="440" width="220" height="24" rx="12" fill="{VIOLET}"/>
{bottles}
<rect x="430" y="840" width="740" height="22" rx="11" fill="#c9a37e"/>
<circle cx="250" cy="250" r="50" fill="{SUN}"/>
"""


def coloring(k="coloring"):
    """Cozy colouring corner: armchair, open book, pencils and lamp."""
    pencils = "".join(
        f'<rect x="{x}" y="{y}" width="20" height="150" rx="9" fill="{c}" transform="rotate({r} {x+10} {y+150})"/>'
        for x, y, c, r in [(1180, 560, CORAL, -10), (1220, 545, SUN, -4),
                           (1260, 545, MINT, 3), (1300, 560, VIOLET, 10)])
    return _bg(k, "#ffe9d6", "#f3e8ff") + f"""
<g filter="url(#soft-{k})">
  <rect x="330" y="400" width="560" height="380" rx="48" fill="{CORAL}" opacity=".88"/>
</g>
<rect x="290" y="350" width="120" height="430" rx="48" fill="#e8563a"/>
<rect x="810" y="350" width="120" height="430" rx="48" fill="#e8563a"/>
<rect x="410" y="470" width="400" height="200" rx="32" fill="#ff8a6b"/>
<rect x="520" y="500" width="180" height="120" rx="24" fill="{SUN}"/>
<path d="M470 700 L610 660 L750 700 L750 800 L610 760 L470 800 Z" fill="#ffffff"/>
<path d="M610 660 L610 760" stroke="#d8cfc4" stroke-width="8"/>
<circle cx="540" cy="720" r="34" fill="none" stroke="{INK}" stroke-width="7" opacity=".55"/>
<path d="M650 740 q40 -50 80 0" stroke="{MINT}" stroke-width="10" fill="none" stroke-linecap="round"/>
<rect x="1120" y="700" width="260" height="26" rx="13" fill="#c9a37e"/>
<rect x="1150" y="726" width="24" height="150" fill="#b08a5f"/>
<rect x="1326" y="726" width="24" height="150" fill="#b08a5f"/>
{pencils}
<path d="M1160 700 L1340 700 L1320 800 L1180 800 Z" fill="{VIOLET}"/>
<rect x="210" y="330" width="20" height="540" rx="10" fill="#b08a5f"/>
<path d="M150 330 L290 330 L255 210 L185 210 Z" fill="{SUN}"/>
<circle cx="220" cy="300" r="34" fill="#ffe9a8"/>
"""


def studio(k="studio"):
    """Studio apartment: shelving divider between bed and sofa zones."""
    books="".join(f'<rect x="{x}" y="{y}" width="26" height="86" rx="6" fill="{c}"/>' for x,y,c in [(735,330,CORAL),(770,330,SUN),(805,330,MINT),(735,545,VIOLET),(770,545,CORAL),(1020,330,MINT),(1055,330,CORAL)])
    return _bg(k,"#fff1e2","#e8f6ff")+f"""
<g filter="url(#soft-{k})"><rect x="700" y="220" width="430" height="620" rx="22" fill="#ffffff"/></g>
<rect x="725" y="245" width="380" height="570" rx="14" fill="#f3e7d8"/>
<rect x="725" y="430" width="380" height="20" fill="#c9a37e"/><rect x="725" y="640" width="380" height="20" fill="#c9a37e"/>
<rect x="905" y="245" width="20" height="570" fill="#c9a37e"/>{books}
<circle cx="1000" cy="560" r="42" fill="{MINT}"/><rect x="972" y="590" width="56" height="50" rx="8" fill="{CORAL}"/>
<rect x="180" y="600" width="430" height="190" rx="36" fill="{VIOLET}" opacity=".85"/>
<rect x="215" y="545" width="360" height="110" rx="30" fill="#9a83ff"/><rect x="250" y="575" width="150" height="80" rx="24" fill="#ffffff"/>
<rect x="1180" y="610" width="300" height="180" rx="36" fill="{CORAL}" opacity=".9"/>
<rect x="1215" y="555" width="230" height="105" rx="30" fill="#ff8a6b"/><rect x="1260" y="585" width="130" height="75" rx="22" fill="{SUN}"/>
<rect x="180" y="840" width="1300" height="22" rx="11" fill="#c9a37e"/><circle cx="260" cy="240" r="52" fill="{SUN}"/>
"""


def cleaning(k="cleaning"):
    """Cleaning supplies corner: door organiser, broom rail and cart."""
    bottles="".join(f'<rect x="{x}" y="{y}" width="52" height="120" rx="13" fill="{c}"/><rect x="{x+13}" y="{y-24}" width="26" height="28" rx="6" fill="{INK}" opacity=".65"/>' for x,y,c in [(520,330,CORAL),(600,330,MINT),(520,540,SUN),(600,540,VIOLET),(1010,650,MINT),(1090,650,CORAL)])
    return _bg(k,"#e2f7ef","#fff4dc")+f"""
<g filter="url(#soft-{k})"><rect x="440" y="170" width="330" height="680" rx="24" fill="#ffffff"/></g>
<rect x="480" y="450" width="250" height="18" rx="9" fill="#9fb3c8"/><rect x="480" y="660" width="250" height="18" rx="9" fill="#9fb3c8"/>
{bottles}
<rect x="880" y="250" width="18" height="560" rx="9" fill="#b08a5f"/><path d="M840 810 L940 810 L915 700 L865 700 Z" fill="{SUN}"/>
<rect x="960" y="610" width="300" height="24" rx="12" fill="{INK}" opacity=".75"/><rect x="960" y="770" width="300" height="24" rx="12" fill="{INK}" opacity=".75"/>
<rect x="985" y="634" width="18" height="136" fill="#9fb3c8"/><rect x="1217" y="634" width="18" height="136" fill="#9fb3c8"/>
<circle cx="1010" cy="825" r="24" fill="{INK}"/><circle cx="1210" cy="825" r="24" fill="{INK}"/>
<rect x="180" y="850" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="280" cy="260" r="50" fill="{SUN}"/>
"""


def holiday(k="holiday"):
    """Christmas decoration storage: stacked bins, ornament box, wreath bag."""
    baubles="".join(f'<circle cx="{x}" cy="{y}" r="34" fill="{c}"/>' for x,y,c in [(565,470,CORAL),(665,470,SUN),(765,470,MINT),(565,580,VIOLET),(665,580,CORAL),(765,580,SUN)])
    return _bg(k,"#e8f6ee","#fff1e2")+f"""
<g filter="url(#soft-{k})"><rect x="240" y="520" width="360" height="150" rx="20" fill="#ffffff" opacity=".92"/></g>
<rect x="240" y="520" width="360" height="34" rx="16" fill="{MINT}"/>
<rect x="270" y="700" width="300" height="150" rx="20" fill="#ffffff" opacity=".85"/>
<rect x="270" y="700" width="300" height="34" rx="16" fill="{CORAL}"/>
<g filter="url(#soft-{k})"><rect x="490" y="400" width="350" height="250" rx="22" fill="#ffffff"/></g>
{baubles}
<circle cx="1120" cy="430" r="150" fill="none" stroke="{MINT}" stroke-width="52"/>
<circle cx="1120" cy="300" r="24" fill="{CORAL}"/><circle cx="1245" cy="500" r="24" fill="{SUN}"/><circle cx="1000" cy="520" r="24" fill="{CORAL}"/>
<path d="M1120 280 q0 -70 60 -90" stroke="{INK}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".6"/>
<rect x="1030" y="640" width="180" height="220" rx="26" fill="{VIOLET}" opacity=".88"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def linen(k="linen"):
    """Linen closet: shelves of folded towels, baskets, rolled towels."""
    towels="".join(f'<rect x="{x}" y="{y}" width="150" height="42" rx="20" fill="{c}"/>' for x,y,c in [(300,300,"#ffffff"),(300,350,MINT),(300,400,"#ffffff"),(300,520,SUN),(300,570,"#ffffff"),(300,620,CORAL)])
    rolls="".join(f'<circle cx="{x}" cy="{y}" r="46" fill="#ffffff"/><circle cx="{x}" cy="{y}" r="20" fill="none" stroke="{c}" stroke-width="9"/>' for x,y,c in [(1080,340,MINT),(1180,340,CORAL),(1080,450,SUN),(1180,450,VIOLET)])
    return _bg(k,"#e8f6ff","#e2f7ef")+f"""
<g filter="url(#soft-{k})"><rect x="240" y="200" width="520" height="640" rx="24" fill="#ffffff"/></g>
<rect x="270" y="470" width="460" height="18" fill="#c9a37e"/><rect x="270" y="700" width="460" height="18" fill="#c9a37e"/>
{towels}
<rect x="520" y="290" width="180" height="160" rx="18" fill="{VIOLET}" opacity=".85"/><rect x="520" y="510" width="180" height="160" rx="18" fill="{CORAL}" opacity=".85"/>
{rolls}
<rect x="980" y="560" width="300" height="180" rx="24" fill="{MINT}" opacity=".8"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def declutter(k="declutter"):
    """Decluttering: three sorting bags and clear labelled bins."""
    bags="".join(f'<path d="M{x} 560 L{x+170} 560 L{x+150} 830 L{x+20} 830 Z" fill="{c}"/><rect x="{x+15}" y="530" width="140" height="34" rx="16" fill="{INK}" opacity=".55"/>' for x,c in [(300,CORAL),(540,MINT),(780,VIOLET)])
    return _bg(k,"#f3eaff","#fff4dc")+f"""
{bags}
<g filter="url(#soft-{k})"><rect x="1030" y="430" width="330" height="180" rx="20" fill="#ffffff" opacity=".92"/></g>
<rect x="1030" y="430" width="330" height="34" rx="16" fill="{SUN}"/>
<rect x="1060" y="640" width="270" height="190" rx="20" fill="#ffffff" opacity=".85"/>
<rect x="1060" y="640" width="270" height="34" rx="16" fill="{MINT}"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""



def workout(k="workout"):
    """Workout corner: mat basket, rack, dumbbells."""
    bands="".join(f'<circle cx="{x}" cy="420" r="46" fill="none" stroke="{c}" stroke-width="20"/>' for x,c in [(1010,CORAL),(1120,MINT),(1230,SUN)])
    return _bg(k,"#e2f7ef","#fff1e2")+f"""
<rect x="300" y="300" width="300" height="26" rx="13" fill="{INK}" opacity=".7"/>
<rect x="360" y="326" width="70" height="330" rx="35" fill="{VIOLET}"/>
<rect x="470" y="326" width="70" height="330" rx="35" fill="{MINT}"/>
<g filter="url(#soft-{k})"><path d="M760 560 L1060 560 L1010 850 L810 850 Z" fill="{SUN}"/></g>
<rect x="745" y="530" width="330" height="42" rx="21" fill="{CORAL}"/>
<rect x="850" y="330" width="64" height="230" rx="32" fill="{VIOLET}" transform="rotate(8 882 445)"/>
{bands}
<rect x="1180" y="720" width="220" height="60" rx="18" fill="{INK}"/><rect x="1240" y="660" width="100" height="60" rx="14" fill="{INK}" opacity=".8"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def toys(k="toys"):
    """Toy storage: cube unit with bins, woven basket, book sling."""
    cubes="".join(f'<rect x="{x}" y="{y}" width="180" height="180" rx="16" fill="{c}"/>' for x,y,c in [(330,300,CORAL),(530,300,"#ffffff"),(730,300,MINT),(330,500,"#ffffff"),(530,500,SUN),(730,500,VIOLET)])
    return _bg(k,"#fff4dc","#e8f6ff")+f"""
<g filter="url(#soft-{k})"><rect x="300" y="270" width="640" height="440" rx="24" fill="#ffffff"/></g>
{cubes}
<path d="M1020 600 L1300 600 L1260 850 L1060 850 Z" fill="{SUN}"/>
<rect x="1005" y="570" width="310" height="42" rx="21" fill="{CORAL}"/>
<circle cx="1100" cy="545" r="52" fill="{MINT}"/><circle cx="1210" cy="550" r="44" fill="{VIOLET}"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def winter(k="winter"):
    """Winter closet: coats on rail, sweater bins, boots."""
    coats="".join(f'<path d="M{x} 300 L{x+55} 250 L{x+110} 300 L{x+95} 640 L{x+15} 640 Z" fill="{c}"/>' for x,c in [(300,VIOLET),(450,CORAL),(600,MINT)])
    boots="".join(f'<path d="M{x} 700 L{x+45} 700 L{x+45} 800 L{x+95} 800 L{x+95} 845 L{x} 845 Z" fill="{INK}" opacity=".8"/>' for x in [980,1110,1240])
    return _bg(k,"#e8f6ff","#f3eaff")+f"""
<rect x="260" y="230" width="560" height="18" rx="9" fill="{INK}" opacity=".7"/>
{coats}
<rect x="900" y="300" width="380" height="170" rx="20" fill="#ffffff"/><rect x="900" y="300" width="380" height="34" rx="16" fill="{MINT}"/>
<rect x="900" y="490" width="380" height="170" rx="20" fill="#ffffff" opacity=".9"/><rect x="900" y="490" width="380" height="34" rx="16" fill="{CORAL}"/>
{boots}
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def paper(k="paper"):
    """Paper station: wall mail organiser, trays, file box."""
    letters="".join(f'<rect x="{x}" y="{y}" width="150" height="100" rx="10" fill="#ffffff" transform="rotate({r} {x+75} {y+50})"/>' for x,y,r in [(380,320,-6),(560,310,5),(470,430,0)])
    return _bg(k,"#fff4dc","#e2f7ef")+f"""
<g filter="url(#soft-{k})"><rect x="330" y="260" width="480" height="380" rx="24" fill="{SUN}"/></g>
{letters}
<circle cx="420" cy="700" r="26" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="560" cy="700" r="26" fill="none" stroke="{INK}" stroke-width="12"/><circle cx="700" cy="700" r="26" fill="none" stroke="{INK}" stroke-width="12"/>
<rect x="920" y="560" width="380" height="36" rx="14" fill="{CORAL}"/><rect x="920" y="650" width="380" height="36" rx="14" fill="{VIOLET}"/><rect x="920" y="740" width="380" height="36" rx="14" fill="{MINT}"/>
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


def spices(k="spices"):
    """Spice cabinet: tiered jars in rows."""
    jars=""
    for row,(y,h) in enumerate([(330,150),(530,150),(730,120)]):
        for i,c in enumerate([CORAL,MINT,SUN,VIOLET,CORAL,MINT]):
            x=340+i*155
            jars+=f'<rect x="{x}" y="{y}" width="110" height="{h}" rx="16" fill="{c}"/><rect x="{x}" y="{y-26}" width="110" height="30" rx="10" fill="{INK}" opacity=".8"/><rect x="{x+22}" y="{y+34}" width="66" height="52" rx="8" fill="#ffffff" opacity=".9"/>'
    return _bg(k,"#fff1e2","#ffe1a8")+f"""
<rect x="290" y="500" width="1020" height="20" rx="10" fill="#c9a37e"/>
<rect x="290" y="700" width="1020" height="20" rx="10" fill="#c9a37e"/>
{jars}
<rect x="180" y="855" width="1240" height="22" rx="11" fill="#c9a37e"/><circle cx="300" cy="250" r="50" fill="{SUN}"/>
"""


SCENES = {"fridge": fridge, "laundry": laundry, "kitchen": kitchen, "closet": closet, "bathroom": bathroom, "entryway": entryway, "pantry": pantry, "underbed": underbed, "desk": desk, "bedroom": bedroom, "home": home, "livingroom": livingroom, "undersink": undersink, "coloring": coloring, "studio": studio, "cleaning": cleaning, "holiday": holiday, "linen": linen, "declutter": declutter, "workout": workout, "toys": toys, "winter": winter, "paper": paper, "spices": spices}


def cover_svg(scene, title):
    body = SCENES[scene]()
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>'


def _wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    return lines


def pin_svg(scene, kicker, headline, domain, variant=0):
    """1000x1500 (2:3) Pin with a large readable text overlay."""
    art = SCENES[scene](k=f"{scene}p{variant}")
    lines = _wrap(headline, 15)
    size = 96 if len(lines) <= 3 else 82
    tspans = "".join(
        f'<tspan x="500" dy="{0 if i == 0 else size * 1.08}">{l}</tspan>' for i, l in enumerate(lines))
    panel_h = 200 + len(lines) * size * 1.08
    accent = [CORAL, VIOLET, MINT][variant % 3]
    art_y = 1500 - 880 if variant % 2 == 0 else 40
    panel_y = 60 if variant % 2 == 0 else 1500 - panel_h - 110
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1500">
<rect width="1000" height="1500" fill="{CREAM}"/>
<svg x="-300" y="{art_y}" width="1600" height="1000" viewBox="0 0 1600 1000">{art}</svg>
<rect x="60" y="{panel_y}" width="880" height="{panel_h}" rx="44" fill="{INK}"/>
<text x="500" y="{panel_y + 90}" text-anchor="middle" font-family="Manrope, Arial, sans-serif" font-weight="800" font-size="34" letter-spacing="6" fill="{accent}">{kicker.upper()}</text>
<text x="500" y="{panel_y + 90 + size + 20}" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-weight="600" font-size="{size}" fill="#fff">{tspans}</text>
<rect x="330" y="1408" width="340" height="60" rx="30" fill="{INK}"/>
<text x="500" y="1448" text-anchor="middle" font-family="Manrope, Arial, sans-serif" font-weight="700" font-size="28" fill="#fff">{domain}</text>
</svg>"""
