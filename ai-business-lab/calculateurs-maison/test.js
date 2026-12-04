// Checks of every formula: node test.js
// Expected values were worked out by hand (shown in comments) or come from the cited sources.
"use strict";
const C = require("./calc.js");
const { T } = require("./tools.js");
let ok = 0, ko = 0;
function check(name, got, want, tol) {
  const t = tol === undefined ? 1e-9 : tol;
  const pass = typeof want === "number" ? Math.abs(got - want) <= t * Math.max(1, Math.abs(want)) : got === want;
  if (pass) ok++; else { ko++; console.log("FAIL", name, "got", got, "want", want); }
}
const near = (n, g, w) => check(n, g, w, 5e-4); // relative 0.05 %, for values rounded by hand

/* ---------- 1. Unit constants (NIST Handbook 44, Appendix C) ---------- */
check("ft->m", C.U.M_PER_FT, 0.3048);
check("in->cm", C.U.CM_PER_IN, 2.54);
check("sqft->m2 = 0.3048^2", C.U.M2_PER_FT2, 0.3048 * 0.3048);
check("yd3->m3 = 0.9144^3", C.U.M3_PER_YD3, 0.9144 ** 3);
check("ft3->L = 0.3048^3*1000", C.U.L_PER_FT3, 0.3048 ** 3 * 1000);
check("gal = 231 in3", C.U.L_PER_GAL, 231 * 2.54 ** 3 / 1000);
check("short ton kg", C.U.KG_PER_TON, 2000 * 0.45359237);
check("acre", C.U.FT2_PER_ACRE, 43560);
check("27 ft3 per yd3", C.U.FT3_PER_YD3, 27);
check("1728 in3 per ft3", C.U.IN3_PER_FT3, 1728);

/* ---------- 2. Conversions both ways ---------- */
near("10 ft = 3.048 m", C.toMetric("ft", 10), 3.048);
near("4 in = 10.16 cm", C.toMetric("in", 4), 10.16);
near("100 sq ft = 9.2903 m2", C.toMetric("sqft", 100), 9.290304);
near("1 cu ft = 28.3168 L", C.toMetric("cuft", 1), 28.316846592);
near("2 cu ft bag = 56.63 L", C.toMetric("cuft", 2), 56.6337);
near("2,565 lb/yd3 = 1,521.8 kg/m3", C.toMetric("lbyd3", 2565), 1521.75);
near("2,700 lb/yd3 = 1,601.8 kg/m3", C.toMetric("lbyd3", 2700), 1601.85);
near("350 sq ft/gal = 8.59 m2/L", C.toMetric("sqftgal", 350), 8.58991);
near("$100/yd3 = $130.80/m3", C.toMetric("usdyd3", 100), 130.795);
near("$50/ton = $55.12/t", C.toMetric("usdton", 50), 55.1156);
near("3 m = 9.8425 ft", C.toUS("ft", 3), 9.84252);
near("10 cm = 3.937 in", C.toUS("in", 10), 3.93701);
near("1 m2 = 10.7639 sq ft", C.toUS("sqft", 1), 10.7639);
near("50 L = 1.7657 cu ft", C.toUS("cuft", 50), 1.76573);
near("1,500 kg/m3 = 2,528.3 lb/yd3", C.toUS("lbyd3", 1500), 2528.3);
check("percent unchanged", C.toMetric("pct", 10), 10);
check("count unchanged", C.toUS("n", 7), 7);
for (const k of Object.keys(C.KINDS)) for (const x of [0.5, 1, 3.7, 12, 250, 4000]) check("round trip " + k + " " + x, C.toUS(k, C.toMetric(k, x)), x, 1e-12);

