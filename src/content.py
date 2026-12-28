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

ARTICLES.append({'slug': 'small-pantry-organization-ideas', 'title': 'Small Pantry Organization Ideas That End the Shelf Shuffle', 'short': 'Small Pantry Organization Ideas', 'description': 'Small pantry organization ideas for cupboards and tiny pantries: decant into clear containers, tier the cans, use the door, spin the corners and label everything.', 'tag': 'Pantry', 'scene': 'pantry', 'color': 'var(--mint)', 'date': '2026-12-09', 'minutes': 9, 'intro': '<p>A small pantry rarely lacks space. It lacks visibility. Three jars of the same spice hide behind each other, the flour bag slumps into the pasta, and every meal starts with the shelf shuffle: moving ten things to reach the one thing you need.</p>\n<p>The fix is a system, not more shelves: one family of containers, stadium seating for jars, the door put to work, and labels that survive whoever unpacks the shopping. Six moves, most of them done in an afternoon.</p>', 'sections': [('decant', 'Decant the staples into one container family', '<p>Bags and boxes are the enemy: they slump, tear, and hide how much is left. Move flour, sugar, rice, pasta and cereal into one family of clear, airtight containers and the shelf instantly reads like a stock list — you can see what is running low before it runs out.</p>\n{pick1}\n<div class="callout"><p><strong>Keep the cooking instructions.</strong> Snip the directions off the packet and tape them to the back of the container before you recycle the box.</p></div>'), ('tiers', 'Give cans and jars stadium seating', '<p>On a flat shelf, only the front row exists. A tiered rack lifts the back rows into view, so the chickpeas stop expiring behind the tomatoes. It is the cheapest visibility upgrade in the whole pantry.</p>\n{pick2}'), ('door', 'The door is a whole extra shelf unit', '<p>The inside of the pantry door is a vertical shelf you already own. A hanging rack there takes spices, wraps, stock cubes and packets — the small, light things that get lost on deep shelves — and puts them at eye level.</p>\n{pick3}'), ('corners', 'Spin the dead corners', '<p>Every pantry has a corner where bottles go to be forgotten. A large turntable turns that dead zone into a carousel: oils and sauces rotate out instead of hiding. One spin replaces the reach-and-topple.</p>\n{pick4}'), ('baskets', 'Basket the awkward stuff', '<p>Packets, onions, snack bars and the odd-shaped things that fit nowhere: give them baskets. One basket per job — baking, snacks, lunchboxes — turns rummaging into grabbing, and a basket lifts out for a proper sort.</p>\n{pick5}'), ('labels', 'Label like you mean it', '<p>A system only survives if everyone can maintain it. Preprinted labels on containers and baskets mean the rice goes back in the rice jar no matter who unpacks. Waterproof vinyl survives the inevitable spills.</p>\n{pick6}'), ('reset', 'The 10-minute weekly reset', '<p>Once a week, before the shop: front-row everything, wipe one shelf, and write the shopping list from what the containers tell you. The pantry stays honest because the system makes the honest state the easy state.</p>')], 'picks': {'pick1': {'n': 1, 'name': 'Rubbermaid Brilliance pantry containers, set of 4', 'best': 'Best staple containers', 'why': 'Crystal-clear Tritan canisters with latching airtight lids; flour, sugar and pasta stay fresh and you can see levels at a glance.', 'yes': 'Decanting flour, sugar, pasta and cereal in a small pantry.', 'no': 'Very long spaghetti in bulk; the largest container is 16 cups.', 'link': 'https://www.amazon.com/dp/B0755GJMVN?tag=nookwise0a-20'}, 'pick2': {'n': 2, 'name': 'Copco 3-tier non-skid spice rack', 'best': 'Best tiered shelf', 'why': 'Stadium steps for jars and cans with a non-skid surface, so bottles stay put when you grab one from the back row.', 'yes': 'Deep shelves where jars hide behind jars.', 'no': 'Extra-tall bottles on the top step under a low shelf.', 'link': 'https://www.amazon.com/dp/B0036OQU56?tag=nookwise0a-20'}, 'pick3': {'n': 3, 'name': 'Delamu over-the-door pantry organiser, 6-tier', 'best': 'Best door storage', 'why': 'Six metal baskets that hang on the pantry door for spices, wraps and packets — a whole shelf unit in space you already own.', 'yes': 'Renters: it hangs over the door, no screws needed.', 'no': 'Doors with very tight frame clearance; check the hook depth.', 'link': 'https://www.amazon.com/dp/B0C4LPSQP3?tag=nookwise0a-20'}, 'pick4': {'n': 4, 'name': 'Copco Pro 15-inch lazy Susan turntable', 'best': 'Best for corners', 'why': 'A big non-skid turntable that spins oils, sauces and jars out of the dead corner and into reach.', 'yes': 'Corner shelves and deep cabinets.', 'no': 'Shelves narrower than 15 inches across.', 'link': 'https://www.amazon.com/dp/B08GCXPRMJ?tag=nookwise0a-20'}, 'pick5': {'n': 5, 'name': 'Casafield water hyacinth pantry baskets, set of 4', 'best': 'Best baskets', 'why': 'Woven baskets with chalkboard labels that corral packets, onions and snack bars into grab-and-go zones.', 'yes': 'Open shelves and mixed packet clutter.', 'no': 'Wet or steamy spots; woven hyacinth prefers dry storage.', 'link': 'https://www.amazon.com/dp/B0CQKL4ZV8?tag=nookwise0a-20'}, 'pick6': {'n': 6, 'name': 'Talented Kitchen clear vinyl pantry labels, 154-pack', 'best': 'Best labels', 'why': 'Preprinted waterproof labels in a clean script for every staple, so the system survives whoever unpacks the shopping.', 'yes': 'Container systems and basket zones.', 'no': 'Staples you change weekly; save the blank labels for those.', 'link': 'https://www.amazon.com/dp/B071R3PKNB?tag=nookwise0a-20'}}, 'pins': ['Small Pantry Organization Ideas That Actually Work', 'Decant Once: The Clear Container Pantry System', 'Pantry Door Storage You Are Not Using Yet']})


ARTICLES.append({'slug': 'under-bed-storage-ideas-small-bedrooms', 'title': 'Under-Bed Storage Ideas: Turn the Dead Zone Into a Second Closet', 'short': 'Under-Bed Storage Ideas', 'description': 'Under-bed storage ideas for small bedrooms: soft bags, vacuum bags for the seasonal swap, rolling frames, shoe organisers, garment bags and one hard tote.', 'tag': 'Bedroom', 'scene': 'underbed', 'color': 'var(--coral)', 'date': '2026-12-09', 'minutes': 9, 'intro': "<p>Under the average bed sits roughly a wardrobe's worth of empty space, currently occupied by dust and one lost sock. In a small bedroom that is too much storage to waste — but it only works if what goes under there is flat, protected and easy to pull back out.</p>\n<p>Match the container to how often you reach for it: soft bags for the seasonal deep-store, wheels for weekly use, and one hard tote for anything crushable. Here is the full system.</p>", 'sections': [('soft-bags', 'Soft bags for the deep store', '<p>Off-season bedding and sweaters belong in big, flat, zippered bags with a clear window, so in six months you can see what is inside without opening anything. Breathable fabric beats plastic boxes for textiles that sit for months.</p>\n{pick1}'), ('vacuum', 'Vacuum bags for the seasonal swap', '<p>A duvet vacuum-sealed is a third of its size. Do the whole winter layer — duvet, coats, spare pillows — in one session each spring, and the bags stack flat under the bed instead of colonising the wardrobe.</p>\n{pick2}\n<div class="callout"><p><strong>Loft warning.</strong> Vacuum storage flattens down and feather fill; give treasured down items a soft bag instead, or re-loft them for a day each season.</p></div>'), ('wheels', 'Wheels for the things you reach for weekly', "<p>Anything you need more than once a month should roll. Low frames on wheels with clear lids turn the under-bed into a drawer: gym kit, craft supplies, the kids' current toy rotation — out and back in seconds, no dragging, no dust clouds.</p>\n{pick3}"), ('shoes', 'A flat home for off-season shoes', '<p>Boots in winter, sandals in summer: the off-season half of your shoes can live flat under the bed in a low organiser with a clear cover, instead of forming a second pile by the door.</p>\n{pick5}'), ('garment', 'Protect the good clothes properly', '<p>Suits, dresses and the coat you wear twice a year deserve covers, not a heap. Breathable garment bags at the back of the rail keep them dust-free and unwrinkled until their moment comes.</p>\n{pick4}'), ('totes', 'One hard tote for the heavy and fragile', '<p>Decorations, keepsakes, books and anything heavy or breakable goes in a latching hard tote. It stacks, it protects, and it stops the soft bags getting crushed by the one box of hardback books.</p>\n{pick6}'), ('reset', 'Label at the foot of the bed', '<p>The system fails if you have to pull everything out to find anything. Keep a small list inside the last bag — or a note on your phone — of what lives under there and where. Future you, mid-season-swap, says thanks.</p>')], 'picks': {'pick1': {'n': 1, 'name': 'Budding Joy 90L under-bed storage containers', 'best': 'Best soft under-bed bags', 'why': 'Huge 90-litre foldable bags with a clear window and reinforced handles, sized flat for under-bed sliding.', 'yes': 'Bedding, sweaters and off-season clothes.', 'no': 'Beds with very low clearance when the bags are stuffed full.', 'link': 'https://www.amazon.com/dp/B09Q38H2J4?tag=nookwise0a-20'}, 'pick2': {'n': 2, 'name': 'Amazon Basics vacuum storage bags, 5-pack', 'best': 'Best vacuum bags', 'why': 'Suck the air out of duvets and winter coats and they stack a third as thick; hand pump included.', 'yes': 'Bulky textiles: duvets, coats, spare pillows.', 'no': 'Down and feather items you want to keep lofty long-term.', 'link': 'https://www.amazon.com/dp/B07RSCPH4N?tag=nookwise0a-20'}, 'pick3': {'n': 3, 'name': 'Yecaye under-bed storage with wheels, 2-pack', 'best': 'Best rolling storage', 'why': 'Low metal frames on 360-degree wheels with clear lids; roll out, grab, roll back — no dragging.', 'yes': "Weekly-use gear: gym kit, craft boxes, kids' toys.", 'no': 'Very thick carpet; wheels prefer hard floors and low pile.', 'link': 'https://www.amazon.com/dp/B0CCCR2Z9V?tag=nookwise0a-20'}, 'pick4': {'n': 5, 'name': 'HomeClean garment bags for hanging clothes, 6-pack', 'best': 'Best garment bags', 'why': 'Breathable zippered covers that keep suits and dresses dust-free at the back of the rail until their season.', 'yes': 'Occasion wear stored in the wardrobe.', 'no': 'Gowns longer than the 40-inch bags.', 'link': 'https://www.amazon.com/dp/B078W4L1MX?tag=nookwise0a-20'}, 'pick5': {'n': 4, 'name': 'Lifewit under-bed shoe storage organiser, set of 2', 'best': 'Best shoe storage', 'why': 'Two low-profile organisers with clear covers hold up to 24 pairs flat under the bed.', 'yes': 'Off-season shoes crowding the entryway.', 'no': 'Tall boots; they belong in the hard tote instead.', 'link': 'https://www.amazon.com/dp/B09GVGM6BX?tag=nookwise0a-20'}, 'pick6': {'n': 6, 'name': 'IRIS USA 53 Qt stackable storage bin with lid', 'best': 'Best hard tote', 'why': 'A sturdy latching tote for the heavy or fragile overflow: decorations, books and keepsakes.', 'yes': 'Anything crushable or heavy that bags cannot protect.', 'no': "Low bed frames; measure the tote's height first.", 'link': 'https://www.amazon.com/dp/B00BCLIWGA?tag=nookwise0a-20'}}, 'pins': ['Under-Bed Storage Ideas for Small Bedrooms', 'The Dead Zone Under Your Bed Is a Second Closet', 'Seasonal Clothes Storage That Actually Fits']})


ARTICLES.append({'slug': 'small-home-office-desk-organization', 'title': 'Small Desk Organization: A Home Office That Fits on One Desk', 'short': 'Small Desk Organization Ideas', 'description': 'Small desk organization for tiny home offices: drawers on the desk, a monitor riser, wall files, drawer trays, paper trays and one box that hides every cable.', 'tag': 'Home Office', 'scene': 'desk', 'color': 'var(--accent)', 'date': '2026-12-09', 'minutes': 9, 'intro': '<p>A small desk fails by inches. The notebook creeps into the keyboard zone, cables colonise the floor, and paper breeds in the corner until the desk is storage with a laptop balanced on top.</p>\n<p>The fix is to give every category a physical home with edges: drawers on top of the desk, paper on the wall, cables in one box. Six pieces, and the desk goes back to being a place to work.</p>', 'sections': [('drawers-on-top', 'Put drawers on the desk, not in it', '<p>Most small desks have no drawers, so small things live loose on the surface. A compact desktop chest gives pens, drives, chargers and notebooks four real drawers — everything grabbable, nothing visible.</p>\n{pick1}'), ('screen-up', 'Raise the screen, win back the desk', '<p>A monitor riser lifts the screen to eye level and creates a parking bay underneath for the keyboard, plus a drawer for the notebook and phone. It is the single biggest space-and-posture win on a small desk.</p>\n{pick3}'), ('paper', 'Paper gets two homes: tray and wall', '<p>Paper on the desk should be passing through, not living there. Stacking trays handle the in-and-out flow; a cascading wall organiser holds the current projects where you can see them — on the wall, not under your elbows.</p>\n{pick6}\n{pick4}'), ('drawer-trays', 'Divide the one drawer you have', '<p>If your desk does have a drawer, it is probably a junk drawer. A modular tray set tiles it into compartments sized for what you actually keep, so the drawer opens to order instead of archaeology.</p>\n{pick5}'), ('cables', 'Cables: one box, one rule', '<p>The rule: if it plugs in, its cable lives in the box. A lidded cable box swallows the power strip and the brick collection, and the floor under the desk goes from nest to nothing.</p>\n{pick2}\n<div class="callout"><p><strong>Label both ends.</strong> A wrap of tape with the device name at each end of every cable saves the unplug-the-wrong-thing ritual forever.</p></div>'), ('reset', 'The Friday 5-minute shutdown', '<p>End the week with the desk empty: paper filed or recycled, cables in the box, drawers shut. Monday-you sits down to a desk that is ready, and the system never drifts far enough to need a big clear-out.</p>')], 'picks': {'pick1': {'n': 1, 'name': 'DEAYOU bamboo desk organiser with 4 drawers', 'best': 'Best desktop drawers', 'why': 'A solid bamboo mini-chest that swallows pens, drives, chargers and notebooks into four real drawers.', 'yes': 'Desks with no drawers at all.', 'no': 'Full-size files; it is stationery scale.', 'link': 'https://www.amazon.com/dp/B09Q8Z3YYV?tag=nookwise0a-20'}, 'pick2': {'n': 6, 'name': 'D-Line cable management box, large', 'best': 'Best cable box', 'why': 'A big lidded box that hides the power strip and brick collection, with cable exits at both ends.', 'yes': 'Floor cable nests under the desk.', 'no': 'Oversized gaming power bricks; check the internal length.', 'link': 'https://www.amazon.com/dp/B00B1EO1RM?tag=nookwise0a-20'}, 'pick3': {'n': 2, 'name': 'Simple Houseware monitor stand riser with drawer', 'best': 'Best monitor riser', 'why': 'Raises the screen to eye level and hides a slide-out drawer plus keyboard parking underneath.', 'yes': 'Laptop-and-monitor setups on shallow desks.', 'no': 'Ultrawide monitors wider than the stand.', 'link': 'https://www.amazon.com/dp/B075KP5JLH?tag=nookwise0a-20'}, 'pick4': {'n': 4, 'name': 'Smead cascading wall organiser, 6 pockets', 'best': 'Best wall files', 'why': 'Six cascading pockets that fan current projects down the wall beside the desk, off the work surface.', 'yes': 'Paper-heavy work in an office with no filing cabinet.', 'no': 'Renters who cannot use even small screws or hooks.', 'link': 'https://www.amazon.com/dp/B00H0FJLZS?tag=nookwise0a-20'}, 'pick5': {'n': 5, 'name': 'SMARTAKE 37-piece drawer organiser trays', 'best': 'Best drawer trays', 'why': 'A modular tray set in four sizes that tiles any desk drawer into compartments that stay put.', 'yes': 'The one junk drawer every desk has.', 'no': 'Very deep drawers; the trays are shallow by design.', 'link': 'https://www.amazon.com/dp/B0C81NRFXJ?tag=nookwise0a-20'}, 'pick6': {'n': 3, 'name': 'Mind Reader stackable paper trays, 2-pack', 'best': 'Best paper trays', 'why': 'Mesh letter trays that stack as high as your paper flow needs: in, out, and nothing in between.', 'yes': 'Printers and paperwork on the desk corner.', 'no': 'Anyone fully paperless; the wall organiser is enough.', 'link': 'https://www.amazon.com/dp/B07QFB9VYJ?tag=nookwise0a-20'}}, 'pins': ['Small Desk Organization for Tiny Home Offices', 'Hide Every Cable: The Calm Desk Setup', 'One Desk, Zero Clutter']})


