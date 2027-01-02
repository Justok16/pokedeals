#!/usr/bin/env node
/* Contrôle « parfait et irréprochable » d'un site AVANT de le montrer (consigne de l'utilisateur du 06/12/2026 :
   « garde ces consignes pour chaque fabrication de site. Parfait et irréprochable »).
   Usage : node outils/controle_site.js <dossier du site>
   Vérifie CHAQUE page .html du dossier à 320, 360, 390, 768 et 1440 px, avec et sans « réduire les animations » :
   - rien ne dépasse de l'écran (largeur du document et chaque élément) ;
   - aucun bloc resté invisible après défilement, aucune image non chargée, aucune erreur JS ni fichier manquant ;
   - chaque champ et bouton de formulaire visible et cliquable, jamais recouvert par une scène fixe (outils/champs_couverts.js, 02/01/2027) ;
   - menu téléphone (bouton .burger ou [aria-controls]) qui s'ouvre et se ferme ;
   - scènes fixes : consigne « Continuez à faire défiler » visible, jamais d'image figée sous le pouce (outils/scenes_fixes.js, 30/12/2026) ;
   - fiche des effets complète (outils/fiche_effets.py verifier) et fiche QUALITE.md remplie (comparaison
     côte à côte avec la démo Prestige, 3 directions, photos et logo du client…).
   Si tout est bon : écrit <dossier>/CONTROLE-SITE.json avec l'empreinte des fichiers. Le crochet
   .claude/hooks/site_controle_avant_publication.py refuse la publication d'un site sans cette preuve à jour. */
const fs = require('fs'), path = require('path'), http = require('http'), crypto = require('crypto');
const { execFileSync } = require('child_process');
const dossier = path.resolve(process.argv[2] || '');
if (!process.argv[2] || !fs.existsSync(dossier)) { console.error('Usage : node outils/controle_site.js <dossier du site>'); process.exit(2); }
const ICI = __dirname;

function empreinte(d) {
  const h = crypto.createHash('sha256');
  const tous = [];
  (function marche(x) { for (const f of fs.readdirSync(x).sort()) { const p = path.join(x, f); const s = fs.statSync(p);
    if (s.isDirectory()) marche(p); else if (!/^(CONTROLE-SITE\.json)$/.test(f) && /\.(html|css|js|webp|avif|jpg|jpeg|png|svg|woff2)$/i.test(f)) tous.push(p); } })(d);
  for (const p of tous) { h.update(path.relative(d, p)); h.update(fs.readFileSync(p)); }
  return h.digest('hex');
}
module.exports = { empreinte };
if (require.main !== module) return;

const alertes = [];
// 1) fiches obligatoires
try { execFileSync('python3', [path.join(ICI, 'fiche_effets.py'), 'verifier', dossier], { stdio: 'pipe' }); }
catch (e) { alertes.push('fiche des effets : ' + (e.stdout || '').toString().trim().split('\n').slice(0, 3).join(' / ')); }
const q = path.join(dossier, 'QUALITE.md');
if (!fs.existsSync(q)) alertes.push('QUALITE.md absent : node outils/controle_site.js crée le modèle, à remplir');
else if (/\|\s*\|\s*$/m.test(fs.readFileSync(q, 'utf8')) || /À REMPLIR/.test(fs.readFileSync(q, 'utf8'))) alertes.push('QUALITE.md : une ligne n\'est pas remplie');
if (!fs.existsSync(q)) fs.writeFileSync(q, `# Fiche qualité du site (à remplir AVANT de montrer)

Règle : même niveau que la démo Prestige (site-dig/demos/prestige), pour toute formule. Chaque ligne : réponse précise.

| Point | Réponse |
|---|---|
| Démo Prestige relue et comparée côte à côte (captures téléphone + ordinateur) : ce qui est au niveau, ce qui a été relevé | À REMPLIR |
| 2 sites primés du même métier ou du même ton regardés : lesquels, ce qui a été repris (sans copier) | À REMPLIR |
| Directions proposées (3) ou raison d'une seule | À REMPLIR |
| Logo et photos du client utilisés (sinon : pourquoi, et zones marquées « à compléter ») | À REMPLIR |
| Signature propre au métier (un seul effet fort) | À REMPLIR |
| Menu téléphone, barre d'appel, formulaire testés au doigt | À REMPLIR |
| Textes : rien d'inventé (prix, avis, labels, chiffres), vouvoiement, français simple | À REMPLIR |
| Mentions légales et confidentialité présentes, crédits photos | À REMPLIR |
| Aspect « fait par l'IA » évité (fond crème, titre à empattements avec un mot en italique, accent orange-brun, petites étiquettes en majuscules, cartes toutes identiques) : ce qui rend ce site propre au client | À REMPLIR |
| Relecture finale « est-ce le mieux que je puisse faire, et est-ce fini ? » | À REMPLIR |
`);