/* ---------- 3. Concrete ---------- */
// 10 x 10 ft slab, 4 in: 10*10*4/12 = 33.333 cu ft = 1.2346 yd3
near("slab 10x10x4 ft3", C.slabFt3(10, 10, 4), 33.3333);
near("slab 10x10x4 yd3", C.yd3(C.slabFt3(10, 10, 4)), 1.23457);
near("slab 10x10x4 m3", C.m3(C.slabFt3(10, 10, 4)), 0.94389);
// 20 x 24 ft, 6 in: 240 ft3 = 8.889 yd3
near("slab 20x24x6", C.yd3(C.slabFt3(20, 24, 6)), 8.88889);
// 3 x 30 ft walk, 4 in: 30 ft3 = 1.111 yd3
near("walk 3x30x4", C.yd3(C.slabFt3(3, 30, 4)), 1.11111);
// 12 x 12 ft, 5 in: 60 ft3 = 2.222 yd3
near("slab 12x12x5", C.yd3(C.slabFt3(12, 12, 5)), 2.22222);
// 27 x 12 ft at 1 in = 27 ft3 = exactly 1 yd3
check("27x12x1 = 1 yd3", C.yd3(C.slabFt3(27, 12, 1)), 1);
// footing 40 ft x 12 in x 8 in: 40*1*0.6667 = 26.667 ft3
near("footing 40x12x8", C.footingFt3(40, 12, 8), 26.6667);
near("footing 100x16x8", C.footingFt3(100, 16, 8), 88.8889);
near("footing 60x20x10 yd3", C.yd3(C.footingFt3(60, 20, 10)), 3.08642);
// column 12 in dia x 4 ft x 4: pi*0.25*16 = 12.566 ft3
near("columns 12in x4ft x4", C.columnFt3(12, 4, 4), 12.5664);
near("column 8in x 3ft", C.columnFt3(8, 3, 1), 1.0472);
near("column 10in x 4ft x 10", C.columnFt3(10, 4, 10), 21.8166);
near("column 18in x 10ft", C.columnFt3(18, 10, 1), 17.6715);
// stairs 4 ft wide, 11 in run, 7 in rise, 3 steps: 4*0.91667*0.58333*6 = 12.833 ft3
near("stairs 3 steps", C.stairsFt3(4, 11, 7, 3), 12.8333);
// 1 step = a single block 4 x 0.91667 x 0.58333 = 2.1389
near("stairs 1 step", C.stairsFt3(4, 11, 7, 1), 2.13889);
// 5 steps, 3 ft wide, 12 in run, 6 in rise: 3*1*0.5*15 = 22.5
near("stairs 5 steps", C.stairsFt3(3, 12, 6, 5), 22.5);
check("stairs fractional steps floored", C.stairsFt3(3, 12, 6, 5.9), C.stairsFt3(3, 12, 6, 5));
// bag yields read from the QUIKRETE data sheet
check("yield 40", C.BAG_YIELD[40], 0.30); check("yield 60", C.BAG_YIELD[60], 0.45); check("yield 80", C.BAG_YIELD[80], 0.60);
// 10x10x4 with 10 %: 36.667 ft3 -> 80 lb: 61.11 -> 62; 60 lb: 81.48 -> 82; 40 lb: 122.2 -> 123
let c = C.concrete(C.slabFt3(10, 10, 4), 10);
near("order ft3", c.orderFt3, 36.6667); near("order yd3", c.orderYd3, 1.35802);
check("bags80", c.bags80, 62); check("bags60", c.bags60, 82); check("bags40", c.bags40, 123);
// no waste: 33.333/0.6 = 55.56 -> 56 ; /0.45 = 74.07 -> 75 ; /0.3 = 111.1 -> 112
c = C.concrete(C.slabFt3(10, 10, 4), 0);
check("bags80 no waste", c.bags80, 56); check("bags60 no waste", c.bags60, 75); check("bags40 no waste", c.bags40, 112);
// exactly 0.6 ft3 -> one 80 lb bag, not two (floating point guard)
check("exact one bag", C.bags(0.6, 0.6, 0), 1);
check("exact 10 bags", C.bags(6, 0.6, 0), 10);
check("exact 2 bags of 0.45", C.bags(0.9, 0.45, 0), 2);
check("a hair over -> 2 bags", C.bags(0.61, 0.6, 0), 2);
// 1 yd3 = 27 ft3 -> 45 bags of 80 lb, 60 of 60 lb, 90 of 40 lb
c = C.concrete(27, 0); check("1 yd3 80lb", c.bags80, 45); check("1 yd3 60lb", c.bags60, 60); check("1 yd3 40lb", c.bags40, 90);
check("zero volume -> 0 bags", C.concrete(0, 10).bags80, 0);
check("negative input ignored", C.slabFt3(-10, 10, 4), 0);

