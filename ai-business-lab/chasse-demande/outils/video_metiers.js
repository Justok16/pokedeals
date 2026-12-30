#!/usr/bin/env node
/* Vidéo verticale 1080 × 1920 de la maison de /metiers/ qui se construit (30/12/2026), pour les réseaux.
   Usage : node outils/video_metiers.js <sortie.mp4>      (muette ; environ 1 minute de fabrication, 4 navigateurs) */
const fs = require('fs'), os = require('os'), path = require('path'), http = require('http'), { execFileSync } = require('child_process'), { chromium } = require('playwright');
const SITE = path.join(__dirname, '..', 'site-dig'), sortie = path.resolve(process.argv[2] || 'maison.mp4'), IPS = 30, ETAPES = 9, DUREE = 2.5, FIN = 2.2;
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { let f = path.join(SITE, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, { 'content-type': TYPES[path.extname(f)] || 'text/plain' }); r.end(e ? '' : d); }); });
/* chaque métier : le geste se fait sur 80 % du temps, puis on regarde */
const total = Math.round((ETAPES * DUREE + FIN) * IPS), avance = t => { const e = Math.min(ETAPES, t / DUREE), k = Math.floor(e), f = e - k; return Math.min(ETAPES, k + Math.min(1, f / .86) * .999); };
(async () => {
  await new Promise(o => srv.listen(0, '127.0.0.1', o)); const d = fs.mkdtempSync(path.join(os.tmpdir(), 'maison-'));
  const partie = async n => {
    const b = await chromium.launch(), g = await (await b.newContext({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true })).newPage();
    await g.goto(`http://127.0.0.1:${srv.address().port}/metiers/`, { waitUntil: 'load' });
    await g.addStyleTag({ content: '.suite,.haut,.choix,.voir{display:none!important}.js .pas,.js .pas~.pas{top:96px;transition:none!important}.pas h1,.pas h2{font-size:4.9rem!important}.pas p{font-size:1.55rem!important;line-height:1.4!important;max-width:19em!important}.maison{height:46%!important;bottom:170px!important}#camera .ciel>path:last-of-type{display:none}.maison-svg{width:100%!important}' });
    await g.evaluate(() => { document.querySelector('.pas p').textContent = 'Le plan est prêt. Le chantier commence.'; const f = [...document.querySelectorAll('.pas')].pop(); f.querySelector('h2').textContent = 'Et votre métier ?'; f.querySelector('p').textContent = 'Essayez-le avec le pouce sur dig16.fr/metiers'; });
    await g.waitForTimeout(400);
    for (let i = n; i < total; i += 4) { await g.evaluate(p => { const s = document.querySelector('.scene'); scrollTo({ top: (s.offsetHeight - innerHeight) * p, behavior: 'instant' }); return new Promise(o => requestAnimationFrame(() => requestAnimationFrame(o))); }, avance(i / IPS) / ETAPES);
      await g.screenshot({ path: path.join(d, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 93 }); }
    await b.close(); };
  await Promise.all([0, 1, 2, 3].map(partie)); srv.close();
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(IPS), '-i', path.join(d, '%05d.jpg'), '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sortie]);
  fs.rmSync(d, { recursive: true }); console.log(sortie, total, 'images', Math.round(fs.statSync(sortie).size / 1024), 'Ko');
})();
