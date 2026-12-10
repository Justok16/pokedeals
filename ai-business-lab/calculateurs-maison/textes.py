"""Page text for each calculator: titles, explanations, worked examples, assumptions with their sources, FAQ.
The worked examples use the same numbers as the default inputs, and test.js checks those results."""

SRC = {
    "quikrete_concrete": ("QUIKRETE Concrete Mix (No. 1101) data sheet", "https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf"),
    "quikrete_calc": ("QUIKRETE quantity calculator (notes on yields)", "https://www.quikrete.com/calculator/"),
    "quikrete_mason": ("QUIKRETE Mason Mix (No. 1136) data sheet", "https://www.quikrete.com/pdfs/data_sheet-mason%20mix%201136.pdf"),
    "quikrete_posts": ("QUIKRETE: Setting posts in concrete", "https://www.quikrete.com/athome/SettingPostsInstructions.asp"),
    "nist": ("NIST Handbook 44 (2026), Appendix C: units of measurement", "https://www.nist.gov/document/2026-nist-handbook-44-appendix-c"),
    "gaf_bundles": ("GAF: How many bundles of shingles are in a square?", "https://www.gaf.com/en-us/blog/your-home/how-many-bundles-of-shingles-are-in-a-square---63a47862-f7e1-4e73-abcf-8d09917a8b8d"),
    "gaf_hdz": ("GAF Timberline HDZ spec sheet", "https://www.gaf.com/en-us/document-library/documents/specifications/timberline-hdz-shingles-spec-sheet-resgn467hdz.pdf"),
    "epa": ("U.S. EPA, Standard Volume-to-Weight Conversion Factors", "https://www.epa.gov/sites/default/files/2016-03/documents/conversions.pdf"),
    "clemson": ("Clemson Cooperative Extension (HGIC): Mulch", "https://hgic.clemson.edu/factsheet/mulch/"),
    "icpi": ("ICPI Tech Spec 10: Application Guide for Interlocking Concrete Pavements", "https://images.thdstatic.com/catalog/pdfImages/9b/9bd64158-3fcc-4d0e-a70c-132350410bbf.pdf"),
    "fnd": ("Floor & Decor: clearance tile FAQ (overage)", "https://www.flooranddecor.com/clearance-tile"),
    "sw": ("Sherwin-Williams: paint calculator FAQ", "https://www.sherwin-williams.com/en-us/color/color-tools/paint-calculator"),
    "trex": ("Trex: How to space deck boards", "https://www.trex.com/deck-ideas/how-to-space-deck-boards"),
    "ps20": ("NIST PS 20-25, American Softwood Lumber Standard (Table 3)", "https://www.nist.gov/document/ps-20-25-final"),
    "bia": ("Brick Industry Association, Technical Note 10", "https://www.gobrick.com/media/file/10-dimensioning-and-estimating-brick-masonry.pdf"),
    "titan": ("Titan America Block Estimating Guide", "https://titanamerica.com/wp-content/uploads/2025/01/Titan-America-Block-Estimating-Guide.pdf"),
    "estar": ("ENERGY STAR: Recommended Home Insulation R-Values", "https://www.energystar.gov/saveathome/seal_insulate/identify-problems-you-want-fix/diy-checks-inspections/insulation-r-values"),
    "estar_diy": ("ENERGY STAR: DIY checks and inspections", "https://www.energystar.gov/saveathome/seal_insulate/identify-problems-you-want-fix/diy-checks-inspections"),
}

FAMILIES = [
    ("concrete", "Concrete & masonry", ["concrete", "concrete-block", "brick"]),
    ("measure", "Measurements", ["square-footage", "cubic-yard"]),
    ("yard", "Landscaping", ["gravel", "mulch", "topsoil", "paver"]),
    ("outdoor", "Roof & outdoor", ["roofing", "fence", "deck"]),
    ("interior", "Interior", ["paint", "drywall", "tile", "insulation"]),
]

NOSRC = "No official figure found; this is our default. Change it to suit your job."

TOOLS = {}

TOOLS["concrete"] = dict(
    menu="Concrete",
    card="Slabs, footings, columns and steps, in cubic yards and 40, 60 or 80 lb bags.",
    title="Concrete Calculator: How Many 80, 60 or 40 lb Bags or Yards",
    desc="How many bags of concrete do you need? Enter a slab, footing, post hole or steps and get cubic yards plus the number of 40, 60 or 80 lb bags.",
    h1="Concrete Calculator",
    chapo="Pick what you're pouring, enter its size, and get the volume to order in cubic yards, plus the number of 40, 60 or 80 lb bags of premix.",
    body="""<section>
<h2>How to use it</h2>
<p>Measure the inside of your forms, not the finished project you picture. For a slab, that's the length and width of the form boards and the thickness of the pour. For a round column or a post hole poured in a tube form, enter the inside diameter of the tube and its height. For steps, enter the width of one step, its run (how deep the tread is) and its rise (how tall it is).</p>
<p>The result already includes the extra you choose in "Extra for waste". Ten percent is the default. Concrete is ordered in full bags, and ready-mix plants usually sell by the cubic yard, so it's cheaper to have a little left over than to run short in the middle of a pour.</p>
<h2>The formulas</h2>
<p><strong>Slab:</strong> volume (cu ft) = length (ft) × width (ft) × thickness (in) ÷ 12</p>
<p><strong>Footing:</strong> volume = length (ft) × width (in) ÷ 12 × depth (in) ÷ 12</p>
<p><strong>Round column:</strong> volume = π × (diameter in inches ÷ 24)² × height (ft) × number of columns</p>
<p><strong>Steps:</strong> each step is a solid block sitting on the ground, so step 1 is one rise tall, step 2 is two rises tall, and so on. Volume = width × run ÷ 12 × rise ÷ 12 × n × (n + 1) ÷ 2, where n is the number of steps.</p>
<p>Then: cubic yards = cubic feet ÷ 27, and bags = cubic feet with the extra ÷ the yield of one bag, rounded up.</p>
<h2>Worked example</h2>
<p>A 10 × 10 ft patio slab, 4 inches thick:</p>
<ol>
<li>10 × 10 × 4 ÷ 12 = 33.33 cu ft</li>
<li>33.33 ÷ 27 = 1.23 cubic yards</li>
<li>With 10% extra: 33.33 × 1.10 = 36.67 cu ft, or 1.36 cubic yards</li>
<li>80 lb bags: 36.67 ÷ 0.60 = 61.1, so <strong>62 bags</strong>. With 60 lb bags (0.45 cu ft) it's 82 bags, and with 40 lb bags (0.30 cu ft) it's 123.</li>
</ol>
<h2>Bags or ready-mix?</h2>
<p>A single 80 lb bag makes only 0.6 cubic feet. One cubic yard takes 45 of them. Bags make sense for post holes, small pads and repairs. For bigger pours, compare the bag count with the price of a ready-mix delivery, which you can enter above. Ask the plant about its minimum order and any short-load fee.</p>
</section>
""",
    assumptions=[
        ("Bag yield", "40 lb: 0.30 cu ft · 60 lb: 0.45 cu ft · 80 lb: 0.60 cu ft", "quikrete_concrete", "Other brands and mixes can differ: check the bag."),
        ("Extra for waste", "10% (you can change it)", "quikrete_calc", "QUIKRETE notes that its yields do not allow for uneven ground or waste. The 10% figure is our default, not a manufacturer number."),
        ("1 cubic yard", "27 cu ft = 0.764555 m³", "nist", ""),
    ],
    faq=[
        ("How many 80 lb bags of concrete make a cubic yard?", "45. One cubic yard is 27 cubic feet and an 80 lb bag of QUIKRETE Concrete Mix yields about 0.60 cubic feet, so 27 ÷ 0.60 = 45. With 60 lb bags it takes 60, and with 40 lb bags it takes 90."),
        ("How thick should a concrete slab be?", "This calculator doesn't decide that. The right thickness depends on what the slab carries, your soil, and your local building code. Four inches is common for patios and walkways, but driveways and anything that supports a structure need guidance from your building department or a contractor."),
        ("Does the calculator include rebar or wire mesh?", "No. It only works out the volume of concrete. Reinforcement, base gravel and form boards are separate, and how much reinforcement a slab needs is a structural question for a professional."),
        ("Why add extra concrete?", "Ground is never perfectly flat, forms bow a little, and some concrete stays in the mixer or wheelbarrow. Running short in the middle of a pour leaves a weak joint, so most people order a bit more than the exact volume."),
        ("Can I use this for post holes?", "Yes: choose \"Round column or post hole\", enter the hole diameter and depth, and the number of holes. The volume of the post itself isn't subtracted, so you'll have a little extra. For a fence, the fence calculator subtracts the post for you."),
    ],
)