/* ---------- 4. Areas ---------- */
check("rect 12x14", C.area("rect", 12, 14), 168);
check("triangle 10x6", C.area("triangle", 10, 6), 30);
near("circle d=10", C.area("circle", 10), 78.5398);
near("circle d=1", C.area("circle", 1), 0.785398);
check("trapezoid 10,6,4", C.area("trapezoid", 10, 6, 4), 32);
check("unknown shape", C.area("hex", 3, 3), 0);
let u = C.areaUnits(43560); check("acre", u.acres, 1); check("sq yd", u.yd2, 4840);
near("m2 of 1,000 sq ft", C.areaUnits(1000).m2, 92.903);
check("9 sq ft = 1 sq yd", C.areaUnits(9).yd2, 1);

/* ---------- 5. Roofing ---------- */
// pitch factor sqrt(1+(r/12)^2), values checked against the usual table
const PF = { 0: 1, 1: 1.0035, 2: 1.0138, 3: 1.0308, 4: 1.0541, 5: 1.0833, 6: 1.1180, 7: 1.1577, 8: 1.2019, 9: 1.25, 10: 1.3017, 11: 1.3566, 12: 1.4142, 14: 1.5366, 16: 1.6667, 18: 1.8028 };
for (const [r, w] of Object.entries(PF)) check("pitch factor " + r + "/12", C.pitchFactor(+r), w, 1e-4);
near("6/12 = 26.57 deg", C.pitchDegrees(6), 26.5651);
check("12/12 = 45 deg", C.pitchDegrees(12), 45, 1e-12);
// 40x30 footprint, 6/12, 10 %, 3 bundles: 1,341.64 sq ft, 13.416 sq, 14.758 -> 44.27 -> 45
let r = C.roofing(1200, 6, 10, 3);
near("roof area", r.roofFt2, 1341.64); near("squares", r.squares, 13.4164); near("order squares", r.orderSquares, 14.7580); check("bundles", r.bundles, 45);
// flat 1,000 sq ft, no waste: 10 squares -> 30 bundles exactly
r = C.roofing(1000, 0, 0, 3); check("flat squares", r.squares, 10); check("flat bundles", r.bundles, 30);
// 2,000 sq ft at 4/12, 15 %: 2,108.2 sq ft -> 21.08 sq -> 24.245 -> 72.73 -> 73
r = C.roofing(2000, 4, 15, 3); near("4/12 area", r.roofFt2, 2108.19); check("4/12 bundles", r.bundles, 73);
// 1,500 sq ft at 12/12, 10 %, 4 bundles per square: 2,121.3 -> 23.334 sq -> 93.34 -> 94
r = C.roofing(1500, 12, 10, 4); near("12/12 area", r.roofFt2, 2121.32); check("12/12 4 bps", r.bundles, 94);

/* ---------- 6. Gravel, mulch, topsoil ---------- */
// 20 x 10 ft at 3 in: 50 ft3 = 1.852 yd3; gravel 2,565 lb/yd3 -> 2.375 tons
let b = C.bulk(200, 3, 2565, 0.5);
near("gravel ft3", b.ft3, 50); near("gravel yd3", b.yd3, 1.85185); near("gravel tons", b.tons, 2.375); near("gravel tonnes", b.tonnes, 2.15456);
check("gravel 0.5 cu ft bags", b.bags, 100);
check("324 sq ft / depth", b.coverPerYd3, 108);
// Clemson rule: 324 sq ft at 1 in = 1 yd3
check("324 sq ft x 1 in = 1 yd3", C.bulk(324, 1, 0, 0).yd3, 1);
check("162 sq ft x 2 in = 1 yd3", C.bulk(162, 2, 0, 0).yd3, 1);
check("108 sq ft x 3 in = 1 yd3", C.bulk(108, 3, 0, 0).yd3, 1);
near("cover at 2 in = 162", C.bulk(1, 2, 0, 0).coverPerYd3, 162);
near("cover at 4 in = 81", C.bulk(1, 4, 0, 0).coverPerYd3, 81);
// mulch 200 sq ft at 3 in: 50 ft3 -> 25 bags of 2 cu ft, 17 bags of 3 cu ft (16.67)
check("mulch 2 cu ft bags", C.bulk(200, 3, 500, 2).bags, 25);
check("mulch 3 cu ft bags", C.bulk(200, 3, 500, 3).bags, 17);
near("mulch weight 500 lb/yd3", C.bulk(200, 3, 500, 2).tons, 0.462963);
// topsoil 20x10 at 4 in: 66.667 ft3 = 2.469 yd3 x 2,392 / 2000 = 2.953 tons; 0.75 cu ft bags: 88.9 -> 89
b = C.bulk(200, 4, 2392, 0.75);
near("topsoil yd3", b.yd3, 2.46914); near("topsoil tons", b.tons, 2.95309); check("topsoil bags", b.bags, 89);
// 1,000 sq ft at 6 in = 500 ft3 = 18.52 yd3
near("1000 sq ft x 6 in", C.bulk(1000, 6, 0, 0).yd3, 18.5185);
check("tons helper", C.tons(27, 2000), 1);
near("tonnes helper", C.tonnes(27, 2000), 0.90718474);

