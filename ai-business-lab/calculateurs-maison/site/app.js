/* Formulas for the home material calculators. No dependencies.
   Every function works in US customary units (feet, inches, cubic feet, pounds).
   Conversions to metric use the exact factors of NIST Handbook 44, Appendix C. */
(function (root) {
  "use strict";
  var U = {
    IN_PER_FT: 12,
    FT2_PER_YD2: 9,
    FT3_PER_YD3: 27,
    IN3_PER_FT3: 1728,
    FT2_PER_ACRE: 43560,
    LB_PER_TON: 2000,             // US short ton
    M_PER_FT: 0.3048,             // exact
    CM_PER_IN: 2.54,              // exact
    M2_PER_FT2: 0.09290304,       // exact
    M3_PER_YD3: 0.764554857984,   // exact
    L_PER_FT3: 28.316846592,      // exact
    KG_PER_LB: 0.45359237,        // exact
    L_PER_GAL: 3.785411784,       // exact (US gallon)
    KG_PER_TON: 907.18474         // exact (short ton)
  };

  /* ---- unit conversion: value in US unit -> value in metric unit, and back ---- */
  var KINDS = {
    ft:      { us: "ft",        metric: "m",       f: U.M_PER_FT },
    in:      { us: "in",        metric: "cm",      f: U.CM_PER_IN },
    sqft:    { us: "sq ft",     metric: "m²",      f: U.M2_PER_FT2 },
    cuft:    { us: "cu ft",     metric: "L",       f: U.L_PER_FT3 },
    lbyd3:   { us: "lb/yd³",    metric: "kg/m³",   f: U.KG_PER_LB / U.M3_PER_YD3 },
    sqftgal: { us: "sq ft/gal", metric: "m²/L",    f: U.M2_PER_FT2 / U.L_PER_GAL },
    usdyd3:  { us: "$/yd³",     metric: "$/m³",    f: 1 / U.M3_PER_YD3 },
    usdton:  { us: "$/ton",     metric: "$/t",     f: 1000 / U.KG_PER_TON }
  };
  function toMetric(kind, v) { var k = KINDS[kind]; return k ? v * k.f : v; }
  function toUS(kind, v) { var k = KINDS[kind]; return k ? v / k.f : v; }

  function num(x) { return typeof x === "number" && isFinite(x) ? x : 0; }
  function pos(x) { x = num(x); return x > 0 ? x : 0; }
  function pct(p) { return 1 + pos(p) / 100; }
  // Round up, but ignore floating-point noise such as 61.00000000001.
  function ceil(x) { return Math.ceil(x - 1e-9); }

  function yd3(ft3) { return ft3 / U.FT3_PER_YD3; }
  function m3(ft3) { return yd3(ft3) * U.M3_PER_YD3; }
  function tons(ft3, lbPerYd3) { return yd3(ft3) * lbPerYd3 / U.LB_PER_TON; }
  function tonnes(ft3, lbPerYd3) { return tons(ft3, lbPerYd3) * U.KG_PER_TON / 1000; }
  function bags(ft3, bagFt3, wastePct) { return bagFt3 > 0 ? ceil(ft3 * pct(wastePct) / bagFt3) : 0; }

  /* ---- concrete ---- */
  // Bag yields from QUIKRETE Concrete Mix (No. 1101) data sheet.
  var BAG_YIELD = { 40: 0.30, 60: 0.45, 80: 0.60 };
  function slabFt3(lengthFt, widthFt, thickIn) { return pos(lengthFt) * pos(widthFt) * pos(thickIn) / 12; }
  function footingFt3(lengthFt, widthIn, depthIn) { return pos(lengthFt) * pos(widthIn) / 12 * pos(depthIn) / 12; }
  function columnFt3(diamIn, heightFt, count) { var r = pos(diamIn) / 24; return Math.PI * r * r * pos(heightFt) * pos(count); }
  // Solid stairs on grade: step i (1..n) is a block run x (i x rise) x width.
  function stairsFt3(widthFt, runIn, riseIn, steps) {
    var n = Math.floor(pos(steps));
    return pos(widthFt) * (pos(runIn) / 12) * (pos(riseIn) / 12) * n * (n + 1) / 2;
  }
  function concrete(ft3, wastePct) {
    var order = ft3 * pct(wastePct);
    return { ft3: ft3, yd3: yd3(ft3), m3: m3(ft3), orderFt3: order, orderYd3: yd3(order), orderM3: m3(order),
      bags40: bags(ft3, BAG_YIELD[40], wastePct), bags60: bags(ft3, BAG_YIELD[60], wastePct), bags80: bags(ft3, BAG_YIELD[80], wastePct) };
  }

  /* ---- areas ---- */
  function area(shape, a, b, c) {
    a = pos(a); b = pos(b); c = pos(c);
    switch (shape) {
      case "rect": return a * b;
      case "triangle": return a * b / 2;          // base, height
      case "circle": return Math.PI * a * a / 4;   // diameter
      case "trapezoid": return (a + b) / 2 * c;   // two parallel sides, height
      default: return 0;
    }
  }
  function areaUnits(ft2) { return { ft2: ft2, yd2: ft2 / U.FT2_PER_YD2, m2: ft2 * U.M2_PER_FT2, acres: ft2 / U.FT2_PER_ACRE }; }

  /* ---- roofing ---- */
  function pitchFactor(risePer12) { var r = pos(risePer12) / 12; return Math.sqrt(1 + r * r); }
  function pitchDegrees(risePer12) { return Math.atan(pos(risePer12) / 12) * 180 / Math.PI; }
  function roofing(footprintFt2, risePer12, wastePct, bundlesPerSquare) {
    var roof = pos(footprintFt2) * pitchFactor(risePer12);
    var squares = roof / 100, orderSquares = squares * pct(wastePct);
    return { factor: pitchFactor(risePer12), degrees: pitchDegrees(risePer12), roofFt2: roof, squares: squares,
      orderSquares: orderSquares, bundles: ceil(orderSquares * pos(bundlesPerSquare)) };
  }

  /* ---- bulk materials: gravel, mulch, topsoil, sand ---- */
  function bulk(areaFt2, depthIn, lbPerYd3, bagFt3) {
    var ft3 = pos(areaFt2) * pos(depthIn) / 12;
    return { ft3: ft3, yd3: yd3(ft3), m3: m3(ft3), tons: tons(ft3, pos(lbPerYd3)), tonnes: tonnes(ft3, pos(lbPerYd3)),
      bags: bags(ft3, pos(bagFt3), 0), coverPerYd3: pos(depthIn) > 0 ? 324 / pos(depthIn) : 0 };
  }

  /* ---- units laid on a surface: pavers, tile, bricks, blocks ---- */
  function perSqFt(lenIn, widIn, jointIn) { var a = (pos(lenIn) + pos(jointIn)) * (pos(widIn) + pos(jointIn)); return a > 0 ? 144 / a : 0; }
  function units(areaFt2, perFt2, wastePct) { var net = pos(areaFt2) * perFt2; return { net: net, order: ceil(net * pct(wastePct)) }; }
  function pavers(areaFt2, lenIn, widIn, jointIn, wastePct, baseIn, sandIn, sandLbYd3) {
    var u = units(areaFt2, perSqFt(lenIn, widIn, jointIn), wastePct);
    var base = pos(areaFt2) * pos(baseIn) / 12, sand = pos(areaFt2) * pos(sandIn) / 12;
    return { net: u.net, order: u.order, baseFt3: base, baseYd3: yd3(base), sandFt3: sand, sandYd3: yd3(sand), sandTons: tons(sand, pos(sandLbYd3)) };
  }
  function tile(areaFt2, lenIn, widIn, jointIn, wastePct, perBox) {
    var u = units(areaFt2, perSqFt(lenIn, widIn, jointIn), wastePct);
    return { net: u.net, order: u.order, boxes: pos(perBox) > 0 ? ceil(u.order / pos(perBox)) : 0 };
  }
  // Brick and block: per-square-foot rate, waste on units, mortar from the net count.
  function masonry(areaFt2, perFt2, wastePct, unitsPerBag, mortarWastePct) {
    var u = units(areaFt2, perFt2, wastePct);
    return { net: u.net, order: u.order, mortarBags: pos(unitsPerBag) > 0 ? ceil(u.net / pos(unitsPerBag) * pct(mortarWastePct)) : 0 };
  }
  // Nominal face sizes (in) from BIA Technical Note 10 (bricks) and standard 8x16 CMU.
  var BRICKS = { modular: 6.75, engineer: 5.63, utility: 3.00, king: 4.55 };
  function blocksPerSqFt(nomLenIn, nomHtIn) { var a = pos(nomLenIn) * pos(nomHtIn); return a > 0 ? 144 / a : 0; }

  /* ---- walls: paint and drywall ---- */
  function wallArea(lengthFt, widthFt, heightFt) { return 2 * (pos(lengthFt) + pos(widthFt)) * pos(heightFt); }
  function paint(paintableFt2, coats, coverage) {
    var gal = pos(coverage) > 0 ? pos(paintableFt2) * Math.max(1, Math.floor(pos(coats))) / pos(coverage) : 0;
    var whole = Math.floor(gal + 1e-9), rest = gal - whole, quarts = ceil(rest * 4);
    if (quarts >= 4) { whole += 1; quarts = 0; }
    return { gallons: gal, roundUp: ceil(gal), mixGal: whole, mixQt: quarts, liters: gal * U.L_PER_GAL };
  }
  function drywall(areaFt2, sheetW, sheetL, wastePct) {
    var s = pos(sheetW) * pos(sheetL);
    return { sheetFt2: s, sheets: s > 0 ? ceil(pos(areaFt2) * pct(wastePct) / s) : 0 };
  }

  /* ---- fence ---- */
  // Post hole per QUIKRETE "Setting posts": diameter 3 x post width; depth 1/3 of the above-ground
  // height (embedment) plus 6 in of gravel. Concrete fills the embedment around a square post.
  function postHoleFt3(postWidthIn, embedIn) {
    var d = 3 * pos(postWidthIn), r = d / 2;
    var in3 = (Math.PI * r * r - pos(postWidthIn) * pos(postWidthIn)) * pos(embedIn);
    return in3 / U.IN3_PER_FT3;
  }
  function fence(lengthFt, spacingFt, extraPosts, picketIn, gapIn, railsPerSection) {
    var sections = pos(spacingFt) > 0 ? ceil(pos(lengthFt) / pos(spacingFt)) : 0;
    var posts = sections > 0 ? sections + 1 + Math.floor(pos(extraPosts)) : 0;
    var w = pos(picketIn) + pos(gapIn);
    return { sections: sections, posts: posts, pickets: w > 0 ? ceil(pos(lengthFt) * 12 / w) : 0, rails: sections * Math.floor(pos(railsPerSection)) };
  }

  /* ---- deck boards ---- */
  function deck(lengthFt, depthFt, boardWidthIn, gapIn, boardLenFt, wastePct) {
    var w = pos(boardWidthIn) + pos(gapIn);
    var rows = w > 0 ? ceil(pos(depthFt) * 12 / w) : 0;
    var perRow = pos(boardLenFt) > 0 ? ceil(pos(lengthFt) / pos(boardLenFt)) : 0;
    var net = rows * perRow;
    return { rows: rows, perRow: perRow, net: net, order: ceil(net * pct(wastePct)), linearFt: rows * pos(lengthFt), deckFt2: pos(lengthFt) * pos(depthFt) };
  }

  /* ---- insulation (ENERGY STAR) ---- */
  // Recommended levels to ADD, retrofitting existing wood-framed buildings (energystar.gov).
  var ESTAR = {
    "1": [30, 25, 13], "2": [49, 38, 13], "3": [49, 38, 19], "4AB": [60, 49, 19], "4C56": [60, 49, 30], "78": [60, 49, 38]
  };
  // R-value per inch used by ENERGY STAR to estimate existing insulation.
  var R_PER_IN = { fiberglassLoose: 2.5, rockwoolLoose: 2.8, cellulose: 3.7, vermiculite: 2.7, fiberglassBatt: 3.2 };
  function insulation(zone, place, material, areaFt2, coveragePerBag) {
    var row = ESTAR[zone]; if (!row) return null;
    var r = place === "attic0" ? row[0] : place === "attic34" ? row[1] : row[2];
    var perIn = R_PER_IN[material] || 0;
    return { r: r, depthIn: perIn > 0 ? r / perIn : 0, bags: pos(coveragePerBag) > 0 ? ceil(pos(areaFt2) / pos(coveragePerBag)) : 0 };
  }

  var Calc = { U: U, KINDS: KINDS, toMetric: toMetric, toUS: toUS, ceil: ceil, yd3: yd3, m3: m3, tons: tons, tonnes: tonnes, bags: bags,
    BAG_YIELD: BAG_YIELD, slabFt3: slabFt3, footingFt3: footingFt3, columnFt3: columnFt3, stairsFt3: stairsFt3, concrete: concrete,
    area: area, areaUnits: areaUnits, pitchFactor: pitchFactor, pitchDegrees: pitchDegrees, roofing: roofing, bulk: bulk,
    perSqFt: perSqFt, units: units, pavers: pavers, tile: tile, masonry: masonry, BRICKS: BRICKS, blocksPerSqFt: blocksPerSqFt,
    wallArea: wallArea, paint: paint, drywall: drywall, postHoleFt3: postHoleFt3, fence: fence, deck: deck,
    ESTAR: ESTAR, R_PER_IN: R_PER_IN, insulation: insulation };
  if (typeof module !== "undefined" && module.exports) module.exports = Calc; else root.Calc = Calc;
})(this);