TOOLS["concrete-block"] = dict(
    menu="Concrete block",
    card="Blocks and bags of mortar for a block wall.",
    title="Concrete Block Calculator: Blocks and Mortar for a Wall",
    desc="Count the concrete blocks (CMU) and bags of mortar mix for a wall from its length and height. Standard 8x8x16 or half-high blocks, with waste.",
    h1="Concrete Block Calculator",
    chapo="Enter the size of the wall and get the number of concrete blocks and 80 lb bags of mortar mix, with a little extra for cuts and breakage.",
    body="""<section>
<h2>How it works</h2>
<p>A standard "8 × 8 × 16" concrete block actually measures 7⅝ × 7⅝ × 15⅝ inches. Add a ⅜ inch mortar joint and each block takes up a 16 × 8 inch patch of wall. That's 128 square inches, so one square foot of wall (144 square inches) holds 144 ÷ 128 = <strong>1.125 blocks</strong>.</p>
<p><strong>Blocks</strong> = wall area (sq ft) × 1.125, plus the extra you choose, rounded up.</p>
<p><strong>Mortar bags</strong> = net number of blocks ÷ blocks laid per bag × (1 + extra mortar), rounded up.</p>
<h2>Worked example</h2>
<p>A garden wall 40 ft long and 4 ft high:</p>
<ol>
<li>Wall area: 40 × 4 = 160 sq ft</li>
<li>Blocks: 160 × 1.125 = 180, plus 5% = 189 blocks</li>
<li>Mortar: 180 ÷ 13 blocks per bag = 13.8 bags, plus 15% = 15.9, so <strong>16 bags</strong> of 80 lb mortar mix</li>
</ol>
<p>Subtract doors, windows and other openings in "Openings to subtract". Corners, bond beams and cap blocks are special shapes: count those separately with your supplier.</p>
<h2>A word on mortar</h2>
<p>QUIKRETE says one 80 lb bag of its Mason Mix lays "up to" 13 standard blocks, which is a best case. The Brick Industry Association suggests adding 15 to 25% to net mortar quantities for waste; we use 15% by default. Titan America's rule of thumb is 3 bags per 100 blocks, but it doesn't say which bag size, so we don't use it in the math.</p>
</section>
""",
    assumptions=[
        ("Blocks per square foot", "1.125 for a 16 × 8 in face (2.25 for half-high 16 × 4)", "titan", "Matches the nominal size: 144 ÷ (16 × 8)."),
        ("Mortar per 80 lb bag", "Up to 13 standard blocks", "quikrete_mason", "Other mortar products differ: check the bag."),
        ("Extra mortar", "15%", "bia", "BIA suggests 15 to 25% for mortar waste (written for brick)."),
        ("Extra blocks", "5%", "bia", "BIA's \"at least 5 percent\" for brick breakage, applied here to blocks."),
    ],
    faq=[
        ("How many concrete blocks are in a square foot?", "1.125 standard 8 × 8 × 16 blocks, because each block plus its mortar joint covers 16 × 8 inches. A 100 sq ft wall needs about 113 blocks before any extra."),
        ("How many blocks does one bag of mortar lay?", "QUIKRETE rates an 80 lb bag of its Mason Mix at up to 13 standard blocks. In practice you'll get fewer, which is why the calculator adds extra mortar."),
        ("Do I need to fill the blocks with concrete or rebar?", "That's a structural decision. Retaining walls, foundation walls and tall walls usually need reinforcement and grout set by your local building code or an engineer. This calculator doesn't size reinforcement or footings."),
        ("Does it count cap blocks?", "No. Count the caps along the top of the wall separately: the wall length divided by the length of one cap block."),
    ],
)

TOOLS["brick"] = dict(
    menu="Brick",
    card="Bricks and mortar bags per wall, for modular and other sizes.",
    title="Brick Calculator: Bricks and Mortar Bags per Wall",
    desc="Find how many bricks and bags of mortar you need for a wall. Modular, engineer, king and utility brick, or your own size, with breakage.",
    h1="Brick Calculator",
    chapo="Enter the size of the wall, pick your brick, and get the number of bricks and 80 lb bags of mortar mix for a single layer (one wythe) of brick.",
    body="""<section>
<h2>How it works</h2>
<p>The Brick Industry Association (BIA) publishes how many bricks cover 100 square feet of wall for each standard size. A modular brick with a ⅜ inch joint takes up 8 × 2⅔ inches of wall, so 100 sq ft holds 675 of them, or <strong>6.75 bricks per square foot</strong>.</p>
<p>For a brick that isn't in the list, choose "Other size" and enter its actual length, height and joint. The calculator then uses: bricks per sq ft = 144 ÷ ((length + joint) × (height + joint)).</p>
<p><strong>Bricks</strong> = wall area × bricks per sq ft, plus the extra, rounded up. <strong>Mortar bags</strong> = net bricks ÷ bricks per bag × (1 + extra mortar), rounded up.</p>
<h2>Worked example</h2>
<p>A wall 20 ft long and 8 ft high in modular brick:</p>
<ol>
<li>Area: 20 × 8 = 160 sq ft</li>
<li>Bricks: 160 × 6.75 = 1,080, plus 5% = 1,134 bricks</li>
<li>Mortar: 1,080 ÷ 37 = 29.2 bags, plus 15% = 33.6, so <strong>34 bags</strong> of 80 lb mortar mix</li>
</ol>
<h2>Common brick sizes</h2>
<table>
<thead><tr><th>Brick</th><th>Nominal face</th><th>Per sq ft</th></tr></thead>
<tbody>
<tr><td>Modular</td><td>8 × 2⅔ in</td><td class="n">6.75</td></tr>
<tr><td>Engineer modular</td><td>8 × 3⅕ in</td><td class="n">5.63</td></tr>
<tr><td>King</td><td>9⅝ × 2¾ in (about)</td><td class="n">4.55</td></tr>
<tr><td>Utility</td><td>12 × 4 in</td><td class="n">3.00</td></tr>
</tbody>
</table>
<p class="note">Figures from BIA Technical Note 10, running bond, ⅜ inch joints (the king row is for a ⅜ to ½ inch joint). Other bond patterns need more brick.</p>
</section>
""",
    assumptions=[
        ("Bricks per square foot", "Modular 6.75 · Engineer 5.63 · King 4.55 · Utility 3.00", "bia", "Running bond, single wythe."),
        ("Extra bricks", "5%", "bia", "BIA: \"at least 5 percent\" for waste and breakage."),
        ("Mortar per 80 lb bag", "Up to 37 standard bricks", "quikrete_mason", "Other products differ: check the bag."),
        ("Extra mortar", "15%", "bia", "BIA suggests adding 15 to 25% to net mortar quantities."),
    ],
    faq=[
        ("How many bricks are in a square foot?", "About 6.75 modular bricks with ⅜ inch mortar joints, according to the Brick Industry Association. That's 675 bricks per 100 square feet."),
        ("How many bricks does a bag of mortar lay?", "QUIKRETE rates an 80 lb bag of Mason Mix at up to 37 standard bricks. Real-world yield is lower, so the calculator adds 15% by default."),
        ("Does this work for a double brick wall?", "It counts one layer of brick. For two wythes, double the result, and ask your supplier about the extra mortar for the collar joint between them."),
        ("Can I build a load-bearing brick wall from these numbers?", "These numbers only cover material quantities. Whether a wall can carry a load, and what footing, ties or reinforcement it needs, is set by your building code and a qualified professional."),
    ],
)

