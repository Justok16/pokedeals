// Makes the 1200x630 share image: node og.js  (writes assets/og.jpg; needs Playwright)
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const tiles = ["Concrete", "Square footage", "Roofing", "Gravel", "Mulch", "Pavers", "Tile", "Paint", "Drywall", "Fence", "Deck", "Brick"];
  await p.setContent(`<html><body style="margin:0;width:1200px;height:630px;overflow:hidden;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#f5f3ee;color:#1f2328;position:relative">
  <div style="position:absolute;inset:0;background-image:linear-gradient(#e7e2d8 1px,transparent 1px),linear-gradient(90deg,#e7e2d8 1px,transparent 1px);background-size:40px 40px;opacity:.8"></div>
  <div style="position:absolute;left:0;top:0;bottom:0;width:18px;background:#c2410c"></div>
  <div style="position:absolute;left:80px;top:64px;display:flex;align-items:center;gap:18px">
    <svg width="72" height="72" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#c2410c"/><path d="M7 22h18M9 22V12l7-5 7 5v10" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/><path d="M13 22v-5h6v5" fill="none" stroke="#fff" stroke-width="2.4"/></svg>
    <span style="font-size:30px;font-weight:800;letter-spacing:.12em;color:#c2410c">FREE CALCULATORS</span></div>
  <div style="position:absolute;left:80px;top:178px;width:1040px;font-size:84px;font-weight:800;line-height:1.02;letter-spacing:-.02em">How much do you<br>need to buy?</div>
  <div style="position:absolute;left:80px;top:392px;width:1060px;display:flex;flex-wrap:wrap;gap:12px">${tiles.map(t => `<span style="font-size:28px;font-weight:700;padding:10px 20px;border-radius:999px;background:#fff;border:2px solid #dedad1">${t}</span>`).join("")}</div>
  <div style="position:absolute;left:80px;bottom:44px;font-size:28px;color:#5a616b">Formulas shown · sources cited · US and metric units</div>
  </body></html>`);
  fs.mkdirSync(path.join(__dirname, "assets"), { recursive: true });
  await p.screenshot({ path: path.join(__dirname, "assets", "og.jpg"), type: "jpeg", quality: 85 });
  await b.close();
})();