/* ---------- 7. Pavers and tile ---------- */
// 4 x 8 in paver, no joint: 144/32 = 4.5 per sq ft
check("paver 4x8 per sq ft", C.perSqFt(8, 4, 0), 4.5);
check("paver 6x6", C.perSqFt(6, 6, 0), 4);
check("paver 12x12", C.perSqFt(12, 12, 0), 1);
check("paver 6x9", C.perSqFt(9, 6, 0), 144 / 54);
// 12 x 12 patio: 648 pavers, +5 % = 680.4 -> 681; base 4 in = 48 ft3 = 1.778 yd3; sand 1 in = 12 ft3 = 0.444 yd3, 0.5424 t
let pv = C.pavers(144, 8, 4, 0, 5, 4, 1, 2441);
check("pavers net", pv.net, 648); check("pavers order", pv.order, 681);
near("base yd3", pv.baseYd3, 1.77778); near("sand yd3", pv.sandYd3, 0.444444); near("sand tons", pv.sandTons, 0.542444);
// 12x12 in tile + 1/8 joint: 144/147.0156 = 0.97949 per sq ft; 120 sq ft -> 117.54 -> +10 % 129.29 -> 130
near("tile per sq ft", C.perSqFt(12, 12, 0.125), 0.979487);
let tl = C.tile(120, 12, 12, 0.125, 10, 10);
near("tile net", tl.net, 117.538); check("tile order", tl.order, 130); check("tile boxes", tl.boxes, 13);
// 24 x 12 tile, 3/16 joint, 200 sq ft, 15 %: per = 144/(24.1875*12.1875)=0.48850 ; 97.70 -> 112.355 -> 113
tl = C.tile(200, 24, 12, 0.1875, 15, 0);
near("big tile net", tl.net, 97.6996); check("big tile order", tl.order, 113); check("no box count", tl.boxes, 0);
// 3x6 subway, 1/16 joint, 40 sq ft, 10 %: 144/(6.0625*3.0625)=7.7559 ; 310.24 -> 341.26 -> 342
tl = C.tile(40, 6, 3, 0.0625, 10, 0); near("subway net", tl.net, 310.237); check("subway order", tl.order, 342);
check("100 sq ft of 12x12 no joint no waste", C.tile(100, 12, 12, 0, 0, 0).order, 100);