TOOLS["square-footage"] = dict(
    menu="Square footage",
    card="Add up rooms and odd shapes in square feet, yards and meters.",
    title="Square Footage Calculator for Rooms, Lots and Odd Shapes",
    desc="Find the square footage of a room, house, yard or lot. Add rectangles, triangles, circles and trapezoids, subtract cutouts. Sq ft, sq yd, m² and acres.",
    h1="Square Footage Calculator",
    chapo="Break your space into simple shapes, add or subtract each one, and get the total area in square feet, square yards, square meters and acres.",
    body="""<section>
<h2>How to measure an odd-shaped space</h2>
<p>Almost any floor plan can be split into rectangles, triangles and circles. An L-shaped room is two rectangles. A bay window is a trapezoid. A round patio is a circle. Measure each piece, add them up, and subtract anything that isn't part of the space, such as a kitchen island or a column.</p>
<p>The calculator starts with two rectangles: a 12 × 14 ft room and a 10 × 8 ft room. Change the numbers, add more areas, or switch an area to "Subtract".</p>
<h2>The formulas</h2>
<table>
<thead><tr><th>Shape</th><th>Area</th></tr></thead>
<tbody>
<tr><td>Rectangle or square</td><td>length × width</td></tr>
<tr><td>Triangle</td><td>base × height ÷ 2</td></tr>
<tr><td>Circle</td><td>π × diameter² ÷ 4</td></tr>
<tr><td>Trapezoid</td><td>(side A + side B) ÷ 2 × height, where A and B are the two parallel sides</td></tr>
</tbody>
</table>
<p>Square yards = square feet ÷ 9. Square meters = square feet × 0.09290304. One acre is 43,560 square feet.</p>
<h2>Worked example</h2>
<p>An L-shaped living area: a 20 × 15 ft space with a 5 × 5 ft corner that belongs to the hallway.</p>
<ol>
<li>Big rectangle: 20 × 15 = 300 sq ft</li>
<li>Corner to subtract: 5 × 5 = 25 sq ft</li>
<li>Total: 300 − 25 = <strong>275 sq ft</strong>, which is 30.56 square yards or 25.55 m²</li>
</ol>
<h2>Tips for accurate numbers</h2>
<p>Measure wall to wall at floor level, and round to the nearest inch rather than the nearest foot: on a 12 ft room, rounding off 5 inches on each side changes the area by almost 10 sq ft. Convert inches to decimal feet by dividing by 12 (6 inches = 0.5 ft, 9 inches = 0.75 ft).</p>
<p class="note">For flooring and tile, add extra for cuts on top of this area. The <a href="/tile-calculator">tile calculator</a> does that for you. The "official" square footage of a home for a sale or an appraisal follows specific measurement rules: ask your appraiser or agent.</p>
</section>
""",
    assumptions=[
        ("Conversions", "1 sq yd = 9 sq ft · 1 sq ft = 0.09290304 m² · 1 acre = 43,560 sq ft", "nist", "Exact values."),
    ],
    faq=[
        ("How do I calculate square footage?", "Multiply the length by the width, both in feet. A room that is 12 ft by 14 ft has 12 × 14 = 168 square feet. For other shapes, split the space into rectangles, triangles and circles and add them up."),
        ("How do I convert inches to feet for square footage?", "Divide the inches by 12 before multiplying. A room 12 ft 6 in by 10 ft 3 in is 12.5 × 10.25 = 128.1 sq ft."),
        ("How many square feet are in a square yard?", "Nine. A square yard is 3 ft × 3 ft. Carpet is often priced per square yard, so divide your square footage by 9."),
        ("How many square feet are in an acre?", "43,560 square feet."),
        ("Does square footage include closets and walls?", "For materials, measure only the surface you'll actually cover, closets included if you're flooring them. The square footage listed for a home sale follows other rules, which vary by market."),
    ],
)

TOOLS["cubic-yard"] = dict(
    menu="Cubic yard",
    card="Turn length, width and depth into cubic yards and meters.",
    title="Cubic Yard Calculator: Convert Feet and Inches to Yards",
    desc="Convert length, width and depth into cubic yards, cubic feet and cubic meters for soil, gravel, mulch, sand or concrete. Rectangles and circles.",
    h1="Cubic Yard Calculator",
    chapo="Enter the length, width and depth of the area to fill, and get the volume in cubic yards, the unit most landscape suppliers and concrete plants sell by.",
    body="""<section>
<h2>The formula</h2>
<p>Bulk materials are sold by the cubic yard: a cube 3 ft on each side, which holds 27 cubic feet.</p>
<p><strong>Cubic yards</strong> = length (ft) × width (ft) × depth (in) ÷ 12 ÷ 27</p>
<p>The depth is divided by 12 because it's usually measured in inches. For a circle, the area is π × diameter² ÷ 4.</p>
<h2>Worked example</h2>
<p>A 12 × 9 ft bed filled 6 inches deep:</p>
<ol>
<li>Area: 12 × 9 = 108 sq ft</li>
<li>Volume: 108 × 6 ÷ 12 = 54 cu ft</li>
<li>Cubic yards: 54 ÷ 27 = <strong>2 cubic yards</strong> (1.53 m³)</li>
</ol>
<h2>Quick reference</h2>
<table>
<thead><tr><th>Depth</th><th>One cubic yard covers</th></tr></thead>
<tbody>
<tr><td>1 in</td><td class="n">324 sq ft</td></tr>
<tr><td>2 in</td><td class="n">162 sq ft</td></tr>
<tr><td>3 in</td><td class="n">108 sq ft</td></tr>
<tr><td>4 in</td><td class="n">81 sq ft</td></tr>
<tr><td>6 in</td><td class="n">54 sq ft</td></tr>
</tbody>
</table>
<p>Need the weight too? The <a href="/gravel-calculator">gravel</a> and <a href="/topsoil-calculator">topsoil</a> calculators convert cubic yards to tons. For concrete bags, use the <a href="/concrete-calculator">concrete calculator</a>.</p>
</section>
""",
    assumptions=[
        ("1 cubic yard", "27 cu ft = 0.764554857984 m³", "nist", "Exact value."),
    ],
    faq=[
        ("How many cubic feet are in a cubic yard?", "27. A cubic yard is 3 ft × 3 ft × 3 ft."),
        ("How do I convert cubic feet to cubic yards?", "Divide by 27. For example, 54 cubic feet ÷ 27 = 2 cubic yards."),
        ("How many square feet does a cubic yard cover?", "324 square feet at 1 inch deep. Divide 324 by the depth in inches: 108 sq ft at 3 inches, 81 sq ft at 4 inches."),
        ("How much does a cubic yard weigh?", "It depends on the material. Mulch is light, while gravel and soil weigh well over a ton per cubic yard. The gravel and topsoil calculators give an estimate you can adjust to your supplier's figure."),
    ],
)

def bulk_body(what, depth_html, example, extra):
    return f"""<section>
<h2>How to use it</h2>
<p>Measure the length and width of the area, or enter its total area if you already know it (the <a href="/square-footage-calculator">square footage calculator</a> helps with odd shapes). Then enter the depth you want. {depth_html}</p>
<h2>The formula</h2>
<p><strong>Cubic yards</strong> = area (sq ft) × depth (in) ÷ 12 ÷ 27. The shortcut is area × depth ÷ 324, because one cubic yard spread 1 inch deep covers 324 square feet.</p>
<p><strong>Weight</strong> = cubic yards × pounds per cubic yard ÷ 2,000 (US tons).</p>
<p><strong>Bags</strong> = cubic feet ÷ the volume of one bag, rounded up. The bag volume is printed on the bag, usually in cubic feet.</p>
<h2>Worked example</h2>
{example}
{extra}
</section>
"""

