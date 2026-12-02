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