/* ---------- 8. Bricks and blocks ---------- */
// BIA Technical Note 10: 675 modular brick per 100 sq ft
check("BIA modular", C.BRICKS.modular * 100, 675);
check("BIA engineer", C.BRICKS.engineer * 100, 563);
check("BIA utility", C.BRICKS.utility * 100, 300);
check("BIA king", C.BRICKS.king * 100, 455);
// nominal 8 x 2-2/3 in -> 144 / 21.333 = 6.75 (same as BIA)
check("modular from nominal size", C.blocksPerSqFt(8, 8 / 3), 6.75, 1e-12);
check("utility from nominal 12x4", C.blocksPerSqFt(12, 4), 3);
check("CMU 16x8 = 1.125", C.blocksPerSqFt(16, 8), 1.125);
check("CMU 16x4 = 2.25", C.blocksPerSqFt(16, 4), 2.25);
// modular brick with actual size + joint: (7.625+0.375)*(2.25+0.375) = 21 in2 -> 6.857
near("actual modular + 3/8 joint", C.perSqFt(7.625, 2.25, 0.375), 6.85714);
// 100 sq ft of modular brick: 675, +5 % = 708.75 -> 709; mortar 675/37*1.15 = 20.98 -> 21
let m = C.masonry(100, 6.75, 5, 37, 15);
check("brick net", m.net, 675); check("brick order", m.order, 709); check("brick mortar", m.mortarBags, 21);
// 20x8 wall = 160 sq ft: 1,080 bricks -> 1,134; mortar 1080/37*1.15 = 33.57 -> 34
m = C.masonry(160, 6.75, 5, 37, 15); check("wall bricks", m.order, 1134); check("wall mortar", m.mortarBags, 34);
// blocks: 40 x 4 ft = 160 sq ft: 180 net, 189 with 5 %; mortar 180/13*1.15 = 15.92 -> 16
m = C.masonry(160, 1.125, 5, 13, 15); check("blocks net", m.net, 180); check("blocks order", m.order, 189); check("block mortar", m.mortarBags, 16);
// 100 sq ft of block, no waste: 112.5 -> 113 ; mortar no extra 112.5/13 = 8.65 -> 9
m = C.masonry(100, 1.125, 0, 13, 0); check("block 100 sq ft", m.order, 113); check("block mortar plain", m.mortarBags, 9);
check("no mortar if per bag 0", C.masonry(100, 1.125, 0, 0, 0).mortarBags, 0);

/* ---------- 9. Paint and drywall ---------- */
check("wall area 14x12x8", C.wallArea(14, 12, 8), 416);
check("wall area 10x10x9", C.wallArea(10, 10, 9), 360);
// 366 sq ft x 2 coats / 350 = 2.0914 gal -> 3 gallons, or 2 gal + 1 quart (0.0914*4 = 0.37 -> 1)
let pt = C.paint(366, 2, 350);
near("paint gallons", pt.gallons, 2.09143); check("paint round up", pt.roundUp, 3); check("paint gal", pt.mixGal, 2); check("paint qt", pt.mixQt, 1);
near("paint liters", pt.liters, 7.91689);
// 400 sq ft, 1 coat, 400 sq ft/gal = exactly 1 gallon
pt = C.paint(400, 1, 400); check("exact 1 gal", pt.roundUp, 1); check("exact 1 gal qt", pt.mixQt, 0); check("exact gal", pt.mixGal, 1);
// 1,000 sq ft, 2 coats, 350: 5.714 -> 6 ; 5 gal + 3 qt
pt = C.paint(1000, 2, 350); check("1000 sq ft round", pt.roundUp, 6); check("1000 gal", pt.mixGal, 5); check("1000 qt", pt.mixQt, 3);
// 0.98 gal -> 4 quarts becomes 1 gallon
pt = C.paint(343, 1, 350); check("0.98 gal -> 1 gal", pt.mixGal, 1); check("0.98 gal -> 0 qt", pt.mixQt, 0);
check("coats below 1 count as 1", C.paint(350, 0, 350).gallons, 1);
// drywall 14x12x8 + ceiling 168 - 35 = 549 sq ft, +10 % = 603.9 / 32 = 18.87 -> 19
let dw = C.drywall(549, 4, 8, 10); check("drywall sheets 4x8", dw.sheets, 19); check("sheet area", dw.sheetFt2, 32);
check("drywall 4x12", C.drywall(549, 4, 12, 10).sheets, 13); // 603.9/48 = 12.58
check("drywall 4x10", C.drywall(549, 4, 10, 10).sheets, 16); // 603.9/40 = 15.10
check("drywall exact", C.drywall(320, 4, 8, 0).sheets, 10);