TOOLS["gravel"] = dict(
    menu="Gravel",
    card="Cubic yards, tons and bags of gravel or crushed stone.",
    title="Gravel Calculator: How Many Tons or Cubic Yards Do I Need?",
    desc="Estimate how much gravel or crushed stone you need for a driveway, path or patio base: cubic yards, tons and bags, with a weight you can adjust.",
    h1="Gravel Calculator",
    chapo="Enter the area and depth to get the gravel volume in cubic yards and an estimate of its weight in tons, since many quarries sell by the ton.",
    body=bulk_body("gravel",
        "A path or a decorative layer is often a few inches deep. A driveway or a base under pavers is deeper and is built in compacted layers: ask your supplier or contractor what your soil and traffic need.",
        """<p>A 20 × 10 ft path, 3 inches deep:</p>
<ol>
<li>Area: 20 × 10 = 200 sq ft</li>
<li>Volume: 200 × 3 ÷ 12 = 50 cu ft = 1.85 cubic yards</li>
<li>Weight: 1.85 × 2,565 lb ÷ 2,000 = <strong>2.38 tons</strong></li>
<li>In 0.5 cu ft bags: 50 ÷ 0.5 = 100 bags</li>
</ol>""",
        """<h2>Why the weight is only an estimate</h2>
<p>A cubic yard of gravel can weigh noticeably more or less depending on the rock, the size of the stones, how much fine material is mixed in, and whether it's wet. The U.S. EPA lists loose gravel at 2,565 lb per cubic yard and dry gravel at 100 lb per cubic foot (2,700 lb per cubic yard). We use 2,565 lb by default. Your quarry knows its own material: if it gives you a figure in tons per cubic yard, multiply by 2,000 and enter the result in "Material weight".</p>
<p class="note">Gravel settles and compacts. If you compact a base, ask your supplier how much extra loose material to order for the compacted depth you need.</p>"""),
    assumptions=[
        ("Gravel weight", "2,565 lb per cubic yard (loose)", "epa", "Varies with the stone and moisture: use your supplier's figure if you have it."),
        ("Bag size", "0.5 cu ft", None, "Common size for bagged gravel, but bags vary: use the size on your bag."),
        ("1 US ton", "2,000 lb = 907.18 kg", "nist", ""),
    ],
    faq=[
        ("How many tons of gravel are in a cubic yard?", "Roughly 1.3 to 1.4 US tons. The EPA lists loose gravel at 2,565 lb per cubic yard (1.28 tons) and dry gravel at 100 lb per cubic foot (1.35 tons). Ask your supplier for the weight of the exact product you're buying."),
        ("How much area does a ton of gravel cover?", "At 2,565 lb per cubic yard, one ton is about 0.78 cubic yards. Spread 3 inches deep, that covers about 84 square feet; at 2 inches, about 126 square feet."),
        ("How deep should gravel be for a driveway?", "It depends on your soil, drainage and the vehicles using it, and driveways are usually built in several compacted layers. Ask a local supplier or contractor rather than relying on a single number."),
        ("Should I order extra gravel?", "Compaction, uneven ground and spreading losses mean you'll usually use a bit more than the exact volume. The calculator gives the exact volume, so round up when you order."),
    ],
)

TOOLS["mulch"] = dict(
    menu="Mulch",
    card="Cubic yards or bags of mulch for your beds.",
    title="Mulch Calculator: How Many Cubic Yards or Bags You Need",
    desc="How much mulch do you need? Get cubic yards for bulk delivery or the number of 2 and 3 cu ft bags for your garden beds, from the area and depth.",
    h1="Mulch Calculator",
    chapo="Enter the size of your beds and the depth you want. You'll get the mulch in cubic yards for a bulk delivery and in bags for the garden center.",
    body=bulk_body("mulch",
        "Clemson Cooperative Extension recommends a 2 to 3 inch layer of most wood and bark mulches. Coarse bark nuggets can go up to 4 inches. Grass clippings and shredded leaves should stay at 2 inches or less, because they mat together.",
        """<p>A 20 × 10 ft bed, 3 inches deep:</p>
<ol>
<li>Area: 20 × 10 = 200 sq ft</li>
<li>Volume: 200 × 3 ÷ 12 = 50 cu ft, or 200 × 3 ÷ 324 = <strong>1.85 cubic yards</strong></li>
<li>In 2 cu ft bags: 50 ÷ 2 = 25 bags. In 3 cu ft bags: 50 ÷ 3 = 16.7, so 17 bags.</li>
</ol>""",
        """<h2>Bulk or bags?</h2>
<p>A cubic yard is 27 cubic feet, so it equals 13.5 bags of 2 cu ft or 9 bags of 3 cu ft. Enter both prices above to compare. Bulk mulch usually means a delivery fee and a pile in the driveway; bags are easier to carry and store.</p>
<h2>Mulch tips from the extension service</h2>
<p>Weed the bed before you mulch. Keep mulch 2 to 3 inches away from the stems of shrubs, and never pile it against tree trunks. Fine-textured mulch piled too deep can starve roots of air.</p>
<p class="note">The weight shown uses the EPA figure for shredded wood chips (500 lb per cubic yard). Real mulch varies a lot with the material and how wet it is.</p>"""),
    assumptions=[
        ("Coverage", "1 cubic yard covers 324 sq ft at 1 inch deep", "clemson", ""),
        ("Recommended depth", "2 to 3 in for most wood and bark mulch", "clemson", "Up to 4 in for coarse bark nuggets."),
        ("Weight", "500 lb per cubic yard (shredded wood chips)", "epa", "Used for the weight only. Varies with material and moisture."),
        ("Bag size", "2 cu ft", None, "Common bag size, but 1.5 and 3 cu ft bags exist too: use the size on your bag."),
    ],
    faq=[
        ("How many bags of mulch are in a yard?", "13.5 bags of 2 cubic feet, or 9 bags of 3 cubic feet, because a cubic yard is 27 cubic feet."),
        ("How deep should mulch be?", "Clemson Cooperative Extension recommends 2 to 3 inches for most wood and bark mulches, up to 4 inches for coarse bark nuggets, and no more than 2 inches of grass clippings or shredded leaves."),
        ("How much area does a yard of mulch cover?", "324 square feet at 1 inch deep, 162 at 2 inches, 108 at 3 inches and 81 at 4 inches."),
        ("How much mulch do I need around a tree?", "Clemson suggests a circle 3 to 4 feet across for a newly planted tree, kept away from the trunk. Use the square footage calculator for the circle's area, then come back here with that area."),
    ],
)