ARTICLES.append({'slug': 'small-bedroom-organization-ideas', 'title': 'Small Bedroom Organization Ideas for Rooms That Are Mostly Bed', 'short': 'Small Bedroom Organization Ideas', 'description': 'Small bedroom organization ideas when there is no room for more furniture: divided drawers, a hanging bedside, jewellery on a hanger, shelf cubes and a spinning vanity.', 'tag': 'Bedroom', 'scene': 'bedroom', 'color': 'var(--violet)', 'date': '2026-12-09', 'minutes': 9, 'intro': '<p>In a small bedroom the bed takes the floor, the wardrobe takes the wall, and everything else negotiates for the leftovers. There is no room for more furniture — so the storage has to hide inside the furniture you already have.</p>\n<p>Drawers get divided, the bedside hangs instead of standing, and shelves turn into pull-out cubes. Six ideas that add storage without adding a single piece of furniture.</p>', 'sections': [('drawers', 'Divide every dresser drawer', '<p>An undivided dresser drawer is a laundry basket you close. Spring-loaded dividers turn it into rows — tees, socks, underwear — so clothes stay folded in files you can see from above, and one missing sock stops unravelling the whole drawer.</p>\n{pick1}'), ('bedside', 'No nightstand? Hang the bedside instead', '<p>When there is no floor for a nightstand, the bedside can hang: a caddy strapped to the bed rail holds phone, book, glasses and bottle. For a solid surface, a clip-on shelf clamps to the rail and takes the lamp and the water glass.</p>\n{pick2}\n{pick6}'), ('jewellery', 'Jewellery lives on a hanger, not in a pile', "<p>Necklaces tangle in drawers and earrings lose their partners. A hanging jewellery organiser takes one hanger's worth of wardrobe rail and gives every piece a clear pocket or loop of its own.</p>\n{pick3}"), ('cubes', 'Cubes turn any shelf into drawers', '<p>Open shelves and wardrobe shelves collect heaps. Fabric cubes turn them into pull-out drawers: one for gym kit, one for scarves, one for the chargers-and-cables diaspora. Pull, grab, slide back.</p>\n{pick4}'), ('vanity', 'A spinning vanity for the dresser top', '<p>The dresser top is prime real estate that bottles colonise. A compact rotating organiser corrals daily makeup and skincare into one footprint, and a spin replaces the morning rummage.</p>\n{pick5}\n<div class="callout"><p><strong>The one-in rule.</strong> A small bedroom stays tidy when the dresser top has a hard border: what does not fit in the organiser lives somewhere else.</p></div>'), ('reset', 'The 5-minute nightly reset', '<p>Clothes to the wardrobe or the wash basket, jewellery to its hanger, the bedside caddy loaded for the night. Five minutes, and the smallest room in the home wakes up as the calmest.</p>')], 'picks': {'pick1': {'n': 1, 'name': 'Utoplike bamboo drawer dividers, 4-pack', 'best': 'Best drawer dividers', 'why': 'Spring-loaded bamboo dividers that turn one deep dresser drawer into rows for tees, socks and underwear.', 'yes': 'Deep drawers where clothes slide into one pile.', 'no': 'Drawers outside the 15 to 17.7 inch fit range.', 'link': 'https://www.amazon.com/dp/B07PX4DDT8?tag=nookwise0a-20'}, 'pick2': {'n': 2, 'name': 'Lilithye bedside caddy organiser', 'best': 'Best bedside caddy', 'why': 'Straps to the bed rail and holds phone, book, glasses and water bottle where a nightstand will not fit.', 'yes': 'Bunk beds, box rooms and bed-against-the-wall setups.', 'no': 'Thick upholstered frames with no rail to strap to.', 'link': 'https://www.amazon.com/dp/B09DKPYXWH?tag=nookwise0a-20'}, 'pick3': {'n': 4, 'name': 'Umbra Little Black Dress hanging jewellery organiser', 'best': 'Best jewellery storage', 'why': 'A double-sided hanging organiser with clear pockets and loops that lives on the wardrobe rail like a garment.', 'yes': 'Necklace tangles and single earrings lost in a drawer.', 'no': 'Chunky statement pieces; the pockets are jewellery scale.', 'link': 'https://www.amazon.com/dp/B005OQFLM2?tag=nookwise0a-20'}, 'pick4': {'n': 5, 'name': 'Amazon Basics fabric storage cubes, 6-pack', 'best': 'Best shelf cubes', 'why': 'Sturdy fabric cubes that turn open shelves and wardrobe tops into tidy pull-out drawers.', 'yes': 'Open shelving and wardrobe shelves.', 'no': 'Cube units over 11 inches; check your shelf size.', 'link': 'https://www.amazon.com/dp/B09TTS4WKJ?tag=nookwise0a-20'}, 'pick5': {'n': 6, 'name': 'Masirs small rotating makeup organiser', 'best': 'Best vanity organiser', 'why': "A compact spinning caddy that keeps daily makeup and skincare within one hand's reach on the dresser top.", 'yes': 'Dresser-top clutter in small bedrooms.', 'no': 'Full skincare collections; it is daily-driver size.', 'link': 'https://www.amazon.com/dp/B0C91RMSLD?tag=nookwise0a-20'}, 'pick6': {'n': 3, 'name': 'BedShelfie bedside shelf, Cable Catch', 'best': 'Best clip-on shelf', 'why': 'A clamp-on tray that becomes a nightstand on any bed rail, with a cable catch for the charging lead.', 'yes': 'Top bunks and beds with zero floor space beside them.', 'no': 'Round rails; it clamps best on square rails.', 'link': 'https://www.amazon.com/dp/B09XLWZ1T1?tag=nookwise0a-20'}}, 'pins': ['Small Bedroom Organization Ideas That Add Storage', 'No Room for a Nightstand? Do This Instead', 'Dresser Drawers That Stay Tidy']})


