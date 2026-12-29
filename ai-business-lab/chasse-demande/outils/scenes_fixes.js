#!/usr/bin/env node
/* Contrôle « l'écran a l'air bloqué » (30/12/2026, retour de vrais visiteurs relayé par l'utilisateur : des amis ont cru
   à une panne quand une image restait fixe sous leur pouce).
   Usage : node outils/scenes_fixes.js <dossier du site> [page.html …]        (téléphone 390 x 844, animations normales puis réduites ; DETAIL=1 affiche les mesures)
   Pour chaque scène qui reste fixe pendant plus d'un demi-écran de défilement :
   - une consigne courte et visible (« Continuez avec le pouce », moteur/suite.js) dès le premier demi-écran ;
   - jamais trois mouvements du pouce de suite (0,6 écran) sans que l'image change.
   Appelé par outils/controle_site.js (sites et maquettes) et par outils/test_pages.py (dig16.fr). */
const L = 390, H = 844, PAS = Math.round(H / 5), SEUIL = 0.6, SUITE_MAX = 3;

/* Dans la page : les plages de défilement où un grand élément reste collé à l'écran. */
function plages() {
  const h = innerHeight, r = [];
  for (const e of document.querySelectorAll('body *')) {
    const c = getComputedStyle(e);
    if (c.position !== 'sticky' || c.display === 'none' || e.offsetHeight < h * 0.6 || e.offsetWidth < innerWidth * 0.6) continue;
    const p = e.parentElement.getBoundingClientRect(), course = p.height - e.offsetHeight;
    if (course > h * 0.5) r.push([p.top + scrollY - (parseFloat(c.top) || 0), course]);
  }
  for (const e of document.querySelectorAll('.pin-spacer')) {
    const b = e.getBoundingClientRect(), course = b.height - (e.firstElementChild ? e.firstElementChild.offsetHeight : h);
    if (course > h * 0.5) r.push([b.top + scrollY, course]);
  }
  return r.map(([a, c]) => [Math.max(0, Math.round(a)), Math.round(c)]).filter((x, i, t) => t.findIndex(y => Math.abs(y[0] - x[0]) < 40) === i);
}

/* Dans la page : une consigne courte, lisible, qui parle bien de faire défiler. */
function consigne() {
  return [...document.querySelectorAll('body *')].some(e => {
    const t = (e.textContent || '').trim();
    if (t.length > 90 || !/(faire|faites) défiler|avec le pouce|keep (scrolling|going)|scroll (down|with)/i.test(t)) return false;
    const b = e.getBoundingClientRect(); if (b.width < 60 || b.height < 12 || b.top < 0 || b.bottom > innerHeight || b.left < 0 || b.right > innerWidth) return false;
    for (let x = e; x && x !== document.body; x = x.parentElement) { const c = getComputedStyle(x); if (c.visibility === 'hidden' || +c.opacity < 0.7) return false; }
    return true;
  });
}

/* Part des points de l'image qui changent entre deux captures, en %. */
function ecart([a, b]) {
  const lire = s => fetch('data:image/jpeg;base64,' + s).then(r => r.blob()).then(createImageBitmap).then(i => {
    const c = new OffscreenCanvas(130, 281).getContext('2d', { willReadFrequently: true }); c.drawImage(i, 0, 0, 130, 281); return c.getImageData(0, 0, 130, 281).data; });
  return Promise.all([lire(a), lire(b)]).then(([x, y]) => { let n = 0; for (let i = 0; i < x.length; i += 4) if (Math.abs((x[i] + x[i + 1] + x[i + 2]) - (y[i] + y[i + 1] + y[i + 2])) > 42) n++; return n * 400 / x.length; });
}

async function controler(navigateur, adresse, nom) {
  const alertes = [], aide = await navigateur.newPage();
  for (const reduit of [false, true]) {
    const ctx = await navigateur.newContext({ viewport: { width: L, height: H }, isMobile: true, hasTouch: true, reducedMotion: reduit ? 'reduce' : 'no-preference' });
    const pg = await ctx.newPage(); await pg.goto(adresse, { waitUntil: 'load' }); await pg.waitForTimeout(900);
    const aller = async y => { await pg.evaluate(v => scrollTo({ top: v, behavior: 'instant' }), y); await pg.waitForTimeout(140); };
    for (const [debut, course] of await pg.evaluate(plages)) {
      const tag = `${nom} : scène fixe de ${(course / H).toFixed(1)} écran(s)${reduit ? ', animations réduites' : ''}`;
      let dite = false, avant = null, suite = 0, pire = 0; const pas = [];
      for (let y = debut, k = 0; y <= debut + course; y += PAS, k++) {
        await aller(y);
        if (k < 3 && !dite) { await pg.waitForTimeout(350); dite = await pg.evaluate(consigne); }
        const vue = (await pg.screenshot({ type: 'jpeg', quality: 60 })).toString('base64');
        if (avant) { const e = await aide.evaluate(ecart, [avant, vue]); pas.push(e.toFixed(1)); suite = e < SEUIL ? suite + 1 : 0; pire = Math.max(pire, suite); }
        avant = vue;
      }
      if (process.env.DETAIL) console.log(`   ${tag} | consigne ${dite ? 'vue' : 'absente'} | % qui change : ${pas.join(' ')}`);
      if (!dite) alertes.push(`${tag} : aucune consigne « avec le pouce » visible (ajouter data-suite et moteur/suite.js)`);
      if (pire >= SUITE_MAX) alertes.push(`${tag} : ${(pire / 5).toFixed(1)} écran défilé sans que rien ne bouge`);
    }
    await ctx.close();
  }
  await aide.close();
  return alertes;
}
module.exports = { controler };

if (require.main === module) {
  const fs = require('fs'), http = require('http'), path = require('path'), { chromium } = require('playwright');
  const racine = path.resolve(process.argv[2] || ''), site = path.join(__dirname, '..', 'site-dig'), pages = process.argv.length > 3 ? process.argv.slice(3) : ['index.html'];
  if (!process.argv[2] || !fs.existsSync(racine)) { console.error('Usage : node outils/scenes_fixes.js <dossier du site> [page.html …]'); process.exit(2); }
  const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.svg': 'image/svg+xml' };
  const srv = http.createServer((q, r) => {
    const p = path.normalize(decodeURIComponent(q.url.split('?')[0]));
    const f = [path.join(racine, p), path.join(site, p)].map(x => x.endsWith('/') ? x + 'index.html' : x).find(x => (x.startsWith(racine) || x.startsWith(site)) && fs.existsSync(x) && fs.statSync(x).isFile());
    if (!f) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  srv.listen(0, async () => {
    const b = await chromium.launch(); let n = 0;
    await Promise.all(pages.map(async p => {
      const a = await controler(b, `http://127.0.0.1:${srv.address().port}/${p}`, p); n += a.length;
      if (a.length) a.forEach(x => console.log('ALERTE ' + x)); else console.log('OK     scènes fixes ' + p);
    }));
    await b.close(); srv.close(); process.exit(n ? 1 : 0);
  });
}