TOOLS["topsoil"] = dict(
    menu="Topsoil",
    card="Cubic yards, tons and bags of topsoil or garden soil.",
    title="Topsoil Calculator: How Many Yards, Tons or Bags of Soil",
    desc="Estimate how much topsoil you need for a lawn, garden bed or raised bed in cubic yards, tons and bags, from the area and depth you want to fill.",
    h1="Topsoil Calculator",
    chapo="Enter the area and the depth to fill. The calculator gives the topsoil in cubic yards, an approximate weight, and the number of bags.",
    body=bulk_body("topsoil",
        "The depth is up to you and your project: a thin layer to level a lawn, a few inches for new sod or seed, more to build up a bed. For a raised bed, enter its inside length and width and the height of soil you want.",
        """<p>A 20 × 10 ft area filled 4 inches deep:</p>
<ol>
<li>Area: 20 × 10 = 200 sq ft</li>
<li>Volume: 200 × 4 ÷ 12 = 66.7 cu ft = <strong>2.47 cubic yards</strong></li>
<li>Weight: 2.47 × 2,392 lb ÷ 2,000 = about 2.95 tons</li>
<li>In 0.75 cu ft bags: 66.7 ÷ 0.75 = 88.9, so 89 bags</li>
</ol>""",
        """<h2>About the weight</h2>
<p>Soil weight depends on its texture and above all on how wet it is. The U.S. EPA lists loose sandy loam soil at 2,392 lb per cubic yard and moist loose earth at 78 lb per cubic foot (about 2,106 lb per cubic yard). We use 2,392 lb by default: change it if your supplier gives you a different figure. Weight matters if you're hauling it yourself, since a pickup's payload is often well under a cubic yard of wet soil.</p>
<p class="note">Loose soil settles after you water it. Many gardeners fill a little higher than the final level they want.</p>"""),
    assumptions=[
        ("Soil weight", "2,392 lb per cubic yard (soil/sandy loam, loose)", "epa", "Wet or clay soils are heavier: use your supplier's figure if you have it."),
        ("Bag size", "0.75 cu ft", None, "Common size for bagged topsoil, but bags vary: use the size on your bag."),
        ("Coverage", "1 cubic yard covers 324 sq ft at 1 inch deep", "nist", "Follows from 27 cu ft per cubic yard."),
    ],
    faq=[
        ("How much does a cubic yard of topsoil weigh?", "Often around a ton, but it varies with moisture and soil type. The EPA lists loose sandy loam at 2,392 lb per cubic yard and moist loose earth at about 2,106 lb. Ask your supplier for their number."),
        ("How many bags of topsoil make a yard?", "A cubic yard is 27 cubic feet: that's 36 bags of 0.75 cu ft, 27 bags of 1 cu ft, or 18 bags of 1.5 cu ft."),
        ("How much soil do I need for a raised bed?", "Multiply the inside length and width (ft) by the soil depth (in), then divide by 324 to get cubic yards. A 4 × 8 ft bed filled 10 inches deep needs 4 × 8 × 10 ÷ 324 = 0.99 cubic yards."),
        ("Is topsoil the same as garden soil?", "Not always. Bagged \"garden soil\" or \"raised bed mix\" often contains compost and other ingredients. The volume math is the same, but check the bag for its volume."),
    ],
)

TOOLS["paver"] = dict(
    menu="Pavers",
    card="Pavers, gravel base and bedding sand for a patio or walk.",
    title="Paver Calculator: Pavers, Gravel Base and Sand for a Patio",
    desc="Calculate how many pavers you need for a patio or walkway, plus the gravel base and bedding sand. Any paver size, joint width and extra for cuts.",
    h1="Paver Calculator",
    chapo="Enter the size of your patio or path and of one paver. You'll get the number of pavers, plus the volume of gravel base and bedding sand underneath.",
    body="""<section>
<h2>The formulas</h2>
<p><strong>Pavers per sq ft</strong> = 144 ÷ ((paver length + joint) × (paver width + joint)), with sizes in inches. Most concrete pavers have small spacer bars on their sides, so the joint is often left at 0.</p>
<p><strong>Pavers</strong> = area × pavers per sq ft, plus the extra for cuts, rounded up.</p>
<p><strong>Base and sand</strong> = area × depth (in) ÷ 12 ÷ 27, in cubic yards.</p>
<h2>Worked example</h2>
<p>A 12 × 12 ft patio with 4 × 8 in pavers:</p>
<ol>
<li>Area: 144 sq ft</li>
<li>Pavers per sq ft: 144 ÷ (8 × 4) = 4.5</li>
<li>Pavers: 144 × 4.5 = 648, plus 5% = 680.4, so <strong>681 pavers</strong></li>
<li>Gravel base, 4 in: 144 × 4 ÷ 12 = 48 cu ft = 1.78 cubic yards</li>
<li>Bedding sand, 1 in: 144 × 1 ÷ 12 = 12 cu ft = 0.44 cubic yards (about 0.54 tons)</li>
</ol>
<h2>Base and sand depth</h2>
<p>The Interlocking Concrete Pavement Institute (ICPI) gives a minimum aggregate base of 4 to 6 inches for walks, 6 to 8 inches for driveways, and a bedding sand layer of 1 to 1½ inches. The right base for your project depends on your soil, drainage, climate and traffic: a local contractor or supplier can tell you what works where you live.</p>
<p>The base volume shown is the compacted thickness. Loose gravel shrinks when you compact it, so ask your supplier how much loose material to order.</p>
<h2>How much extra?</h2>
<p>We found no manufacturer figure for paver overage, so the default is 5%. Herringbone, diagonal layouts, curves and borders all mean more cuts: raise it to suit your design, and keep a few spares for future repairs, since color can vary between production runs.</p>
</section>
""",
    assumptions=[
        ("Gravel base", "4 in", "icpi", "ICPI minimum for walks: 4 to 6 in (6 to 8 in for driveways)."),
        ("Bedding sand", "1 in", "icpi", "ICPI: 1 to 1½ in."),
        ("Sand weight", "2,441 lb per cubic yard (loose)", "epa", "Varies with moisture."),
        ("Extra pavers", "5%", None, NOSRC),
    ],
    faq=[
        ("How many pavers do I need per square foot?", "Divide 144 by the face area of one paver in square inches. Four by eight inch pavers: 144 ÷ 32 = 4.5 per square foot. Six by nine: 144 ÷ 54 = 2.67. Twelve by twelve: 1."),
        ("How thick should the gravel base be under pavers?", "ICPI gives a minimum of 4 to 6 inches of compacted aggregate base for walks and 6 to 8 inches for driveways, adjusted for soil and traffic. Check with a local pro for your site."),
        ("How much sand goes under pavers?", "ICPI calls for a bedding sand layer about 1 to 1½ inches thick, screeded smooth over the compacted base. Joint sand is swept in after the pavers are laid and isn't counted here."),
        ("Can I use this for a driveway?", "You can count pavers for any area, but a driveway needs a thicker, engineered base and pavers rated for vehicles. Get advice from a contractor or the paver manufacturer."),
    ],
)