/* ---------- 10. Fence ---------- */
// 100 ft at 8 ft: 12.5 -> 13 sections, 14 posts; pickets 1200/5.5 = 218.2 -> 219; rails 26
let fe = C.fence(100, 8, 0, 5.5, 0, 2);
check("sections", fe.sections, 13); check("posts", fe.posts, 14); check("pickets", fe.pickets, 219); check("rails", fe.rails, 26);
// 96 ft at 8 ft: exactly 12 sections, 13 posts
fe = C.fence(96, 8, 0, 3.5, 2, 3); check("96 ft sections", fe.sections, 12); check("96 ft posts", fe.posts, 13); check("pickets with gap", fe.pickets, 210); check("3 rails", fe.rails, 36);
check("extra posts", C.fence(50, 6, 2, 5.5, 0, 2).posts, 12); // 1152/5.5 = 209.45 -> 210 above; here 50/6 = 8.33 -> 9 sections, 10 posts + 2 = 12
// hole: 4x4 (3.5 in), 6 ft fence -> 24 in embedded: (pi*5.25^2 - 3.5^2)*24/1728 = 1.0325 ft3
near("post hole 4x4", C.postHoleFt3(3.5, 24), 1.03250);
near("post hole 6x6", C.postHoleFt3(5.5, 24), 2.54973);
check("14 posts x 1.0325 x 1.1 / 0.6 -> 27 bags", C.bags(14 * C.postHoleFt3(3.5, 24), 0.6, 10), 27);

/* ---------- 11. Deck ---------- */
// 16 x 12 ft, 5.5 in boards, 3/16 gap: 144/5.6875 = 25.32 -> 26 rows; 16 ft boards: 1 per row; 26 -> +5 % 27.3 -> 28
let dk = C.deck(16, 12, 5.5, 0.1875, 16, 5);
check("deck rows", dk.rows, 26); check("deck per row", dk.perRow, 1); check("deck net", dk.net, 26); check("deck order", dk.order, 28); check("deck linear ft", dk.linearFt, 416);
// 20 x 10 with 12 ft boards: 2 per row; rows 120/5.6875 = 21.1 -> 22; 44 boards
dk = C.deck(20, 10, 5.5, 0.1875, 12, 0); check("deck 20x10 rows", dk.rows, 22); check("deck 20x10 per row", dk.perRow, 2); check("deck 20x10 boards", dk.order, 44);
// 3.5 in boards, 1/4 gap, 8 ft deep: 96/3.75 = 25.6 -> 26
check("narrow boards rows", C.deck(8, 8, 3.5, 0.25, 8, 0).rows, 26);

/* ---------- 12. Insulation (ENERGY STAR table) ---------- */
const ES = { "1": [30, 25, 13], "2": [49, 38, 13], "3": [49, 38, 19], "4AB": [60, 49, 19], "4C56": [60, 49, 30], "78": [60, 49, 38] };
for (const z of Object.keys(ES)) {
  check("zone " + z + " attic empty", C.insulation(z, "attic0", "cellulose", 100, 0).r, ES[z][0]);
  check("zone " + z + " attic 3-4 in", C.insulation(z, "attic34", "cellulose", 100, 0).r, ES[z][1]);
  check("zone " + z + " floor", C.insulation(z, "floor", "fiberglassBatt", 100, 0).r, ES[z][2]);
}
check("R per in fiberglass loose", C.R_PER_IN.fiberglassLoose, 2.5);
check("R per in cellulose", C.R_PER_IN.cellulose, 3.7);
check("R per in batts", C.R_PER_IN.fiberglassBatt, 3.2);
check("R per in rock wool", C.R_PER_IN.rockwoolLoose, 2.8);
// R-60 blown fiberglass at 2.5/in = 24 in; R-49 cellulose = 13.24 in
check("R60 fiberglass depth", C.insulation("4AB", "attic0", "fiberglassLoose", 1200, 0).depthIn, 24);
near("R49 cellulose depth", C.insulation("4AB", "attic34", "cellulose", 1200, 0).depthIn, 13.2432);
// 1,200 sq ft / 40 sq ft per bag = 30 bags; / 45 = 26.67 -> 27
check("insulation bags", C.insulation("4AB", "attic0", "fiberglassLoose", 1200, 40).bags, 30);
check("insulation bags round up", C.insulation("4AB", "attic0", "fiberglassLoose", 1200, 45).bags, 27);
check("unknown zone", C.insulation("9", "attic0", "cellulose", 1, 1), null);