/* Tool definitions: input fields (values kept in US units) and how each result is shown.
   Depends on calc.js (window.Calc). */
(function (root) {
  "use strict";
  var C = root.Calc || (typeof require === "function" ? require("./calc.js") : null);

  function f(n, d) {
    if (!isFinite(n)) n = 0;
    return n.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
  }
  function f2(n) { return f(n, 2); }
  function i(n) { return f(n, 0); }
  function money(n) { return "$" + f(n, 2); }
  function plural(n, one, many) { return i(n) + " " + (Math.round(n) === 1 ? one : many); }
  // Volume shown in the chosen system first, the other in brackets.
  function vol(ft3, sys) {
    var y = C.yd3(ft3), m = C.m3(ft3);
    return sys === "metric" ? f2(m) + " m³ (" + f2(y) + " yd³)" : f2(y) + " yd³ (" + f(ft3, 1) + " cu ft · " + f2(m) + " m³)";
  }
  function area(ft2, sys) {
    var m2 = ft2 * C.U.M2_PER_FT2;
    return sys === "metric" ? f(m2, 2) + " m² (" + f(ft2, 1) + " sq ft)" : f(ft2, 1) + " sq ft (" + f(m2, 2) + " m²)";
  }
  function weight(tons, sys) {
    var t = tons * C.U.KG_PER_TON / 1000;
    return sys === "metric" ? f2(t) + " metric tons (" + f2(tons) + " US tons)" : f2(tons) + " US tons (" + i(tons * 2000) + " lb · " + f2(t) + " t)";
  }
  function trim(x) { var t = f(x, x % 1 ? 4 : 0); return t.indexOf(".") < 0 ? t : t.replace(/0+$/, "").replace(/\.$/, ""); }
  function inch(x) { return trim(x) + " in"; }
  function ft(x) { return trim(x) + " ft"; }
  function len(x, sys) { return sys === "metric" ? f(x * C.U.M_PER_FT, 2) + " m" : ft(x); }
  function lenIn(x, sys) { return sys === "metric" ? f(x * C.U.CM_PER_IN, 1) + " cm" : inch(x); }

  var dims = function (v) { return v.how === "dims"; };
  var byArea = function (v) { return v.how === "area"; };
  function areaFields(l, w) {
    return [
      { id: "how", label: "Measure by", kind: "sel", def: "dims", opts: [["dims", "Length × width"], ["area", "Total area"]] },
      { id: "len", label: "Length", kind: "ft", def: l, show: dims },
      { id: "wid", label: "Width", kind: "ft", def: w, show: dims },
      { id: "area", label: "Area", kind: "sqft", def: l * w, show: byArea }
    ];
  }
  function areaOf(v) { return v.how === "area" ? v.area : v.len * v.wid; }
  function areaStep(v) {
    return v.how === "area" ? "Area = " + f(v.area, 2) + " sq ft" : "Area = " + ft(v.len) + " × " + ft(v.wid) + " = " + f(v.len * v.wid, 2) + " sq ft";
  }
  function cost(rows, qty, price, what) {
    if (price > 0) rows.push(["Cost at your price", money(qty * price) + " (" + what + ")"]);
  }
  // "What to buy" lines: key (stable id, used for an optional shop link in ui.js), quantity, product, optional note.
  function buy(key, qty, what, note) { return { key: key, qty: qty, what: what, note: note || "" }; }
  function ceilDiv(a, b) { return b > 0 ? Math.ceil(a / b - 1e-9) : 0; }
  var waste = function (def, label) { return { id: "waste", label: label || "Extra for waste", kind: "pct", def: def, min: 0, max: 50 }; };

  var BAGSEL = [["80", "80 lb (0.60 cu ft)"], ["60", "60 lb (0.45 cu ft)"], ["50", "50 lb (0.375 cu ft)"], ["40", "40 lb (0.30 cu ft)"]];
  var YIELD = { 80: 0.60, 60: 0.45, 50: 0.375, 40: 0.30 };

  var T = {};

  T.concrete = {
    fields: [
      { id: "shape", label: "What are you pouring?", kind: "sel", def: "slab", opts: [["slab", "Slab, patio or sidewalk"], ["footing", "Wall footing"], ["column", "Round column or post hole (tube form)"], ["stairs", "Steps"]] },
      { id: "len", label: "Length", kind: "ft", def: 10, show: function (v) { return v.shape === "slab"; } },
      { id: "wid", label: "Width", kind: "ft", def: 10, show: function (v) { return v.shape === "slab"; } },
      { id: "thick", label: "Thickness", kind: "in", def: 4, show: function (v) { return v.shape === "slab"; } },
      { id: "flen", label: "Footing length", kind: "ft", def: 40, show: function (v) { return v.shape === "footing"; } },
      { id: "fwid", label: "Footing width", kind: "in", def: 12, show: function (v) { return v.shape === "footing"; } },
      { id: "fdep", label: "Footing depth", kind: "in", def: 8, show: function (v) { return v.shape === "footing"; } },
      { id: "cdia", label: "Diameter", kind: "in", def: 12, show: function (v) { return v.shape === "column"; } },
      { id: "cht", label: "Height or depth", kind: "ft", def: 4, show: function (v) { return v.shape === "column"; } },
      { id: "cnum", label: "How many", kind: "n", def: 4, show: function (v) { return v.shape === "column"; } },
      { id: "swid", label: "Step width", kind: "ft", def: 4, show: function (v) { return v.shape === "stairs"; } },
      { id: "srun", label: "Run (tread depth)", kind: "in", def: 11, show: function (v) { return v.shape === "stairs"; } },
      { id: "srise", label: "Rise (step height)", kind: "in", def: 7, show: function (v) { return v.shape === "stairs"; } },
      { id: "steps", label: "Number of steps", kind: "n", def: 3, show: function (v) { return v.shape === "stairs"; } },
      waste(10),
      { id: "pbag", label: "Price per 80 lb bag (optional)", kind: "usd", def: 0 },
      { id: "pyd", label: "Ready-mix price (optional)", kind: "usdyd3", def: 0 }
    ],
    compute: function (v, sys) {
      var ft3, s = [];
      if (v.shape === "slab") { ft3 = C.slabFt3(v.len, v.wid, v.thick); s.push("Volume = " + ft(v.len) + " × " + ft(v.wid) + " × (" + inch(v.thick) + " ÷ 12) = " + f(ft3, 3) + " cu ft"); }
      else if (v.shape === "footing") { ft3 = C.footingFt3(v.flen, v.fwid, v.fdep); s.push("Volume = " + ft(v.flen) + " × (" + inch(v.fwid) + " ÷ 12) × (" + inch(v.fdep) + " ÷ 12) = " + f(ft3, 3) + " cu ft"); }
      else if (v.shape === "column") { ft3 = C.columnFt3(v.cdia, v.cht, v.cnum); s.push("Volume = π × (" + inch(v.cdia) + " ÷ 24)² × " + ft(v.cht) + " × " + i(v.cnum) + " = " + f(ft3, 3) + " cu ft"); }
      else { ft3 = C.stairsFt3(v.swid, v.srun, v.srise, v.steps); var n = Math.floor(v.steps); s.push("Volume = " + ft(v.swid) + " × (" + inch(v.srun) + " ÷ 12) × (" + inch(v.srise) + " ÷ 12) × (" + n + " × " + (n + 1) + " ÷ 2) = " + f(ft3, 3) + " cu ft"); }
      var c = C.concrete(ft3, v.waste);
      s.push("Cubic yards = " + f(ft3, 3) + " ÷ 27 = " + f(c.yd3, 3) + " yd³");
      s.push("With " + f(v.waste, 0) + "% extra: " + f(ft3, 3) + " × " + f(1 + v.waste / 100, 2) + " = " + f(c.orderFt3, 3) + " cu ft = " + f(c.orderYd3, 3) + " yd³");
      s.push("80 lb bags = " + f(c.orderFt3, 3) + " ÷ 0.60 = " + f(c.orderFt3 / 0.6, 2) + " → " + c.bags80);
      var rows = [
        ["Exact volume", vol(ft3, sys)],
        ["80 lb bags", i(c.bags80)], ["60 lb bags", i(c.bags60)], ["40 lb bags", i(c.bags40)]
      ];
      cost(rows, c.bags80, v.pbag, "80 lb bags");
      if (v.pyd > 0) rows.push(["Ready-mix cost at your price", money(c.orderYd3 * v.pyd) + " (" + f2(c.orderYd3) + " yd³)"]);
      return { main: sys === "metric" ? [f2(c.orderM3), "m³ of concrete", "including " + f(v.waste, 0) + "% extra · " + f2(c.orderYd3) + " yd³"] : [f2(c.orderYd3), "cubic yards of concrete", "including " + f(v.waste, 0) + "% extra · " + f2(c.orderM3) + " m³"], rows: rows, steps: s,
        buy: [buy("concrete-80lb", i(c.bags80), "80 lb bags of concrete mix", "Each yields about 0.60 cu ft. Easiest size for most small pours."),
          buy("concrete-60lb", i(c.bags60), "60 lb bags, if you'd rather lift less", "About 0.45 cu ft each."),
          buy("concrete-40lb", i(c.bags40), "40 lb bags", "About 0.30 cu ft each."),
          buy("ready-mix", f2(c.orderYd3) + " yd³", "of ready-mix, delivered by truck", "Bags or truck: compare the price of both with your supplier.")] };
    }
  };

  var SHAPES = { rect: ["Length", "Width"], triangle: ["Base", "Height"], circle: ["Diameter"], trapezoid: ["Side A", "Side B", "Height"] };
  T["square-footage"] = {
    fields: [
      { id: "areas", label: "Areas", kind: "areas", def: [{ sign: 1, shape: "rect", a: 12, b: 14, c: 0 }, { sign: 1, shape: "rect", a: 10, b: 8, c: 0 }] },
      { id: "price", label: "Price per sq ft (optional)", kind: "usd", def: 0 }
    ],
    shapes: SHAPES,
    compute: function (v, sys) {
      var tot = 0, s = [];
      v.areas.forEach(function (r, k) {
        var a = C.area(r.shape, r.a, r.b, r.c) * (r.sign < 0 ? -1 : 1);
        tot += a;
        var how = r.shape === "rect" ? ft(r.a) + " × " + ft(r.b) : r.shape === "triangle" ? ft(r.a) + " × " + ft(r.b) + " ÷ 2" :
          r.shape === "circle" ? "π × " + ft(r.a) + "² ÷ 4" : "(" + ft(r.a) + " + " + ft(r.b) + ") ÷ 2 × " + ft(r.c);
        s.push("Area " + (k + 1) + (r.sign < 0 ? " (subtracted)" : "") + ": " + how + " = " + f(Math.abs(a), 2) + " sq ft");
      });
      tot = Math.max(0, tot);
      var u = C.areaUnits(tot);
      s.push("Total = " + f(tot, 2) + " sq ft; square yards = " + f(tot, 2) + " ÷ 9 = " + f(u.yd2, 2));
      var rows = [["Square feet", f(u.ft2, 2)], ["Square yards", f(u.yd2, 2)], ["Square meters", f(u.m2, 2)], ["Acres", f(u.acres, 4)]];
      cost(rows, tot, v.price, f(tot, 1) + " sq ft");
      return { main: sys === "metric" ? [f(u.m2, 2), "square meters", f(u.ft2, 1) + " sq ft"] : [f(u.ft2, 1), "square feet", f(u.m2, 2) + " m² · " + f(u.yd2, 2) + " sq yd"], rows: rows, steps: s,
        buy: [buy("flooring-sqft", f(u.ft2, 0) + " sq ft", "of flooring, sod or pavers (sold by the square foot)", "Add the extra for cuts that the product's instructions recommend."),
          buy("carpet-sqyd", f(u.yd2, 1) + " sq yd", "of carpet (often sold by the square yard)")] };
    }
  };

  var PITCH = []; for (var p = 0; p <= 18; p++) PITCH.push([String(p), p + " in 12" + (p === 0 ? " (flat)" : "")]);
  T.roofing = {
    fields: [
      { id: "how", label: "Measure by", kind: "sel", def: "dims", opts: [["dims", "Footprint length × width"], ["area", "Footprint area"]] },
      { id: "len", label: "Length incl. overhangs", kind: "ft", def: 40, show: dims },
      { id: "wid", label: "Width incl. overhangs", kind: "ft", def: 30, show: dims },
      { id: "area", label: "Footprint area", kind: "sqft", def: 1200, show: byArea },
      { id: "pitch", label: "Roof pitch (rise per 12 in of run)", kind: "sel", def: "6", opts: PITCH },
      waste(10),
      { id: "bps", label: "Bundles per square", kind: "n", def: 3, min: 1 },
      { id: "price", label: "Price per bundle (optional)", kind: "usd", def: 0 }
    ],
    compute: function (v, sys) {
      var fp = areaOf(v), r = C.roofing(fp, +v.pitch, v.waste, v.bps);
      var s = [areaStep(v).replace("Area", "Footprint"),
        "Pitch factor = √(1 + (" + v.pitch + " ÷ 12)²) = " + f(r.factor, 4),
        "Roof area = " + f(fp, 2) + " × " + f(r.factor, 4) + " = " + f(r.roofFt2, 2) + " sq ft",
        "Squares = " + f(r.roofFt2, 2) + " ÷ 100 = " + f(r.squares, 2) + "; with " + f(v.waste, 0) + "% extra = " + f(r.orderSquares, 3),
        "Bundles = " + f(r.orderSquares, 3) + " × " + i(v.bps) + " = " + f(r.orderSquares * v.bps, 2) + " → " + r.bundles];
      var rows = [["Roof surface", area(r.roofFt2, sys)], ["Roofing squares (no waste)", f2(r.squares)], ["Squares to order", f2(r.orderSquares)],
        ["Pitch factor", f(r.factor, 3) + " (" + f(r.degrees, 1) + "°)"]];
      cost(rows, r.bundles, v.price, plural(r.bundles, "bundle", "bundles"));
      return { main: [i(r.bundles), "bundles of shingles", f2(r.orderSquares) + " squares including " + f(v.waste, 0) + "% extra"], rows: rows, steps: s,
        buy: [buy("shingle-bundles", i(r.bundles), "bundles of asphalt shingles", i(v.bps) + " bundles per square (100 sq ft): check the wrapper of the shingle you pick."),
          buy("roof-squares", f2(r.orderSquares), "squares of roofing, if your supplier quotes by the square")] };
    }
  };

  function bulkTool(o) {
    return {
      fields: areaFields(o.l, o.w).concat([
        { id: "depth", label: "Depth", kind: "in", def: o.depth },
        { id: "dens", label: "Material weight", kind: "lbyd3", def: o.dens },
        { id: "bag", label: "Bag size", kind: "cuft", def: o.bag },
        { id: "pyd", label: "Bulk price (optional)", kind: o.priceKind, def: 0 },
        { id: "pbag", label: "Price per bag (optional)", kind: "usd", def: 0 }
      ]),
      compute: function (v, sys) {
        var a = areaOf(v), b = C.bulk(a, v.depth, v.dens, v.bag);
        var s = [areaStep(v), "Volume = " + f(a, 2) + " × (" + inch(v.depth) + " ÷ 12) = " + f(b.ft3, 3) + " cu ft",
          "Cubic yards = " + f(b.ft3, 3) + " ÷ 27 = " + f(b.yd3, 3) + " yd³",
          "Weight = " + f(b.yd3, 3) + " × " + i(v.dens) + " lb ÷ 2,000 = " + f(b.tons, 3) + " US tons",
          "Bags = " + f(b.ft3, 3) + " ÷ " + f(v.bag, 2) + " = " + f(v.bag > 0 ? b.ft3 / v.bag : 0, 2) + " → " + b.bags];
        var rows = [["Volume", vol(b.ft3, sys)], ["Approximate weight", weight(b.tons, sys)],
          [(sys === "metric" ? f(v.bag * C.U.L_PER_FT3, 0) + " L" : f(v.bag, 2) + " cu ft") + " bags", i(b.bags)],
          sys === "metric" ? ["One cubic meter covers", (v.depth > 0 ? f(1 / (v.depth * C.U.CM_PER_IN / 100), 1) : "0") + " m² at this depth"] : ["One cubic yard covers", f(b.coverPerYd3, 0) + " sq ft at this depth"]];
        if (v.pyd > 0) rows.push(o.priceKind === "usdton" ? ["Bulk cost at your price", money(b.tons * v.pyd) + " (" + f2(b.tons) + " tons)"] : ["Bulk cost at your price", money(b.yd3 * v.pyd) + " (" + f2(b.yd3) + " yd³)"]);
        cost(rows, b.bags, v.pbag, plural(b.bags, "bag", "bags"));
        var lines = [o.what === "gravel" ? buy("gravel-bulk", f2(b.tons) + " tons", "of gravel, bulk (quarries often sell by the ton)", "That's about " + f2(b.yd3) + " yd³ at the weight you set.")
          : buy(o.what + "-bulk", f2(b.yd3) + " yd³", "of " + o.what + ", bulk delivery", "Landscape suppliers usually sell by the cubic yard."),
          buy(o.what + "-bag", i(b.bags), "bags of " + f(v.bag, v.bag % 1 ? 2 : 0) + " cu ft", "Garden-center bags; change the bag size above to match the product.")];
        if (o.what === "mulch" && v.bag !== 3) lines.push(buy("mulch-bag-3", i(ceilDiv(b.ft3, 3)), "bags of 3 cu ft, the other common size"));
        if (o.what === "mulch" && v.bag !== 2) lines.push(buy("mulch-bag-2", i(ceilDiv(b.ft3, 2)), "bags of 2 cu ft, the other common size"));
        return { buy: lines, main: sys === "metric" ? [f2(b.m3), "m³ of " + o.what, f2(b.tonnes) + " metric tons · " + f2(b.yd3) + " yd³"] : [f2(b.yd3), "cubic yards of " + o.what, "about " + f2(b.tons) + " tons · " + i(b.bags) + " bags of " + f(v.bag, 2) + " cu ft"], rows: rows, steps: s };
      }
    };
  }
  T.gravel = bulkTool({ l: 20, w: 10, depth: 3, dens: 2565, bag: 0.5, priceKind: "usdton", what: "gravel" });
  T.mulch = bulkTool({ l: 20, w: 10, depth: 3, dens: 500, bag: 2, priceKind: "usdyd3", what: "mulch" });
  T.topsoil = bulkTool({ l: 20, w: 10, depth: 4, dens: 2392, bag: 0.75, priceKind: "usdyd3", what: "topsoil" });

  T.paver = {
    fields: areaFields(12, 12).concat([
      { id: "plen", label: "Paver length", kind: "in", def: 8 },
      { id: "pwid", label: "Paver width", kind: "in", def: 4 },
      { id: "joint", label: "Joint width", kind: "in", def: 0 },
      waste(5),
      { id: "base", label: "Gravel base depth", kind: "in", def: 4 },
      { id: "sand", label: "Bedding sand depth", kind: "in", def: 1 },
      { id: "sdens", label: "Sand weight", kind: "lbyd3", def: 2441 },
      { id: "price", label: "Price per paver (optional)", kind: "usd", def: 0 }
    ]),
    compute: function (v, sys) {
      var a = areaOf(v), r = C.pavers(a, v.plen, v.pwid, v.joint, v.waste, v.base, v.sand, v.sdens);
      var per = C.perSqFt(v.plen, v.pwid, v.joint);
      var s = [areaStep(v), "Pavers per sq ft = 144 ÷ ((" + inch(v.plen) + " + " + inch(v.joint) + ") × (" + inch(v.pwid) + " + " + inch(v.joint) + ")) = " + f(per, 4),
        "Pavers = " + f(a, 2) + " × " + f(per, 4) + " = " + f(r.net, 2) + "; with " + f(v.waste, 0) + "% extra = " + f(r.net * (1 + v.waste / 100), 2) + " → " + r.order,
        "Base = " + f(a, 2) + " × (" + inch(v.base) + " ÷ 12) ÷ 27 = " + f(r.baseYd3, 3) + " yd³",
        "Sand = " + f(a, 2) + " × (" + inch(v.sand) + " ÷ 12) ÷ 27 = " + f(r.sandYd3, 3) + " yd³"];
      var rows = [["Pavers without extra", f(r.net, 1)], ["Gravel base (compacted volume)", vol(r.baseFt3, sys)], ["Bedding sand", vol(r.sandFt3, sys)], ["Sand weight", weight(r.sandTons, sys)]];
      cost(rows, r.order, v.price, plural(r.order, "paver", "pavers"));
      return { main: [i(r.order), "pavers", "including " + f(v.waste, 0) + "% extra for " + area(a, sys)], rows: rows, steps: s,
        buy: [buy("pavers", i(r.order), "pavers of " + trim(v.plen) + " × " + trim(v.pwid) + " in", "Pavers are often sold by the pallet or by the square foot: ask how many come per pallet."),
          buy("paver-base", f2(r.baseYd3) + " yd³", "of gravel base (crushed stone)", "Compacted volume; order a little more, since it settles when compacted."),
          buy("paver-sand", f2(r.sandYd3) + " yd³", "of bedding sand", "About " + f2(r.sandTons) + " tons at the weight you set.")] };
    }
  };

  T.tile = {
    fields: areaFields(12, 10).concat([
      { id: "tlen", label: "Tile length", kind: "in", def: 12 },
      { id: "twid", label: "Tile width", kind: "in", def: 12 },
      { id: "joint", label: "Grout joint", kind: "in", def: 0.125 },
      waste(10, "Extra for cuts and breakage"),
      { id: "box", label: "Tiles per box (optional)", kind: "n", def: 0 },
      { id: "price", label: "Price per sq ft of tile (optional)", kind: "usd", def: 0 }
    ]),
    compute: function (v, sys) {
      var a = areaOf(v), r = C.tile(a, v.tlen, v.twid, v.joint, v.waste, v.box), per = C.perSqFt(v.tlen, v.twid, v.joint);
      var s = [areaStep(v), "Tiles per sq ft = 144 ÷ ((" + inch(v.tlen) + " + " + inch(v.joint) + ") × (" + inch(v.twid) + " + " + inch(v.joint) + ")) = " + f(per, 4),
        "Tiles = " + f(a, 2) + " × " + f(per, 4) + " = " + f(r.net, 2) + "; with " + f(v.waste, 0) + "% extra = " + f(r.net * (1 + v.waste / 100), 2) + " → " + r.order];
      if (r.boxes) s.push("Boxes = " + r.order + " ÷ " + i(v.box) + " = " + f(r.order / v.box, 2) + " → " + r.boxes);
      var tileFt2 = r.order * v.tlen * v.twid / 144;
      var rows = [["Tiles without extra", f(r.net, 1)], ["Tile surface bought", area(tileFt2, sys)]];
      if (r.boxes) rows.push(["Boxes", i(r.boxes)]);
      cost(rows, tileFt2, v.price, f(tileFt2, 1) + " sq ft of tile");
      return { main: [i(r.order), "tiles", "including " + f(v.waste, 0) + "% extra for " + area(a, sys)], rows: rows, steps: s,
        buy: [r.boxes ? buy("tile-boxes", i(r.boxes), "boxes of " + i(v.box) + " tiles", i(r.order) + " tiles in all. Buy every box from the same lot so the shade matches.")
          : buy("tile-sqft", f(tileFt2, 1) + " sq ft", "of " + trim(v.tlen) + " × " + trim(v.twid) + " in tile (" + i(r.order) + " tiles)", "Tile is sold by the box: enter the tiles per box above to get the box count."),
          buy("grout", "", "grout and thin-set suited to your tile", "The amount depends on the product: its bag lists the coverage.")] };
    }
  };

  T.paint = {
    fields: [
      { id: "len", label: "Room length", kind: "ft", def: 14 }, { id: "wid", label: "Room width", kind: "ft", def: 12 },
      { id: "ht", label: "Wall height", kind: "ft", def: 8 },
      { id: "doors", label: "Doors", kind: "n", def: 1 }, { id: "darea", label: "Area of one door", kind: "sqft", def: 20 },
      { id: "wins", label: "Windows", kind: "n", def: 2 }, { id: "warea", label: "Area of one window", kind: "sqft", def: 15 },
      { id: "ceil", label: "Paint the ceiling too?", kind: "sel", def: "no", opts: [["no", "No, walls only"], ["yes", "Yes, same paint"]] },
      { id: "coats", label: "Number of coats", kind: "n", def: 2, min: 1 },
      { id: "cov", label: "Coverage per gallon (see the label)", kind: "sqftgal", def: 350 },
      { id: "price", label: "Price per gallon (optional)", kind: "usd", def: 0 }
    ],
    compute: function (v, sys) {
      var walls = C.wallArea(v.len, v.wid, v.ht), open = Math.floor(v.doors) * v.darea + Math.floor(v.wins) * v.warea;
      var ceil = v.ceil === "yes" ? v.len * v.wid : 0, net = Math.max(0, walls - open + ceil);
      var coats = Math.max(1, Math.floor(v.coats)), r = C.paint(net, coats, v.cov);
      var s = ["Walls = 2 × (" + ft(v.len) + " + " + ft(v.wid) + ") × " + ft(v.ht) + " = " + f(walls, 2) + " sq ft",
        "Openings = " + i(v.doors) + " × " + f(v.darea, 1) + " + " + i(v.wins) + " × " + f(v.warea, 1) + " = " + f(open, 2) + " sq ft"];
      if (ceil) s.push("Ceiling = " + ft(v.len) + " × " + ft(v.wid) + " = " + f(ceil, 2) + " sq ft");
      s.push("Paintable area = " + f(net, 2) + " sq ft", "Gallons = " + f(net, 2) + " × " + coats + " coats ÷ " + f(v.cov, 0) + " = " + f(r.gallons, 3));
      var rows = [["Paintable area", area(net, sys)], ["Exact amount", f2(r.gallons) + " gal (" + f(r.liters, 1) + " L)"],
        ["Or buy", (r.mixGal ? plural(r.mixGal, "gallon", "gallons") : "") + (r.mixGal && r.mixQt ? " + " : "") + (r.mixQt ? plural(r.mixQt, "quart", "quarts") : "")]];
      cost(rows, r.roundUp, v.price, plural(r.roundUp, "gallon", "gallons"));
      var five = Math.floor(r.roundUp / 5), rest = r.roundUp - five * 5;
      var lines = [buy("paint-gallon", i(r.roundUp), r.roundUp === 1 ? "gallon of paint" : "gallons of paint", "Coverage is on the can; mix the cans together for an even color.")];
      if (r.mixQt && r.mixGal + r.mixQt / 4 < r.roundUp) lines.push(buy("paint-quart", (r.mixGal ? plural(r.mixGal, "gallon", "gallons") + " + " : "") + plural(r.mixQt, "quart", "quarts"), "instead, if you want less left over"));
      if (five) lines.push(buy("paint-5gal", five + " × 5 gal" + (rest ? " + " + plural(rest, "gallon", "gallons") : ""), "for a larger job: 5-gallon buckets", "Same paint, fewer cans to open."));
      return { buy: lines, main: [i(r.roundUp), r.roundUp === 1 ? "gallon of paint" : "gallons of paint", f2(r.gallons) + " gal exactly for " + coats + (coats === 1 ? " coat" : " coats")], rows: rows, steps: s };
    }
  };

  T.drywall = {
    fields: [
      { id: "len", label: "Room length", kind: "ft", def: 14 }, { id: "wid", label: "Room width", kind: "ft", def: 12 },
      { id: "ht", label: "Wall height", kind: "ft", def: 8 },
      { id: "ceil", label: "Include the ceiling?", kind: "sel", def: "yes", opts: [["yes", "Yes"], ["no", "No, walls only"]] },
      { id: "open", label: "Doors and windows (total area)", kind: "sqft", def: 35 },
      { id: "sheet", label: "Sheet size", kind: "sel", def: "4x8", opts: [["4x8", "4 × 8 ft (32 sq ft)"], ["4x10", "4 × 10 ft (40 sq ft)"], ["4x12", "4 × 12 ft (48 sq ft)"]] },
      waste(10),
      { id: "price", label: "Price per sheet (optional)", kind: "usd", def: 0 }
    ],
    compute: function (v, sys) {
      var walls = C.wallArea(v.len, v.wid, v.ht), ceil = v.ceil === "yes" ? v.len * v.wid : 0, net = Math.max(0, walls + ceil - v.open);
      var d = v.sheet.split("x"), r = C.drywall(net, +d[0], +d[1], v.waste);
      var s = ["Walls = 2 × (" + ft(v.len) + " + " + ft(v.wid) + ") × " + ft(v.ht) + " = " + f(walls, 2) + " sq ft"];
      if (ceil) s.push("Ceiling = " + ft(v.len) + " × " + ft(v.wid) + " = " + f(ceil, 2) + " sq ft");
      s.push("Net area = " + f(walls + ceil, 2) + " − " + f(v.open, 2) + " = " + f(net, 2) + " sq ft",
        "Sheets = " + f(net, 2) + " × " + f(1 + v.waste / 100, 2) + " ÷ " + r.sheetFt2 + " = " + f(net * (1 + v.waste / 100) / r.sheetFt2, 2) + " → " + r.sheets);
      var rows = [["Surface to cover", area(net, sys)], ["Sheet size", d[0] + " × " + d[1] + " ft" + (sys === "metric" ? " (" + f(d[0] * 0.3048, 2) + " × " + f(d[1] * 0.3048, 2) + " m)" : "")]];
      cost(rows, r.sheets, v.price, plural(r.sheets, "sheet", "sheets"));
      return { main: [i(r.sheets), "drywall sheets", d[0] + " × " + d[1] + " ft, including " + f(v.waste, 0) + "% extra"], rows: rows, steps: s,
        buy: [buy("drywall-sheets", i(r.sheets), d[0] + " × " + d[1] + " ft drywall sheets", "Longer sheets mean fewer seams to tape, if you can carry them."),
          buy("drywall-finish", "", "joint tape, joint compound and drywall screws", "Amounts depend on the products: check their labels for coverage.")] };
    }
  };

  T.fence = {
    fields: [
      { id: "len", label: "Fence length", kind: "ft", def: 100 },
      { id: "spacing", label: "Post spacing (on center)", kind: "ft", def: 8 },
      { id: "extra", label: "Extra posts (corners, gates)", kind: "n", def: 0 },
      { id: "ht", label: "Height above ground", kind: "ft", def: 6 },
      { id: "post", label: "Post size", kind: "sel", def: "3.5", opts: [["3.5", "4×4 (3½ in actual)"], ["5.5", "6×6 (5½ in actual)"]] },
      { id: "picket", label: "Picket width", kind: "in", def: 5.5 },
      { id: "gap", label: "Gap between pickets", kind: "in", def: 0 },
      { id: "rails", label: "Rails per section", kind: "n", def: 2 },
      { id: "bag", label: "Concrete bag", kind: "sel", def: "80", opts: BAGSEL },
      waste(10, "Extra concrete")
    ],
    compute: function (v, sys) {
      var r = C.fence(v.len, v.spacing, v.extra, v.picket, v.gap, v.rails), pw = +v.post;
      var embed = v.ht * 12 / 3, hole = embed + 6, per = C.postHoleFt3(pw, embed), tot = per * r.posts;
      var bagsN = C.bags(tot, YIELD[v.bag], v.waste);
      var s = ["Sections = " + ft(v.len) + " ÷ " + ft(v.spacing) + " = " + f(v.spacing > 0 ? v.len / v.spacing : 0, 2) + " → " + r.sections,
        "Posts = " + r.sections + " + 1 + " + i(v.extra) + " = " + r.posts,
        "Pickets = " + ft(v.len) + " × 12 ÷ (" + inch(v.picket) + " + " + inch(v.gap) + ") → " + r.pickets,
        "Hole: " + inch(pw * 3) + " wide (3 × post), " + f(embed, 1) + " in of post in concrete + 6 in gravel = " + f(hole, 1) + " in deep",
        "Concrete per post = (π × " + f(pw * 1.5, 2) + "² − " + f(pw, 2) + "²) × " + f(embed, 1) + " ÷ 1,728 = " + f(per, 3) + " cu ft",
        "Bags = " + f(tot, 3) + " × " + f(1 + v.waste / 100, 2) + " ÷ " + YIELD[v.bag] + " = " + f(tot * (1 + v.waste / 100) / YIELD[v.bag], 2) + " → " + bagsN];
      var rows = [["Pickets", i(r.pickets)], ["Rails", i(r.rails)], ["Hole size", lenIn(pw * 3, sys) + " wide × " + lenIn(hole, sys) + " deep"],
        ["Concrete", vol(tot, sys)], [v.bag + " lb bags of concrete", i(bagsN)]];
      return { main: [i(r.posts), "fence posts", r.sections + " sections of " + len(v.spacing, sys) + " or less"], rows: rows, steps: s,
        buy: [buy("fence-posts", i(r.posts), (pw === 3.5 ? "4×4" : "6×6") + " posts", "Long enough for " + ft(v.ht) + " above ground plus " + f(embed / 12, 1) + " ft set in concrete."),
          buy("fence-pickets", i(r.pickets), "pickets", trim(v.picket) + " in wide."),
          buy("fence-rails", i(r.rails), "rails", "One per rail line in each section."),
          buy("fence-concrete", i(bagsN), v.bag + " lb bags of concrete mix", "For the post holes.")] };
    }
  };

  T.deck = {
    fields: [
      { id: "len", label: "Deck length (along the boards)", kind: "ft", def: 16 },
      { id: "dep", label: "Deck width (across the boards)", kind: "ft", def: 12 },
      { id: "bw", label: "Board width (actual)", kind: "in", def: 5.5 },
      { id: "gap", label: "Gap between boards", kind: "in", def: 0.1875 },
      { id: "bl", label: "Board length", kind: "sel", def: "16", opts: [["8", "8 ft"], ["10", "10 ft"], ["12", "12 ft"], ["16", "16 ft"], ["20", "20 ft"]] },
      waste(5),
      { id: "price", label: "Price per board (optional)", kind: "usd", def: 0 }
    ],
    compute: function (v, sys) {
      var r = C.deck(v.len, v.dep, v.bw, v.gap, +v.bl, v.waste);
      var s = ["Rows = " + ft(v.dep) + " × 12 ÷ (" + inch(v.bw) + " + " + inch(v.gap) + ") = " + f(v.bw + v.gap > 0 ? v.dep * 12 / (v.bw + v.gap) : 0, 2) + " → " + r.rows,
        "Boards per row = " + ft(v.len) + " ÷ " + v.bl + " ft = " + f(v.len / +v.bl, 2) + " → " + r.perRow,
        "Boards = " + r.rows + " × " + r.perRow + " = " + r.net + "; with " + f(v.waste, 0) + "% extra → " + r.order];
      var rows = [["Rows of boards", i(r.rows)], ["Boards per row", i(r.perRow)], ["Deck surface", area(r.deckFt2, sys)], ["Decking length", sys === "metric" ? f(r.linearFt * 0.3048, 1) + " m" : i(r.linearFt) + " linear ft"]];
      cost(rows, r.order, v.price, plural(r.order, "board", "boards"));
      return { main: [i(r.order), "deck boards", v.bl + " ft long, including " + f(v.waste, 0) + "% extra"], rows: rows, steps: s,
        buy: [buy("deck-boards", i(r.order), v.bl + " ft deck boards", "Wood or composite, " + trim(v.bw) + " in actual width."),
          buy("deck-fasteners", "", "deck screws or hidden fasteners", "The decking maker lists how many per square foot.")] };
    }
  };

  function wallFields(l, h) {
    return [
      { id: "how", label: "Measure by", kind: "sel", def: "dims", opts: [["dims", "Wall length × height"], ["area", "Total wall area"]] },
      { id: "len", label: "Wall length", kind: "ft", def: l, show: dims },
      { id: "wid", label: "Wall height", kind: "ft", def: h, show: dims },
      { id: "area", label: "Wall area", kind: "sqft", def: l * h, show: byArea },
      { id: "open", label: "Openings to subtract", kind: "sqft", def: 0 }
    ];
  }
  T["concrete-block"] = {
    fields: wallFields(40, 4).concat([
      { id: "size", label: "Block face (nominal)", kind: "sel", def: "16x8", opts: [["16x8", "16 × 8 in (standard)"], ["16x4", "16 × 4 in (half-high)"]] },
      waste(5),
      { id: "per", label: "Blocks per bag of mortar", kind: "n", def: 13 },
      { id: "mw", label: "Extra mortar", kind: "pct", def: 15 },
      { id: "price", label: "Price per block (optional)", kind: "usd", def: 0 }
    ]),
    compute: function (v, sys) {
      var a = Math.max(0, areaOf(v) - v.open), d = v.size.split("x"), per = C.blocksPerSqFt(+d[0], +d[1]);
      var r = C.masonry(a, per, v.waste, v.per, v.mw);
      var s = [areaStep(v).replace("Area", "Wall area") + (v.open ? "; minus openings " + f(v.open, 2) + " = " + f(a, 2) + " sq ft" : ""),
        "Blocks per sq ft = 144 ÷ (" + d[0] + " × " + d[1] + ") = " + f(per, 4),
        "Blocks = " + f(a, 2) + " × " + f(per, 4) + " = " + f(r.net, 2) + "; with " + f(v.waste, 0) + "% extra → " + r.order,
        "Mortar bags = " + f(r.net, 2) + " ÷ " + i(v.per) + " × " + f(1 + v.mw / 100, 2) + " = " + f(v.per > 0 ? r.net / v.per * (1 + v.mw / 100) : 0, 2) + " → " + r.mortarBags];
      var rows = [["Blocks without extra", f(r.net, 1)], ["80 lb bags of mortar mix", i(r.mortarBags)], ["Wall area", area(a, sys)]];
      cost(rows, r.order, v.price, plural(r.order, "block", "blocks"));
      return { main: [i(r.order), "concrete blocks", "including " + f(v.waste, 0) + "% extra"], rows: rows, steps: s,
        buy: [buy("cmu-blocks", i(r.order), (v.size === "16x8" ? "standard 8×8×16" : "half-high 4×8×16") + " concrete blocks"),
          buy("mortar-80lb", i(r.mortarBags), "80 lb bags of mortar mix")] };
    }
  };

  var custom = function (v) { return v.brick === "custom"; };
  T.brick = {
    fields: wallFields(20, 8).concat([
      { id: "brick", label: "Brick size", kind: "sel", def: "modular", opts: [["modular", "Modular (6.75 per sq ft)"], ["engineer", "Engineer modular (5.63 per sq ft)"], ["king", "King (4.55 per sq ft)"], ["utility", "Utility (3.00 per sq ft)"], ["custom", "Other size"]] },
      { id: "blen", label: "Brick length (actual)", kind: "in", def: 7.625, show: custom },
      { id: "bht", label: "Brick height (actual)", kind: "in", def: 2.25, show: custom },
      { id: "joint", label: "Mortar joint", kind: "in", def: 0.375, show: custom },
      waste(5),
      { id: "per", label: "Bricks per bag of mortar", kind: "n", def: 37 },
      { id: "mw", label: "Extra mortar", kind: "pct", def: 15 },
      { id: "price", label: "Price per brick (optional)", kind: "usd", def: 0 }
    ]),
    compute: function (v, sys) {
      var a = Math.max(0, areaOf(v) - v.open);
      var per = v.brick === "custom" ? C.perSqFt(v.blen, v.bht, v.joint) : C.BRICKS[v.brick];
      var r = C.masonry(a, per, v.waste, v.per, v.mw);
      var s = [areaStep(v).replace("Area", "Wall area") + (v.open ? "; minus openings " + f(v.open, 2) + " = " + f(a, 2) + " sq ft" : "")];
      if (v.brick === "custom") s.push("Bricks per sq ft = 144 ÷ ((" + inch(v.blen) + " + " + inch(v.joint) + ") × (" + inch(v.bht) + " + " + inch(v.joint) + ")) = " + f(per, 4));
      else s.push("Bricks per sq ft (BIA table) = " + f(per, 2));
      s.push("Bricks = " + f(a, 2) + " × " + f(per, 4) + " = " + f(r.net, 2) + "; with " + f(v.waste, 0) + "% extra → " + r.order,
        "Mortar bags = " + f(r.net, 2) + " ÷ " + i(v.per) + " × " + f(1 + v.mw / 100, 2) + " = " + f(v.per > 0 ? r.net / v.per * (1 + v.mw / 100) : 0, 2) + " → " + r.mortarBags);
      var rows = [["Bricks without extra", f(r.net, 1)], ["80 lb bags of mortar mix", i(r.mortarBags)], ["Wall area", area(a, sys)]];
      cost(rows, r.order, v.price, plural(r.order, "brick", "bricks"));
      return { main: [i(r.order), "bricks", "including " + f(v.waste, 0) + "% extra"], rows: rows, steps: s,
        buy: [buy("bricks", i(r.order), "bricks", "Buy them all at once so the color matches."),
          buy("mortar-80lb", i(r.mortarBags), "80 lb bags of mortar mix")] };
    }
  };

  var MAT = { fiberglassLoose: "blown fiberglass", cellulose: "blown cellulose", rockwoolLoose: "blown rock wool", fiberglassBatt: "fiberglass batts" };
  T.insulation = {
    fields: [
      { id: "zone", label: "Climate zone", kind: "sel", def: "4AB", opts: [["1", "Zone 1"], ["2", "Zone 2"], ["3", "Zone 3"], ["4AB", "Zone 4A or 4B"], ["4C56", "Zone 4C, 5 or 6"], ["78", "Zone 7 or 8"]] },
      { id: "place", label: "Where", kind: "sel", def: "attic0", opts: [["attic0", "Attic with no insulation"], ["attic34", "Attic with 3–4 in already"], ["floor", "Floor over a crawlspace or basement"]] },
      { id: "mat", label: "Insulation you plan to add", kind: "sel", def: "fiberglassLoose", opts: [["fiberglassLoose", "Blown fiberglass (R-2.5 per in)"], ["cellulose", "Blown cellulose (R-3.7 per in)"], ["rockwoolLoose", "Blown rock wool (R-2.8 per in)"], ["fiberglassBatt", "Fiberglass batts (R-3.2 per in)"]] },
      { id: "len", label: "Length", kind: "ft", def: 40 }, { id: "wid", label: "Width", kind: "ft", def: 30 },
      { id: "cov", label: "Coverage per bag or roll at that R-value (from the label)", kind: "sqft", def: 0 },
      { id: "price", label: "Price per bag or roll (optional)", kind: "usd", def: 0 }
    ],
    compute: function (v, sys) {
      var a = v.len * v.wid, r = C.insulation(v.zone, v.place, v.mat, a, v.cov);
      var s = ["ENERGY STAR level to add for this zone and location: R-" + r.r,
        "Depth ≈ R-" + r.r + " ÷ " + C.R_PER_IN[v.mat] + " per inch = " + f(r.depthIn, 1) + " in",
        "Area = " + ft(v.len) + " × " + ft(v.wid) + " = " + f(a, 2) + " sq ft"];
      if (r.bags) s.push("Bags = " + f(a, 2) + " ÷ " + f(v.cov, 1) + " = " + f(a / v.cov, 2) + " → " + r.bags);
      var rows = [["Approximate depth of " + MAT[v.mat], lenIn(r.depthIn, sys)], ["Area", area(a, sys)],
        ["Bags or rolls", r.bags ? i(r.bags) : "Enter the coverage from the product label"]];
      if (r.bags) cost(rows, r.bags, v.price, plural(r.bags, "bag", "bags"));
      return { main: ["R-" + r.r, "recommended to add", "about " + lenIn(r.depthIn, sys) + " of " + MAT[v.mat]], rows: rows, steps: s,
        buy: [r.bags ? buy("insulation-bags", i(r.bags), v.mat === "fiberglassBatt" ? "rolls of fiberglass batts" : "bags of " + MAT[v.mat], "Rated for R-" + r.r + " at the coverage you entered.")
          : buy("insulation-bags", "", (v.mat === "fiberglassBatt" ? "rolls of fiberglass batts" : "bags of " + MAT[v.mat]) + " rated for R-" + r.r, "Enter the coverage from the product label above to get the count.")] };
    }
  };

  T["cubic-yard"] = {
    fields: [
      { id: "shape", label: "Shape", kind: "sel", def: "rect", opts: [["rect", "Rectangle or square"], ["circle", "Circle"]] },
      { id: "len", label: "Length", kind: "ft", def: 12, show: function (v) { return v.shape === "rect"; } },
      { id: "wid", label: "Width", kind: "ft", def: 9, show: function (v) { return v.shape === "rect"; } },
      { id: "dia", label: "Diameter", kind: "ft", def: 10, show: function (v) { return v.shape === "circle"; } },
      { id: "depth", label: "Depth", kind: "in", def: 6 },
      { id: "qty", label: "How many of these", kind: "n", def: 1, min: 1 }
    ],
    compute: function (v, sys) {
      var a = v.shape === "rect" ? v.len * v.wid : C.area("circle", v.dia), q = Math.max(1, Math.floor(v.qty));
      var ft3 = a * v.depth / 12 * q;
      var s = [(v.shape === "rect" ? "Area = " + ft(v.len) + " × " + ft(v.wid) : "Area = π × " + ft(v.dia) + "² ÷ 4") + " = " + f(a, 2) + " sq ft",
        "Volume = " + f(a, 2) + " × (" + inch(v.depth) + " ÷ 12)" + (q > 1 ? " × " + q : "") + " = " + f(ft3, 3) + " cu ft",
        "Cubic yards = " + f(ft3, 3) + " ÷ 27 = " + f(C.yd3(ft3), 3)];
      var rows = [["Cubic yards", f(C.yd3(ft3), 3)], ["Cubic feet", f(ft3, 2)], ["Cubic meters", f(C.m3(ft3), 3)]];
      return { main: sys === "metric" ? [f2(C.m3(ft3)), "cubic meters", f2(C.yd3(ft3)) + " yd³"] : [f2(C.yd3(ft3)), "cubic yards", f(ft3, 1) + " cu ft · " + f2(C.m3(ft3)) + " m³"], rows: rows, steps: s,
        buy: [buy("bulk-yd3", f2(C.yd3(ft3)) + " yd³", "of bulk material (soil, mulch, gravel, sand)", "Bulk is sold by the cubic yard, or by the ton for stone."),
          buy("bag-2cuft", i(ceilDiv(ft3, 2)), "bags of 2 cu ft"), buy("bag-3cuft", i(ceilDiv(ft3, 3)), "bags of 3 cu ft"),
          buy("bag-05cuft", i(ceilDiv(ft3, 0.5)), "bags of 0.5 cu ft (typical for bagged stone)")] };
    }
  };

  var Tools = { T: T, fmt: f };
  if (typeof module !== "undefined" && module.exports) module.exports = Tools; else root.Tools = Tools;
})(this);