TOOLS["roofing"] = dict(
    menu="Roofing",
    card="Roof area, squares and shingle bundles from the pitch.",
    title="Roofing Calculator: Squares and Shingle Bundles by Pitch",
    desc="Estimate your roof area, roofing squares and bundles of asphalt shingles from the house footprint and roof pitch, with a waste allowance you set.",
    h1="Roofing Calculator",
    chapo="Measure the footprint of the roof from the ground, pick the pitch, and get the roof area, the number of squares and the bundles of shingles to order.",
    body="""<section>
<h2>How to use it</h2>
<p>You don't need to climb on the roof. Measure the outside of the house and add the overhangs (the eaves and rakes), or take the dimensions from a plan. Then pick the pitch: the number of inches the roof rises for every 12 inches it runs horizontally. A 6 in 12 roof rises 6 inches per foot.</p>
<p>The calculator multiplies the flat footprint by a pitch factor to get the real sloped area. This works for gable and hip roofs as long as every plane has the same pitch. If parts of your roof have different pitches, run the calculator for each part and add the results.</p>
<h2>The formulas</h2>
<p><strong>Pitch factor</strong> = √(1 + (rise ÷ 12)²). For 6 in 12, that's √1.25 = 1.118.</p>
<p><strong>Roof area</strong> = footprint × pitch factor</p>
<p><strong>Squares</strong> = roof area ÷ 100. A roofing square is 100 sq ft of roof.</p>
<p><strong>Bundles</strong> = squares × (1 + waste) × bundles per square, rounded up.</p>
<h2>Worked example</h2>
<p>A house 40 × 30 ft including overhangs, 6 in 12 pitch:</p>
<ol>
<li>Footprint: 40 × 30 = 1,200 sq ft</li>
<li>Roof area: 1,200 × 1.118 = 1,341.6 sq ft, or 13.42 squares</li>
<li>With 10% waste: 13.42 × 1.10 = 14.76 squares</li>
<li>Bundles: 14.76 × 3 = 44.3, so <strong>45 bundles</strong></li>
</ol>
<h2>Pitch factors</h2>
<table>
<thead><tr><th>Pitch</th><th>Factor</th><th>Angle</th></tr></thead>
<tbody>
<tr><td>3 in 12</td><td class="n">1.031</td><td>14.0°</td></tr>
<tr><td>4 in 12</td><td class="n">1.054</td><td>18.4°</td></tr>
<tr><td>5 in 12</td><td class="n">1.083</td><td>22.6°</td></tr>
<tr><td>6 in 12</td><td class="n">1.118</td><td>26.6°</td></tr>
<tr><td>8 in 12</td><td class="n">1.202</td><td>33.7°</td></tr>
<tr><td>10 in 12</td><td class="n">1.302</td><td>39.8°</td></tr>
<tr><td>12 in 12</td><td class="n">1.414</td><td>45.0°</td></tr>
</tbody>
</table>
<h2>What's not included</h2>
<p>Starter strips, hip and ridge caps, underlayment, drip edge, flashing and nails are separate items with their own coverage. Check the product data sheets. The minimum pitch a shingle can go on, and how it must be installed, are set by the manufacturer and your local code.</p>
<p class="note">Roof work is dangerous. Measuring from the ground or from plans is safer than walking a roof, and installation is best left to a licensed, insured roofer.</p>
</section>
""",
    assumptions=[
        ("Bundles per square", "3", "gaf_bundles", "GAF: three bundles per square for most standard asphalt shingles (3-tab and architectural). Some products use 4 or more: check the wrapper."),
        ("Waste allowance", "10%", "gaf_bundles", "GAF: contractors usually include 10 to 15%. Hips, valleys and dormers push it higher."),
        ("1 square", "100 sq ft of roof", "gaf_bundles", ""),
    ],
    faq=[
        ("How many bundles of shingles are in a square?", "Three for most standard asphalt shingles, both 3-tab and architectural, according to GAF. Some heavier or specialty shingles take four or more bundles per square, so check the product."),
        ("What is a roofing square?", "100 square feet of roof surface. A 2,000 sq ft roof is 20 squares."),
        ("How do I find my roof pitch without climbing up?", "Look at the gable end from a ladder at the eave, or in the attic: measure 12 inches level from a rafter and then straight up to the underside of the rafter. That height in inches is the rise per 12. Some smartphone level apps can also read the angle from the ground."),
        ("How much waste should I add for shingles?", "GAF says contractors usually add 10 to 15%. Use the high end, or more, for hip roofs and roofs with valleys, dormers and skylights."),
        ("Is the footprint the same as my house's square footage?", "No. Use the outside dimensions including the overhangs. A two-story house has a much smaller roof footprint than its living area, and an attached garage or porch roof needs to be added."),
    ],
)

TOOLS["fence"] = dict(
    menu="Fence",
    card="Posts, pickets, rails and bags of concrete for a fence line.",
    title="Fence Calculator: Posts, Pickets, Rails and Concrete",
    desc="Count fence posts, pickets and rails for a wood fence, and the bags of concrete to set the posts, from the fence length and post spacing you choose.",
    h1="Fence Calculator",
    chapo="Enter the length of your fence line and how far apart the posts go. You'll get the posts, pickets, rails and bags of concrete for the post holes.",
    body="""<section>
<h2>How it works</h2>
<p><strong>Sections</strong> = fence length ÷ post spacing, rounded up. <strong>Posts</strong> = sections + 1 for a straight run, plus any extra posts you add for corners, ends and gates.</p>
<p><strong>Pickets</strong> = fence length × 12 ÷ (picket width + gap), rounded up. Leave the gap at 0 for a solid privacy fence.</p>
<p><strong>Rails</strong> = sections × rails per section.</p>
<p><strong>Concrete</strong>: QUIKRETE's instructions for setting posts call for a hole three times as wide as the post, deep enough for one third to one half of the above-ground length of the post, plus 6 inches of gravel at the bottom. The calculator uses the one-third depth, fills the hole with concrete around a square post, and converts that into bags.</p>
<h2>Worked example</h2>
<p>100 ft of 6 ft privacy fence, posts every 8 ft, 4×4 posts, 5½ in pickets, 2 rails:</p>
<ol>
<li>Sections: 100 ÷ 8 = 12.5, so 13 sections and <strong>14 posts</strong></li>
<li>Pickets: 1,200 ÷ 5.5 = 218.2, so 219 pickets</li>
<li>Rails: 13 × 2 = 26</li>
<li>Each hole: 10½ in wide (3 × 3½ in), 24 in of post in concrete + 6 in of gravel = 30 in deep</li>
<li>Concrete per post: (π × 5.25² − 3.5²) × 24 ÷ 1,728 = 1.03 cu ft</li>
<li>14 posts with 10% extra: 15.9 cu ft ÷ 0.60 = 26.5, so 27 bags of 80 lb concrete mix</li>
</ol>
<h2>Before you dig</h2>
<p>Call 811 a few days before digging so utility lines can be marked; it's free. Check your property line, HOA rules and local code for fence height, setbacks and post depth: frost depth and wind can call for deeper holes than this rule of thumb. Gate posts usually need to be bigger and set deeper.</p>
<p class="note">A "4×4" post actually measures 3½ × 3½ inches and a nominal 6 inch board is 5½ inches wide, per the American Softwood Lumber Standard. Enter real sizes if yours differ.</p>
</section>
""",
    assumptions=[
        ("Post hole", "3 × the post width across; depth = ⅓ of the above-ground height + 6 in gravel", "quikrete_posts", "QUIKRETE gives ⅓ to ½ of the above-ground length; we use ⅓. Local code or frost depth can require more."),
        ("Bag yields", "80 lb: 0.60 · 60 lb: 0.45 · 50 lb: 0.375 · 40 lb: 0.30 cu ft", "quikrete_concrete", "QUIKRETE Concrete Mix. Fast-setting mixes can differ: check the bag."),
        ("Actual lumber sizes", "4×4 = 3½ in · 6×6 = 5½ in · 6 in board = 5½ in", "ps20", "Minimum dressed dry sizes."),
        ("Post spacing", "8 ft", None, "A common spacing for wood fences, not a rule: use the spacing your panels or plans call for."),
    ],
    faq=[
        ("How many fence posts do I need?", "Divide the fence length by the post spacing, round up to get the number of sections, then add one post. Add an extra post for each corner, end and gate. 100 ft at 8 ft spacing needs 14 posts."),
        ("How deep should fence posts be?", "QUIKRETE suggests one third to one half of the post's above-ground height, plus 6 inches for gravel. Local frost depth and code can require more, so check with your building department."),
        ("How many bags of concrete per fence post?", "For a 4×4 post on a 6 ft fence, with QUIKRETE's 3× wide hole and 2 ft of post in concrete, about 1 cubic foot: two 80 lb bags per post. Bigger posts and deeper holes take more."),
        ("How far apart should fence posts be?", "Many wood fences use 6 to 8 ft between posts, but the right spacing depends on the panels or materials you use and on wind exposure. Follow the product's instructions."),
    ],
)

