#!/usr/bin/env node
/* Contrôle « champ recouvert » (02/01/2027). Une scène fixe glissait d'un écran sur le formulaire de couvreurs-charente.com :
   l'outil de test remplissait les champs sans rien voir, alors qu'un visiteur n'aurait pas pu les toucher.
   Pour chaque champ, case, bouton d'un formulaire : on l'amène à 30, 50 et 70 % de la hauteur de l'écran et on regarde
   ce qui se trouve vraiment sous le doigt (elementFromPoint). Recouvert à 2 places sur 3 = ALERTE.
   Usage : node outils/champs_couverts.js <dossier du site> [page.html …] ; appelé par outils/controle_site.js. */
async function controler(b, url, nom) {
  const alertes = [];
  for (const [w, h] of [[390, 844], [1440, 900]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: w < 800 }), pg = await ctx.newPage();
    await pg.goto(url, { waitUntil: 'load' }); await pg.waitForTimeout(400);
    const c = await pg.evaluate(async () => {
      const out = [], pause = () => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      document.documentElement.style.scrollBehavior = 'auto';
      for (const e of document.querySelectorAll('form input, form select, form textarea, form button')) {
        const cs = getComputedStyle(e), r0 = e.getBoundingClientRect();
        // champ caché, piège à robots, case habillée (on regarde alors son étiquette)
        if (e.type === 'hidden' || cs.visibility === 'hidden' || cs.display === 'none' || e.closest('[aria-hidden=true],[hidden]') || e.tabIndex < 0) continue;
        const cible = (+cs.opacity < .1 || r0.width < 4 || r0.height < 4) ? e.closest('label') : e;
        if (!cible || !cible.getClientRects().length) continue;
        let n = 0, quoi = '';
        for (const part of [.3, .5, .7]) {
          const r = cible.getBoundingClientRect(); scrollTo(0, r.top + scrollY + Math.min(r.height, 60) / 2 - innerHeight * part); await pause();
          const q = cible.getBoundingClientRect(), x = q.left + Math.min(q.width / 2, 24), y = q.top + Math.min(q.height, 60) / 2;
          if (y < 0 || y > innerHeight || x < 0 || x > innerWidth) continue; // haut ou bas de page : place impossible
          const d = document.elementFromPoint(x, y), l = e.closest('label') || (e.id && document.querySelector('label[for="' + CSS.escape(e.id) + '"]'));
          if (!d || !(cible.contains(d) || d.contains(cible) && !['fixed', 'sticky'].includes(getComputedStyle(d).position) || l && l.contains(d))) { n++; quoi = d ? d.tagName.toLowerCase() + (d.className && d.className.trim ? '.' + d.className.trim().split(/\s+/)[0] : '') : 'rien'; }
        }
        if (n >= 2) out.push((e.name || e.id || e.textContent.trim().slice(0, 30)) + ' sous ' + quoi);
      }
      return out;
    });
    if (c.length) alertes.push(`${nom} ${w}px : ${c.length} champ(s) ou bouton(s) recouvert(s) : ${c.slice(0, 4).join(', ')}`);
    await ctx.close();
  }
  return alertes;
}
module.exports = { controler };
if (require.main === module) (async () => {
  const fs = require('fs'), path = require('path'), http = require('http'), d = path.resolve(process.argv[2] || '.');
  const pages = process.argv.slice(3).length ? process.argv.slice(3) : fs.readdirSync(d).filter(f => f.endsWith('.html'));
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.webp': 'image/webp', '.avif': 'image/avif', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const f = path.join(d, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(d) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'content-type': types[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(r => srv.listen(0, r));
  const b = await require('playwright').chromium.launch(); let n = 0;
  for (const p of pages) for (const a of await controler(b, `http://127.0.0.1:${srv.address().port}/${p}`, p)) { n++; console.log('ALERTE ' + a); }
  console.log(n ? `${n} ALERTE(S)` : `OK     champs visibles et cliquables sur ${pages.length} page(s)`);
  await b.close(); srv.close(); process.exit(n ? 1 : 0);
})();