// 2) rendu
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'application/javascript', '.webp': 'image/webp', '.avif': 'image/avif', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml', '.woff2': 'font/woff2' };
const pages = fs.readdirSync(dossier).filter(f => f.endsWith('.html')).sort();
const srv = http.createServer((rq, rs) => { let p = decodeURIComponent(rq.url.split('?')[0]); if (p === '/') p = '/index.html';
  // une démo de dig16.fr emprunte ses polices à la racine du site (/moteur/…) : on les sert aussi (29/12/2026)
  const racine = path.join(ICI, '..', 'site-dig'), commun = /^\/(moteur\/|img\/|mesure\.js$)/.test(p) && dossier.startsWith(path.resolve(racine));
  const f = commun ? path.join(racine, path.normalize(p)) : path.join(dossier, p); if (!(commun || f.startsWith(dossier)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { rs.writeHead(404); return rs.end(); }
  rs.writeHead(200, { 'content-type': types[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(rs); });
srv.listen(0, async () => {
  const port = srv.address().port; const { chromium } = require('playwright'); const b = await chromium.launch();
  // Trois largeurs à la fois (02/01/2027) : mêmes contrôles, environ trois fois plus vite.
  const file = [false, true].flatMap(reduit => [320, 360, 390, 768, 1440].map(w => [reduit, w]));
  const passer = async (reduit, w) => {
    const ctx = await b.newContext({ viewport: { width: w, height: w < 800 ? 780 : 900 }, reducedMotion: reduit ? 'reduce' : 'no-preference' });
    const pg = await ctx.newPage(); const errs = new Set();
    pg.on('pageerror', e => errs.add('erreur JS ' + e.message)); pg.on('requestfailed', r => errs.add('échec ' + r.url()));
    pg.on('response', r => { if (r.status() >= 400) errs.add(r.status() + ' ' + r.url()); });
    for (const p of pages) {
      const tag = `${p} ${w}px${reduit ? ' animations réduites' : ''}`;
      await pg.goto(`http://127.0.0.1:${port}/${p}`, { waitUntil: 'networkidle' });
      await pg.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 350) { scrollTo({ top: y, behavior: 'instant' }); await new Promise(r => setTimeout(r, 50)); } scrollTo({ top: 0, behavior: 'instant' }); });
      await pg.waitForTimeout(1500);
      const r = await pg.evaluate(() => {
        const W = document.documentElement.clientWidth, out = [];
        for (const el of document.querySelectorAll('body *')) {
          if (el.closest('script,style,.saut,[data-deborde-ok]')) continue;
          const cs = getComputedStyle(el); if (cs.position === 'fixed' && el.hidden) continue;
          // ignorer ce qui est volontairement rogné par un parent (bandeau défilant, image recadrée)
          let a = el.parentElement, rogne = false; while (a && a !== document.body) { const o = getComputedStyle(a).overflowX; if (o === 'hidden' || o === 'clip' || o === 'auto' || o === 'scroll') { rogne = true; break; } a = a.parentElement; }
          if (rogne) continue;
          const b = el.getBoundingClientRect(); if (!b.width || !b.height) continue;
          if (b.right > W + 1 || b.left < -1) out.push(`${el.tagName.toLowerCase()}.${el.className} « ${(el.textContent || '').trim().slice(0, 30)} »`);
        }
        const caches = [...document.querySelectorAll('[data-r],.monte,.reveal')].filter(e => +getComputedStyle(e).opacity < 0.9).length;
        const imgs = [...document.images].filter(i => !i.complete || !i.naturalWidth).map(i => i.getAttribute('src'));
        return { large: document.documentElement.scrollWidth > W, out: out.slice(0, 4), caches, imgs };
      });
      if (r.large) alertes.push(`${tag} : la page est plus large que l'écran`);
      for (const o of r.out) alertes.push(`${tag} : dépasse du bord : ${o}`);
      if (r.caches) alertes.push(`${tag} : ${r.caches} bloc(s) restés invisibles`);
      for (const i of r.imgs) alertes.push(`${tag} : image non chargée ${i}`);
      if (w < 960) {
        const bt = await pg.$('.burger, header button[aria-controls]');
        if (bt && await bt.isVisible()) {
          await bt.click(); await pg.waitForTimeout(250);
          const ouvert = await bt.getAttribute('aria-expanded'); await bt.click(); await pg.waitForTimeout(250);
          const ferme = await bt.getAttribute('aria-expanded');
          if (ouvert !== 'true' || ferme !== 'false') alertes.push(`${tag} : le menu téléphone ne s'ouvre ou ne se ferme pas`);
        } else if (p === pages[0] && w === 360 && !reduit) {
          const liens = await pg.$$eval('header nav a, header a', l => l.filter(a => a.offsetParent).length);
          if (liens < 3) alertes.push(`${tag} : pas de menu visible sur téléphone`);
        }
      }
    }
    for (const e of errs) alertes.push(`${w}px${reduit ? ' réduit' : ''} : ${e}`);
    await ctx.close();
  };
  await Promise.all([0, 1, 2].map(async () => { while (file.length) await passer(...file.shift()); }));
  // Formulaires : rien ne recouvre un champ quand on l'amène à l'écran (défaut trouvé sur couvreurs-charente.com le 02/01/2027).
  for (const p of pages) alertes.push(...await require('./champs_couverts.js').controler(b, `http://127.0.0.1:${port}/${p}`, p));
  // Scènes fixes : consigne visible et image toujours en mouvement (retour de vrais visiteurs, 30/12/2026).
  for (const p of pages) alertes.push(...await require('./scenes_fixes.js').controler(b, `http://127.0.0.1:${port}/${p}`, p));
  // Aspect « fait par l'IA » (vidéo 4suZfOWvqKY, 22/12/2026) : signalé, non bloquant (la charte du client peut l'expliquer).
  for (const p of pages) {
    const pg = await b.newPage({ viewport: { width: 1440, height: 900 } });
    await pg.goto(`http://localhost:${port}/${p}`, { waitUntil: 'load' });
    const traits = await pg.evaluate(() => {
      const cs = getComputedStyle, vu = e => e.getClientRects().length > 0, rvb = c => (c.match(/[\d.]+/g) || []).map(Number), t = [];
      const fond = [document.body, document.documentElement].map(e => rvb(cs(e).backgroundColor)).find(c => c.length === 3) || [255, 255, 255];
      if (fond[0] > 235 && fond[0] - fond[2] >= 8 && fond[0] - fond[2] < 45) t.push('fond crème');
      const h = document.querySelector('h1');
      if (h && !/sans-serif/.test(cs(h).fontFamily) && /serif/.test(cs(h).fontFamily) && [...h.querySelectorAll('*')].some(e => cs(e).fontStyle === 'italic')) t.push('titre à empattements avec un mot en italique');
      const brun = c => c.length === 3 && c[0] > 140 && c[0] < 225 && c[1] > 50 && c[1] < 135 && c[2] < 95 && c[0] - c[1] > 55;
      if ([...document.querySelectorAll('a,button')].some(e => vu(e) && brun(rvb(cs(e).backgroundColor)))) t.push('bouton orange-brun');
      const n = [...document.querySelectorAll('p,span,div,small')].filter(e => vu(e) && !e.children.length && e.textContent.trim().length > 2 && cs(e).textTransform === 'uppercase' && parseFloat(cs(e).letterSpacing) > 0.5 && parseFloat(cs(e).fontSize) <= 14).length;
      if (n >= 3) t.push(n + ' petites étiquettes en majuscules');
      return t;
    });
    if (traits.length >= 2) console.log(`INFO : ${p} : aspect « fait par l'IA » possible (${traits.join(', ')}) : à justifier dans QUALITE.md ou à changer.`);
    await pg.close();
  }
  // Mention France Rénov' (arrêté du 7 juillet 2026, en vigueur le 01/10/2026 ; ajouté le 01/01/2027) : obligatoire sur chaque page d'un
  // vrai client qui propose ces travaux. Une entreprise fictive (démo) ne propose rien : simple information.
  const mention = require('./mention_renov/regles.js');
  for (const p of pages) {
    const code = fs.readFileSync(path.join(dossier, p), 'utf8'), r = mention.lire(code), v = mention.verdict(r);
    if (!['absente', 'partielle', 'averifier'].includes(v)) continue;
    const dit = `${p} : mention France Rénov' ${v} (la page cite ${r.travaux.join(', ') || 'le service public'}) : bannière officielle cliquable vers france-renov.gouv.fr/servicepublic`;
    if (/fictiv|Ville-Exemple|Exempleville|site de d[ée]monstration/i.test(code)) console.log('INFO : ' + dit + ' : à poser si la démo devient un vrai site.'); else alertes.push(dit);
  }
  await b.close(); srv.close();
  const uniques = [...new Set(alertes)];
  const preuve = path.join(dossier, 'CONTROLE-SITE.json');
  if (uniques.length) { if (fs.existsSync(preuve)) fs.unlinkSync(preuve); for (const a of uniques.slice(0, 40)) console.log('ALERTE : ' + a); console.log(`${uniques.length} alerte(s) : le site ne doit pas être montré.`); process.exit(1); }
  fs.writeFileSync(preuve, JSON.stringify({ date: new Date().toISOString(), pages: pages.length, largeurs: [320, 360, 390, 768, 1440], empreinte: empreinte(dossier) }, null, 1));
  console.log(`OK : ${pages.length} page(s), 5 largeurs, avec et sans animations réduites ; preuve écrite (CONTROLE-SITE.json).`);
});