TOOLS["deck"] = dict(
    menu="Deck boards",
    card="Number of deck boards for a deck, with gaps and waste.",
    title="Deck Board Calculator: How Many Boards You Need",
    desc="Work out how many deck boards to buy from your deck size, board width, gap and board length. For wood or composite decking, with extra for cuts.",
    h1="Deck Board Calculator",
    chapo="Enter the deck size and your board size. The calculator counts the rows of boards, the boards per row and the total to buy.",
    body="""<section>
<h2>How it works</h2>
<p>The boards run along the deck's length, and the rows stack up across its width.</p>
<p><strong>Rows</strong> = deck width (ft) × 12 ÷ (board width + gap), rounded up.</p>
<p><strong>Boards per row</strong> = deck length ÷ board length, rounded up.</p>
<p><strong>Boards</strong> = rows × boards per row, plus the extra you choose, rounded up.</p>
<p>Use the actual board width, not the nominal size: a "6 inch" deck board is 5½ inches wide. For composite decking, use the width and gap from the manufacturer's install guide.</p>
<h2>Worked example</h2>
<p>A 16 × 12 ft deck with boards running the 16 ft way, 5½ in boards, 3/16 in gaps, 16 ft boards:</p>
<ol>
<li>Rows: 144 ÷ (5.5 + 0.1875) = 25.3, so 26 rows</li>
<li>Boards per row: 16 ÷ 16 = 1</li>
<li>Boards: 26 × 1 = 26, plus 5% = 27.3, so <strong>28 boards</strong></li>
</ol>
<h2>Choosing board lengths</h2>
<p>When the deck is longer than your boards, the ends have to meet over a joist, so plan the joints before you buy. Lengths that divide the deck neatly waste less: a 20 ft deck is two 10 ft boards per row with no offcut, while 12 ft boards would leave 4 ft of scrap on every row.</p>
<h2>What's not included</h2>
<p>This counts surface boards only. Framing, joist size and spacing, footings, ledger attachment, railings and stairs are structural and safety items set by your local building code: get them checked by your building department or a qualified professional.</p>
</section>
""",
    assumptions=[
        ("Board width", "5½ in (nominal 6 in)", "ps20", "Composite boards vary: check the product."),
        ("Gap between boards", "3/16 in", "trex", "Trex's width-to-width gap for its composite boards. Wood and other brands differ: follow your product's guide."),
        ("Extra boards", "5%", None, NOSRC),
    ],
    faq=[
        ("How many deck boards do I need for a 12 × 12 deck?", "With 5½ in boards and 3/16 in gaps: 144 ÷ 5.6875 = 25.3, so 26 rows of 12 ft boards, or 28 boards with 5% extra."),
        ("What size gap should deck boards have?", "Follow the decking manufacturer. Trex recommends 3/16 inch between the long sides of its composite boards, and 1/8 to 3/16 inch end to end depending on the temperature when you install."),
        ("How wide is a 5/4 × 6 deck board really?", "About 5½ inches wide. Nominal lumber sizes are larger than the real ones: a nominal 6 inch board is 5½ inches wide when dry, per the American Softwood Lumber Standard."),
        ("Does it calculate joists?", "No. Joist size, spacing and span are structural and depend on your lumber, loads and local code. Ask your building department or a deck professional."),
    ],
)

TOOLS["paint"] = dict(
    menu="Paint",
    card="Gallons of paint for a room, with coats and openings.",
    title="Paint Calculator: How Many Gallons of Paint for a Room",
    desc="How much paint do you need? Get the gallons for a room's walls and ceiling, minus doors and windows, for one or two coats, with coverage you can change.",
    h1="Paint Calculator",
    chapo="Enter the room size, the doors and windows, and the number of coats. You'll get the gallons of paint to buy, or a mix of gallons and quarts.",
    body="""<section>
<h2>The formula</h2>
<p><strong>Wall area</strong> = 2 × (length + width) × wall height</p>
<p><strong>Paintable area</strong> = wall area − doors − windows (+ the ceiling, length × width, if you're painting it with the same paint)</p>
<p><strong>Gallons</strong> = paintable area × number of coats ÷ coverage per gallon</p>
<h2>Worked example</h2>
<p>A 14 × 12 ft bedroom with 8 ft walls, one door and two windows, two coats:</p>
<ol>
<li>Walls: 2 × (14 + 12) × 8 = 416 sq ft</li>
<li>Minus the door (20 sq ft) and two windows (2 × 15 sq ft): 416 − 50 = 366 sq ft</li>
<li>Paint: 366 × 2 ÷ 350 = 2.09 gallons</li>
<li>Buy <strong>3 gallons</strong>, or 2 gallons and 1 quart</li>
</ol>
<h2>Coverage per gallon</h2>
<p>Sherwin-Williams says a gallon typically covers about 350 to 400 square feet, depending on the wall texture. We use 350, the low end, so you're less likely to run short. The exact coverage is printed on the can or the product data sheet: enter it above. Rough or porous surfaces, fresh drywall, and big color changes all use more paint, and may need a primer.</p>
<h2>Tips</h2>
<p>Buy enough of one color at once and mix the cans together (called "boxing") so the shade matches across the room. Measure your actual doors and windows if they're unusual; the 20 and 15 sq ft defaults are only typical sizes. Trim, doors and cabinets are usually painted with a different product.</p>
</section>
""",
    assumptions=[
        ("Coverage", "350 sq ft per gallon", "sw", "Sherwin-Williams: about 350 to 400 sq ft. Check your can."),
        ("Door and window areas", "20 sq ft per door, 15 sq ft per window", None, "Typical sizes only: measure yours (width × height in feet)."),
        ("1 US gallon", "3.785 L · 4 quarts", "nist", ""),
    ],
    faq=[
        ("How many square feet does a gallon of paint cover?", "About 350 to 400 square feet per coat, according to Sherwin-Williams, depending on the surface. The label on your can gives the figure for that product."),
        ("How much paint do I need for a 12 × 12 room?", "With 8 ft walls: 2 × (12 + 12) × 8 = 384 sq ft. After a door and two windows (50 sq ft), that's 334 sq ft. Two coats at 350 sq ft per gallon: 1.9 gallons, so 2 gallons."),
        ("Do I need two coats?", "Often, especially for a color change or a new surface. One coat can be enough when you repaint the same color over a sound surface. The calculator lets you choose."),
        ("Should I subtract doors and windows?", "Yes for an accurate estimate, but don't overdo it: a small leftover is handy for touch-ups."),
    ],
)

TOOLS["drywall"] = dict(
    menu="Drywall",
    card="Drywall sheets for walls and ceiling, 4x8 to 4x12.",
    title="Drywall Calculator: How Many Sheets for Walls and Ceiling",
    desc="Find how many sheets of drywall you need for a room's walls and ceiling in 4x8, 4x10 or 4x12 sheets, minus openings, with extra for cuts.",
    h1="Drywall Calculator",
    chapo="Enter the room size and the sheet size you plan to buy. The calculator gives the area to cover and the number of drywall sheets.",
    body="""<section>
<h2>The formula</h2>
<p><strong>Area</strong> = 2 × (length + width) × wall height, plus the ceiling (length × width) if you include it, minus doors and windows.</p>
<p><strong>Sheets</strong> = area × (1 + extra) ÷ area of one sheet, rounded up. A 4 × 8 sheet covers 32 sq ft, a 4 × 10 covers 40 and a 4 × 12 covers 48.</p>
<h2>Worked example</h2>
<p>A 14 × 12 ft room, 8 ft walls, ceiling included, 35 sq ft of doors and windows, 4 × 8 sheets:</p>
<ol>
<li>Walls: 2 × (14 + 12) × 8 = 416 sq ft</li>
<li>Ceiling: 14 × 12 = 168 sq ft</li>
<li>Net: 416 + 168 − 35 = 549 sq ft</li>
<li>Sheets: 549 × 1.10 ÷ 32 = 18.9, so <strong>19 sheets</strong></li>
</ol>
<h2>Which sheet size?</h2>
<p>Longer sheets mean fewer joints to tape, but they're heavy and awkward to carry up stairs or lift onto a ceiling. With 12 ft sheets the same room takes 13 sheets. Check what fits through your doors and in your vehicle before you choose.</p>
<h2>About the extra</h2>
<p>We found no official manufacturer figure for drywall waste, so the default is 10%. Rooms with many openings, angles or a vaulted ceiling waste more. Fire-rated, moisture-resistant and ceiling panels, and how thick they need to be, depend on where they go: your local building code decides that, for example between a garage and the house.</p>
</section>
""",
    assumptions=[
        ("Extra for cuts", "10%", None, NOSRC),
        ("Sheet sizes", "4 × 8, 4 × 10, 4 × 12 ft", None, "Choose the size you'll buy; others exist."),
    ],
    faq=[
        ("How many sheets of drywall do I need for a 12 × 12 room?", "With 8 ft walls and the ceiling: 384 + 144 = 528 sq ft. Minus about 35 sq ft of openings, that's 493 sq ft. With 10% extra in 4 × 8 sheets: 493 × 1.1 ÷ 32 = 16.9, so 17 sheets."),
        ("How many square feet is a sheet of drywall?", "A 4 × 8 ft sheet is 32 sq ft, a 4 × 10 is 40 sq ft and a 4 × 12 is 48 sq ft."),
        ("Should I subtract windows and doors?", "Yes for big openings like doors and patio doors. Many installers don't subtract small windows, because the cutout is usually scrap anyway."),
        ("Does it include screws, tape and joint compound?", "No, only the sheets. Check the fastener spacing and finishing products recommended by the drywall manufacturer."),
    ],
)

