"""Article content. Original writing, no prices, no star ratings, no copied
product text. To monetise a pick after Amazon approval, paste the SiteStripe
link into its `link=` argument and rebuild."""


def pick(n, name, best, why, yes, no, link=None):
    return dict(n=n, name=name, best=best, why=why, yes=yes, no=no, link=link)


ARTICLES = [
    # ------------------------------------------------------------------
    dict(
        slug="small-fridge-organization-ideas",
        scene="fridge",
        tag="Kitchen",
        color="var(--coral)",
        title="Fridge Organization Ideas That Make a Small Fridge Feel Twice as Big",
        short="Fridge Organization Ideas for Small Fridges",
        description="Renter-friendly fridge organization ideas for small and apartment fridges: zones, clear bins, turntables and a 10-minute weekly reset.",
        date="2026-11-20",
        minutes=9,
        pins=["Small Fridge Organization Ideas That Actually Work",
              "Make a Tiny Fridge Feel Twice as Big",
              "The 10-Minute Weekly Fridge Reset"],
        intro="""<p>A small fridge rarely runs out of space because it's too small. It runs out because nothing has a home: the yoghurt drifts to the back, three half-jars of sauce hide behind the milk, and the produce drawer turns into a mystery. Pinterest searches for fridge organisation have climbed sharply this year, and most of what people save is the same idea: <strong>zones you can see</strong>.</p>
<p>This guide is written for apartment fridges, under-counter fridges and the narrow fridge-freezers that come with most rentals. Everything here is removable, so nothing costs you your deposit.</p>""",
        sections=[
            ("zones", "Start with zones, not containers", """
<p>Buying bins first is the most common mistake. Empty the fridge, wipe it down, and decide what each shelf is <em>for</em> before you buy anything. A simple layout that works in almost every fridge:</p>
<ul>
<li><strong>Top shelf, ready to eat:</strong> leftovers, snacks, things you want everyone to grab first.</li>
<li><strong>Middle shelf, dairy and eggs:</strong> the most stable temperature in most fridges.</li>
<li><strong>Bottom shelf, raw ingredients:</strong> meat and fish on a tray so nothing drips onto other food.</li>
<li><strong>Drawers, produce:</strong> one for fruit, one for veg, because some fruits release ethylene and speed up vegetable spoilage.</li>
<li><strong>Door, condiments only:</strong> it is the warmest part of the fridge, so keep milk off it.</li>
</ul>
<div class="callout"><p><strong>Measure before you shop.</strong> Write down each shelf's width, depth and the clearance height. Most organiser frustration comes from a bin that's 1 cm too tall for the shelf it was bought for.</p></div>"""),
            ("bins", "Clear bins: the single biggest upgrade", """
<p>Clear, stackable bins turn each shelf into drawers you can pull out. You see everything at once, and spills stay in a container you can rinse instead of soaking into the shelf.</p>""" + "{pick1}{pick2}"),
            ("turntable", "Use a turntable for the back corners", """
<p>The back corners of a fridge are where food goes to be forgotten. A turntable (lazy Susan) brings them to the front with one spin, which works well for sauces, jams and small jars on the middle shelf.</p>""" + "{pick3}"),
            ("door", "Fix the door and the drawers", """
<p>Door shelves are shallow, so tall bottles fall over and small sachets disappear. Two quick fixes:</p>
<ol>
<li>Put a <strong>narrow bin</strong> on one door shelf for loose sachets, single cheese portions and tubes.</li>
<li>Line the crisper drawers with a <strong>washable mat</strong> and keep a small towel in the veg drawer to absorb moisture, so greens last longer.</li>
</ol>""" + "{pick4}"),
            ("eggs-drinks", "Eggs, drinks and the awkward stuff", """
<p>Cartons are fine for eggs. A lidded egg tray mainly helps when you want to stack something on top. Cans are the real space hog: a <strong>can dispenser</strong> that rolls drinks to the front gets back a surprising amount of room on a bottom shelf.</p>""" + "{pick5}"),
            ("labels", "Labels and a 'use first' bin", """
<p>A <strong>"use first" bin</strong> on the top shelf is the habit that pays for everything else. Anything open, nearly out of date or left over goes in it, and meals start there. Pair it with simple labels on each bin so whoever puts the shopping away keeps the system working.</p>""" + "{pick6}"),
            ("reset", "The 10-minute weekly reset", """
<p>Systems drift. Before your weekly shop, take ten minutes:</p>
<ol>
<li>Pull out the "use first" bin and plan two meals around it.</li>
<li>Bin anything spoiled and wipe the shelf it was on.</li>
<li>Rinse one bin per week in rotation, so no single cleaning session is big.</li>
<li>Write the shopping list from the empty spaces, not from memory.</li>
</ol>
<p>That last step is the quiet win: an organised fridge tells you what you're out of, so you stop buying a fourth jar of mustard.</p>"""),
        ],
        picks={
            "pick1": pick(1, "ClearSpace fridge organiser bins, 8-pack", "Best overall",
                          "Pull-out handles turn deep shelves into drawers. Choose BPA-free plastic you can see through from the front, not just the top.",
                          "Deep shelves, families, anyone who loses food at the back.",
                          "Very short shelves under 15 cm clearance; measure first.",
                          link="https://www.amazon.com/dp/B0984YGW8H?tag=nookwise0a-20"),
            "pick2": pick(2, "iDesign Linus slim narrow organiser bin", "Best for slim fridges",
                          "Slim bins 10–12 cm wide fit compact fridges where standard bins waste the side gaps.",
                          "Under-counter and dorm fridges, sachets and snacks.",
                          "Big batches of leftovers. Use standard bins for those.",
                          link="https://www.amazon.com/dp/B00C3AUTKQ?tag=nookwise0a-20"),
            "pick3": pick(3, "LAMU lazy Susan turntable organiser with removable bins", "Best for corners",
                          "A raised edge stops jars sliding off mid-spin. A clear one is easier to keep clean and looks lighter on the shelf.",
                          "Sauces, jams and small jars on middle shelves.",
                          "Very narrow fridges where a circle wastes the corners.",
                          link="https://www.amazon.com/dp/B0D7VZ5T31?tag=nookwise0a-20"),
            "pick4": pick(4, "StaHom washable shelf liner roll, cut to fit", "Best low-effort win",
                          "Liners catch drips so you rinse a mat instead of scrubbing a shelf. Cut-to-fit sheets work in any fridge size.",
                          "Crisper drawers and glass shelves in rentals.",
                          "People who won't wash them. A dirty liner is worse than none.",
                          link="https://www.amazon.com/dp/B09MVK5MXJ?tag=nookwise0a-20"),
            "pick5": pick(5, "Simple Houseware soda can organiser and dispenser", "Best for drinks",
                          "Cans roll to the front as you take one, so a whole pack sits in one tidy lane instead of a loose pile.",
                          "Households that keep fizzy drinks or sparkling water cold.",
                          "Fridges with low bottom-shelf clearance; check the height.",
                          link="https://www.amazon.com/dp/B09NQX1VSH?tag=nookwise0a-20"),
            "pick6": pick(6, "VITEVER waterproof pantry labels for bins and jars, 308-pack", "Best for keeping it going",
                          "Wipe-clean labels survive condensation and peel off without residue when you move.",
                          "Shared flats and families where several people put food away.",
                          "Solo households who already know where everything goes.",
                          link="https://www.amazon.com/dp/B09XQHRSRW?tag=nookwise0a-20"),
        },
    ),
    # ------------------------------------------------------------------
    dict(
        slug="small-laundry-room-organization",
        scene="laundry",
        tag="Laundry",
        color="var(--mint)",
        title="Small Laundry Room Organization: Ideas for Closets, Corners and Nooks",
        short="Small Laundry Room Organization Ideas",
        description="Small-space laundry organization ideas for laundry closets, kitchen nooks and bathroom corners: vertical storage, slim carts, drying and sorting.",
        date="2026-11-14",
        minutes=8,
        pins=["Small Laundry Room Organization Ideas",
              "Laundry Closet Storage That Fits Tiny Spaces",
              "Turn a Laundry Nook Into a Real Room"],
        intro="""<p>Most laundry "rooms" are a closet, a gap in the kitchen, or a washer squeezed next to a bath. Small-space laundry was one of the fastest-rising home searches on Pinterest this year, and the reason is simple: laundry happens several times a week, so a badly set-up corner is annoying several times a week.</p>
<p>The fix is almost always to <strong>go up, go narrow, and separate the jobs</strong>: dirty, washing, drying and folded each get their own spot.</p>""",
        sections=[
            ("vertical", "Go vertical above the machine", """
<p>The wall above a washer is usually wasted. A shelf or two at head height holds detergent, stain spray and dryer sheets, which keeps the top of the machine clear for folding.</p>""" + "{pick1}" + """
<div class="callout"><p><strong>Renting?</strong> Look for tension-rod shelving or freestanding over-the-washer racks instead of anything that needs drilling.</p></div>"""),
            ("gap", "Use the gap beside the washer", """
<p>That 15–25 cm gap between the machine and the wall is ideal for a <strong>slim rolling cart</strong>. Detergents, a lint roller and spare hangers slide out when you need them and tuck away when you don't.</p>""" + "{pick2}"),
            ("sorting", "Sort before it's dirty", """
<p>Sorting on the floor is where small laundries turn messy. A divided hamper or two stacking baskets (lights and darks) means the wash is already sorted by the time it's full.</p>""" + "{pick3}"),
            ("drying", "Drying without a dryer", """
<p>If you air-dry, a <strong>wall-mounted or over-the-door drying rack</strong> folds flat when not in use. For hanging items, a retractable line or a small tension rod in the laundry closet works well.</p>""" + "{pick4}"),
            ("folding", "Create a folding surface", """
<p>No counter? A padded <strong>top-of-machine mat</strong> stops things sliding and protects the lid. In a closet laundry, a fold-down wall shelf at waist height does the same job.</p>""" + "{pick5}"),
            ("small-stuff", "Contain the small stuff", """
<p>Odd socks, coins from pockets, hair ties. Give them a small jar or labelled bin on the shelf. A <strong>"lost sock" bin</strong> sounds silly until it saves you ten minutes every week.</p>
<ul>
<li>Decant detergent pods into a lidded jar <strong>only if it's out of children's reach</strong>, and keep the original label.</li>
<li>Hang an over-the-door organiser for cleaning sprays if the laundry shares a cupboard.</li>
<li>Keep a stain kit (remover, soft brush, old toothbrush) together in one caddy.</li>
</ul>""" + "{pick6}"),
            ("routine", "A routine that keeps it small", """
<p>A small laundry space can't hold a backlog. The habit that works: <strong>one load a day, start to finish</strong>, rather than five loads on Sunday. It keeps the baskets from overflowing and means the folding surface stays clear.</p>"""),
        ],
        picks={
            "pick1": pick(1, "VEVOR over-the-washer and dryer storage shelf, 3-tier", "Best for renters",
                          "Straddles the machine with no drilling and adds two or three shelves of storage above it.",
                          "Front-loaders and top-loaders with clearance above.",
                          "Stacked washer-dryers that reach the ceiling.",
                          link="https://www.amazon.com/dp/B0F2M48NR2?tag=nookwise0a-20"),
            "pick2": pick(2, "SPACEKEEPER slim rolling storage cart, 3-tier", "Best for the side gap",
                          "Fits the narrow gap beside a machine and rolls out. Choose metal or thick plastic so bottles don't bow the shelves.",
                          "Any gap of about 15 cm or more.",
                          "Very heavy bulk detergent jugs. Keep those on the floor.",
                          link="https://www.amazon.com/dp/B0829P3CBR?tag=nookwise0a-20"),
            "pick3": pick(3, "SONGMICS divided laundry hamper with removable bags", "Best for sorting",
                          "Two or three sections and lift-out bags mean you carry one sorted load straight to the machine.",
                          "Families and shared flats.",
                          "Tiny bathrooms. A single slim hamper may fit better.",
                          link="https://www.amazon.com/dp/B0DM23J4XP?tag=nookwise0a-20"),
            "pick4": pick(4, "Step Up wall-mounted folding drying rack", "Best for air-drying",
                          "Folds flat against the wall when empty and gives several metres of drying space when open.",
                          "Homes without a dryer, delicates and knits.",
                          "Renters who can't drill. Choose an over-door rack instead.",
                          link="https://www.amazon.com/dp/B0CQ2J7CNJ?tag=nookwise0a-20"),
            "pick5": pick(5, "SEIRI silicone washer and dryer top mats, 2-pack", "Best quick fix",
                          "Turns the machine lid into a folding table and protects it from scratches.",
                          "Laundry closets with no counter.",
                          "Top-loaders you open constantly, since you'll move it every time.",
                          link="https://www.amazon.com/dp/B0D4JL57W3?tag=nookwise0a-20"),
            "pick6": pick(6, "LUXENEST glass laundry storage jars set with labels", "Best for small items",
                          "Glass or clear plastic jars keep pods, pegs and lost socks visible and contained.",
                          "Open shelving where you want it to look tidy.",
                          "Homes with toddlers. Store pods in closed, high cabinets.",
                          link="https://www.amazon.com/dp/B0CCBZY49B?tag=nookwise0a-20"),
        },
    ),
    # ------------------------------------------------------------------
    dict(
        slug="tiny-kitchen-organization-renters",
        scene="kitchen",
        tag="Kitchen",
        color="var(--sun)",
        title="Tiny Kitchen Organization: Renter-Friendly Ways to Find More Space",
        short="Tiny Kitchen Organization for Renters",
        description="Tiny kitchen organization ideas for renters: wall rails, under-shelf baskets, cabinet risers, pan organisers and no-drill storage.",
        date="2026-11-07",
        minutes=10,
        pins=["Tiny Kitchen Organization Ideas for Renters",
              "No-Drill Storage for Small Kitchens",
              "Find Hidden Space in a Tiny Kitchen"],
        intro="""<p>A tiny kitchen has three hidden storage zones most people never use: <strong>the air inside cabinets</strong>, <strong>the walls</strong>, and <strong>the backs of doors</strong>. Use all three and a galley kitchen starts working like a bigger one.</p>
<p>Everything below is renter-safe or uses removable adhesive. Where something needs a screw, we say so.</p>""",
        sections=[
            ("declutter", "First, cut what you don't cook with", """
<p>The cheapest storage is fewer things. Pull everything out of one cabinet at a time and keep only what you've used in the last few months. Duplicates (three spatulas, two colanders) are the usual culprits. Donate them before buying a single organiser.</p>"""),
            ("cabinets", "Use the air inside your cabinets", """
<p>Most cabinets have a single shelf with a lot of empty height above each stack. <strong>Shelf risers</strong> double the usable surface, and <strong>under-shelf baskets</strong> slide onto an existing shelf to make a new level beneath it.</p>""" + "{pick1}{pick2}"),
            ("pans", "Stand pans and lids up", """
<p>Stacked pans mean lifting four to reach one. A <strong>vertical pan and lid organiser</strong> files them like books, so each one comes out on its own. It's the most satisfying upgrade on this list.</p>""" + "{pick3}"),
            ("walls", "Put the walls to work", """
<p>A <strong>rail with S-hooks</strong> above the counter holds utensils, mugs and a small herb pot, which frees a whole drawer. Magnetic knife strips get knives off the counter. Adhesive rail systems exist for renters, but check the weight rating and keep heavy cast iron off them.</p>""" + "{pick4}"),
            ("doors", "The backs of doors", """
<p>Inside a cabinet door is the perfect depth for foil, cling film, chopping boards and spice jars. Over-door racks on the pantry door hold a surprising amount of tins and snacks.</p>""" + "{pick5}"),
            ("under-sink", "Tame the under-sink cabinet", """
<p>Pipes make the under-sink cabinet awkward, so most of its space ends up as a jumble of bottles. A <strong>two-tier sliding organiser</strong> that works around the pipes, plus a tension rod to hang spray bottles by their triggers, turns it into usable storage.</p>""" + "{pick6}"),
            ("counter", "Keep counters for cooking", """
<p>Counter space is the most valuable square footage in a tiny kitchen. A few rules:</p>
<ul>
<li>Only appliances you use <strong>daily</strong> live on the counter.</li>
<li>Group daily items (oil, salt, pepper) on one small tray so you can lift it all to wipe underneath.</li>
<li>An over-the-sink cutting board or a dish rack that rolls up over the sink adds prep space when you need it.</li>
</ul>"""),
            ("maintain", "Keep it working", """
<p>Once a month, empty one zone and reset it. If something hasn't moved since last month, ask whether it needs to be in the kitchen at all. Tiny kitchens stay tidy by <strong>subtraction</strong>, not by adding more organisers.</p>"""),
        ],
        picks={
            "pick1": pick(1, "X-cosrack expandable cabinet shelf organisers, 2-pack", "Best overall",
                          "Adjustable-width risers fit odd cabinet sizes and double the usable surface for plates and mugs.",
                          "Plate stacks, mugs, tins.",
                          "Cabinets with very low shelves. Measure the clearance.",
                          link="https://www.amazon.com/dp/B0CVVJ7BJ4?tag=nookwise0a-20"),
            "pick2": pick(2, "Nxconsu under-shelf storage baskets, 2-pack", "Best no-tool storage",
                          "Slide onto an existing shelf to create a new level for wraps, napkins or bags.",
                          "Shelves of standard thickness (check the clip size).",
                          "Heavy items, which make the basket sag.",
                          link="https://www.amazon.com/dp/B0BTVS9CLW?tag=nookwise0a-20"),
            "pick3": pick(3, "Felibeaco adjustable pots and pans organiser rack", "Best for pans",
                          "Adjustable dividers hold pans and lids upright so each lifts out on its own.",
                          "Deep lower cabinets and pull-out drawers.",
                          "Very heavy cast iron, which needs a sturdier metal rack.",
                          link="https://www.amazon.com/dp/B07W4QM476?tag=nookwise0a-20"),
            "pick4": pick(4, "Dseap kitchen rail with 8 S-hooks, stainless steel", "Best wall upgrade",
                          "Frees a whole drawer by hanging utensils and mugs in reach of the hob.",
                          "Galley kitchens and backsplashes with spare wall.",
                          "Renters who can't drill. Look for adhesive versions with a weight rating.",
                          link="https://www.amazon.com/dp/B08BFW2HP9?tag=nookwise0a-20"),
            "pick5": pick(5, "Spectrum grid over-the-cabinet-door basket", "Best hidden storage",
                          "Hangs over a door with no tools and holds boards, foil or cleaning supplies.",
                          "Cabinet doors with a gap at the top hinge side.",
                          "Doors that close flush with no gap; check first.",
                          link="https://www.amazon.com/dp/B00EDN73Q4?tag=nookwise0a-20"),
            "pick6": pick(6, "REALINN 2-tier pull-out under-sink organiser, 2-pack", "Best for under-sink",
                          "Height-adjustable tiers fit around pipes and slide out so nothing hides at the back.",
                          "Bulky cleaning bottles and sponges.",
                          "Cabinets with a garbage disposal taking up most of the width.",
                          link="https://www.amazon.com/dp/B0C5DBMYZF?tag=nookwise0a-20"),
        },
    ),
    # ------------------------------------------------------------------
    dict(
        slug="small-closet-organization-ideas",
        scene="closet",
        tag="Bedroom",
        color="var(--violet)",
        title="Small Closet Organization Ideas That Actually Work in Rentals",
        short="Small Closet Organization Ideas",
        description="Small closet organization ideas for reach-in closets and rentals: slim hangers, double rods, shelf dividers, over-door storage and seasonal swaps.",
        date="2026-10-30",
        minutes=8,
        pins=["Small Closet Organization Ideas for Rentals",
              "Double Your Closet Space Without Drilling",
              "Small Closet, Big Capacity"],
        intro="""<p>A reach-in closet with one rod and one shelf can hold nearly twice as much with the right setup. The changes that make the most difference are surprisingly boring: <strong>matching slim hangers, a second rod, and dividers on the top shelf</strong>.</p>
<p>None of it needs a drill, so it all moves with you.</p>""",
        sections=[
            ("edit", "Edit first: the hanger trick", """
<p>Turn every hanger backwards. When you wear something, hang it back the normal way. After a season, anything still backwards is a candidate to donate. It's an easy, honest way to see what you actually wear.</p>"""),
            ("hangers", "Switch to slim, matching hangers", """
<p>Bulky plastic and wire hangers waste rod space and let clothes slip. Slim velvet-flocked hangers are thinner and grip fabric, and a rail of matching hangers looks calmer and is easier to scan.</p>""" + "{pick1}"),
            ("double-rod", "Add a second hanging rod", """
<p>Shirts, skirts and folded trousers only need half the closet's height. A <strong>hanging closet rod extender</strong> hooks over the existing rod to add a lower rail, roughly doubling short-hang space in minutes.</p>""" + "{pick2}"),
            ("shelf", "Divide the top shelf", """
<p>Folded jumpers on a high shelf topple into one heap. <strong>Shelf dividers</strong> keep stacks upright, and <strong>lidded fabric boxes</strong> with labels hold off-season clothes, bags and spare bedding.</p>""" + "{pick3}{pick4}"),
            ("door", "Use the door for shoes and accessories", """
<p>An over-the-door shoe organiser with clear pockets holds shoes, but also scarves, belts and chargers. On a closet without a door, a slim shoe rack on the floor under short-hang items works as well.</p>""" + "{pick5}"),
            ("drawers", "Make drawers work harder", """
<p>File-fold T-shirts and knits vertically so you can see every one at a glance, and use <strong>clear drawer organiser trays</strong> for socks and underwear. Vertical folding usually fits about a third more in the same drawer.</p>""" + "{pick6}"),
            ("seasonal", "Do a seasonal swap", """
<p>Only the current season needs prime space. Twice a year, move off-season clothes into labelled boxes on the top shelf or under the bed. Your closet then holds half the clothes and is twice as easy to use.</p>"""),
        ],
        picks={
            "pick1": pick(1, "Amazon Basics slim velvet hangers, 30-pack", "Best overall",
                          "Thinner than standard hangers and grippy, so silky tops and wide necks don't slide off. This 30-pack in grey/silver is the fastest way to make a whole rail match.",
                          "Shirts, dresses, lightweight jackets.",
                          "Heavy winter coats. Use a sturdy wooden hanger for those.",
                          link="https://www.amazon.com/dp/B0756DXV8M?tag=nookwise0a-20"),
            "pick2": pick(2, "Honey-Can-Do hanging double closet rod", "Best space doubler",
                          "Hooks over the existing rod to add a second rail below, with no tools and adjustable height.",
                          "Shirts, skirts and folded trousers.",
                          "Closets full of long dresses and coats.",
                          link="https://www.amazon.com/dp/B004ZVN75U?tag=nookwise0a-20"),
            "pick3": pick(3, "HBlife clear shelf dividers, 6-pack", "Best for stacks",
                          "Slide onto the shelf to keep folded stacks upright and separated, and double as a vertical organiser for bags.",
                          "Jumpers, jeans and bags on a single high shelf.",
                          "Very thick shelves. Check the shelf thickness they fit first.",
                          link="https://www.amazon.com/dp/B093C7BZV5?tag=nookwise0a-20"),
            "pick4": pick(4, "Fab totes fabric storage bags, 6-pack", "Best for off-season",
                          "Breathable, foldable bags with zips, clear windows and handles keep dust off stored clothes and stack neatly.",
                          "Top shelves and under-bed storage.",
                          "Damp spaces. Use sealed plastic there.",
                          link="https://www.amazon.com/dp/B092ZDHJMN?tag=nookwise0a-20"),
            "pick5": pick(5, "Simple Houseware over-the-door organiser, 24 clear pockets", "Best for shoes and accessories",
                          "Clear pockets show everything and the door holds what the floor can't.",
                          "Flats, trainers, scarves and belts.",
                          "Heavy boots and doors with very tight clearance.",
                          link="https://www.amazon.com/dp/B01D58DRVC?tag=nookwise0a-20"),
            "pick6": pick(6, "Vtopmart clear drawer organiser trays, 25-piece", "Best for drawers",
                          "25 clear trays in four sizes mix and match inside a drawer, so file-folded clothes and small items each get a fixed home you can see at a glance.",
                          "Socks, underwear, T-shirts and small accessories.",
                          "Very deep drawers where you need tall dividers instead.",
                          link="https://www.amazon.com/dp/B08KXKVT4K?tag=nookwise0a-20"),
        },
    ),
# ------------------------------------------------------------------
    dict(
        slug="small-bathroom-organization-ideas",
        scene="bathroom",
        tag="Bathroom",
        color="var(--violet)",
        title="Small Bathroom Organization Ideas That Give You Counter Space Back",
        short="Small Bathroom Organization Ideas",
        description="Small bathroom organization ideas for rentals and tiny ensuites: over-toilet storage, no-drill shower shelves, slim cabinets and back-of-door storage.",
        date="2026-12-09",
        minutes=9,
        pins=["Small Bathroom Organization Ideas for Rentals",
              "No-Drill Shower Storage That Actually Holds",
              "Tiny Bathroom, Clear Counter"],
        intro="""<p>A small bathroom fails in a predictable way: everything ends up on the counter around the sink, because there's nowhere else for it to go. The room itself usually has plenty of storage — it's just vertical, hidden behind the door, or floating above the toilet where nobody thinks to look.</p>
<p>This guide works through a small bathroom zone by zone: <strong>above the toilet, inside the shower, the gap beside the sink, the counter itself, and the back of the door</strong>. Almost everything is freestanding or adhesive, so renters keep their deposit.</p>""",
        sections=[
            ("above-toilet", "Use the wall above the toilet", """
<p>The space above the toilet is the biggest wasted wall in most small bathrooms. A cabinet or rack that straddles the tank turns it into a linen cupboard: spare towels, toilet paper and cleaning supplies all live there instead of under the sink.</p>
<div class="callout"><p><strong>Measure first.</strong> Check the height from the floor to where a cabinet top would sit, and leave enough room above the tank lid to lift it off for repairs.</p></div>""" + "{pick1}"),
            ("shower", "Get bottles off the shower floor", """
<p>Shampoo bottles on the shower floor or tub edge look messy and grow slime underneath. Two fixes, depending on your walls: a <strong>hanging caddy</strong> over the shower head needs no fitting at all, while <strong>adhesive shelves</strong> spread bottles along the wall and hold more.</p>""" + "{pick2}{pick3}"),
            ("gap", "Fill the gap beside the sink or toilet", """
<p>Most small bathrooms have a 15–25 cm slot between the toilet and the vanity, or between the vanity and the wall. A <strong>slim cabinet</strong> made for that gap swallows toilet paper, wipes and cleaning bottles that otherwise crowd the counter.</p>""" + "{pick4}"),
            ("counter", "Corral the counter, don't expand it", """
<p>You can't make the counter bigger, but you can stop small things spreading across it. One organiser for toothbrushes and toothpaste, one tray for daily skincare, and everything else leaves the counter entirely.</p>""" + "{pick5}"),
            ("door", "The back of the door is a storage wall", """
<p>A bathroom door is a full-height storage surface nobody uses. An over-the-door rack holds rolled towels where a linen cupboard would — and in a small bathroom, it often replaces one.</p>""" + "{pick6}"),
            ("routine", "The weekly 5-minute bathroom reset", """
<p>Small bathrooms drift back to chaos faster than any other room because they're used constantly. Once a week:</p>
<ol>
<li>Return everything on the counter to its zone.</li>
<li>Move nearly-empty bottles to the front of the shower caddy so they get finished.</li>
<li>Check the over-toilet cabinet and restock paper before it runs out.</li>
<li>Wipe the counter while it's actually clear — the whole point of the system.</li>
</ol>"""),
        ],
        picks={
            "pick1": pick(1, "Yaheetech over-the-toilet storage cabinet with glass doors", "Best over-toilet storage",
                          "A freestanding cabinet that straddles the toilet, with glass doors that hide clutter and an adjustable shelf for towels and paper.",
                          "Bathrooms with no linen cupboard and a standard-height toilet.",
                          "Very low ceilings or high tanks; check the 66-inch height and tank clearance.",
                          link="https://www.amazon.com/dp/B081YJD7G3?tag=nookwise0a-20"),
            "pick2": pick(2, "Zenna Home rustproof hanging shower caddy", "Best hanging caddy",
                          "Aluminium, so it won't rust, and it hooks straight over the shower head with two shelves and hooks for razors and sponges.",
                          "Showers with a standard fixed shower head and no spare wall.",
                          "Handheld-only showers with nowhere to hang it.",
                          link="https://www.amazon.com/dp/B00HWQ80JS?tag=nookwise0a-20"),
            "pick3": pick(3, "EUDELE adhesive shower caddy, 5-pack", "Best no-drill shelves",
                          "Five rustproof stainless pieces — two caddies, soap holders and a toothbrush holder — on adhesive rated to 40 lb, with no drilling.",
                          "Smooth tile, glass or marble shower walls in rentals.",
                          "Textured tile or painted walls, where adhesive pads won't grip.",
                          link="https://www.amazon.com/dp/B0BLSCY6PR?tag=nookwise0a-20"),
            "pick4": pick(4, "Hzuaneri slim bathroom storage cabinet", "Best for the toilet–sink gap",
                          "About 8 inches wide with open shelves, a closed compartment and a toilet-paper holder, on wheels so it pulls out for cleaning.",
                          "Gaps of roughly 20 cm beside the toilet or vanity.",
                          "Bathrooms with no floor gap at all; measure before ordering.",
                          link="https://www.amazon.com/dp/B0C27SCBNK?tag=nookwise0a-20"),
            "pick5": pick(5, "OXO Good Grips stainless steel toothbrush organiser", "Best for the counter",
                          "Holds four brushes and a toothpaste tube in one compact caddy, with vents top and bottom so brushes dry instead of sitting in water.",
                          "Shared sinks and couples' bathrooms.",
                          "Big families; buy two rather than one oversized caddy.",
                          link="https://www.amazon.com/dp/B003M8GMUO?tag=nookwise0a-20"),
            "pick6": pick(6, "Aetyord 6-tier over-the-door towel rack", "Best door storage",
                          "Six tiers for rolled towels plus a top basket, hanging over the door with no drilling — close to a linen cupboard's worth of towels.",
                          "Doors with a little clearance at the top.",
                          "Doors that already bind or scrape the frame.",
                          link="https://www.amazon.com/dp/B0DP694S2C?tag=nookwise0a-20"),
        },
    ),
    # ------------------------------------------------------------------
    dict(
        slug="small-entryway-organization-ideas",
        scene="entryway",
        tag="Entryway",
        color="var(--sun)",
        title="Small Entryway Organization Ideas for Hallways With No Room to Spare",
        short="Small Entryway Organization Ideas",
        description="Small entryway organization for narrow hallways and studio doors: slim shoe cabinets, wall hooks, a key and mail station, shoe benches and umbrella storage.",
        date="2026-12-09",
        minutes=9,
        pins=["Small Entryway Organization Ideas That Fit Anywhere",
              "Narrow Hallway? Steal These Shoe Storage Ideas",
              "The 5-Minute Entryway Reset"],
        intro="""<p>The entryway is the smallest working space in most homes: shoes, coats, keys, mail and bags all land in the same square metre, usually in a pile by the door. In a narrow hallway or a studio where the door opens into the living room, there isn't even a square metre to spare.</p>
<p>The system that works is a <strong>landing strip</strong>: one home for shoes, one for coats, one small station for keys and mail, all within arm's reach of the door. Everything below is slim, wall-mounted or both.</p>""",
        sections=[
            ("shoes-first", "Shoes first: hide them in a slim cabinet", """
<p>Shoes are 80% of entryway mess. A <strong>flip-drawer shoe cabinet</strong> only about 25 cm deep hides a family's everyday pairs behind doors, so the hallway reads as furniture, not a shoe pile. Keep the top surface clear for keys — or better, give keys their own station below.</p>""" + "{pick1}"),
            ("coats", "Coats go on the wall, not a stand", """
<p>A freestanding coat stand eats floor space a narrow hallway doesn't have. A <strong>wall-mounted rack</strong> holds the same coats in zero floor space. Mount it at a height where coat hems clear the shoe cabinet.</p>
<div class="callout"><p><strong>Renting?</strong> If you can't screw into the wall, an over-the-door hook rack on the nearest door does the same job with no holes at all.</p></div>""" + "{pick2}"),
            ("drop-zone", "Build a drop zone for keys and mail", """
<p>Keys and mail cause the daily scavenger hunt. One small wall station — <strong>hooks for keys, a slot for mail, a shelf for wallet and sunglasses</strong> — ends it. Everything you grab on the way out lives in one 40 cm stretch of wall.</p>""" + "{pick3}"),
            ("bench", "A bench that earns its footprint", """
<p>If there's width for one piece of furniture, make it a <strong>shoe bench</strong>: somewhere to sit while putting shoes on, with the shoes stored underneath or inside it. It replaces both a chair and a shoe rack.</p>""" + "{pick4}"),
            ("overflow", "Overflow shoes: stack them where you can see them", """
<p>Everyday pairs live by the door; the rest shouldn't. <strong>Clear stackable boxes</strong> turn off-season and occasional shoes into a tidy stack in a closet or under the bed, and because they're clear, you actually wear them again.</p>""" + "{pick5}"),
            ("wet-gear", "Give wet gear a corner", """
<p>Wet umbrellas propped against a wall wreck paint and floors. A <strong>slim umbrella stand with a drip tray</strong> takes one corner — about 20 cm square — and keeps the water contained.</p>""" + "{pick6}"),
            ("reset", "The 5-minute entryway reset", """
<p>Entryways drift daily, so the reset is short and frequent:</p>
<ol>
<li>Any pair of shoes past the household limit goes to the clear boxes.</li>
<li>Mail gets sorted at the station, not carried further into the home.</li>
<li>Coats not worn this week move to a bedroom closet.</li>
<li>Keys back on their hooks — every night, no exceptions.</li>
</ol>"""),
        ],
        picks={
            "pick1": pick(1, "Nicetree slim shoe cabinet with 2 flip drawers", "Best shoe storage",
                          "Only about 9.5 inches deep, with flip drawers that hide everyday pairs and a top surface that works as a console.",
                          "Narrow hallways and studio entrances.",
                          "Mostly tall boots; flip drawers are sized for shoes.",
                          link="https://www.amazon.com/dp/B0DSBRW7WN?tag=nookwise0a-20"),
            "pick2": pick(2, "Amazon Basics wall-mounted coat rack, 5 hooks", "Best wall hooks",
                          "Five double hooks on a wood plank, each holding up to 5 lb — coats up top, bags below, in zero floor space.",
                          "Entryways with a free stretch of wall by the door.",
                          "Renters who can't use screws; choose an over-door rack instead.",
                          link="https://www.amazon.com/dp/B07L2XBB4R?tag=nookwise0a-20"),
            "pick3": pick(3, "Dahey key holder and mail organiser with shelf", "Best drop zone",
                          "A mail slot, four double key hooks and a small top shelf for wallet and sunglasses — the whole grab-and-go station in one piece.",
                          "Households that lose keys or drown in hallway mail.",
                          "Hanging heavy coats; it's sized for keys and letters.",
                          link="https://www.amazon.com/dp/B07SYNVVQN?tag=nookwise0a-20"),
            "pick4": pick(4, "Haotian shoe storage bench with cushion", "Best seat + storage",
                          "A cushioned seat over a flip-drawer shoe cabinet, made for narrow entryways where you sit to put shoes on.",
                          "Entries around 80 cm wide or more.",
                          "Very tight halls; measure the width before ordering.",
                          link="https://www.amazon.com/dp/B09RF427J4?tag=nookwise0a-20"),
            "pick5": pick(5, "Kuject clear stackable shoe boxes, 12-pack", "Best for overflow shoes",
                          "Clear, foldable boxes that stack into a stable tower, so off-season pairs stay visible instead of forgotten in bags.",
                          "Sneaker collections and seasonal shoes stored in a closet.",
                          "The two pairs you wear every day; keep those by the door.",
                          link="https://www.amazon.com/dp/B09VC2TWQ8?tag=nookwise0a-20"),
            "pick6": pick(6, "SONGMICS umbrella stand with drip tray", "Best for wet gear",
                          "A square steel stand that fits a corner, with a detachable drip tray and hooks for folding umbrellas and canes.",
                          "Rainy climates and homes with a free entryway corner.",
                          "Entries with no floor corner at all; wall-mount hooks instead.",
                          link="https://www.amazon.com/dp/B0C85BSLJJ?tag=nookwise0a-20"),
        },
    ),
]
