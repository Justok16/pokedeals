// Browser checks of the built site: node check.js [screenshot folder]
// Serves site/ locally (addresses without .html), then for every page, on mobile 390x844 and desktop 1280x900,
// in light and dark mode: no console error, no horizontal overflow, exactly one h1; then checks results on screen.
const { chromium } = require("playwright");
const http = require("http"), fs = require("fs"), path = require("path");
const SITE = path.join(__dirname, "site");
const SHOTS = process.argv[2] || "";
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".jpg": "image/jpeg", ".xml": "application/xml", ".txt": "text/plain" };

function serve() {
  return new Promise(res => {
    const srv = http.createServer((q, r) => {
      let p = decodeURIComponent(q.url.split("?")[0]);
      if (p === "/") p = "/index.html";
      let f = path.join(SITE, p), code = 200;
      if (!f.startsWith(SITE)) { r.statusCode = 400; return r.end(); }
      if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) f += ".html";
      if (!fs.existsSync(f)) { f = path.join(SITE, "404.html"); code = 404; }
      r.statusCode = code;
      r.setHeader("Content-Type", TYPES[path.extname(f)] || "application/octet-stream");
      r.end(fs.readFileSync(f));
    }).listen(0, () => res(srv));
  });
}

(async () => {
  const srv = await serve();
  const base = "http://127.0.0.1:" + srv.address().port;
  const sm = fs.readFileSync(path.join(SITE, "sitemap.xml"), "utf8");
  const pages = sm.match(/<loc>[^<]+<\/loc>/g).map(x => new URL(x.replace(/<\/?loc>/g, "")).pathname).concat(["/legal", "/no-such-page"]);
  const browser = await chromium.launch();
  let fails = 0, passes = 0;
  const fail = m => { fails++; console.log("FAIL", m); };
  const pass = () => passes++;
  if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });

  const configs = [
    { name: "mobile-light", viewport: { width: 390, height: 844 }, colorScheme: "light", isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
    { name: "mobile-dark", viewport: { width: 390, height: 844 }, colorScheme: "dark", isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
    { name: "desktop-light", viewport: { width: 1280, height: 900 }, colorScheme: "light" },
    { name: "desktop-dark", viewport: { width: 1280, height: 900 }, colorScheme: "dark" },
  ];
  for (const cfg of configs) {
    const ctx = await browser.newContext(cfg);
    for (const pg of pages) {
      const p = await ctx.newPage();
      const errs = [];
      p.on("console", m => { if (m.type() === "error" && !/404 \(Not Found\)/.test(m.text())) errs.push(m.text()); });
      p.on("pageerror", e => errs.push(String(e)));
      const resp = await p.goto(base + pg, { waitUntil: "load" });
      const where = cfg.name + " " + pg;
      if (pg === "/no-such-page" ? resp.status() !== 404 : resp.status() !== 200) fail(where + " status " + resp.status()); else pass();
      await p.waitForTimeout(80);
      const info = await p.evaluate(() => ({
        h1: document.querySelectorAll("h1").length,
        over: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        main: (document.querySelector("[data-main]") || {}).textContent || null,
        calc: !!document.getElementById("calc"),
        bg: getComputedStyle(document.body).backgroundColor,
        inner: (() => { const c = document.getElementById("calc"); if (!c) return [];
          const R = c.getBoundingClientRect();
          return [...c.querySelectorAll("*")].filter(e => { const r = e.getBoundingClientRect(); return r.width > 1 && (r.right > R.right + 0.5 || r.left < R.left - 0.5); })
            .slice(0, 3).map(e => e.tagName + "." + e.className); })(),
      }));
      if (info.inner.length) fail(where + " content sticks out of the calculator: " + info.inner.join(", ")); else pass();
      if (info.h1 !== 1) fail(where + " has " + info.h1 + " h1"); else pass();
      if (info.over > 0) fail(where + " overflows by " + info.over + "px"); else pass();
      if (info.calc && !info.main) fail(where + " shows no result"); else pass();
      const dark = cfg.colorScheme === "dark";
      const lum = info.bg.match(/\d+/g).slice(0, 3).reduce((a, b) => a + +b, 0);
      if (dark ? lum > 150 : lum < 600) fail(where + " background " + info.bg + " does not match the color scheme"); else pass();
      // open the menu and the math panel, then check overflow again
      if (info.calc) {
        await p.click(".menu summary");
        await p.click("details.steps summary");
        const over2 = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
        if (over2 > 0) fail(where + " overflows with menu open by " + over2 + "px"); else pass();
        await p.click(".menu summary");
      }
      if (errs.length) fail(where + " console: " + errs.join(" | ")); else pass();
      if (SHOTS) await p.screenshot({ path: path.join(SHOTS, (pg === "/" ? "home" : pg.slice(1)) + "-" + cfg.name + ".png"), fullPage: true });
      await p.close();
    }
    await ctx.close();
  }

  // results on screen
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const p = await ctx.newPage();
  p.on("pageerror", e => fail("pageerror " + e));
  const main = () => p.textContent("[data-main]");
  const rowText = label => p.evaluate(l => { const d = [...document.querySelectorAll("dl.rows div")].find(x => x.querySelector("dt").textContent === l); return d ? d.querySelector("dd").textContent : null; }, label);
  async function expect(what, got, want) { if (got === want) pass(); else fail(what + ": got " + JSON.stringify(got) + " want " + JSON.stringify(want)); }
  async function open(slug) { await p.goto(base + "/" + slug, { waitUntil: "load" }); await p.evaluate(() => { try { localStorage.clear(); } catch (e) {} }); await p.reload({ waitUntil: "load" }); }
  async function set(id, val) { await p.fill("#f-" + id, String(val)); }

  const defaults = { "concrete-calculator": "1.36", "square-footage-calculator": "248.0", "roofing-calculator": "45", "gravel-calculator": "1.85", "mulch-calculator": "1.85",
    "topsoil-calculator": "2.47", "paver-calculator": "681", "tile-calculator": "130", "paint-calculator": "3", "drywall-calculator": "19", "fence-calculator": "14",
    "deck-calculator": "28", "concrete-block-calculator": "189", "brick-calculator": "1,134", "insulation-calculator": "R-60", "cubic-yard-calculator": "2.00" };
  for (const [slug, want] of Object.entries(defaults)) { await open(slug); await expect(slug + " default result", await main(), want); }

  await open("concrete-calculator");
  await expect("concrete 80 lb bags", await rowText("80 lb bags"), "62");
  await set("thick", 6);                                   // 50 ft3 x 1.1 = 55 ft3 = 2.037 yd3; 55/0.6 = 91.7 -> 92
  await expect("concrete 6 in", await main(), "2.04");
  await expect("concrete 6 in bags", await rowText("80 lb bags"), "92");
  await set("thick", 4);
  await p.click('[data-units="metric"]');
  await expect("concrete metric result", await main(), "1.04");
  await expect("length shown in m", await p.inputValue("#f-len"), "3.048");
  await expect("thickness shown in cm", await p.inputValue("#f-thick"), "10.16");
  await set("len", 3); await set("wid", 3); await set("thick", 10);   // 0.9 m3 x 1.1 = 0.99
  await expect("concrete typed in metric", await main(), "0.99");
  await p.click('[data-units="us"]');
  await expect("back to US: length", await p.inputValue("#f-len"), "9.8425");
  await p.reload({ waitUntil: "load" });
  await p.click('[data-units="metric"]'); await p.reload({ waitUntil: "load" });
  await expect("metric choice remembered", await p.getAttribute('[data-units="metric"]', "aria-pressed"), "true");
  await p.click('[data-units="us"]');
  await p.selectOption("#f-shape", "stairs");
  await expect("stairs", await main(), "0.52");

  await open("square-footage-calculator");
  await p.click("button.add");
  await p.selectOption(".arow:nth-of-type(3) select:not(.sign)", "triangle");
  await p.fill("#a2a", "10"); await p.fill("#a2b", "6");   // 248 + 30
  await expect("sq ft with triangle", await main(), "278.0");
  await p.selectOption(".arow:nth-of-type(3) select.sign", "-1");
  await expect("sq ft minus triangle", await main(), "218.0");

  await open("roofing-calculator");
  await p.selectOption("#f-pitch", "4");                    // 1200 x 1.05409 = 1264.9 -> 12.649 x 1.1 x 3 = 41.7 -> 42
  await expect("roofing 4/12", await main(), "42");
  await p.click("details.prices summary");
  await set("price", 40);
  await expect("roofing cost", await rowText("Cost at your price"), "$1,680.00 (42 bundles)");

  await open("paint-calculator");
  await set("coats", 1);                                    // 366 / 350 = 1.046
  await expect("paint 1 coat", await main(), "2");
  await expect("paint 1 coat mix", await rowText("Or buy"), "1 gallon + 1 quart");

  await open("tile-calculator");
  await set("waste", 15);                                   // 117.538 x 1.15 = 135.2 -> 136
  await expect("tile 15%", await main(), "136");
  await set("box", 8);
  await expect("tile boxes", await rowText("Boxes"), "17");

  await open("deck-calculator");
  await p.selectOption("#f-bl", "8");                       // 26 rows x 2 = 52 -> 54.6 -> 55
  await expect("deck 8 ft boards", await main(), "55");

  await open("fence-calculator");
  await set("spacing", 6);                                  // 16.7 -> 17 sections, 18 posts
  await expect("fence 6 ft spacing", await main(), "18");

  await open("insulation-calculator");
  await p.selectOption("#f-zone", "1");
  await expect("insulation zone 1", await main(), "R-30");
  await p.selectOption("#f-place", "floor");
  await expect("insulation zone 1 floor", await main(), "R-13");
  await set("cov", 40);
  await expect("insulation bags", await rowText("Bags or rolls"), "30");

  await open("gravel-calculator");
  await p.selectOption("#f-how", "area");
  await set("area", 324); await set("depth", 1);            // exactly 1 yd3
  await expect("gravel 324 sq ft x 1 in", await main(), "1.00");

  await open("brick-calculator");
  await p.selectOption("#f-brick", "utility");              // 160 x 3 = 480 -> 504
  await expect("utility brick", await main(), "504");

  await open("concrete-block-calculator");
  await set("open", 20);                                    // 140 x 1.125 = 157.5 -> 165.4 -> 166
  await expect("block with opening", await main(), "166");

  await open("cubic-yard-calculator");
  await set("qty", 3);
  await expect("cubic yard x3", await main(), "6.00");

  await browser.close(); srv.close();
  console.log(passes + " browser checks passed, " + fails + " failed");
  process.exit(fails ? 1 : 0);
})().catch(e => { console.log("ERROR", e); process.exit(1); });