TOOLS["tile"] = dict(
    menu="Tile",
    card="Tiles and boxes for a floor or wall, with grout joints.",
    title="Tile Calculator: How Many Tiles and Boxes, With Waste",
    desc="Calculate how many tiles you need for a floor, wall or backsplash, from the area, tile size and grout joint, with 10 or 15% extra and box count.",
    h1="Tile Calculator",
    chapo="Enter the area, the tile size and the grout joint. You'll get the number of tiles, the boxes to buy and the extra for cuts and breakage.",
    body="""<section>
<h2>The formula</h2>
<p><strong>Tiles per sq ft</strong> = 144 ÷ ((tile length + joint) × (tile width + joint)), all in inches. The grout joint matters with small tiles: it adds to the space each tile takes up.</p>
<p><strong>Tiles</strong> = area × tiles per sq ft, plus the extra, rounded up. <strong>Boxes</strong> = tiles ÷ tiles per box, rounded up.</p>
<h2>Worked example</h2>
<p>A 12 × 10 ft floor with 12 × 12 in tile and ⅛ in grout joints:</p>
<ol>
<li>Area: 120 sq ft</li>
<li>Tiles per sq ft: 144 ÷ (12.125 × 12.125) = 0.9795</li>
<li>Tiles: 120 × 0.9795 = 117.5, plus 10% = 129.3, so <strong>130 tiles</strong></li>
<li>At 10 tiles per box: 13 boxes</li>
</ol>
<h2>How much extra tile?</h2>
<p>Floor &amp; Decor recommends at least 10% overage for standard layouts and 15% for diagonal, herringbone and other patterns, because of the extra cuts at the edges and corners. Large tiles, small rooms with lots of corners, and fragile or handmade tile can call for more. Keep a few spare tiles after the job: the same color can be hard to find later.</p>
<p class="note">Buy all your tile from the same lot (the batch number on the box) so the shade matches. Thinset, grout and backer board are separate items: check the coverage on their bags.</p>
</section>
""",
    assumptions=[
        ("Extra for cuts and breakage", "10% (straight layout)", "fnd", "Floor & Decor: at least 10% for standard layouts, 15% for diagonal or herringbone."),
    ],
    faq=[
        ("How much extra tile should I buy?", "Floor & Decor recommends at least 10% for a standard grid and 15% for diagonal or herringbone layouts. Add more for complex rooms or fragile tile."),
        ("How many 12 × 12 tiles do I need for 100 square feet?", "About 100 without joints, 98 with ⅛ inch joints. With 10% extra, plan on 108 to 110 tiles."),
        ("Does grout width change the tile count?", "Yes, slightly, and more with small tiles. With 3 × 6 subway tile, a 1/16 inch joint means about 7.8 tiles per square foot instead of 8."),
        ("How do I count tiles for a backsplash?", "Measure each wall section, subtract outlets and windows if they're large, and enter the total area. Small wall areas have proportionally more cuts, so consider 15% extra."),
    ],
)

TOOLS["insulation"] = dict(
    menu="Insulation",
    card="ENERGY STAR R-values by climate zone, depth and bags.",
    title="Insulation Calculator: R-Value by Zone, Depth and Bags",
    desc="See the ENERGY STAR recommended R-value to add to your attic or floor by climate zone, the depth of insulation it takes, and the bags you need.",
    h1="Insulation Calculator",
    chapo="Pick your climate zone and where you're adding insulation. You'll see the R-value ENERGY STAR recommends adding, about how deep that is, and how many bags to buy.",
    body="""<section>
<h2>What the calculator does</h2>
<p><strong>R-value</strong>: it looks up the level ENERGY STAR recommends adding when retrofitting an existing wood-framed home, for your climate zone and location. These figures are based on the 2021 International Energy Conservation Code.</p>
<p><strong>Depth</strong> = R-value ÷ R per inch. ENERGY STAR uses about R-2.5 per inch for loose fiberglass, R-2.8 for loose rock wool, R-3.7 for cellulose and R-3.2 for fiberglass batts to estimate insulation levels.</p>
<p><strong>Bags</strong> = area ÷ coverage per bag. Every product is different, so take the coverage from the chart on the bag or roll, at the R-value you're installing.</p>
<h2>Worked example</h2>
<p>An uninsulated 40 × 30 ft attic in climate zone 4A:</p>
<ol>
<li>ENERGY STAR recommends adding <strong>R-60</strong></li>
<li>In blown fiberglass: 60 ÷ 2.5 = about 24 inches deep</li>
<li>Area: 40 × 30 = 1,200 sq ft. If the bag chart says one bag covers 40 sq ft at R-60: 1,200 ÷ 40 = 30 bags</li>
</ol>
<h2>ENERGY STAR recommended levels to add</h2>
<table>
<thead><tr><th>Zone</th><th>Attic, uninsulated</th><th>Attic with 3–4 in</th><th>Floor</th></tr></thead>
<tbody>
<tr><td>1</td><td class="n">R-30</td><td class="n">R-25</td><td class="n">R-13</td></tr>
<tr><td>2</td><td class="n">R-49</td><td class="n">R-38</td><td class="n">R-13</td></tr>
<tr><td>3</td><td class="n">R-49</td><td class="n">R-38</td><td class="n">R-19</td></tr>
<tr><td>4A and 4B</td><td class="n">R-60</td><td class="n">R-49</td><td class="n">R-19</td></tr>
<tr><td>4C, 5 and 6</td><td class="n">R-60</td><td class="n">R-49</td><td class="n">R-30</td></tr>
<tr><td>7 and 8</td><td class="n">R-60</td><td class="n">R-49</td><td class="n">R-38</td></tr>
</tbody>
</table>
<p>To find your climate zone, see the map on the ENERGY STAR page linked below. For walls, basements and crawlspace walls, ENERGY STAR gives separate advice on the same page.</p>
<h2>Before you start</h2>
<p>Seal air leaks before adding insulation, and keep insulation clear of recessed lights and chimneys as the product instructions require. ENERGY STAR warns that some attics have vermiculite insulation, which may contain asbestos: don't disturb it until it's been tested. Walk only on joists or truss chords, never on the ceiling drywall.</p>
</section>
""",
    assumptions=[
        ("Recommended R-values", "See the table above", "estar", "Retrofitting existing wood-framed buildings; based on the 2021 IECC."),
        ("R per inch", "Loose fiberglass 2.5 · rock wool 2.8 · cellulose 3.7 · fiberglass batts 3.2", "estar_diy", "ENERGY STAR's estimating figures. Your product's label is the reference."),
        ("Coverage per bag", "From your product label", None, "No default: products differ too much."),
    ],
    faq=[
        ("How much attic insulation do I need?", "ENERGY STAR recommends adding R-30 to R-60 to an uninsulated attic, depending on your climate zone: R-30 in zone 1, R-49 in zones 2 and 3, and R-60 in zones 4 to 8."),
        ("How many inches is R-60?", "About 24 inches of blown fiberglass at R-2.5 per inch, or about 16 inches of cellulose at R-3.7 per inch. Check the depth chart on the bag, since products differ."),
        ("How do I know how much insulation I already have?", "Measure its depth in a few places. ENERGY STAR estimates the R-value as about 2.5 × depth for loose fiberglass, 3.7 × depth for cellulose and 3.2 × depth for fiberglass batts."),
        ("Where does the calculator get its numbers?", "The recommended levels come from ENERGY STAR's table for retrofitting existing homes. The calculator doesn't add any recommendation of its own."),
    ],
)