/* ---------- 13. What the pages show (tools.js) ---------- */
function run(id, changes, sys) {
  const t = T[id], v = {};
  t.fields.forEach(fd => { v[fd.id] = fd.kind === "areas" ? JSON.parse(JSON.stringify(fd.def)) : fd.def; });
  Object.assign(v, changes || {});
  return t.compute(v, sys || "us");
}
const row = (res, label) => (res.rows.find(x => x[0] === label) || [])[1];
let o = run("concrete");
check("page concrete main", o.main[0], "1.36"); check("page concrete 80lb", row(o, "80 lb bags"), "62"); check("page concrete 40lb", row(o, "40 lb bags"), "123");
o = run("concrete", {}, "metric"); check("page concrete metric", o.main[0], "1.04");
o = run("concrete", { shape: "stairs" }); check("page stairs", o.main[0], "0.52"); // 12.833*1.1/27 = 0.5228
o = run("concrete", { shape: "column" }); check("page columns", o.main[0], "0.51"); // 12.566*1.1/27 = 0.512
o = run("concrete", { shape: "footing" }); check("page footing", o.main[0], "1.09"); // 26.667*1.1/27 = 1.0864
o = run("concrete", { pbag: 6.5 }); check("page concrete cost", row(o, "Cost at your price"), "$403.00 (80 lb bags)");
o = run("square-footage"); check("page sqft", o.main[0], "248.0"); check("page sqyd", row(o, "Square yards"), "27.56");
o = run("square-footage", { areas: [{ sign: 1, shape: "rect", a: 20, b: 15 }, { sign: -1, shape: "rect", a: 5, b: 5 }] }); check("page L-shape", o.main[0], "275.0");
o = run("square-footage", {}, "metric"); check("page sqft metric", o.main[0], "23.04");
o = run("roofing"); check("page roofing", o.main[0], "45");
o = run("gravel"); check("page gravel", o.main[0], "1.85"); check("page gravel bags", row(o, "0.50 cu ft bags"), "100");
o = run("mulch"); check("page mulch", o.main[0], "1.85"); check("page mulch bags", row(o, "2.00 cu ft bags"), "25");
o = run("topsoil"); check("page topsoil", o.main[0], "2.47");
o = run("paver"); check("page pavers", o.main[0], "681");
o = run("tile"); check("page tile", o.main[0], "130");
o = run("paint"); check("page paint", o.main[0], "3"); check("page paint mix", row(o, "Or buy"), "2 gallons + 1 quart");
o = run("drywall"); check("page drywall", o.main[0], "19");
o = run("fence"); check("page fence posts", o.main[0], "14"); check("page fence bags", row(o, "80 lb bags of concrete"), "27"); check("page pickets", row(o, "Pickets"), "219");
o = run("deck"); check("page deck", o.main[0], "28");
o = run("concrete-block"); check("page blocks", o.main[0], "189"); check("page block mortar", row(o, "80 lb bags of mortar mix"), "16");
o = run("brick"); check("page bricks", o.main[0], "1,134"); check("page brick mortar", row(o, "80 lb bags of mortar mix"), "34");
o = run("insulation"); check("page insulation", o.main[0], "R-60");
o = run("cubic-yard"); check("page cubic yard", o.main[0], "2.00"); // 12*9*0.5 = 54 ft3 = 2 yd3
o = run("cubic-yard", { shape: "circle" }); check("page cubic yard circle", o.main[0], "1.45"); // 78.54*0.5/27 = 1.4544

// the math lines keep whole numbers intact (10 ft, not 1 ft) and trim decimals (0.1875 in, 2.5 in)
check("math line slab", run("concrete").steps[0], "Volume = 10 ft × 10 ft × (4 in ÷ 12) = 33.333 cu ft");
check("math line deck gap", run("deck").steps[0].indexOf("(5.5 in + 0.1875 in)") > 0, true);
check("math line 100 ft", run("fence").steps[0].indexOf("100 ft ÷ 8 ft") > 0, true);
check("math line 20 ft", run("gravel").steps[0], "Area = 20 ft × 10 ft = 200.00 sq ft");

console.log(ok + " checks passed, " + ko + " failed");
process.exit(ko ? 1 : 0);