ARTICLES.append(
dict(
        slug="new-year-tidy-home-reset",
        scene="home",
        tag="Home",
        color="var(--sun)",
        title="The New Year Tidy Home Reset: One Room a Day for 7 Days",
        short="New Year Tidy Home Reset: 7 Days, 7 Rooms",
        description="A New Year tidy home reset for small homes: one room a day for 7 days, with a 30-minute routine per room, renter-friendly storage and a keep-it-tidy habit to finish.",
        date="2026-12-09",
        minutes=9,
        pins=["New Year Tidy Home Reset: One Room a Day",
              "7 Days to a Calmer Small Home",
              "The January Reset for Small Spaces"],
        intro="""<p>A whole-home reset sounds like a weekend lost to cleaning. Done one room a day, it is seven half-hours — and by the end of the week every room you live in has a system, not just a tidy surface.</p>
<p>This plan is built for small homes and rentals: nothing needs drilling, nothing needs a big shop first, and each day ends with the room <em>usable</em>, not half-finished. Start it in early December and the January surge of fresh-start energy does the rest — or start it any week you need a reset.</p>
<p>Each day follows the same rhythm: set a 30-minute timer, clear the surfaces first so you can see what you actually own, then put back only what earns its place.</p>""",
        sections=[
            ("prep", "Before day 1: the 15-minute setup", """
<p>Do this once, before the week starts, and every day gets faster. You need three bags and a timer: one bag for donations, one box for things that belong in another room, and one bin bag for rubbish. Keep them by the front door all week so nothing you remove sneaks back onto a shelf.</p>
<p>Take a quick photo of each room before you start. Small homes change slowly, and a before photo is the only honest way to see a week's progress Then pick your seven days and write them on the fridge: same time each day works best.</p>"""),
            ("day1", "Day 1 — Entryway: the 5-minute exit", """
<p>Everything you grab on the way out lives here, so it is the fastest win. Empty the entryway completely, then put back only what you use daily: keys, bag, coat, shoes.</p>
<ul>
<li>A <strong>small tray or bowl</strong> by the door for keys and change — nothing else lives in it.</li>
<li>One hook per person, no more. Extra coats go to the closet.</li>
<li>A <strong>slim shoe tray</strong> keeps the floor clear and the dirt in one place.</li>
</ul>
<p>Set a rule now: nothing is left by the door that does not belong to leaving the house. One pair of shoes per person out on the tray, the rest in the closet — and empty the key tray once a week, because receipts, coins and dead batteries collect there faster than anywhere else in the house.</p>""" + "{pick1}"),
            ("day2", "Day 2 — Kitchen: counters back to zero", """
<p>Clear every counter, wipe them down, and only put back what you used yesterday. Appliances you use weekly, not daily, move into a cabinet.</p>
<p>Then fix the worst drawer: empty it, bin the broken and duplicate tools, and give the rest a <strong>drawer organiser</strong> so it stays sorted. A kitchen that starts the day at zero is a kitchen you can cook in without clearing up first.</p>
<p>Finish with the two spots that undo a tidy kitchen fastest: the sink, which should be empty before bed, and the top of the fridge, which is storage, not a shelf for things with no home.</p>""" + "{pick2}"),
            ("day3", "Day 3 — Fridge and pantry: the use-first sweep", """
<p>Pull everything out of the fridge, bin what is spoiled, and move anything nearly finished into one <strong>"use first" bin</strong> on the top shelf — tonight's dinner starts there. Do the same in the pantry: group by use (breakfast, cooking, snacks) and put the oldest at the front.</p>
<p>While everything is out, check dates properly: condiments and sauces are the usual suspects, and a half-used jar from last year is taking the space of something you will actually eat. Wipe the shelves before anything goes back, and leave one empty spot on each shelf — a full fridge looks organised for a day and then collapses, because there is nowhere to put the shopping. If your fridge guide is already set up, this is the 10-minute version of it — see our <a href="/articles/small-fridge-organization-ideas.html">fridge organisation guide</a> for the full zone system.</p>
<p>Write the shopping list from the empty spaces, not from memory.</p>"""),
            ("day4", "Day 4 — Closet: the backwards-hanger edit", """
<p>Turn every hanger backwards. Over the next month, anything still backwards is a candidate to donate — but today, just do the easy half: pull out anything you know you will not wear again and bag it for donation now.</p>
<p>Then make the closet work with what is left: matching slim hangers, a <strong>second hanging rod</strong> for shirts, and dividers on the top shelf. See our <a href="/articles/small-closet-organization-ideas.html">small closet guide</a> for the full setup.</p>
<p>Do the floor last, because it is where the closet actually fails: shoes in pairs, nothing loose, and one bag or box for the accessories that migrate here from other rooms. From today, one in, one out — a new top means an old one leaves.</p>""" + "{pick3}"),
            ("day5", "Day 5 — Bathroom and laundry: small spaces, big calm", """
<p>Small wet rooms go messy fastest. Empty the cabinet under the sink, keep only what you use weekly, and contain the rest in one <strong>caddy or small basket</strong> per person.</p>
<p>In the laundry corner, sort the system not the pile: one basket for lights, one for darks, and a <strong>slim rolling cart</strong> in the gap beside the machine for detergent and pegs. See our <a href="/articles/small-laundry-room-organization.html">small laundry room guide</a> for the vertical-storage version of this.</p>
<p>Check dates while you are in there: medicines, sunscreen and half-used products expire quietly, and an expired bottle is just clutter with a label. One towel per person on the rail, the rest folded and stored.</p>""" + "{pick4}"),
            ("day6", "Day 6 — Living room: one home for everything", """
<p>The living room is where things with no home end up. Give the three usual suspects a fixed place: remotes and chargers in a <strong>small lidded basket</strong> on the shelf, books and magazines in one stack only, and a <strong>storage ottoman or lidded box</strong> for blankets and the things that migrate here from other rooms.</p>
<p>Then set the 10-minute evening reset: every night, everything in this room goes back to its home. It is the habit that keeps days 1–5 from unravelling.</p>
<p>Deal with cables while you are here, because they are half the visual mess: one charging spot, chargers coiled and clipped, and anything you have not plugged in for a month goes in a labelled box in a cupboard. Cap the book and magazine stack at what fits on one shelf — when it grows past that, the oldest leaves.</p>""" + "{pick5}"),
            ("day7", "Day 7 — Desk and the keep-it-tidy habit", """
<p>Last day, the smallest room: your desk or work corner. Clear it to zero, keep only what you used this week, and file the rest — papers in one tray, cables in one <strong>cable organiser</strong>, pens in one pot.</p>
<p>Then write the week's one-line rule for each room on a card and stick it inside a cupboard door: entryway clear, counters at zero, use-first bin, hangers forward, one basket per person, 10-minute evening reset. A reset only lasts if the rule is shorter than the excuse.</p>
<p>Sort the paper properly before you file it: action, file, recycle — and if a paper needs no action and you would never look for it again, it is recycling, not filing. Photograph the receipts and guarantees you need to keep, then let the paper go.</p>""" + "{pick6}"),
            ("keep", "After the 7 days: the weekly 30 minutes", """
<p>Keep the reset with one 30-minute session a week, same day each week: 10 minutes on the room that drifted most, 10 minutes on the fridge use-first bin, 10 minutes on laundry and surfaces. Small homes stay tidy by subtraction and by routine, not by buying more organisers.</p>
<p>When a room slips — and one will, usually the entryway or the living room — do not redo the whole week. Run that room's day again, on its own, in 30 minutes, and it is back. That is the whole point of a one-room-a-day system: no room is ever more than one half-hour from tidy again.</p>"""),
        ],
        picks={
            "pick1": pick(1, "Slim shoe tray with a raised edge", "Best for the entryway",
                          "Catches mud and water in one wipeable tray and marks the exact spot shoes belong.",
                          "Hallways and entryways with hard floors.",
                          "Deep-pile carpet by the door, where a tray wobbles.", link="https://www.amazon.com/dp/B0G3RQ4XKD?tag=nookwise0a-20"),
            "pick2": pick(2, "Adjustable drawer organiser trays", "Best for the kitchen drawer",
                          "Mix-and-match trays fit odd drawer sizes and stop utensils sliding into one pile.",
                          "Cutlery, utensils and the junk drawer.",
                          "Very shallow drawers under 5 cm deep; measure first.", link="https://www.amazon.com/dp/B08KXKVT4K?tag=nookwise0a-20"),
            "pick3": pick(3, "Hanging closet rod extender", "Best space doubler",
                          "Hooks over the existing rod to add a lower rail, with no tools — the fastest closet win in this reset.",
                          "Shirts, skirts and folded trousers.",
                          "Closets full of long dresses and coats.", link="https://www.amazon.com/dp/B004ZVN75U?tag=nookwise0a-20"),
            "pick4": pick(4, "Slim rolling storage cart (3–4 tier)", "Best for the laundry gap",
                          "Fits the narrow gap beside a washer and rolls out, keeping detergent and pegs off the floor.",
                          "Any gap of about 15 cm or more.",
                          "Very heavy bulk detergent jugs. Keep those on the floor.", link="https://www.amazon.com/dp/B0829P3CBR?tag=nookwise0a-20"),
            "pick5": pick(5, "Lidded storage basket or ottoman", "Best for the living room",
                          "One lidded box hides blankets, remotes and chargers and doubles as a side table or footrest.",
                          "Small living rooms with no spare cupboard.",
                          "Homes where it would block a walkway; measure the spot first.", link="https://www.amazon.com/dp/B00PC74FQG?tag=nookwise0a-20"),
            "pick6": pick(6, "Cable organiser box and clips", "Best for the desk",
                          "Hides a power strip and routes cables so the desk starts the day clear, not tangled.",
                          "Work-from-home desks and TV corners.",
                          "Desks with a single device and no cables to hide.", link="https://www.amazon.com/dp/B00B1EO1RM?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="small-living-room-organization-ideas",
        scene="livingroom",
        tag="Living Room",
        color="var(--violet)",
        title="Small Living Room Organization Ideas That Hide the Clutter in Plain Sight",
        short="Small Living Room Organization Ideas",
        description="Small living room organization ideas for renters: a storage ottoman, woven baskets, a sofa caddy, a blanket ladder and under-sofa storage, all with no drilling.",
        date="2026-12-14",
        minutes=8,
        pins=["Small Living Room Organization Ideas That Actually Work",
              "No Cupboards? Hide Living Room Clutter in Plain Sight",
              "The 10-Minute Evening Reset for a Small Living Room"],
        intro="""<p>The living room is where a small home keeps everything that has no home: remotes, chargers, blankets, board games, the book you are halfway through and three things that migrated from other rooms. In a rental there is rarely a spare cupboard to absorb it, so the answer is not more furniture — it is furniture and containers that hide storage in plain sight.</p>
<p>Everything in this guide is freestanding and removable. Nothing needs drilling, and nothing will cost you your deposit when you move out.</p>""",
        sections=[
            ("homes", "Start by giving the usual suspects a home", """
<p>Before buying anything, walk the room and list what is actually out of place. In most small living rooms it is the same five things: remotes and chargers, blankets and throws, books and magazines, games and hobby bits, and cables. Each one needs exactly one home, close to where it is used.</p>
<ul>
<li><strong>Remotes and chargers:</strong> one spot beside the sofa, not the coffee table.</li>
<li><strong>Blankets:</strong> visible but contained — a ladder or basket, never a pile on the sofa arm.</li>
<li><strong>Books and magazines:</strong> one stack or one basket, capped at what fits.</li>
<li><strong>Games and hobby bits:</strong> hidden storage — inside an ottoman or under the sofa.</li>
<li><strong>Cables:</strong> one charging spot for the whole room.</li>
</ul>
<div class="callout"><p><strong>The one-home rule.</strong> If an item has two possible homes, it will end up in neither. Pick one spot per category and defend it for a week; the room stays tidy almost by itself after that.</p></div>"""),
            ("ottoman", "A storage ottoman replaces the coffee table", """
<p>In a small living room, a coffee table is mostly a surface for clutter to land on. A storage ottoman does the same job — tray on top for drinks, feet up in the evening — and swallows blankets, games and spare cushions inside. A 30-inch bench size fits most two-seater sofas and doubles as extra seating when guests come.</p>""" + "{pick1}"),
            ("baskets", "Woven baskets: storage that looks like decor", """
<p>Baskets are the renter's cupboard. A set of three graduated seagrass baskets handles the overflow that makes a room look messy: the large one for throws, the medium for magazines and the book you are reading, the small for chargers, remotes and the bits that live on the side table. Because they look intentional, they can sit out in the open without reading as clutter.</p>""" + "{pick2}"),
            ("caddy", "A sofa caddy ends the remote hunt", """
<p>Remotes vanish because they have no home within arm's reach. A fabric caddy drapes over the sofa arm and gives remotes, phone, glasses and a magazine their own pockets, exactly where you sit. It also protects the armrest from wear — a small deposit-saver in a rental.</p>""" + "{pick3}"),
            ("ladder", "A blanket ladder uses the wall, not the floor", """
<p>Throws are the bulkiest soft clutter in the room. A leaning blanket ladder stores three or four of them vertically against a wall, taking almost no floor space and needing no fixings. It also turns your nicest blanket into part of the decor instead of a lump on the sofa.</p>""" + "{pick4}"),
            ("sidetable", "A C-shaped side table instead of a second table", """
<p>When floor space is tight, a C-shaped table slides its base under the sofa so the top hovers beside you — a home for a mug, a book and a phone that takes up no extra room. One with built-in charging also creates the room's single charging spot, which ends cables trailing across the floor.</p>""" + "{pick5}"),
            ("undersofa", "Under the sofa is free storage", """
<p>The gap under most sofas is 10–15 cm of dead space. A low rolling container turns it into a drawer for board games, spare cables, seasonal cushions and the things you only need monthly. Wheels matter: without them, under-sofa storage becomes a place things go to be forgotten. The same trick works under the bed — see our <a href="/articles/under-bed-storage-ideas-small-bedrooms.html">under-bed storage guide</a>.</p>""" + "{pick6}"),
            ("reset", "The 10-minute evening reset", """
<p>Storage only works if things go back. Set a timer for 10 minutes each evening: remotes in the caddy, throws on the ladder, books in the basket, games in the ottoman, mugs to the kitchen. It is the same habit that anchors day 6 of our <a href="/articles/new-year-tidy-home-reset.html">7-day tidy home reset</a>, and it is what keeps a small living room calm between proper cleans.</p>
<p>If the reset regularly takes longer than 10 minutes, the room is holding more than it can store. That is a decluttering signal, not a storage problem — one bag out, and the system works again.</p>"""),
        ],
        picks={
            "pick1": pick(1, "Storage ottoman bench, 30-inch (SONGMICS MAZIE)", "Best coffee-table replacement",
                          "A flipping lid hides blankets and games, the padded top works as a footrest or extra seat, and it folds flat when you move.",
                          "Small living rooms with a two-seater sofa and no spare cupboard.",
                          "Rooms where you need a hard table surface daily; use a tray on top or keep a small side table.",
                          link="https://www.amazon.com/dp/B0CDW3RWW7?tag=nookwise0a-20"),
            "pick2": pick(2, "Round seagrass storage baskets, set of 3 (GIB)", "Best-looking storage",
                          "Three graduated woven baskets with handles contain throws, magazines and chargers while looking like decor, not storage.",
                          "Rentals where storage has to sit out in the open.",
                          "Damp corners; natural seagrass prefers dry rooms.",
                          link="https://www.amazon.com/dp/B0D31739VD?tag=nookwise0a-20"),
            "pick3": pick(3, "Sofa armrest organiser caddy, 6 pockets (Joywell)", "Best for remotes",
                          "Drapes over the sofa arm with pockets for remotes, phone, tablet and magazines, exactly where you sit.",
                          "Anyone who loses the remote weekly.",
                          "Very narrow or rounded armrests; measure the arm width first.",
                          link="https://www.amazon.com/dp/B07GDBWNXW?tag=nookwise0a-20"),
            "pick4": pick(4, "Wooden blanket ladder, 57-inch (FUIN)", "Best vertical storage",
                          "Leans against the wall and holds three or four throws vertically, using almost no floor space and no fixings.",
                          "Small rooms with one bare stretch of wall.",
                          "Homes with climbing toddlers or cats that treat it as a gym; secure it or skip it.",
                          link="https://www.amazon.com/dp/B0CWRN2K4F?tag=nookwise0a-20"),
            "pick5": pick(5, "C-shaped side table with charging station (VASAGLE)", "Best small-space table",
                          "The base slides under the sofa so the top sits beside you, with USB ports and outlets for the room's one charging spot.",
                          "Sofas with at least a few centimetres of clearance underneath.",
                          "Low platform sofas with no gap underneath; measure before ordering.",
                          link="https://www.amazon.com/dp/B0D52ZQ7R9?tag=nookwise0a-20"),
            "pick6": pick(6, "Rolling under-sofa storage containers, 2-pack (Gawerk)", "Best hidden storage",
                          "Low metal-mesh drawers on wheels turn the dead space under the sofa into storage for games, cables and seasonal items.",
                          "Sofas with roughly 10 cm or more of clearance.",
                          "Very low sofas; measure the gap and the container height first.",
                          link="https://www.amazon.com/dp/B0CHRM5MW7?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="under-sink-organization-ideas",
        scene="undersink",
        tag="Kitchen",
        color="var(--mint)",
        title="Under-Sink Organization Ideas That Fit Around the Pipes",
        short="Under-Sink Organization Ideas",
        description="Under-sink organization ideas for kitchen and bathroom cabinets: sliding drawers, expandable shelves that fit around pipes, clear stackable drawers and door baskets, all renter-friendly.",
        date="2026-12-15",
        minutes=8,
        pins=["Under-Sink Organization That Fits Around the Pipes",
              "Stop Kneeling and Digging: Sliding Under-Sink Drawers",
              "The Under-Sink Checklist: Every Bottle With a Home"],
        intro="""<p>The cabinet under the sink is the most wasted space in a small home. Pipes cut through the middle, the back is dark, and everything you own ends up in one layer on the floor — so half the cabinet's height is empty air while bottles topple over each other.</p>
<p>The fix is not a bigger cabinet. It is storage shaped around the pipes: sliding drawers that bring the back to you, shelves that expand around the plumbing, and the inside of the door, which most people never use. Everything here is freestanding or adhesive, so renters can take it all when they move.</p>""",
        sections=[
            ("measure", "Measure the pipes before you buy anything", """
<p>Under-sink cabinets fail on measurements, not products. Before ordering, write down four numbers: cabinet width, depth, the height from floor to the bottom of the sink bowl, and where the pipes sit (centre, left or right) with the clearance on each side.</p>
<ul>
<li><strong>Tall bottles</strong> (spray cleaners, bleach) need about 28 cm of clear height.</li>
<li><strong>Sliding drawers</strong> need depth: most need 35–40 cm front to back.</li>
<li><strong>Door baskets</strong> need the door to close — check nothing inside sticks out into the basket's space.</li>
</ul>
<div class="callout"><p><strong>Empty it first.</strong> Pull everything out, check dates, and bin the duplicates. Most under-sink cabinets hold three half-used bottles of the same cleaner. One of each, plus one backup, is enough.</p></div>"""),
            ("sliding", "Sliding drawers bring the back to you", """
<p>The single biggest upgrade is a two-tier organiser whose baskets slide out. Instead of kneeling and reaching past the pipes, you pull the drawer toward you and everything is visible at once. Plastic versions never rust in a damp cabinet, which makes them a safe pick for bathrooms.</p>""" + "{pick1}"),
            ("expandable", "Expandable shelves fit around the plumbing", """
<p>When the pipes sit in the middle, a fixed shelf wastes both sides. An expandable two-tier shelf stretches to your cabinet's width and its panels lift out where the pipes pass through, so you gain a full second level instead of two awkward corners.</p>""" + "{pick2}"),
            ("clear", "Clear stackable drawers for the small stuff", """
<p>Sponges, dishwasher pods, cotton pads, spare toothbrushes — the small items are what make the cabinet look chaotic. Clear stackable drawers group them where you can see them, and stacking uses the vertical space beside the pipes that nothing else fits.</p>""" + "{pick3}"),
            ("door", "The inside of the door is free storage", """
<p>A basket that hooks over the cabinet door holds dish soap, brushes and sponges at the front, exactly where you reach for them, and uses space that is otherwise empty. No screws, no adhesive — it lifts off when you move out.</p>""" + "{pick4}"),
            ("spray", "Hang spray bottles instead of standing them", """
<p>Spray bottles are tall, tippy and always in the way. Adhesive hangers grip them by the trigger neck and mount on the cabinet wall or door, freeing the floor for everything else. Damage-free strips mean renters can remove them cleanly.</p>""" + "{pick5}"),
            ("turntable", "A turntable for the deep corner", """
<p>If one side of the cabinet is deep and dark, a lazy Susan turntable turns it into reachable storage: spin, and the bottle at the back comes to the front. A multi-pack lets you do the kitchen, bathroom and pantry in one go — see also our <a href="/articles/small-pantry-organization-ideas.html">small pantry guide</a>.</p>""" + "{pick6}"),
            ("keep", "Keep it that way: the one-in, one-out rule", """
<p>Under-sink cabinets refill themselves with duplicates. The rule that holds the system: a new bottle only goes in when the old one is finished or binned, and backups live in one labelled spot, not scattered. Once a month, pull the drawers out, wipe the cabinet floor, and check for leaks while you are there — catching a slow drip early is worth more than any organiser. For the rest of the kitchen, see our <a href="/articles/tiny-kitchen-organization-renters.html">tiny kitchen guide</a>.</p>"""),
        ],
        picks={
            "pick1": pick(1, "2-tier under-sink organiser with sliding drawers (madesmart)", "Best overall",
                          "Two pull-out baskets with adjustable dividers bring everything at the back within reach, and the plastic frame never rusts in a damp cabinet.",
                          "Kitchen and bathroom cabinets with standard depth.",
                          "Very shallow cabinets; measure depth before ordering.",
                          link="https://www.amazon.com/dp/B06Y2FS8FK?tag=nookwise0a-20"),
            "pick2": pick(2, "Expandable 2-tier under-sink shelf (Simple Houseware)", "Best around pipes",
                          "Expands from 15 to 25 inches wide with panels that configure around the plumbing, adding a full second level.",
                          "Wide cabinets with centre pipes.",
                          "Narrow single-door cabinets under about 38 cm wide.",
                          link="https://www.amazon.com/dp/B081K723P2?tag=nookwise0a-20"),
            "pick3": pick(3, "Stackable clear storage drawers, 8-pack (Vtopmart)", "Best for small items",
                          "Clear drawers stack beside the pipes and keep sponges, pods and toiletries visible instead of buried.",
                          "Bathroom cabinets and the gaps beside plumbing.",
                          "Tall bottles; these are for small items only.",
                          link="https://www.amazon.com/dp/B0F42LWN56?tag=nookwise0a-20"),
            "pick4": pick(4, "Over-cabinet-door basket (Spectrum Crystal)", "Best use of the door",
                          "Hooks over the cabinet door with padded brackets — no tools, no adhesive — and holds soap, brushes and sponges up front.",
                          "Renters who cannot drill or stick anything permanent.",
                          "Doors thicker than standard or cabinets packed to the front edge.",
                          link="https://www.amazon.com/dp/B00307UU14?tag=nookwise0a-20"),
            "pick5": pick(5, "Spray bottle hangers, damage-free (Command)", "Best for spray bottles",
                          "Adhesive hangers grip spray bottles by the neck on the cabinet wall or door, freeing the cabinet floor.",
                          "Rentals — the strips remove cleanly.",
                          "Very heavy full-size bottles over about 950 ml.",
                          link="https://www.amazon.com/dp/B06ZYH43CS?tag=nookwise0a-20"),
            "pick6": pick(6, "Lazy Susan turntables, 10-inch, 4-pack (LANDNEOO)", "Best for deep corners",
                          "Non-skid turntables spin back-corner bottles to the front; the 4-pack covers kitchen, bathroom and pantry.",
                          "Deep cabinets where things get lost at the back.",
                          "Cabinets narrower than about 26 cm.",
                          link="https://www.amazon.com/dp/B0B3WSZ3QP?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="cozy-coloring-corner-small-home",
        scene="coloring",
        tag="Cozy Corner",
        color="var(--coral)",
        title="A Cozy Colouring Corner in a Small Home: Books and a Setup That Tucks Away",
        short="A Cozy Colouring Corner in a Small Home",
        description="How to set up a screen-free colouring corner in a small home: four cozy colouring books for adults, a folding lap desk and a marker rack that tuck away when you are done.",
        date="2026-12-19",
        minutes=7,
        pins=["A Cozy Colouring Corner in a Small Home",
              "Screen-Free Evenings: Colouring Books for Small Spaces",
              "The Colouring Setup That Tucks Away in a Tiny Flat"],
        intro="""<p>You do not need a craft room to colour. You need one comfortable seat, a flat surface that appears when you want it and disappears when you do not, and your pencils kept where you can see every colour at once. In a small home, that corner becomes the easiest screen-free reset there is: twenty minutes, a warm drink, and a page that slowly fills with colour.</p>
<p><strong>Full disclosure before we start:</strong> the four colouring books in this guide are my own. I publish them under the pen name Maisie Rowan (the "cozy corners coloring books" series), so I earn a royalty when a copy sells. The links here are also affiliate links, and as an Amazon Associate I earn from qualifying purchases. I have written the honest notes below the same way I would for any other pick, including who each book is <em>not</em> for.</p>""",
        sections=[
            ("corner", "Claim a corner, not a room", """
<p>Pick the seat you already relax in — the end of the sofa, an armchair by a window, even the bed with pillows stacked behind you. Colouring works in small homes precisely because the whole setup is portable: a book, a lap desk and a pencil rack take up less space than a shoebox when they are put away.</p>
<ul>
<li><strong>Light:</strong> sit where daylight falls over your shoulder, or keep one warm lamp within reach. Colour choices look wrong under harsh ceiling light.</li>
<li><strong>Surface:</strong> a lap desk or folding tray beats balancing the book on your knees — your lines stay steadier and your neck lasts longer.</li>
<li><strong>Storage:</strong> everything lives in one basket or on one small shelf beside the seat, so starting takes ten seconds, not a hunt through drawers. Our <a href="/articles/small-living-room-organization-ideas.html">small living room guide</a> has basket and ottoman ideas that suit this perfectly.</li>
</ul>
<div class="callout"><p><strong>Bold and easy beats intricate.</strong> All four books below use bold outlines and uncluttered scenes. In a short evening session you can finish a page, which is the satisfying part — highly detailed books tend to sit half-done for months.</p></div>"""),
            ("bakery", "For bakery lovers: warm shelves and the shop cat", """
<p>The bakery book is 40 pages of relaxing bakery interiors — bread shelves, cake displays, cosy counters — with a shop cat appearing through the scenes. Food scenes are forgiving to colour: warm browns, creams and reds look good even when you are tired and not thinking hard about palettes.</p>""" + "{pick1}"),
            ("bookshop", "For readers: bookshops, reading nooks and cafe corners", """
<p>The bookshop book leans into reading nooks, warm bookshop cafes and quiet corners between shelves. It suits anyone whose ideal evening already involves a book — colouring a reading nook while sitting in your own is a particular kind of calm. The cafe book is its sibling: 40 pages of cafe windows, counters and cosy tables, made for slow mornings as much as evenings.</p>""" + "{pick2}" + """
<p>Between the two, choose by mood: bookshop for lamplight and quiet, cafe for daylight and a coffee beside you. Plenty of people keep one by the sofa and one by the bed.</p>""" + "{pick3}"),
            ("christmas", "For the holidays: a seasonal book that earns its shelf space", """
<p>The Christmas book is the seasonal one — bold and easy holiday scenes with cosy homes, sweet treats, cute animals and calm winter moments. It is at its best from late November through December, and it makes an easy gift alongside a set of pencils because the recipient does not need to be "artistic" to enjoy it.</p>
<p>Honest note: outside the holiday season it will sit on the shelf, so if you only buy one book from this list, start with the bakery, bookshop or cafe title and add this one when the decorations come out.</p>""" + "{pick4}"),
            ("desk", "A folding lap desk that disappears afterwards", """
<p>The accessory that makes or breaks a colouring corner is the surface. A folding lap desk with a tilting top and legs that fold flat gives you a steady, angled page on the sofa or in bed, then slides behind the sofa or under the bed when you are done. The tilt matters more than it sounds: a slight angle is kinder on your wrist and neck over a full page.</p>""" + "{pick5}"),
            ("rack", "See every colour at once: a marker and pencil rack", """
<p>Colouring stalls when your pencils live in a tin and you dig for the right green. A desktop rack with individual slots keeps markers and coloured pencils sorted by colour family, visible at a glance, and off the small surface you are working on. It sits beside your seat during a session and goes back on the shelf after.</p>
<p>One tip: store alcohol markers horizontally in the rack so the ink stays evenly distributed between both tips, and keep pencils point-up so you can read the colour names on the barrels.</p>""" + "{pick6}"),
            ("routine", "The 20-minute evening reset", """
<p>The corner only works if it is easy to start and easy to put away. A simple routine: book and rack out, phone in another room, one page or twenty minutes, whichever comes first. Then everything goes back into its basket or shelf spot — the same habit behind day 6 of our <a href="/articles/new-year-tidy-home-reset.html">7-day tidy home reset</a>, applied to one small corner.</p>
<p>Finished pages make good low-cost decor, too: a small frame by the door, rotated monthly, turns the corner into a tiny gallery and reminds you the habit is working.</p>"""),
        ],
        picks={
            "pick1": pick(1, "The Cozy Bakery Coloring Book (Maisie Rowan)", "Best for bakery lovers",
                          "40 bold and easy pages of bakery interiors, fresh breads, sweet cakes and cozy moments with the shop cat. Warm, forgiving colour palettes that suit tired evenings.",
                          "Anyone who finds food scenes relaxing and wants pages they can finish in one sitting.",
                          "People who prefer intricate, highly detailed line art; these scenes are deliberately bold and simple.",
                          link="https://www.amazon.com/dp/B0HP7Q1MHY?tag=nookwise0a-20"),
            "pick2": pick(2, "The Cozy Bookshop Coloring Book (Maisie Rowan)", "Best for readers",
                          "40 bold and easy pages of reading nooks, warm bookshop cafes, quiet corners and bookish scenes, made for lamplight colouring.",
                          "Book lovers who want a calm, screen-free evening ritual.",
                          "Anyone after landscapes or animals; this one stays indoors among the shelves.",
                          link="https://www.amazon.com/dp/B0HP64BPGQ?tag=nookwise0a-20"),
            "pick3": pick(3, "The Cozy Cafe Coloring Book (Maisie Rowan)", "Best for slow mornings",
                          "40 bold and easy pages of cafe windows, counters and cosy tables. Pairs naturally with a coffee and daylight.",
                          "Morning colourers and cafe-scene fans.",
                          "People who want a different theme on every page; this book stays happily in the cafe.",
                          link="https://www.amazon.com/dp/B0HRJ395DW?tag=nookwise0a-20"),
            "pick4": pick(4, "The Cozy Christmas Coloring Book (Maisie Rowan)", "Best for the holidays",
                          "Bold and easy holiday scenes: cozy homes, sweet treats, cute animals and calm winter moments for relaxation and Christmas joy.",
                          "December evenings and easy, thoughtful gifts with a set of pencils.",
                          "Year-round colouring; it is a seasonal book and will rest on the shelf after the holidays.",
                          link="https://www.amazon.com/dp/B0HQR5XZRM?tag=nookwise0a-20"),
            "pick5": pick(5, "Folding lap desk with tilting top (HUANUO)", "Best small-space surface",
                          "Legs fold flat for storage behind the sofa, the top tilts for a comfortable colouring angle, and it works on a sofa, bed or floor cushion.",
                          "Small homes with no spare desk; colouring from the sofa or bed.",
                          "Anyone wanting a permanent desk; this is a session surface, not furniture.",
                          link="https://www.amazon.com/dp/B0B3MY89VZ?tag=nookwise0a-20"),
            "pick6": pick(6, "Art marker storage rack, 120 slots (SANFURNEY)", "Best for seeing every colour",
                          "Individual slots keep up to 120 markers, brushes and coloured pencils sorted and visible, so you grab the right colour without digging.",
                          "Colourers whose pencils currently live in a tin or drawer.",
                          "Very small pencil sets; a simple cup is enough under about 24 colours.",
                          link="https://www.amazon.com/dp/B0BBTZMJLG?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="studio-apartment-organization-ideas",
        scene="studio",
        tag="Studio Apartment",
        color="var(--violet)",
        title="Studio Apartment Organization Ideas That Make One Room Work Like Three",
        short="Studio Apartment Organization Ideas",
        description="Studio apartment organization ideas for renters: zone one room into sleep, living and work areas with a shelving divider, storage ottoman, over-door organiser, rolling cart and under-bed boxes.",
        date="2026-12-20",
        minutes=8,
        pins=["Studio Apartment Organization That Works Like Three Rooms",
              "One Room, Three Zones: Studio Storage Without Walls",
              "Small Studio, Sorted: The Renter-Friendly Storage Checklist"],
        intro="""<p>A studio apartment asks one room to be a bedroom, a living room and often an office — and it fails when those jobs blur into each other. The bed becomes the sofa, the sofa becomes the laundry pile, and there is nowhere that feels finished. The fix is not more furniture. It is <strong>zones</strong>: clear areas for sleeping, living and working, divided by storage instead of walls.</p>
<p>Everything in this guide is renter-friendly and removable. Nothing needs drilling into structural walls, and every piece earns its floor space by doing two jobs.</p>""",
        sections=[
            ("zones", "Zone the room before you buy anything", """
<p>Stand at the door and decide where each job lives. A layout that works in most studios: bed in the quietest corner away from the door, living area near the window and light, and a small work or dressing spot in between. Keep a clear walking path from door to kitchen to bathroom — if you have to step around furniture, the layout is wrong, not the room.</p>
<ul>
<li><strong>Sleep zone:</strong> bed, bedside surface, nothing work-related in sight if you can help it.</li>
<li><strong>Living zone:</strong> sofa or armchair, a surface for drinks, storage for blankets and remotes.</li>
<li><strong>Flex zone:</strong> desk, dressing area or dining spot that can change job during the day.</li>
</ul>
<div class="callout"><p><strong>Measure first.</strong> Note the width of the gap where a divider would stand and the clearance under your bed. Most studio storage regret is a piece that is a few centimetres too wide for the only spot it could go.</p></div>"""),
            ("divide", "Divide without walls: a shelving room divider", """
<p>The single hardest-working piece in a studio is an open bookcase used as a divider. It splits the bed from the living area so you are not staring at your pillow from the sofa, while the open shelves keep light flowing and store books, baskets and folded clothes on both sides. Style the living side, keep the bed side calm, and the room instantly reads as two spaces.</p>
<p>Anchor tall shelving to the wall with the anti-tip kit if your lease allows a small screw; if not, choose a wide, low unit that is stable on its own. Our <a href="/articles/small-living-room-organization-ideas.html">small living room guide</a> has more hide-the-clutter ideas for the sofa side.</p>""" + "{pick1}"),
            ("furniture", "Furniture that stores: the lift-top ottoman", """
<p>In one room, every piece of furniture should hide something. A lift-top storage ottoman works as a coffee table, extra seating for a guest, a footrest, and a home for blankets, board games or the spare bedding that otherwise lives on a chair. The lid keeps the living zone looking finished even when the storage inside is not.</p>""" + "{pick2}"),
            ("vertical", "Go vertical: doors and walls are free storage", """
<p>Studios run out of floor long before they run out of wall. The back of the bathroom or closet door is prime real estate: an over-door organiser with clear pockets holds toiletries, accessories, cables and the small things that otherwise cover every surface. Clear windows matter — if you cannot see it, you will buy a duplicate.</p>""" + "{pick3}" + """
<p>For the flex zone, a pegboard above a small desk keeps keys, headphones, notebooks and a plant off the work surface and lets you rearrange hooks as your routine changes. Check your lease before drilling; many pegboards can hang from adhesive strips or lean on the desk against the wall.</p>""" + "{pick6}"),
            ("cart", "A rolling cart that changes jobs", """
<p>A slim three-tier rolling cart is the studio's spare room on wheels. Park it beside the sofa as a side table, roll it to the desk for work supplies, or use it as a bedside table at night. Lockable wheels stop it drifting, and because it moves, it never permanently eats floor space in any one zone.</p>""" + "{pick4}"),
            ("closet", "Closet overflow lives under the bed", """
<p>Studio closets are usually one rail and a shelf — nowhere near a whole wardrobe. The space under the bed is your seasonal closet: clear latching boxes on wheels slide out like drawers and hold out-of-season clothes, spare linen and shoes. Label the end of each box so you pull the right one first time. More detail in our <a href="/articles/under-bed-storage-ideas-small-bedrooms.html">under-bed storage guide</a>, and the <a href="/articles/small-closet-organization-ideas.html">small closet guide</a> covers doubling the rail itself.</p>""" + "{pick5}"),
            ("entryway", "A drop zone by the door, and the 10-minute reset", """
<p>Without a hallway, coats, bags and keys land wherever you stop walking. Claim one small drop zone by the door — a hook row, a basket for shoes, one tray for keys and post — and the rest of the room stays calmer. Then protect the zones with a short nightly reset: bed made, sofa clear, desk closed down. It is day 1 thinking from our <a href="/articles/new-year-tidy-home-reset.html">7-day tidy home reset</a>, shrunk to one room: ten minutes, same order, every night.</p>
<p>A studio feels bigger when each zone has a job and a boundary. Divide with storage, store inside furniture, use doors and walls, and let wheels and under-bed boxes absorb the overflow.</p>"""),
        ],
        picks={
            "pick1": pick(1, "5-tier open bookcase room divider (VASAGLE)", "Best zone divider",
                          "A tall open bookcase that splits sleep and living zones while storing books, baskets and folded clothes on both sides, without blocking light.",
                          "Studios where the bed and sofa share one open space.",
                          "Very narrow rooms where a divider would block the only walking path; measure first.",
                          link="https://www.amazon.com/dp/B07Y8GLHSS?tag=nookwise0a-20"),
            "pick2": pick(2, "Lift-top storage ottoman coffee table (SIMPLIHOME Owen)", "Best two-job furniture",
                          "Upholstered square ottoman with a hydraulic lift top: coffee table, extra seat and hidden storage for blankets and spare bedding in one footprint.",
                          "Living zones with no room for a separate coffee table and storage chest.",
                          "Anyone needing a hard, stable desk surface; the padded top is for trays, not laptops all day.",
                          link="https://www.amazon.com/dp/B0849FMKZJ?tag=nookwise0a-20"),
            "pick3": pick(3, "Over-door organiser with clear pockets (STORAGE MANIAC)", "Best use of a door",
                          "Six large clear-window pockets plus side mesh pockets hang over a door with no tools, keeping toiletries, accessories and cables visible.",
                          "Renters; bathroom, closet or bedroom doors with a standard gap at the top.",
                          "Doors that already close tightly with no clearance, or very heavy items in every pocket.",
                          link="https://www.amazon.com/dp/B0D4DZKWXB?tag=nookwise0a-20"),
            "pick4": pick(5, "3-tier metal rolling utility cart (OLIXIS)", "Best flexible storage",
                          "Slim metal cart with lockable caster wheels that works as a side table, desk caddy or bedside table and parks in a corner when not needed.",
                          "Flex zones that change job between work, living and sleep.",
                          "Thick high-pile carpet where small casters struggle to roll.",
                          link="https://www.amazon.com/dp/B0DQTN1LBY?tag=nookwise0a-20"),
            "pick5": pick(6, "Under-bed storage containers with wheels, 2-pack (HOMZ)", "Best closet overflow",
                          "Clear 60-quart containers with latching lids and smooth wheels that slide out from under the bed like drawers for seasonal clothes and linen.",
                          "Beds with roughly 15 cm or more of clearance underneath.",
                          "Low platform beds; measure your under-bed height before ordering.",
                          link="https://www.amazon.com/dp/B06ZZY2M92?tag=nookwise0a-20"),
            "pick6": pick(4, "Wooden pegboard wall organiser kit (IliBx)", "Best vertical storage",
                          "Wood-look pegboard panels with shelves and hooks that keep keys, headphones and notebooks off a small desk and rearrange as your routine changes.",
                          "Work corners and entryway drop zones in small studios.",
                          "Rentals where drilling is banned and adhesive mounting is not suitable for the weight.",
                          link="https://www.amazon.com/dp/B0G1Y3ZPLB?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="cleaning-supplies-storage-ideas",
        scene="cleaning",
        tag="Cleaning",
        color="var(--mint)",
        title="Cleaning Supplies Storage Ideas for Small Homes With No Utility Closet",
        short="Cleaning Supplies Storage Ideas",
        description="Cleaning supplies storage ideas for small homes with no utility closet: an over-door organiser, broom grippers, under-sink sliding storage, a rolling cart, a vacuum stand and a grab-and-go caddy.",
        date="2026-12-20",
        minutes=8,
        pins=["Cleaning Supplies Storage for Homes With No Utility Closet",
              "No Utility Closet? Store Cleaning Supplies Behind a Door",
              "The January Cleaning Reset: Every Supply With a Home"],
        intro="""<p>January is when cleaning supplies multiply: new cloths, a fresh mop head, three half-used sprays from the holiday shop. In a small home with no utility closet, they end up under the sink in a pile, behind the bathroom door, and wherever the vacuum last stopped. The result is buying duplicates and putting off cleaning because gathering everything takes longer than the job.</p>
<p>This guide gives every supply a home using doors, walls and one rolling cart — all renter-friendly, nothing that needs a cupboard you do not have.</p>""",
        sections=[
            ("audit", "Audit first: one of everything, in one place", """
<p>Gather every cleaning product and tool from under sinks, bathroom shelves and corners into one spot. Most small homes own two or three of the same spray and none of the one they need. Keep one open bottle per job, put backups in a single labelled box, and let go of anything dried out or duplicated beyond use.</p>
<ul>
<li><strong>Daily:</strong> dish soap, surface spray, cloths, bin liners.</li>
<li><strong>Weekly:</strong> bathroom cleaner, floor cleaner, mop, vacuum attachments.</li>
<li><strong>Rarely:</strong> oven cleaner, descaler, spare heads and refills — these can live furthest away.</li>
</ul>
<div class="callout"><p><strong>Store by frequency, not by type.</strong> Daily items at arm's reach, weekly items one step away, rare items in the hardest spot. That one rule ends most under-sink digging.</p></div>"""),
            ("door", "The back of a door is your utility closet", """
<p>An adjustable over-door organiser with wire baskets turns the inside of a closet, bathroom or kitchen door into the utility cupboard you do not have. Baskets hold spray bottles upright and visible, cloths fold into the top tier, and everything is at eye level instead of on your knees. Choose adjustable tiers so tall bottles fit without wasting the shelf above.</p>""" + "{pick1}"),
            ("wall", "Brooms and mops belong on the wall, not the floor", """
<p>Long-handled tools leaning in a corner fall over, block cupboards and make a small room look untidy. Adhesive broom grippers hold a broom and mop upright on the wall inside a closet, behind a door or in a laundry corner — and because they are damage-free strips, renters can remove them cleanly. Hang tools head-up so mop heads dry instead of sitting damp on the floor.</p>
<p>If you have a laundry nook, our <a href="/articles/small-laundry-room-organization.html">small laundry room guide</a> shows where a tool rail fits beside the machines.</p>""" + "{pick2}"),
            ("undersink", "Under the sink: a sliding zone, not a pile", """
<p>The cabinet under the kitchen sink is still the right home for daily sprays and dishwasher supplies — it just needs structure. A two-tier organiser with a sliding bottom drawer brings bottles at the back out to you and works around the pipes instead of fighting them. Keep only kitchen items here; bathroom cleaners live in the bathroom so you are not carrying bottles room to room. Our <a href="/articles/under-sink-organization-ideas.html">under-sink guide</a> covers measuring around plumbing in detail.</p>""" + "{pick3}"),
            ("cart", "One rolling cart for the weekly clean", """
<p>A three-tier rolling cart turns cleaning into a single trip: sprays and cloths on top, bathroom supplies in the middle, bin liners and spare heads below. Roll it room to room on cleaning day, then park it in a corner, beside the washing machine or inside a closet. It is also the refill station — when a bottle on the cart runs low, the backup box tells you before you run out.</p>""" + "{pick4}"),
            ("vacuum", "Give the vacuum a parking spot", """
<p>A cordless vacuum leaning against a wall slowly colonises a corner with its charger and attachments. A freestanding floor stand holds the vacuum and its heads upright in one small footprint, with no wall drilling — ideal for rentals where the wall mount that came in the box is not allowed. Park it near a socket so charging is part of putting it away.</p>""" + "{pick5}"),
            ("caddy", "A grab-and-go caddy for quick jobs", """
<p>For the five-minute bathroom wipe-down or a spill, a handled cleaning caddy with pockets beats three trips to the cupboard. Keep it stocked with the daily kit — surface spray, bathroom spray, cloths, a brush — and store it on the cart or under the bathroom sink. Our <a href="/articles/small-bathroom-organization-ideas.html">small bathroom guide</a> has storage ideas for the room it will visit most.</p>""" + "{pick6}" + """
<p>Put together, the system is simple: door for bottles, wall for long tools, sliding drawer under the sink, cart for the weekly clean, stand for the vacuum, caddy for quick jobs. January's reset then takes minutes to maintain instead of an afternoon to rebuild.</p>"""),
        ],
        picks={
            "pick1": pick(1, "Over-door organiser, 6 adjustable tiers (Lavish Home)", "Best utility-closet substitute",
                          "Adjustable wire baskets hang over a door and hold spray bottles upright and visible, turning dead door space into a full cleaning cupboard.",
                          "Small homes with no utility closet; closet, bathroom or kitchen doors.",
                          "Doors with no top clearance, or households storing very heavy bulk bottles.",
                          link="https://www.amazon.com/dp/B01N5U0YE1?tag=nookwise0a-20"),
            "pick2": pick(2, "Damage-free broom grippers, 2-pack (Command)", "Best renter-friendly tool storage",
                          "Adhesive grippers hold a broom and mop upright on the wall with no screws, and the strips remove cleanly when you move out.",
                          "Rentals; inside closets, behind doors and laundry corners.",
                          "Very heavy tools over the stated weight limit, or textured walls where strips struggle.",
                          link="https://www.amazon.com/dp/B01G1Y42H0?tag=nookwise0a-20"),
            "pick3": pick(3, "2-tier under-sink organiser with sliding drawers (Sevenblue)", "Best under-sink zone",
                          "Two tiers with a sliding bottom drawer bring back-of-cabinet bottles within reach and fit around standard kitchen plumbing.",
                          "Kitchen cabinets where daily sprays and dishwasher supplies live.",
                          "Very narrow cabinets; measure width and pipe position before ordering.",
                          link="https://www.amazon.com/dp/B0CBDF4SMK?tag=nookwise0a-20"),
            "pick4": pick(4, "3-tier metal rolling utility cart (Simple Houseware)", "Best weekly-clean station",
                          "Heavy-duty metal cart with mesh baskets that carries the whole weekly clean room to room, then parks in a corner as a refill station.",
                          "Homes where cleaning supplies are scattered across rooms.",
                          "Homes with stairs between every room and nowhere to park the cart.",
                          link="https://www.amazon.com/dp/B081KBXT5N?tag=nookwise0a-20"),
            "pick5": pick(5, "Universal cordless vacuum floor stand (IZSOHHOME)", "Best vacuum parking spot",
                          "Freestanding metal stand holds a cordless stick vacuum and its attachments upright in one footprint, with no wall drilling or installation.",
                          "Renters who cannot use a wall mount; corners near a socket.",
                          "Large upright or canister vacuums; this suits cordless stick models.",
                          link="https://www.amazon.com/dp/B0D1XSZP2X?tag=nookwise0a-20"),
            "pick6": pick(6, "Cleaning caddy organiser with handle (Storage Standard)", "Best grab-and-go kit",
                          "Handled caddy bag with pockets and an adjustable strap that keeps daily sprays, brushes and cloths together for five-minute jobs.",
                          "Quick bathroom wipe-downs and spill duty between weekly cleans.",
                          "Bulk storage; this is a daily kit, not a home for backups.",
                          link="https://www.amazon.com/dp/B0BJPF5SMH?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="christmas-decoration-storage-ideas-small-homes",
        scene="holiday",
        tag="Seasonal",
        color="var(--coral)",
        title="Christmas Decoration Storage Ideas for Small Homes With No Attic or Garage",
        short="Christmas Decoration Storage Ideas",
        description="Christmas decoration storage ideas for small homes and rentals: divided ornament boxes, light reels that stop tangles, a slim tree bag, wreath storage that hangs, and one labelled zone under the bed or on the closet top shelf.",
        date="2026-12-22",
        minutes=8,
        pins=["Christmas Decoration Storage Without an Attic or Garage",
              "Store Every Ornament in One Divided Box, No Breakage",
              "Wrap Christmas Lights Once, Untangle Never"],
        intro="""<p>In a small home, Christmas decorations earn the worst storage in the house — under the bed, the top of the closet, behind a door — because they are used for one month and stored for eleven. That is exactly why they need a system: sort first, one container per category, protect the fragile pieces, and label everything like you will forget what is inside. You will.</p>
<p>This guide packs a whole Christmas into one labelled zone that fits a rental with no attic and no garage, so next December starts with decorating, not digging.</p>""",
        sections=[
            ("sort", "Sort before you pack: keep, donate, broken", """
<p>Packing day is the one moment every decoration passes through your hands, so make the decisions then. Three piles: <strong>keep</strong>, <strong>donate</strong>, and <strong>broken</strong>. Dead light strands, cracked ornaments and the garland you never hang do not earn eleven months of shelf space in a small home.</p>
<p>What survives the sort goes into clear stackable bins with latching lids — one bin per category (tree decor, table and mantel, outdoor and window), so you can see contents without opening anything and lids stay on when bins stack on a closet top shelf. Clear beats cardboard here: no damp, no crushed corners, no mystery boxes. Our <a href="/articles/small-closet-organization-ideas.html">small closet guide</a> shows how to claim that top shelf, and the <a href="/articles/under-bed-storage-ideas-small-bedrooms.html">under-bed storage guide</a> covers the other classic hiding spot.</p>""" + "{pick1}"),
            ("ornaments", "Every ornament gets its own cell", """
<p>Glass ornaments break from knocking together, not from being stored. A divided ornament box gives each bauble its own compartment across stacked trays, so nothing touches and nothing rolls. The 64-ornament size suits most small-home trees; count your collection before ordering, and tissue-wrap true heirlooms separately inside their cells.</p>
<div class="callout"><p><strong>Pack by tree zone.</strong> Top-of-tree ornaments in the top tray, heavy ones in the bottom tray. Next year you unpack in the order you decorate.</p></div>""" + "{pick2}"),
            ("lights", "Lights on reels, never in bundles", """
<p>A bundled strand of lights is a January problem you hand to next December. Wind each strand separately onto a storage reel, test it before packing (a dead strand found now is a replacement bought calmly, not urgently), and label the reel with where it goes: tree, window, balcony. A zippered bag holding several reels keeps plugs, spare bulbs and fuses in one place instead of scattered through three bins.</p>""" + "{pick3}"),
            ("tree", "The tree stores slim", """
<p>An artificial tree in its original box is mostly air. A handled tree storage bag compresses the branches, stands upright in a closet corner or slides under the bed, and a label card slot ends the "which bag is the tree" question. Measure your tree's height first and choose the bag size for disassembled trees — sections come apart before they go in, and forcing a too-small bag is how branch hinges bend.</p>""" + "{pick4}"),
            ("wreath", "Wreaths hang, they don't stack", """
<p>A wreath stored flat under a bin comes out flat. A round wreath bag with a reinforced handle hangs on an over-door or closet hook, keeps the shape, and uses zero shelf space — the one storage spot small homes always have spare. Measure your wreath's diameter and pick the bag size above it; a slightly roomy bag protects bows and berries better than a tight one.</p>""" + "{pick5}"),
            ("wrap", "Gift wrap gets one tall home", """
<p>Wrap, ribbon, cards and tags scattered across drawers means buying a new roll every December because last year's is lost. One upright gift wrap organiser holds rolls vertically with pockets for ribbon, bows, tape and scissors, so January-sale finds pack away immediately instead of living behind the sofa until spring. It stands in a closet corner or slides under the bed beside the tree bag.</p>""" + "{pick6}" + """
<p>Finish with the closing reset: label every bin on the lid and two sides with contents and room, keep a one-line list inside the last bin or on your phone, heaviest bin lowest, and the fragile ornament box where nothing stacks on top of it. Keep candles out of hot spots and everything out of damp cardboard. Then fold the whole season into the <a href="/articles/new-year-tidy-home-reset.html">New Year tidy home reset</a> — one labelled zone, eleven months of not thinking about it.</p>"""),
        ],
        picks={
            "pick1": pick(1, "Clear stackable storage bins with latching lids, 32-quart, set of 6 (Amazon Basics)", "Best one-bin-per-category system",
                          "Clear bins with secure latching lids stack on a closet top shelf and show contents at a glance, so each decoration category gets its own labelled home.",
                          "Small homes storing decorations on closet shelves or under the bed; one bin per category.",
                          "Very bulky items like large wreaths or the tree itself; those get their own bags below.",
                          link="https://www.amazon.com/dp/B09V5KXQ1J?tag=nookwise0a-20"),
            "pick2": pick(2, "Christmas ornament storage box with dividers, holds 64 ornaments (ZOBER)", "Best breakage protection",
                          "Adjustable cardboard dividers create 64 individual compartments across four levels, with dual zippers and handles, so glass ornaments never knock together.",
                          "A single small-home tree's worth of standard round ornaments.",
                          "Oversized or unusually shaped ornaments that exceed the divider cells; wrap those separately.",
                          link="https://www.amazon.com/dp/B08CL4G68R?tag=nookwise0a-20"),
            "pick3": pick(3, "Christmas light storage bag with 5 metal reels (Hosuly)", "Best tangle prevention",
                          "Five metal reels wind each light strand separately inside a tear-proof zippered bag with reinforced handles, ending the annual untangling session.",
                          "Homes with several strands for tree, windows and balcony that need labelling by location.",
                          "Very long outdoor light runs that exceed a reel; wind those on a larger cord reel instead.",
                          link="https://www.amazon.com/dp/B0CB6CW9PW?tag=nookwise0a-20"),
            "pick4": pick(4, "Large Christmas tree storage bag, fits up to 9 ft artificial trees (ZOBER)", "Best slim tree storage",
                          "Waterproof bag with stitch-reinforced handles, dual zipper and a label card slot compresses a disassembled tree to stand in a closet corner or slide under the bed.",
                          "Artificial trees up to 9 ft that come apart into sections; rentals with no attic or garage.",
                          "Assembled trees or real trees; this is for disassembled artificial trees only — measure first.",
                          link="https://www.amazon.com/dp/B08CNPN4N9?tag=nookwise0a-20"),
            "pick5": pick(5, "Christmas wreath storage bag with reinforced handle, 30-inch (BALEINE)", "Best zero-shelf storage",
                          "Round zippered bag with a reinforced handle hangs on a door or closet hook, keeping the wreath's shape without using any shelf space.",
                          "Door wreaths up to 30 inches in homes short on shelf space.",
                          "Wreaths larger than the bag diameter; measure before ordering and size up if unsure.",
                          link="https://www.amazon.com/dp/B0FF8PH48R?tag=nookwise0a-20"),
            "pick6": pick(6, "Gift wrap organiser with extra pockets, fits up to 27 rolls (Homior)", "Best one-home wrap storage",
                          "Heavy-duty fabric organiser holds up to 27 wrapping paper rolls with extra pockets for ribbon, bows, tape and scissors, standing upright in a closet corner.",
                          "Homes where wrap, ribbon and cards currently scatter across drawers.",
                          "Extra-long commercial rolls that exceed the organiser length; check roll length first.",
                          link="https://www.amazon.com/dp/B08YH1NDGG?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="small-linen-closet-organization-ideas",
        scene="linen",
        tag="Linen Closet",
        color="var(--mint)",
        title="Small Linen Closet Organization Ideas That Stop the Towel Avalanche",
        short="Small Linen Closet Organization Ideas",
        description="Small linen closet organization ideas for rentals: stackable shelf baskets, sheet storage boxes, a rolled towel rack, door storage, vacuum bags for spare bedding and clear shelf dividers.",
        date="2026-12-23",
        minutes=8,
        pins=["Small Linen Closet Storage That Stops the Towel Avalanche",
              "Sheet Storage Boxes: Every Set in Its Own Folder",
              "Roll Towels, Save a Whole Shelf in a Tiny Linen Closet"],
        intro="""<p>Every small home has one: the linen closet where towels lean, sheet sets unravel, and pulling one pillowcase brings three things down with it. The problem is rarely the size of the closet. It is that soft, slippery things are stored in loose stacks with nothing holding their shape or their place.</p>
<p>This guide fixes a small linen closet shelf by shelf — baskets that contain, folders that keep sheet sets together, and dividers that stop stacks toppling — all renter-friendly and removable.</p>""",
        sections=[
            ("baskets", "Contain the soft stuff in baskets first", """
<p>Loose stacks of towels and blankets slump because fabric has no edges. Stackable fabric baskets with a steel frame give every category walls: bath towels in one, hand towels and washcloths in another, spare blankets in a third. You pull a basket out like a drawer instead of excavating a pile, and the shelf stays tidy because the basket holds the shape.</p>
<p>Measure your shelf depth first and choose baskets that leave a finger's width at the front, so they slide without catching. If your linen lives inside a bedroom wardrobe instead, our <a href="/articles/small-closet-organization-ideas.html">small closet guide</a> covers claiming shelf space there.</p>""" + "{pick1}"),
            ("sheets", "Sheet sets belong in folders, not piles", """
<p>A folded sheet set never stays folded — the fitted sheet escapes, pillowcases migrate, and you end up re-washing a set to find its partners. Foldable sheet storage boxes solve it completely: one whole set (fitted sheet, flat sheet, pillowcases) folds into a labelled folder with a clear window, and the folders stand upright like books.</p>
<div class="callout"><p><strong>Label by bed, not by colour.</strong> "Main bed", "Guest bed", "Kids" beats "blue set" at 11pm when you are changing sheets.</p></div>""" + "{pick2}"),
            ("towels", "Roll towels to save a whole shelf", """
<p>Folded bath towels are bulky; rolled towels stand upright, show every colour at once, and take roughly a third less shelf. A wall-mounted vertical towel rack inside the closet door or on the bathroom wall holds six large towels in the footprint of one folded stack — and guests can take one without disturbing the rest. Pair it with the storage in our <a href="/articles/small-bathroom-organization-ideas.html">small bathroom guide</a> if towels live in the bathroom instead.</p>""" + "{pick3}"),
            ("door", "The inside of the door is a free shelf", """
<p>A linen closet door is usually dead space. An over-door organiser with clear deep pockets turns it into storage for washcloths, guest hand towels, spare pillowcases and the first-aid bits that always end up with the linens. Clear pockets matter here: you see what is inside without opening anything, and nothing falls out when the door swings.</p>""" + "{pick4}"),
            ("vacuum", "Vacuum-bag the bedding you rarely touch", """
<p>Spare duvets, guest pillows and the heavy winter blanket are mostly air. Vacuum storage bags compress them flat enough to slide onto the top shelf or under the bed, freeing the easy-reach shelves for weekly linens. Keep one spare set uncompressed for unexpected guests, and let the rest shrink. Our <a href="/articles/small-bedroom-organization-ideas.html">small bedroom guide</a> has more ideas for the bedding that overflows the closet.</p>""" + "{pick5}"),
            ("dividers", "Dividers stop the avalanche for good", """
<p>Whatever stays in open stacks — everyday towels, throws, table linen — needs bookends. Clear acrylic shelf dividers clip onto the shelf and hold each stack upright and separate, so pulling one towel no longer topples the pile beside it. They are invisible, removable, and the single cheapest-looking upgrade that makes a linen closet look professionally organised.</p>
<p>Finish with a two-set rule: two sheet sets per bed, two bath towels per person in rotation, one spare. Anything beyond that is laundry backlog disguised as storage — donate the extras and the closet suddenly fits.</p>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "Linen closet organiser storage bins with steel frame, 4-pack (AARAINBOW)", "Best containment for soft stacks",
                          "Stackable foldable fabric baskets with a steel frame hold towels, sweaters and blankets in shape, sliding out like drawers instead of slumping piles.",
                          "Small linen closets where loose towel and blanket stacks keep toppling.",
                          "Very deep shelves where baskets would hide at the back; measure shelf depth first.",
                          link="https://www.amazon.com/dp/B0C8JQHPZG?tag=nookwise0a-20"),
            "pick2": pick(2, "Bed sheet organisers and storage, 4-pack XL (SpaceAid)", "Best sheet-set keeper",
                          "Foldable sheet folders with a clear window keep each full bedding set together and labelled, standing upright like books on the shelf.",
                          "Homes juggling multiple bed sizes where sheet sets constantly separate.",
                          "Bulky duvets and comforters; these are sized for sheet sets, queen and king included.",
                          link="https://www.amazon.com/dp/B0C9QBRQB4?tag=nookwise0a-20"),
            "pick3": pick(3, "Wall-mounted vertical rolled towel rack with shelf, white (Liuoud)", "Best shelf saver",
                          "Two-tier wall rack holds up to six large rolled bath towels vertically with a shelf on top, using wall space instead of a whole closet shelf.",
                          "Tiny linen closets and bathrooms where folded towels eat the shelf.",
                          "Rentals where wall mounting is banned; check whether adhesive mounting suits your wall.",
                          link="https://www.amazon.com/dp/B0CT8R1PZ2?tag=nookwise0a-20"),
            "pick4": pick(4, "Over-door organiser, 6 tiers with clear deep pockets (Univivi)", "Best use of the door",
                          "Hanging organiser with twelve clear compartments and mesh side pockets stores washcloths, hand towels and spare pillowcases behind the closet door.",
                          "Closets with a standard door and no spare shelf for small linens.",
                          "Very narrow doors or doors that must close flush against shelves; check clearance.",
                          link="https://www.amazon.com/dp/B0FN4F4M4H?tag=nookwise0a-20"),
            "pick5": pick(5, "Jumbo vacuum storage bags, X-large 3-pack (SpaceAid)", "Best for spare bedding",
                          "Sealer compression bags shrink spare comforters, blankets and pillows flat for the top shelf or under the bed.",
                          "Guest bedding and seasonal blankets that are mostly air.",
                          "Everyday linens you reach for weekly; compression is for long-term storage.",
                          link="https://www.amazon.com/dp/B0BM92QM48?tag=nookwise0a-20"),
            "pick6": pick(6, "Clear acrylic shelf dividers, 8-pack (JOY DECOR)", "Best avalanche stopper",
                          "Adjustable clear dividers clip onto wooden shelves and hold towel and linen stacks upright and separated, with rounded corners and anti-slip mats.",
                          "Open towel and blanket stacks that lean and topple when one item is pulled.",
                          "Wire shelving; these are made for solid wood or board shelves.",
                          link="https://www.amazon.com/dp/B0CHYSFQPY?tag=nookwise0a-20"),
        },
    )
)


ARTICLES.append(
    dict(
        slug="decluttering-small-home-checklist",
        scene="declutter",
        tag="Decluttering",
        color="var(--violet)",
        title="Decluttering a Small Home: The Room-by-Room Checklist That Actually Finishes",
        short="Decluttering a Small Home Checklist",
        description="A room-by-room decluttering checklist for small homes that actually finishes: sorting bags, clear bins, labels, under-bed storage, drawer trays and a cable box, timed for the January reset.",
        date="2026-12-23",
        minutes=9,
        pins=["Decluttering a Small Home: The Room-by-Room Checklist",
              "The January Declutter That Actually Finishes, Room by Room",
              "Three Bags, One Weekend: Small Home Declutter System"],
        intro="""<p>January decluttering usually dies the same way: one heroic Saturday, three half-sorted rooms, and donation bags still sitting by the door in February. In a small home the mess of decluttering is worse than the clutter, because there is nowhere to stage it.</p>
<p>This checklist works room by room, smallest win first, with a hard rule that keeps it finishable: nothing moves to the next room until the bags from this one have left the home. Pair it with our <a href="/articles/new-year-tidy-home-reset.html">New Year tidy home reset</a> for the cleaning pass afterwards.</p>""",
        sections=[
            ("setup", "Set up three bags before you touch anything", """
<p>Every declutter decision is one of three: keep, donate, recycle-or-bin. Three reusable colour-coded sorting bags standing open in the room make the decision physical — an item goes in a bag the second you decide, not into a "maybe" pile. Work one surface or one drawer at a time, set a timer for 25 minutes, and stop when it rings. Small finished zones beat one big abandoned one.</p>
<p>Start at the entryway, the room that sets the tone: coats, shoes and mail first, using the landing-zone ideas in our <a href="/articles/small-entryway-organization-ideas.html">small entryway guide</a>.</p>""" + "{pick1}"),
            ("living", "Living room: clear surfaces, then contain what stays", """
<p>Living rooms collect paper, chargers, remotes and "temporary" piles. Clear every surface completely, then only put back what earns its place. What stays but is not used daily — board games, spare blankets, photo albums — goes into clear stackable bins with latching lids, one category per bin, so storage stays visible instead of becoming mystery boxes. More hiding spots are in our <a href="/articles/small-living-room-organization-ideas.html">small living room guide</a>.</p>""" + "{pick2}"),
            ("label", "Label everything you keep, immediately", """
<p>Unlabelled bins are where decluttering goes to die: six months later you re-buy what you already own because you cannot find it. A small handheld label maker turns "misc cables" into a findable home in seconds, and labelled storage is what stops the next declutter from being needed at all. Label the bin, the shelf edge, and the drawer — future you is the audience.</p>""" + "{pick3}"),
            ("bedroom", "Bedroom: the under-bed is your storage unit", """
<p>Bedrooms declutter fastest by category: clothes you have not worn in a year, then shoes, then the bedside drawer. Seasonal clothes and spare bedding that survive the sort belong under the bed in rolling containers with clear lids — visible, dust-free, and out of the wardrobe's way. If it does not fit under the bed or in the wardrobe, it does not fit in a small home; that is the capacity rule that keeps January's work done.</p>""" + "{pick4}"),
            ("drawers", "Kitchen and bathroom drawers: trays end the junk drawer", """
<p>Every small home has a junk drawer because small things have no assigned place. Clear drawer organiser trays in mixed sizes give batteries, tape, chargers and toiletries exact homes, and — this is the point — a visible limit: when the tray is full, something leaves before anything new enters. Empty the whole drawer, sort into the three bags, then tray what remains.</p>""" + "{pick5}"),
            ("cables", "Finish with cables, the last visible clutter", """
<p>Cable nests behind the TV and desk make a decluttered room still look messy. A woven cable management box hides the power strip and charger bricks in something that looks like decor, with slots for cables in and out. It is the final ten percent that makes the whole reset look finished.</p>
<p>Close the loop the same day: donation bag to the charity shop or collection point, recycling out, bins labelled and shelved. Then adopt the one-in-one-out rule for January — every new thing that enters sends one thing out — and the checklist only needs a light refresh next year.</p>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "Reusable sorting bags, pack of 3 colour-coded (JIALAI HOME)", "Best three-bag system",
                          "Waterproof reusable bags in three colours stand open for keep, donate and recycle sorting, so every decision lands in a bag immediately.",
                          "Room-by-room decluttering where piles usually replace decisions.",
                          "Heavy rubble or sharp items; these are for household sorting, not renovation waste.",
                          link="https://www.amazon.com/dp/B09Y32MQRM?tag=nookwise0a-20"),
            "pick2": pick(2, "ClearView latch storage bins, 27-quart, 6-pack (Sterilite)", "Best visible storage",
                          "Stackable clear bins with latching lids and recessed tops keep kept items visible, dust-free and neatly stacked in closets.",
                          "Board games, spare blankets and seasonal items that survive the sort.",
                          "Very bulky items like duvets; vacuum bags suit those better.",
                          link="https://www.amazon.com/dp/B004QJIAXU?tag=nookwise0a-20"),
            "pick3": pick(3, "P-Touch PT-N25BT Bluetooth label maker (Brother)", "Best label-everything tool",
                          "Portable handheld label maker connects by Bluetooth to print tidy labels for bins, shelves and drawers from your phone.",
                          "Anyone whose storage fails because nothing is labelled.",
                          "Large shipping labels; this prints narrow home-organisation tape.",
                          link="https://www.amazon.com/dp/B0DFFHQPSC?tag=nookwise0a-20"),
            "pick4": pick(4, "Under-bed storage with wheels, 2-pack rolling containers (NADAMOO)", "Best bedroom overflow",
                          "Low-profile rolling containers with heavy-duty wheels glide out from under the bed for seasonal clothes, shoes and blankets.",
                          "Bedrooms where the wardrobe is full but under-bed space is empty.",
                          "Very low bed frames; measure clearance including the wheels first.",
                          link="https://www.amazon.com/dp/B0C1FM1HK5?tag=nookwise0a-20"),
            "pick5": pick(5, "Clear drawer organiser set, 30 pieces, 5 sizes (WOWBOX)", "Best junk-drawer fix",
                          "Mixed-size clear trays give batteries, chargers, toiletries and utensils exact homes with a visible capacity limit in every drawer.",
                          "Kitchen, bathroom and desk drawers full of loose small things.",
                          "Deep drawers of bulky items; trays are for small-item order.",
                          link="https://www.amazon.com/dp/B0BDRVF8CJ?tag=nookwise0a-20"),
            "pick6": pick(6, "Rattan cable management box with 2 open slots (Cantalop)", "Best finishing touch",
                          "Handmade rattan box hides power strips, routers and charger bricks behind the TV or desk, with slots for cables in and out.",
                          "Living rooms and desks where cable nests undo the tidy look.",
                          "Oversized power strips; measure yours against the box first.",
                          link="https://www.amazon.com/dp/B0CMLQNX3V?tag=nookwise0a-20"),
        },
    )
)

ARTICLES.append(
    dict(
        slug="small-apartment-workout-storage-ideas",
        scene="workout",
        tag="Workout Storage",
        color="var(--mint)",
        title="Small Apartment Workout Storage: A Home Gym Corner That Disappears",
        short="Small Apartment Workout Storage Ideas",
        description="Small apartment workout storage that packs away in a minute: a mat holder, a compact gym rack, fabric bands, a woven basket, adjustable dumbbells and a foldable mat.",
        date="2026-12-29",
        minutes=8,
        pins=["A Home Gym Corner in 1 Square Metre, No Spare Room Needed",
              "Yoga Mat Off the Floor: The Renter-Safe Wall Trick",
              "Dumbbells, Bands, Towel: One Rack, Zero Floor Pile"],
        intro="""<p>January gear has a way of becoming February clutter: the mat leans in a corner, bands drape over a chair, and dumbbells migrate across the floor. In a small apartment the problem is rarely the workout — it is that the equipment has no home that looks like it belongs in a living room.</p>
<p>This guide is storage first, exercise second: a workout corner in about one square metre that packs away in a minute. Measure your corner before you buy anything, check rack dimensions against your wall, and remember heavy adjustable dumbbells need a floor that can take them. It pairs well with our <a href="/articles/decluttering-small-home-checklist.html">decluttering checklist</a> and <a href="/articles/new-year-tidy-home-reset.html">New Year tidy home reset</a>.</p>""",
        sections=[
            ("mat-holder", "Get the mat off the floor first", """<p>A rolled mat leaning in a corner is the single most visible piece of workout clutter, and it always falls over. A wall-mounted holder lifts mats and a foam roller flat against the wall, out of the walkway. Be honest about your lease first: this style fixes to the wall, so if drilling is banned, skip to the basket and foldable mat below instead.</p>""" + "{pick1}"),
            ("rack", "One rack, one footprint", """<p>Weights, bands and a towel in one compact rack beats three small piles. Three tiers take dumbbells and kettlebells, a side basket swallows the rolled mat, and hooks keep bands and your towel off the floor. Check the rack's width against your wall run — in a studio corner, a few centimetres decide whether it fits. Our <a href="/articles/studio-apartment-organization-ideas.html">studio apartment guide</a> has more one-room zoning ideas.</p>""" + "{pick2}"),
            ("bands", "Bands are the drawer-sized gym", """<p>Fabric resistance bands give you a full lower-body workout that stores in a drawer or pouch. Wide fabric loops stay put better than thin latex and come in graded levels, so one small set replaces a shelf of equipment. Keep them in the rack's hook row or a basket so they are visible enough to actually use.</p>""" + "{pick3}"),
            ("basket", "A basket hides gear in plain sight", """<p>When the workout corner shares the living room, a large woven basket is the disguise: rolled mat, foam roller and small accessories drop in, and what guests see is living-room storage. This one is wide rather than narrow, so check its diameter against your floor space, and expect the mat to stand proud of the rim. More hiding spots are in our <a href="/articles/small-living-room-organization-ideas.html">small living room guide</a>.</p>""" + "{pick4}"),
            ("dumbbells", "Adjustable dumbbells replace a whole rack", """<p>One adjustable pair covering light to heavy weights replaces a wall of fixed dumbbells — the biggest space saving in this guide, and the higher-ticket pick. Two compact blocks live in the corner or under the rack. Check your floor can take the weight, keep them off thin laminate, and note that heavier expansion stages are sold separately.</p>""" + "{pick5}"),
            ("foldable", "A mat that folds flat beats a mat that curls", """<p>If a rolled mat is the clutter you most want gone, a foldable mat slides flat behind a sofa or into a closet gap and lays flat again without curling edges. The trade-off is fold creases under hands and knees, and thinner cushioning than a plush studio mat.</p>
<div class="callout"><p><strong>The one-minute test:</strong> whatever you buy, the corner should pack away in about a minute and come back out just as fast. Gear that takes ten minutes to set up stops being used by February. Prices and stock change, so check them on Amazon when you click through.</p></div>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "StoreYourBoard Yoga Mat Storage Rack (Large)", "Getting the mat off the floor",
                          "A slim wall-mounted rack lifts rolled mats and a foam roller off the floor, which is the single biggest visual win in a small workout corner.",
                          "Choose it if you are allowed to fix a rack to the wall and want the mat stored flat against it instead of leaning in a corner.",
                          "Skip it if you rent with a strict no-drilling rule, because this is a wall-mounted rack rather than an over-door holder.",
                          link="https://www.amazon.com/dp/B091JGXY7W?tag=nookwise0a-20"),
            "pick2": pick(2, "YOTTOY 3-Tier Gym Storage Rack with Side Basket and 6 Hooks", "One footprint for all your gear",
                          "Three tiers plus a side basket for a rolled mat and six hooks for bands and a towel keep dumbbells, kettlebells and small gear in one compact footprint.",
                          "Choose it if your corner currently holds a loose pile of weights, bands and a mat that needs one home.",
                          "Skip it if your available wall run is very narrow, so measure the rack against your corner before ordering.",
                          link="https://www.amazon.com/dp/B0G47LH4GR?tag=nookwise0a-20"),
            "pick3": pick(3, "Tribe Lifting Fabric Resistance Bands, 5-Band Set", "Drawer-sized strength training",
                          "Five wide fabric loop bands in graded resistance levels fold into a drawer or pouch, so a whole lower-body workout needs almost no storage space.",
                          "Choose it if you want strength work at home without storing dumbbells, and prefer fabric bands that stay put over thin latex loops.",
                          "Skip it if you have a latex sensitivity, because the bands are a cotton and latex blend, so check the listing materials first.",
                          link="https://www.amazon.com/dp/B0CS9JW78T?tag=nookwise0a-20"),
            "pick4": pick(4, "INDRESSME XXXLarge Woven Cotton Rope Storage Basket", "Hiding gear in plain sight",
                          "A large woven cotton rope basket with handles holds a rolled mat, foam roller and small accessories while reading as living-room storage rather than gym equipment.",
                          "Choose it if your workout corner shares the living room and you want the gear to disappear into the decor between sessions.",
                          "Skip it if your corner is tight, because this basket is wide rather than narrow, so check its diameter against your floor space first.",
                          link="https://www.amazon.com/dp/B07CLZBQ12?tag=nookwise0a-20"),
            "pick5": pick(5, "PowerBlock Elite EXP Adjustable Dumbbells, Stage 1 Pair (5-50 lb)", "Replacing a whole dumbbell rack",
                          "One pair adjusts from 5 to 50 lb per dumbbell with a selector pin, replacing a rack of fixed dumbbells with two compact blocks that live in a corner.",
                          "Choose it if you lift regularly at home and want many weights without giving a whole wall to a dumbbell rack.",
                          "Skip it if your floor cannot take heavy weights or you only need light dumbbells, and note that heavier expansion stages are sold separately.",
                          link="https://www.amazon.com/dp/B00A21NRNO?tag=nookwise0a-20"),
            "pick6": pick(6, "Polyfit Foldable Yoga Mat, 7mm", "A mat that folds flat behind the sofa",
                          "This 72 by 24 inch mat folds flat instead of rolling, so it slides behind a sofa or into a closet gap and lays flat again without curling edges.",
                          "Choose it if a rolled mat in the corner is the clutter you most want gone and you have a flat gap to store it in.",
                          "Skip it if you want a thick, heavily cushioned mat or dislike fold creases under your hands and knees during floor work.",
                          link="https://www.amazon.com/dp/B0D1KT6J71?tag=nookwise0a-20"),
        },
    )
)

ARTICLES.append(
    dict(
        slug="toy-storage-ideas-small-living-room",
        scene="toys",
        tag="Toy Storage",
        color="var(--coral)",
        title="Toy Storage Ideas for a Small Living Room That Still Looks Grown-Up",
        short="Toy Storage Ideas for a Small Living Room",
        description="Toy storage ideas for a small living room that still looks grown-up: a neutral cube unit, a woven basket, clear stackable bins, a stuffed animal hammock, a rolling cart and a book sling.",
        date="2026-12-29",
        minutes=8,
        pins=["Toy Storage That Still Looks Grown-Up in a Small Living Room",
              "The 5-Minute Tidy: Toys Gone Before Guests Arrive",
              "Stuffed Animals Off the Sofa With One Corner Hammock"],
        intro="""<p>Toys in a small living room are not the problem — toy storage that screams primary colours is. The goal is a room that works for play at 4pm and still looks like an adult lives there at 8pm, with a tidy-up that takes minutes, not a project.</p>
<p>The system below mixes closed storage (what guests should not see), open storage (what children need to reach), and one rolling piece that leaves the room entirely. It builds on our <a href="/articles/small-living-room-organization-ideas.html">small living room guide</a> and the room-by-room approach in our <a href="/articles/decluttering-small-home-checklist.html">decluttering checklist</a>.</p>""",
        sections=[
            ("cube", "Start with one grown-up anchor piece", """<p>A low cube unit in a wood or neutral finish reads as living-room furniture, not nursery furniture. Closed fabric bins hide the visual noise; leave a cube or two open for books or a plant so it does not look like a wall of boxes. Note this unit includes three bins for six cubes — add neutral bins if you want every cube closed.</p>""" + "{pick1}"),
            ("basket", "One big basket for the five-minute tidy", """<p>Soft toys and blankets are the bulk of living-room clutter, and they all fit in one large woven basket beside the sofa. It looks like a blanket basket, carries by its handles to another room, and makes the end-of-day tidy a single toss-around. Keep tiny pieces out of it — they sink and vanish.</p>""" + "{pick2}"),
            ("bins", "Clear bins for the small pieces", """<p>Building blocks, puzzle pieces and tiny sets are what make a room look messy even when it is tidy. Clear stackable bins with latching lids keep each set sorted and visible inside a cupboard or cube. The honest limit: clear plastic still shows clutter, so these live inside closed storage, not on display.</p>""" + "{pick3}"),
            ("hammock", "Lift stuffed animals into the corner", """<p>A plush collection eats sofa and floor space. A macrame corner hammock lifts it into dead corner space and reads more like wall decor than storage. It needs hooks fixed into the wall, so renters should check the lease or use the basket instead.</p>""" + "{pick4}"),
            ("cart", "A rolling cart that leaves the room", """<p>Art supplies and current favourites need to be near play but not live in the living room. A 3-tier rolling cart parks beside the sofa during the day and rolls into a closet, hallway or bedroom at night. It suits smaller items — heavy or oversized toys still need the cube unit. The same trick works for cleaning gear in our <a href="/articles/cleaning-supplies-storage-ideas.html">cleaning supplies storage guide</a>.</p>""" + "{pick5}"),
            ("books", "Forward-facing books stop the coffee-table pile", """<p>Picture books end up in piles because spines on a shelf are hard for small hands to browse. A forward-facing sling shelf shows covers, so children can choose and reshelve themselves, with bins below for extras. It holds a rotating selection, not a whole library — swap titles from a closet box every few weeks.</p>
<div class="callout"><p><strong>The capacity rule:</strong> when the basket and bins are full, something rotates out before anything new comes in. In a small living room, storage size is the toy limit — and that is what keeps the room grown-up.</p></div>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "Furinno Basic 3x2 Cube Storage Bookcase Organizer with Bins, Espresso/Brown", "Best for hiding everyday toys in a unit that reads as living-room furniture",
                          "Six cubes with three fabric bins let you close away clutter while leaving a couple of cubes open for books or a plant.",
                          "Choose it if you want one low, grown-up anchor piece against a wall.",
                          "Skip it if you need all six cubes closed, because only three bins are included.",
                          link="https://www.amazon.com/dp/B00DMBUFC2?tag=nookwise0a-20"),
            "pick2": pick(2, "KAKAMAY Large Blanket Basket 20 x 13 Inch Woven Cotton Rope Basket with Handles, White/Brown", "Best for a fast end-of-day tidy of soft toys beside the sofa",
                          "The large woven rope basket with handles swallows plush toys and blankets while looking like a blanket basket, not a toy box.",
                          "Choose it if most of the living-room clutter is soft, bulky and needs to disappear in one toss.",
                          "Skip it for tiny pieces, because small toys will sink to the bottom and be hard to find.",
                          link="https://www.amazon.com/dp/B09Z2SYJQD?tag=nookwise0a-20"),
            "pick3": pick(3, "GAMENOTE 6 Quart Storage Bins with Lids, Clear Stackable Plastic Latching Boxes, 6 Pack", "Best for building blocks, puzzles and small sets you want to see at a glance",
                          "Clear stackable bins with latching lids keep small pieces sorted, visible and contained in a cupboard or cube.",
                          "Choose them if loose small parts are what make the room look messy.",
                          "Skip them as your only storage, because clear plastic still shows the clutter if left out on display.",
                          link="https://www.amazon.com/dp/B0B5MZ5G6D?tag=nookwise0a-20"),
            "pick4": pick(4, "iHansee Stuffed Animal Storage Hammock Corner, 55 Inch Cream Macrame Toy Net", "Best for a plush-toy collection that is taking over the sofa and floor",
                          "A cream macrame corner hammock lifts stuffed animals into unused corner space and reads more like wall decor than storage.",
                          "Choose it if you have a free corner and a lot of soft toys to get off the ground.",
                          "Skip it if you cannot fix hooks into the wall or the corner is needed for a lamp or plant.",
                          link="https://www.amazon.com/dp/B0G581T2CF?tag=nookwise0a-20"),
            "pick5": pick(5, "Pipishell 3-Tier Rolling Cart with Wheels, White", "Best for art supplies and current favourites that need to move out of sight",
                          "Three tiers on caster wheels give crayons, paper and small toys a home that can roll beside the sofa for play and away afterwards.",
                          "Choose it if play happens in the living room but storage has to live somewhere else.",
                          "Skip it for heavy or oversized toys, because the tiers suit smaller items best.",
                          link="https://www.amazon.com/dp/B0BP6NNPLG?tag=nookwise0a-20"),
            "pick6": pick(6, "MallBest Toddler Bookshelf Solid Wood Book Display Rack with Storage Bins, Natural", "Best for picture books that end up in piles on the coffee table",
                          "Forward-facing sling shelves in natural wood show book covers so children can choose and reshelve, with bins below for extras.",
                          "Choose it if a small reading corner would stop books spreading across the room.",
                          "Skip it if you need storage for many books, because a small sling shelf holds a rotating selection rather than a whole library.",
                          link="https://www.amazon.com/dp/B0CBPYQNWN?tag=nookwise0a-20"),
        },
    )
)

ARTICLES.append(
    dict(
        slug="winter-clothes-storage-small-closet",
        scene="winter",
        tag="Seasonal Storage",
        color="var(--violet)",
        title="Winter Clothes Storage in a Small Closet Without Losing Your Summer Clothes",
        short="Winter Clothes Storage in a Small Closet",
        description="Winter clothes storage for a small closet that keeps summer clothes in reach: hanging vacuum bags, sweater bins with windows, a boot rack, door pockets, compression cubes and hanging shelves.",
        date="2026-12-29",
        minutes=8,
        pins=["Winter Clothes Storage That Leaves Room for Summer Too",
              "Shrink Bulky Coats on the Rail, No Spare Closet Needed",
              "Boots Off the Closet Floor in Seven Inches of Rail"],
        intro="""<p>A small closet fails twice a year: winter coats swallow the rail in November, then summer clothes have nowhere to go in April. The fix is not a bigger closet — it is compressing what is bulky, stacking what folds, and using the door and the rail's dead space so both seasons can live side by side.</p>
<p>Everything here is removable and renter-friendly. Start with the rail ideas in our <a href="/articles/small-closet-organization-ideas.html">small closet guide</a>, and if spare bedding is competing for the same shelf, our <a href="/articles/small-linen-closet-organization-ideas.html">linen closet guide</a> covers that half.</p>""",
        sections=[
            ("vacuum", "Compress coats where they hang", """<p>Heavy coats are mostly air. Hanging vacuum bags compress them flat while they stay on hangers, so the rail suddenly holds winter and summer at once. A hand pump is included, which matters if you do not own a vacuum with a hose. Skip compression for leather and delicate pieces you would rather not squash.</p>""" + "{pick1}"),
            ("sweaters", "Sweaters stack in bins you can see into", """<p>Folded sweaters topple and hide. Stackable cloth bins with a metal frame and clear windows keep a whole collection on one shelf, dust-covered but visible, with zippers that open from the top or front. Measure your shelf depth first — the footprint is generous.</p>""" + "{pick2}"),
            ("boots", "Boots belong on the rail, not the floor", """<p>Tall boots lined up on the closet floor steal the space everything else needs, and their shafts flop and crease. A hanging boot rack holds five pairs straight in about seven inches of rail width and keeps shafts rigid. It earns its keep only if you actually own tall boots; ankle boots are fine on a shelf.</p>""" + "{pick3}"),
            ("door", "Scarves and gloves go on the door", """<p>Small winter accessories vanish into drawers and coat pockets. Twenty-four clear pockets over the closet door put every scarf, glove pair and hat in sight, in space that was doing nothing. Check your door still closes with hooks over the top before you fill it.</p>""" + "{pick4}"),
            ("cubes", "Compression cubes for the season swap", """<p>Zip-compression packing cubes flatten off-season clothes into a shelf, drawer or suitcase without a vacuum, and the biggest swallows a puffy jacket plus layers. They are not airtight, so they suit clothes you rotate often rather than archive for years — and the same cubes work for travel.</p>""" + "{pick5}"),
            ("shelves", "Hanging shelves turn rail into folded storage", """<p>If you have hanging width to spare but no built-in shelves, a fabric hanging organiser turns one column of rail into six shelves for folded sweaters and summer basics side by side. Sturdy boards stop the compartments sagging shut. It needs its own clear column, so it works after the coats are compressed, not before.</p>
<div class="callout"><p><strong>Order matters:</strong> compress coats first, stack sweaters second, then add door pockets and hanging shelves. Each step frees the space the next one needs — and summer clothes stay in the closet all winter.</p></div>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "BAGSMART 6 Pack Hanging Vacuum Storage Bags for Clothes", "Best for shrinking bulky winter coats on the rail so summer clothes can stay hanging beside them",
                          "The six airtight hanging bags compress heavy coats, suits and jackets while they stay on hangers, and a hand pump is included.",
                          "Buy it if your coats eat most of the rail and you want them stored flat without giving up hanging space entirely.",
                          "Skip it if you dislike sealing and pumping bags each season or your coats are leather or delicate pieces you would rather not compress.",
                          link="https://www.amazon.com/dp/B0GFDHFZ2P?tag=nookwise0a-20"),
            "pick2": pick(2, "ZenStorage 3-Pack 60L Large Cloth Storage Bins with Metal Frame and Clear Window", "Best for stacking a whole sweater collection on one closet shelf and still seeing what is inside",
                          "Each 60L linen bin has a metal frame for stacking, clear windows on the front, top and sides, and zippers that open from the top or front.",
                          "Buy it if you have shelf height for a stack and want sweaters dust-covered but visible at a glance.",
                          "Skip it if your shelf is too shallow for the roughly 19.7 by 15.5 inch footprint, so measure before ordering.",
                          link="https://www.amazon.com/dp/B0D625LCXC?tag=nookwise0a-20"),
            "pick3": pick(3, "Boot Butler Boot Rack 5-Pair Hanging Boot Storage Organizer", "Best for getting tall boots off the closet floor without their shafts flopping over",
                          "It hangs five pairs of boots straight in about seven inches of closet width and keeps the shafts rigid so they hold their shape.",
                          "Buy it if boot pairs are lined up on the floor stealing space from everything else in a small closet.",
                          "Skip it if you mostly own ankle boots or have no spare hanging width to give up on the rail.",
                          link="https://www.amazon.com/dp/B00IFQWK04?tag=nookwise0a-20"),
            "pick4": pick(4, "Honey-Can-Do 24-Pocket Over-the-Door Closet Organizer SFT-01242", "Best for scarves, gloves and hats that otherwise vanish into drawers and coat pockets",
                          "The 24 clear vinyl pockets hang over a standard closet door, so every winter accessory is visible and grabs in seconds.",
                          "Buy it if small winter accessories are your main clutter and the inside of the closet door is currently wasted space.",
                          "Skip it if your door will not close with hooks over the top or you want pockets deep enough for bulky knitwear.",
                          link="https://www.amazon.com/dp/B001F51AHG?tag=nookwise0a-20"),
            "pick5": pick(5, "TRIPPED Travel Gear Large Compression Packing Cubes 7-Piece Set", "Best for compressing off-season clothes into a shelf, drawer or suitcase without a vacuum",
                          "The seven-piece set includes extra-large and large cubes that zip down to squeeze out air, with the biggest fitting a puffy jacket plus folded layers.",
                          "Buy it if you rotate seasons often and want the same cubes to work for travel as well as closet storage.",
                          "Skip it if you need truly airtight long-term storage, since zip compression flattens clothes but does not seal them.",
                          link="https://www.amazon.com/dp/B09JHWDMZF?tag=nookwise0a-20"),
            "pick6": pick(6, "StorageWorks 6-Shelf Hanging Closet Organizer, Fabric", "Best for turning a short stretch of rail into folded storage for sweaters and summer basics side by side",
                          "Six fabric shelves hang from metal hooks on the closet rod, with sturdy boards that hold folded clothes without the compartments sagging shut.",
                          "Buy it if you have hanging space to spare but no built-in shelves for folded winter and summer clothes.",
                          "Skip it if your rail is already packed with coats, because the organizer needs its own clear column of hanging space.",
                          link="https://www.amazon.com/dp/B09493XGR5?tag=nookwise0a-20"),
        },
    )
)

ARTICLES.append(
    dict(
        slug="paper-mail-organization-small-home",
        scene="paper",
        tag="Paper Organization",
        color="var(--sun)",
        title="Paper and Mail Organization for a Small Home With No Office",
        short="Paper and Mail Organization for a Small Home",
        description="Paper and mail organization for a small home with no office: a wall mail organiser with key hooks, a vertical file sorter, an accordion file, a compact shredder, a file box and letter trays.",
        date="2026-12-29",
        minutes=8,
        pins=["Mail and Paper Sorted in a Home With No Office",
              "Stop the Kitchen-Counter Paper Pile for Good",
              "One Folder for a Year of Household Paperwork"],
        intro="""<p>Paper does not need an office — it needs a landing strip. In a small home, mail lands on the kitchen counter, bills migrate to the sofa, and important documents hide inside unimportant piles. The system below gives every piece of paper exactly one of four fates: act, file, archive, or shred.</p>
<p>It starts at the front door, so pair it with our <a href="/articles/small-entryway-organization-ideas.html">small entryway guide</a>; if a desk corner is where paper breeds, our <a href="/articles/small-home-office-desk-organization.html">small desk guide</a> clears that surface first.</p>""",
        sections=[
            ("landing", "Catch mail at the door, with the keys", """<p>A wall-mounted mail organiser with key hooks and a small drawer makes the entryway the single landing strip: letters in the slot, keys on hooks, nothing reaching the counter. It needs proper wall mounting to hold its load, so renters with a strict no-drilling rule should use the letter trays below instead.</p>""" + "{pick1}"),
            ("active", "Active paper stands upright, in categories", """<p>Bills to pay, forms to return and this week's paperwork should stand on edge where you can see the tabs, not collapse into a flat pile. A five-section vertical sorter does that in a narrow footprint on a desk or shelf. Five categories is the point — more than that and filing becomes its own chore.</p>""" + "{pick2}"),
            ("file", "One accordion folder for the year's paperwork", """<p>Taxes, warranties, manuals and records fit in one expanding file with labelled pockets, a zip closure and a handle. It tucks into a closet, needs no cabinet, and can be grabbed whole in an emergency. Soft sides will not stop crushing, so it is for documents, not bulky files.</p>""" + "{pick3}"),
            ("shred", "Shred sensitive mail as it arrives", """<p>Bank statements and old bills accumulate because destroying them feels like a project. A compact cross-cut shredder beside the desk turns it into a two-minute weekly habit, cutting paper and expired cards into small pieces. Compact shredders need cool-down breaks, so shred little and often rather than clearing years of backlog in one sitting.</p>""" + "{pick4}"),
            ("archive", "Archive in a box that moves like a suitcase", """<p>Long-term documents belong in a latching file box that holds hanging folders, carries by a handle, and stores in a closet or under a bed like a mini filing cabinet. This one is sized for letter files, so check your folder size before ordering. Our <a href="/articles/under-bed-storage-ideas-small-bedrooms.html">under-bed storage guide</a> covers where archive boxes hide best.</p>""" + "{pick5}"),
            ("trays", "Two trays: in, and to file", """<p>The simplest system that survives real life is two stackable letter trays — incoming mail on top, papers to file below — in one small footprint on a counter or desk. When the lower tray fills, you file for ten minutes. Two trays fill fast if your paper volume is high; that fullness is the reminder working as designed.</p>
<div class="callout"><p><strong>The weekly ten minutes:</strong> empty the in-tray, shred what is sensitive, file what is done. Paper systems fail from backlog, not from bad storage — small and weekly beats perfect and never.</p></div>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "Lwenki Wall Mount Key Holder with Mail Organizer, Paulownia Wood with 7 Metal Hooks and Storage Drawer", "Best for a front-door drop zone that catches mail and keys before they spread",
                          "The wall-mounted paulownia wood unit combines a mail compartment, a small storage drawer and seven metal hooks, so letters, keys and leashes all land in one spot without using any floor or counter space.",
                          "Choose it if your entryway has free wall space beside the door and mail currently piles up on the nearest flat surface.",
                          "Skip it if you cannot drill into the wall, since it needs proper mounting hardware to hold its load safely.",
                          link="https://www.amazon.com/dp/B0G4CHT9SV?tag=nookwise0a-20"),
            "pick2": pick(2, "SUPEASY 5-Section File Organizer for Desk, Mesh Vertical File Folder Holder", "Best for keeping active folders upright and visible on a small desk",
                          "Five upright mesh sections with a reinforced base stand folders on edge in a narrow footprint, so bills, forms and current paperwork stay separated instead of collapsing into one flat pile.",
                          "Choose it if you work through a handful of paper categories every week and want to see each folder tab at a glance.",
                          "Skip it if your desk has almost no spare depth, since upright folders still need room to lean and be pulled out.",
                          link="https://www.amazon.com/dp/B0GFDHBVTR?tag=nookwise0a-20"),
            "pick3": pick(3, "ENGPOW Accordion File Organizer, Fireproof Expanding File Folder with 13 Pockets, Handle and Labels", "Best for sorting a year of household paperwork into one grab-and-go folder",
                          "Thirteen expanding pockets with labels, a zip closure and a carry handle let you file taxes, warranties and records by category, then tuck the whole folder into a closet or carry it out in an emergency.",
                          "Choose it if you want simple category filing without buying a cabinet or giving up shelf space to a box.",
                          "Skip it if you need rigid protection for bulky files, since the soft sides will not stop crushing or heavy stacking.",
                          link="https://www.amazon.com/dp/B0CNKHZG41?tag=nookwise0a-20"),
            "pick4": pick(4, "Amazon Basics 8-Sheet High Security Cross Cut Paper and Credit Card Shredder with P-4 Security", "Best for destroying sensitive mail in small regular batches at home",
                          "The compact cross-cut shredder takes up to eight sheets per pass into small P-4 pieces and has a 3.7-gallon bin, so bank statements, old bills and expired cards can be destroyed as they arrive instead of accumulating.",
                          "Choose it if you shred a little each week and have a corner beside a desk or cabinet for a small floor unit.",
                          "Skip it if you plan to clear years of backlog in one sitting, since compact shredders need cool-down breaks between batches.",
                          link="https://www.amazon.com/dp/B0C6LZ8S34?tag=nookwise0a-20"),
            "pick5": pick(5, "IRIS USA File Box with Lid, Portable File Organizer for Letter Files with Organizer Lid, Handle and Secure Buckle", "Best for long-term document storage that still moves easily between rooms",
                          "The plastic file box holds letter-size hanging folders on a rim ledge, latches shut with buckles and carries by a sturdy handle, while the organizer lid keeps pens and clips with the files.",
                          "Choose it if you want archive storage for a closet or under a bed that you can pull out and open like a mini filing cabinet.",
                          "Skip it if you need to store legal-size folders flat, since this box is sized around letter-size hanging files.",
                          link="https://www.amazon.com/dp/B09FVJZD3L?tag=nookwise0a-20"),
            "pick6": pick(6, "BLU MONACO Paper Tray Stackable Gold Mesh Set of 2, Stackable Letter Trays for Desk Organization", "Best for a simple in-and-out tray system on a kitchen counter or desk",
                          "Two stackable metal mesh letter trays give incoming mail and papers-to-file their own tier in one small footprint, and they can also be split between two spots if that suits your routine better.",
                          "Choose it if your main problem is loose mail with nowhere to land and you want the system to look tidy in a living space.",
                          "Skip it if you handle large volumes of paper daily, since two open trays fill quickly and offer no separation within each pile.",
                          link="https://www.amazon.com/dp/B086VPGCFN?tag=nookwise0a-20"),
        },
    )
)

ARTICLES.append(
    dict(
        slug="spice-storage-ideas-small-kitchen",
        scene="spices",
        tag="Spice Storage",
        color="var(--coral)",
        title="Spice Storage Ideas for a Small Kitchen With One Tiny Cabinet",
        short="Spice Storage Ideas for a Small Kitchen",
        description="Spice storage ideas for a small kitchen with one tiny cabinet: an expandable tiered rack, a drawer insert, magnetic tins, uniform glass jars, an over-door rack and a pull-out cabinet rack.",
        date="2026-12-29",
        minutes=8,
        pins=["Spice Storage for One Tiny Cabinet, Every Jar Visible",
              "No Cabinet Space? Spices on the Side of the Fridge",
              "The Drawer Trick That Frees a Whole Kitchen Cabinet"],
        intro="""<p>One tiny cabinet and thirty spice jars is a maths problem with a predictable ending: the jar you need is always at the back, and you own three of the same spice because the first two were invisible. The fix is visibility — every jar seen at a glance, or moved somewhere with room to spare.</p>
<p>These six options cover the cabinet, a drawer, the fridge side and the back of a door, so at least one fits your kitchen. For the rest of the room, see our <a href="/articles/tiny-kitchen-organization-renters.html">tiny kitchen guide</a> and <a href="/articles/small-pantry-organization-ideas.html">small pantry guide</a>.</p>""",
        sections=[
            ("tiered", "Tier the cabinet so the back row shows", """<p>An expandable three-tier rack lifts back-row jars above the front row and stretches sideways to fill the shelf width you actually have. It is the cheapest fix that keeps spices in the cabinet they already live in. Check shelf depth and jar height first — tall bottles may not fit under the shelf above.</p>""" + "{pick1}"),
            ("drawer", "Move spices into one spare drawer", """<p>A drawer insert holds jars at an angle with labels facing up, so opening the drawer shows the whole collection at once — and frees the cabinet for plates. It needs a drawer deeper than about four inches near the stove that you can genuinely give over to spices.</p>""" + "{pick2}"),
            ("magnetic", "Use the side of the fridge", """<p>Magnetic tins with clear lids stick to any flat metal surface, turning the fridge side into spice storage that takes no shelf at all. Everyday spices sit in sight while you cook. It only works if your fridge side is exposed and magnetic, and you are willing to decant into tins.</p>""" + "{pick3}"),
            ("jars", "Uniform jars pack tighter than odd shapes", """<p>Half the cabinet problem is mismatched supermarket jars wasting the gaps between them. Twenty-four same-size glass jars with bamboo lids, labels and a funnel line up in neat rows with no wasted space. The trade-off: small jars mean frequent topping up if you buy spices in large bags.</p>""" + "{pick4}"),
            ("door", "Overflow goes on the back of a door", """<p>When the collection outgrows the cabinet, six no-drill hanging baskets on a pantry or kitchen door add vertical storage for jars and taller bottles. This is a full door rack, not a small cabinet-door rack, so check the door closes with clearance before ordering.</p>""" + "{pick5}"),
            ("pullout", "Pull-out tiers for deep cabinets", """<p>In a deep cabinet, two independently sliding tiers pull the whole collection out toward you instead of forcing you to dig behind the front row. It is the most built-in-feeling option here and needs careful measuring and fitting, so renters who cannot fit hardware should choose the tiered rack instead.</p>
<div class="callout"><p><strong>Decant once, label everything:</strong> whichever storage you choose, uniform jars with clear labels are what make it stay tidy. Unlabelled jars are how duplicates happen.</p></div>""" + "{pick6}"),
        ],
        picks={
            "pick1": pick(1, "VenDotbi Spice Rack, 3-Tier Expandable Bamboo Spice Rack Organizer for Cabinet", "Best for making every jar in one tiny cabinet visible at a glance",
                          "The three bamboo steps lift back-row jars above the front row and the rack expands sideways to fill the shelf width you actually have.",
                          "Choose it if your spices already live in that one cabinet and you keep losing jars behind other jars.",
                          "Skip it if your cabinet shelf is too shallow for three stepped rows or your jars are mostly tall bottles.",
                          link="https://www.amazon.com/dp/B0B5X3S3X8?tag=nookwise0a-20"),
            "pick2": pick(2, "MIUKAA Clear Acrylic Spice Drawer Organizer, 4 Tier- 2 Set Expandable From 13\" to 26\" Drawer Seasoning Organizer", "Best for moving spices out of the cabinet into one spare drawer",
                          "The two clear acrylic sets expand to fit the drawer width and hold jars at an angle so labels face up when you open it.",
                          "Choose it if you have a drawer deeper than about 4 inches near the stove that you can give over to spices.",
                          "Skip it if every drawer is shallow or already full, because this needs a dedicated drawer to work.",
                          link="https://www.amazon.com/dp/B09K7CVJ89?tag=nookwise0a-20"),
            "pick3": pick(3, "Bekith 20 Pack Magnetic Spice Jars, Magnetic Spice Containers for Refrigerator, Seasoning Tins with Clear Top Lid, 240 PVC Spice Label Set", "Best for freeing cabinet space entirely by using the side of the fridge",
                          "Twenty magnetic tins with clear lids stick to any flat metal surface, so your everyday spices sit in sight without taking a shelf.",
                          "Choose it if your fridge side is exposed and magnetic and you like grabbing spices while you cook.",
                          "Skip it if your fridge is built in, non-magnetic, or you would rather not decant spices into tins.",
                          link="https://www.amazon.com/dp/B073PWV35Q?tag=nookwise0a-20"),
            "pick4": pick(4, "NETANY 24 Pcs Glass Spice Jars with Bamboo Lids, 4 oz Glass Jars with Minimalist Farmhouse Spice Labels Stickers, Collapsible Funnel", "Best for replacing a jumble of mismatched jars with one uniform set that packs tightly",
                          "Twenty-four same-size 4 oz glass jars with bamboo lids, labels and a collapsible funnel line up in neat rows with no wasted gaps.",
                          "Choose it if odd-shaped supermarket jars are the real reason your tiny cabinet feels full.",
                          "Skip it if you buy spices in large bags you refill from often, since 4 oz jars mean frequent topping up.",
                          link="https://www.amazon.com/dp/B09FXXDGRJ?tag=nookwise0a-20"),
            "pick5": pick(5, "OneAhead Design 6-Tier Over The Door Spice Rack, Large-Capacity Adjustable Hanging Pantry Organizer", "Best for a big spice collection when the cabinet simply cannot hold it all",
                          "Six no-drill hanging baskets turn the back of a pantry or kitchen door into vertical storage for jars and taller bottles.",
                          "Choose it if you have a door near the kitchen with clearance for the rack to hang and close properly.",
                          "Skip it if your only door is a tight-fitting cabinet door or you have no door space to spare.",
                          link="https://www.amazon.com/dp/B0FHKZT84P?tag=nookwise0a-20"),
            "pick6": pick(6, "BOIVSHI 2-Tier Spice Rack Organizer, Pull Out Spice Rack for Cabinet, Height Adjustable Heavy Duty Metal Basket", "Best for deep cabinets where jars at the back are impossible to reach",
                          "Two independently sliding metal tiers pull the whole collection out toward you instead of forcing you to dig behind the front row.",
                          "Choose it if your one cabinet is deep and you are willing to measure carefully and fit the sliding frame.",
                          "Skip it if you rent and cannot fit hardware, or your cabinet opening is narrower than the rack needs.",
                          link="https://www.amazon.com/dp/B0CQ1KV136?tag=nookwise0a-20"),
        },
    )
)