/* Calculator interface: builds the form for the tool named in <body data-tool>, converts units, shows results. */
(function () {
  "use strict";
  var C = window.Calc, Tools = window.Tools;
  var root = document.getElementById("calc");
  if (!root || !C || !Tools) return;
  var tool = Tools.T[root.getAttribute("data-tool")];
  if (!tool) return;
  var sys = "us";
  try { if (localStorage.getItem("units") === "metric") sys = "metric"; } catch (e) {}
  var v = {};
  tool.fields.forEach(function (fd) { v[fd.id] = fd.kind === "areas" ? JSON.parse(JSON.stringify(fd.def)) : fd.def; });

  var UNIT = { pct: ["%", "%"], n: ["", ""], usd: ["$", "$"], sel: ["", ""] };
  function unitLabel(kind) {
    if (C.KINDS[kind]) return sys === "metric" ? C.KINDS[kind].metric : C.KINDS[kind].us;
    return (UNIT[kind] || ["", ""])[0];
  }
  function show(x) { // value in US units -> text for the input in the current system
    var n = sys === "metric" ? C.toMetric(currentKind, x) : x;
    var k = Math.abs(n) >= 100 ? 100 : 10000, r = Math.round(n * k) / k;
    return String(r);
  }
  var currentKind;
  function display(kind, x) { currentKind = kind; return show(x); }
  function parse(s) { var n = parseFloat(String(s).replace(",", ".")); return isFinite(n) && n >= 0 ? n : 0; }
  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    for (var k in attrs) if (attrs.hasOwnProperty(k)) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }

  var form = document.getElementById("fields"), out = document.getElementById("result"), buyList = document.getElementById("buy");

  /* Shop links for the "What to buy" list: EMPTY ON PURPOSE (no affiliate links for now).
     To add one later, map a line's key (see buy("...") in tools.js) to a URL and a short label, e.g.
       "concrete-80lb": { url: "https://www.example-store.com/...", label: "See prices" },
     The link is rendered with rel="sponsored nofollow noopener"; also add a disclosure sentence next to
     the list in build.py (BUY_DISCLOSURE) and in the legal page before publishing any affiliate link. */
  var SHOP = {};

  function renderBuy(lines) {
    if (!buyList) return;
    buyList.textContent = "";
    (lines || []).forEach(function (b) {
      var li = el("li", { "data-product": b.key });
      li.appendChild(el("span", b.qty ? { "class": "q" } : { "class": "q tick", "aria-hidden": "true" }, b.qty || "✓"));
      var t = el("span", { "class": "t" });
      t.appendChild(el("strong", {}, b.what));
      if (b.note) t.appendChild(el("small", {}, b.note));
      var shop = SHOP[b.key];
      if (shop && shop.url) t.appendChild(el("a", { href: shop.url, rel: "sponsored nofollow noopener", "class": "shop" }, shop.label || "See prices"));
      li.appendChild(t);
      buyList.appendChild(li);
    });
  }
  var toggles = root.querySelectorAll("[data-units]");

  var PRICE = { usd: 1, usdyd3: 1, usdton: 1 };
  function build() {
    var prOpen = !!form.querySelector("details.prices[open]");
    form.textContent = "";
    var prices = null;
    tool.fields.forEach(function (fd) {
      if (fd.kind === "areas") return buildAreas(fd);
      var target = form;
      if (PRICE[fd.kind]) {
        if (!prices) {
          var det = el("details", { "class": "prices" }); det.open = prOpen;
          det.appendChild(el("summary", {}, "Add your prices (optional)"));
          prices = el("div", { "class": "pgrid" }); det.appendChild(prices); form.appendChild(det);
        }
        target = prices;
      }
      var id = "f-" + fd.id, box = el("div", { "class": fd.kind === "sel" ? "f wide" : "f", "data-f": fd.id });
      var lab = el("label", { "for": id }, fd.label);
      box.appendChild(lab);
      var input;
      if (fd.kind === "sel") {
        input = el("select", { id: id });
        fd.opts.forEach(function (o) { var op = el("option", { value: o[0] }, o[1]); if (o[0] === v[fd.id]) op.selected = true; input.appendChild(op); });
        input.addEventListener("change", function () { v[fd.id] = input.value; refresh(); });
        box.appendChild(input);
      } else {
        var wrap = el("div", { "class": "in" });
        input = el("input", { id: id, type: "number", inputmode: "decimal", step: "any", min: "0", value: display(fd.kind, v[fd.id]) });
        if (fd.kind === "usd") wrap.appendChild(el("span", { "class": "pre", "aria-hidden": "true" }, "$"));
        wrap.appendChild(input);
        var u = fd.kind === "usd" ? "" : unitLabel(fd.kind);
        if (u) { var us = el("span", { "class": "u", "aria-hidden": "true" }, u); wrap.appendChild(us); lab.appendChild(el("span", { "class": "sr" }, " (" + u + ")")); }
        input.addEventListener("input", function () {
          var n = parse(input.value);
          v[fd.id] = sys === "metric" ? C.toUS(fd.kind, n) : n;
          refresh();
        });
        box.appendChild(wrap);
      }
      target.appendChild(box);
    });
    refresh();
  }

  function buildAreas(fd) {
    var box = el("div", { "class": "areas", "data-f": fd.id });
    v[fd.id].forEach(function (r, k) {
      var row = el("fieldset", { "class": "arow" });
      row.appendChild(el("legend", {}, "Area " + (k + 1)));
      var sign = el("select", { "aria-label": "Add or subtract area " + (k + 1), "class": "sign" });
      [["1", "Add"], ["-1", "Subtract"]].forEach(function (o) { var op = el("option", { value: o[0] }, o[1]); if (+o[0] === r.sign) op.selected = true; sign.appendChild(op); });
      sign.addEventListener("change", function () { r.sign = +sign.value; refresh(); });
      var shape = el("select", { "aria-label": "Shape of area " + (k + 1) });
      [["rect", "Rectangle"], ["triangle", "Triangle"], ["circle", "Circle"], ["trapezoid", "Trapezoid"]].forEach(function (o) { var op = el("option", { value: o[0] }, o[1]); if (o[0] === r.shape) op.selected = true; shape.appendChild(op); });
      shape.addEventListener("change", function () { r.shape = shape.value; build(); });
      var top = el("div", { "class": "atop" }); top.appendChild(sign); top.appendChild(shape);
      var del = null;
      if (v[fd.id].length > 1) {
        del = el("button", { type: "button", "class": "del", "aria-label": "Remove area " + (k + 1) }, "Remove");
        del.addEventListener("click", function () { v[fd.id].splice(k, 1); build(); });
      }
      row.appendChild(top);
      var dimsBox = el("div", { "class": "adims" });
      tool.shapes[r.shape].forEach(function (name, j) {
        var key = "abc"[j], id = "a" + k + key;
        var f = el("div", { "class": "f" });
        var lab = el("label", { "for": id }, name);
        lab.appendChild(el("span", { "class": "sr" }, " (" + unitLabel("ft") + ")"));
        f.appendChild(lab);
        var wrap = el("div", { "class": "in" });
        var input = el("input", { id: id, type: "number", inputmode: "decimal", step: "any", min: "0", value: display("ft", r[key]) });
        input.addEventListener("input", function () { var n = parse(input.value); r[key] = sys === "metric" ? C.toUS("ft", n) : n; refresh(); });
        wrap.appendChild(input); wrap.appendChild(el("span", { "class": "u", "aria-hidden": "true" }, unitLabel("ft")));
        f.appendChild(wrap); dimsBox.appendChild(f);
      });
      row.appendChild(dimsBox);
      if (del) { var bot = el("div", { "class": "abot" }); bot.appendChild(del); row.appendChild(bot); }
      box.appendChild(row);
    });
    if (v[fd.id].length < 12) {
      var add = el("button", { type: "button", "class": "add" }, "+ Add another area");
      add.addEventListener("click", function () { v[fd.id].push({ sign: 1, shape: "rect", a: 10, b: 10, c: 0 }); build(); var ins = form.querySelectorAll(".arow"); var last = ins[ins.length - 1]; if (last) last.querySelector("input").focus(); });
      box.appendChild(add);
    }
    form.appendChild(box);
  }

  function refresh() {
    tool.fields.forEach(function (fd) {
      if (!fd.show) return;
      var box = form.querySelector('[data-f="' + fd.id + '"]');
      if (box) box.hidden = !fd.show(v);
    });
    var r;
    try { r = tool.compute(v, sys); } catch (e) { r = null; }
    var wasOpen = !!out.querySelector("details.steps[open]");
    out.textContent = "";
    if (!r) { out.appendChild(el("p", { "class": "vide" }, "Check the numbers you entered.")); renderBuy([]); return; }
    renderBuy(r.buy);
    var big = el("p", { "class": "big" });
    big.appendChild(el("span", { "class": "num", "data-main": "" }, r.main[0]));
    big.appendChild(el("span", { "class": "what" }, " " + r.main[1]));
    out.appendChild(big);
    if (r.main[2]) out.appendChild(el("p", { "class": "sub" }, r.main[2]));
    var dl = el("dl", { "class": "rows" });
    r.rows.forEach(function (row) { var d = el("div"); d.appendChild(el("dt", {}, row[0])); d.appendChild(el("dd", {}, row[1])); dl.appendChild(d); });
    out.appendChild(dl);
    var det = el("details", { "class": "steps" });
    det.open = wasOpen;
    det.appendChild(el("summary", {}, "Show the math (in US units)"));
    var ol = el("ol");
    r.steps.forEach(function (s) { ol.appendChild(el("li", {}, s)); });
    det.appendChild(ol);
    out.appendChild(det);
  }

  function setSys(s) {
    sys = s;
    try { localStorage.setItem("units", s); } catch (e) {}
    for (var k = 0; k < toggles.length; k++) toggles[k].setAttribute("aria-pressed", toggles[k].getAttribute("data-units") === s ? "true" : "false");
    build();
  }
  for (var k = 0; k < toggles.length; k++) toggles[k].addEventListener("click", function () { setSys(this.getAttribute("data-units")); });
  setSys(sys);
})();
