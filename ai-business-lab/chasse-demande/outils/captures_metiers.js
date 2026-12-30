#!/usr/bin/env node
/* Images de https://dig16.fr/metiers/ (30/12/2026) : la scène de chaque exemple vue sur téléphone, et l'aperçu de partage 1200 × 630.
   Usage : node outils/captures_metiers.js            (à relancer après python3 outils/page_metiers.py si un exemple change) */
const fs = require('fs'), path = require('path'), http = require('http'), { execFileSync } = require('child_process'), { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', 'site-dig'), SORTIE = path.join(SITE, 'img', 'metiers');
/* moment de la scène choisi pour que le geste du métier se lise d'un coup d'œil */
const MOMENT = { maconnerie: .93, toiture: .72, menuiserie: .9, electricite: .97, chauffage: .93, platrerie: .66, peinture: .72 };
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { let f = path.join(SITE, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(f)] || 'text/plain' }); r.end(e ? '' : d); }); });
const png = (f, s, l, h, q) => execFileSync('python3', ['-c', 'import sys;from PIL import Image;a=Image.open(sys.argv[1]).convert("RGB").resize((int(sys.argv[3]),int(sys.argv[4])),Image.LANCZOS);a.save(sys.argv[2],quality=int(sys.argv[5]),**({"method":6} if sys.argv[2].endswith("webp") else {"optimize":True,"progressive":True}))', f, s, l, h, q].map(String));
(async () => {
  await new Promise(o => srv.listen(0, '127.0.0.1', o)); const U = `http://127.0.0.1:${srv.address().port}`; fs.mkdirSync(SORTIE, { recursive: true });
  const b = await chromium.launch(), tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'metiers-'));
  await Promise.all(Object.entries(MOMENT).map(async ([m, p]) => {
    const c = await b.newContext({ viewport: { width: 390, height: 760 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true }), g = await c.newPage();
    await g.goto(`${U}/metiers/${m}/`, { waitUntil: 'load' }); await g.addStyleTag({ content: '.suite,.barre,.mention{display:none!important}' }); await g.waitForTimeout(400);
    await g.evaluate(p => { const s = document.querySelector('.scene'), r = s.getBoundingClientRect(); scrollTo({ top: scrollY + r.top + (r.height - innerHeight) * p, behavior: 'instant' }); }, p); await g.waitForTimeout(1300);
    const h = await g.evaluate(() => Math.round(document.querySelector('.tete').getBoundingClientRect().bottom)), f = path.join(tmp, m + '.png');
    await g.screenshot({ path: f, clip: { x: 0, y: h, width: 390, height: 580 } });
    png(f, path.join(SORTIE, m + '-780.webp'), 780, 1160, 80); png(f, path.join(SORTIE, m + '-400.webp'), 400, 595, 80); await c.close(); }));
  const g = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 2 }); await g.goto(`${U}/metiers/`, { waitUntil: 'load' });
  await g.addStyleTag({ content: '.suite,.menu,.choix,.pas p,.pas .voir{display:none!important}.pas{transition:none!important}.pas h1{font-size:5.4rem!important}.maison{left:41%!important;height:97%!important}' });
  await g.evaluate(() => { const s = document.querySelector('.scene'); scrollTo({ top: s.offsetHeight - innerHeight, behavior: 'instant' }); }); await g.waitForTimeout(700);
  await g.evaluate(() => document.querySelectorAll('.pas').forEach((x, i) => x.classList.toggle('on', !i))); await g.waitForTimeout(300);
  await g.screenshot({ path: path.join(tmp, 'a.png') }); png(path.join(tmp, 'a.png'), path.join(SORTIE, 'apercu.jpg'), 1200, 630, 84);
  await b.close(); srv.close(); fs.rmSync(tmp, { recursive: true });
  for (const f of fs.readdirSync(SORTIE).sort()) console.log(f, Math.round(fs.statSync(path.join(SORTIE, f)).size / 1024) + ' Ko');
})();
