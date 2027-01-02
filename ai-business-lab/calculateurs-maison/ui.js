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
