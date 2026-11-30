// Audit Playwright de NOVA CORPORATE. Lancer le site (npm run build && npx next start -p 3210), puis : npm run audit
const { chromium } = require('playwright');
const fs = require('fs');
const BASE = 'http://localhost:3210';
const PAGES = ['/', '/services', '/expertises', '/realisations', '/a-propos', '/contact'];
const TAILLES = [
  { nom: 'tel', width: 375, height: 740, mobile: true },
  { nom: 'tablette', width: 820, height: 1100, mobile: true },
  { nom: 'portable', width: 1280, height: 800, mobile: false },
  { nom: 'grand', width: 1920, height: 1080, mobile: false },
];
const out = process.argv[2] || __dirname + '/resultats';
fs.mkdirSync(out, { recursive: true });
const R = { pages: {}, tests: [], console: [] };
const test = (nom, ok, detail = '') => { R.tests.push({ nom, ok: !!ok, detail: String(detail).slice(0, 700) }); };

(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });

  // 1. Toutes les pages, toutes les tailles : statut, débordement, console, captures
  for (const t of TAILLES) {
    const c = await b.newContext({ viewport: { width: t.width, height: t.height }, deviceScaleFactor: 1, hasTouch: t.mobile, isMobile: t.mobile });
    const p = await c.newPage();
    p.on('console', m => { if (m.type() === 'error') R.console.push(`[${t.nom}] ${p.url()} : ${m.text().slice(0, 200)}`); });
    p.on('pageerror', e => R.console.push(`[${t.nom}] ${p.url()} PAGEERROR : ${String(e).slice(0, 200)}`));
    for (const chemin of PAGES) {
      const rep = await p.goto(BASE + chemin, { waitUntil: 'networkidle' }).catch(e => null);
      const statut = rep ? rep.status() : 0;
      await p.waitForTimeout(1200);
      // faire défiler pour déclencher les révélations
      const h = await p.evaluate(() => document.documentElement.scrollHeight);
      for (let y = 0; y < h; y += t.height * 0.8) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(250); }
      await p.waitForTimeout(900);
      const info = await p.evaluate(() => {
        const de = document.documentElement;
        const caches = [...document.querySelectorAll('[data-reveal]')].filter(e => getComputedStyle(e).opacity === '0').length;
        const petites = [...document.querySelectorAll('a,button,input,textarea,select')].filter(e => {
          const r = e.getBoundingClientRect();
          return r.width > 0 && (r.height < 24 || r.width < 24) && !e.closest('.sr-only') && getComputedStyle(e).position !== 'absolute';
        }).map(e => (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30));
        return {
          debordement: de.scrollWidth - de.clientWidth,
          h1: document.querySelectorAll('h1').length,
          titre: document.title,
          desc: document.querySelector('meta[name=description]')?.content || '',
          canonical: document.querySelector('link[rel=canonical]')?.href || '',
          og: !!document.querySelector('meta[property="og:title"]') && !!document.querySelector('meta[property="og:image"]'),
          jsonld: document.querySelectorAll('script[type="application/ld+json"]').length,
          revelationsCachees: caches,
          ciblesPetites: petites,
          hauteur: de.scrollHeight,
          niveaux: [...document.querySelectorAll('h1,h2,h3,h4')].map(e => +e.tagName[1]),
        };
      });
      const nom = (chemin === '/' ? 'accueil' : chemin.slice(1)) + '-' + t.nom;
      await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(300);
      await p.screenshot({ path: `${out}/${nom}.png`, fullPage: true }).catch(() => {});
      R.pages[nom] = { statut, ...info };
      test(`${nom} : page servie (200)`, statut === 200, `statut ${statut}`);
      test(`${nom} : pas de débordement horizontal`, info.debordement <= 0, `${info.debordement}px`);
      test(`${nom} : un seul h1`, info.h1 === 1, `${info.h1} h1`);
      test(`${nom} : aucun bloc resté invisible`, info.revelationsCachees === 0, `${info.revelationsCachees} cachés`);
      let saut = false; for (let i = 1; i < info.niveaux.length; i++) if (info.niveaux[i] - info.niveaux[i - 1] > 1) saut = true;
      test(`${nom} : titres sans saut de niveau`, !saut, info.niveaux.join(''));
    }
    await c.close();
  }

  // 2. SEO par page (une taille)
  const titres = new Set(), descs = new Set();
  for (const chemin of PAGES) {
    const k = (chemin === '/' ? 'accueil' : chemin.slice(1)) + '-portable';
    const i = R.pages[k]; if (!i || i.statut !== 200) continue;
    test(`SEO ${chemin} : titre unique`, i.titre && !titres.has(i.titre), i.titre); titres.add(i.titre);
    test(`SEO ${chemin} : description unique (50-170 car.)`, i.desc.length >= 50 && i.desc.length <= 170 && !descs.has(i.desc), `${i.desc.length} car.`); descs.add(i.desc);
    test(`SEO ${chemin} : lien canonique`, !!i.canonical, i.canonical);
    test(`SEO ${chemin} : balises de partage (Open Graph)`, i.og);
  }
  for (const f of ['/robots.txt', '/sitemap.xml', '/manifest.webmanifest', '/icon.svg', '/opengraph-image']) {
    const r = await fetch(BASE + f).catch(() => null);
    test(`Fichier ${f}`, r && r.status === 200, r ? r.status : 'erreur');
  }
  const r404 = await fetch(BASE + '/page-qui-n-existe-pas');
  const t404 = await r404.text();
  test('Page 404 : statut 404 et page aux couleurs du site', r404.status === 404 && /NOVA/.test(t404) && /accueil/i.test(t404), r404.status);
  const hd = (await fetch(BASE + '/')).headers;
  for (const h of ['content-security-policy', 'x-content-type-options', 'referrer-policy', 'x-frame-options', 'permissions-policy'])
    test(`En-tête de sécurité ${h}`, !!hd.get(h), hd.get(h) || 'absent');

  // 3. Navigation ordinateur
  {
    const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
    const p = await c.newPage();
    await p.goto(BASE + '/', { waitUntil: 'networkidle' });
    for (const [label, chemin] of [['Services', '/services'], ['Expertises', '/expertises'], ['Réalisations', '/realisations'], ['À propos', '/a-propos'], ['Nous écrire', '/contact']]) {
      await p.locator('header nav[aria-label="Navigation principale"]').getByRole('link', { name: label, exact: true }).click();
      await p.waitForURL('**' + chemin, { timeout: 8000 }).catch(() => {});
      await p.waitForTimeout(700);
      const ok = new URL(p.url()).pathname === chemin;
      const h1 = await p.locator('h1').first().textContent().catch(() => '');
      const courant = await p.locator(`header a[aria-current="page"]`).count();
      const haut = await p.evaluate(() => window.scrollY);
      test(`Menu ordinateur → ${label}`, ok && h1 && !/404|introuvable/i.test(h1), `${p.url()} h1="${(h1 || '').trim().slice(0, 40)}"`);
      test(`Menu ordinateur → ${label} : page courante signalée`, courant >= 1, `${courant}`);
      test(`Menu ordinateur → ${label} : arrivée en haut de page`, haut < 5, `scrollY ${haut}`);
    }
    await p.locator('header').getByRole('link', { name: /accueil/ }).click(); await p.waitForURL(BASE + '/').catch(() => {});
    test('Logo → accueil', new URL(p.url()).pathname === '/');
    // boutons du hero
    await p.waitForTimeout(1500);
    await p.getByRole('link', { name: /Parler de votre projet/ }).first().click();
    await p.waitForURL('**/contact', { timeout: 8000 }).catch(() => {});
    test('Bouton « Parler de votre projet » → contact', new URL(p.url()).pathname === '/contact', p.url());
    await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
    await p.getByRole('link', { name: /Découvrir/ }).first().click(); await p.waitForTimeout(2500);
    const y = await p.evaluate(() => window.scrollY);
    test('Lien « Découvrir » fait défiler vers la suite', y > 300, `scrollY ${y}`);
    // tous les liens internes du site répondent
    const liens = new Set();
    for (const chemin of PAGES) {
      const r = await p.goto(BASE + chemin, { waitUntil: 'domcontentloaded' }).catch(() => null);
      if (!r || r.status() !== 200) continue;
      (await p.$$eval('a[href^="/"]', as => as.map(a => a.getAttribute('href').split('#')[0]))).forEach(l => liens.add(l));
    }
    const casses = [];
    for (const l of liens) { const r = await fetch(BASE + l); if (r.status !== 200) casses.push(`${l} (${r.status})`); }
    test(`Liens internes (${liens.size}) tous valides`, casses.length === 0, casses.join(', '));
    // transition entre pages : le rideau couvre l'écran, puis se retire
    await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
    const hautRideau = () => p.evaluate(() => Math.round(document.querySelector('[data-rideau]')?.getBoundingClientRect().top ?? 99999));
    const avant = await hautRideau();
    await p.locator('header nav[aria-label="Navigation principale"]').getByRole('link', { name: 'Expertises', exact: true }).click();
    // plusieurs relevés : on garde la position la plus haute atteinte par le rideau pendant la transition
    let pendant = 99999; for (let i = 0; i < 30; i++) { pendant = Math.min(pendant, Math.abs(await hautRideau())); await p.waitForTimeout(40); }
    await p.waitForURL('**/expertises', { timeout: 8000 }).catch(() => {}); await p.waitForTimeout(1800);
    const apres = await p.evaluate(() => { const r = document.querySelector('[data-rideau]')?.getBoundingClientRect(); return r ? (r.bottom <= 0 || r.top >= window.innerHeight) : false; });
    test('Transition : rideau hors écran au repos', avant >= 800, `haut à ${avant}px`);
    test('Transition : le rideau couvre l\'écran pendant le changement de page', pendant < 200, `haut à ${pendant}px`);
    test('Transition : le rideau s\'est retiré et la page est arrivée', apres && new URL(p.url()).pathname === '/expertises', p.url());
    // ancre : accueil → /services#innovation
    await p.goto(BASE + '/', { waitUntil: 'networkidle' });
    await p.locator('a[href="/services#innovation"]').first().scrollIntoViewIfNeeded(); await p.waitForTimeout(800);
    await p.locator('a[href="/services#innovation"]').first().click();
    await p.waitForURL('**/services#innovation', { timeout: 8000 }).catch(() => {}); await p.waitForTimeout(2000);
    const hautAncre = await p.evaluate(() => document.getElementById('innovation')?.getBoundingClientRect().top ?? -9999);
    test('Lien vers une ancre (/services#innovation) : arrive sur le bon bloc, sous l\'en-tête', hautAncre > 40 && hautAncre < 250, `haut du bloc à ${Math.round(hautAncre)}px`);
    // clavier : lien d'évitement
    await p.goto(BASE + '/', { waitUntil: 'networkidle' });
    await p.keyboard.press('Tab');
    const premier = await p.evaluate(() => document.activeElement?.textContent?.trim());
    test('Clavier : premier Tab = « Aller au contenu »', /Aller au contenu/.test(premier || ''), premier);
    await p.keyboard.press('Enter'); await p.waitForTimeout(300);
    const cible = await p.evaluate(() => document.activeElement?.id);
    test('Clavier : le lien d\'évitement place le focus dans le contenu', cible === 'contenu', `focus sur #${cible}`);
    await c.close();
  }

  // 4. Menu téléphone
  {
    const c = await b.newContext({ viewport: { width: 375, height: 740 }, hasTouch: true, isMobile: true });
    const p = await c.newPage();
    await p.goto(BASE + '/', { waitUntil: 'networkidle' });
    const btn = p.locator('header button[aria-controls="menu-mobile"]');
    await btn.click(); await p.waitForTimeout(700);
    test('Menu téléphone : s\'ouvre', await p.locator('#menu-mobile').isVisible() && (await btn.getAttribute('aria-expanded')) === 'true');
    await p.screenshot({ path: `${out}/menu-tel-ouvert.png` });
    const focusDedans = await p.evaluate(() => { const m = document.getElementById('menu-mobile'); return m.contains(document.activeElement); });
    test('Menu téléphone : le focus entre dans le menu', focusDedans);
    for (let i = 0; i < 12; i++) await p.keyboard.press('Tab');
    const piege = await p.evaluate(() => !!document.activeElement.closest('header'));
    test('Menu téléphone : le focus reste dans le menu (piège)', piege);
    await p.keyboard.press('Escape'); await p.waitForTimeout(600);
    test('Menu téléphone : Échap ferme', !(await p.locator('#menu-mobile').isVisible()));
    const retour = await p.evaluate(() => document.activeElement?.getAttribute('aria-controls'));
    test('Menu téléphone : le focus revient sur le bouton', retour === 'menu-mobile', retour);
    await btn.click(); await p.waitForTimeout(600);
    await p.locator('#menu-mobile').getByRole('link', { name: 'Services', exact: true }).click();
    await p.waitForURL('**/services', { timeout: 8000 }).catch(() => {}); await p.waitForTimeout(600);
    test('Menu téléphone : lien Services → page et menu refermé', new URL(p.url()).pathname === '/services' && !(await p.locator('#menu-mobile').isVisible()), p.url());
    await c.close();
  }

  // 5. Formulaire de contact
  {
    const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
    const p = await c.newPage();
    const r = await p.goto(BASE + '/contact', { waitUntil: 'networkidle' });
    const form = p.locator('form');
    if (r.status() === 200 && await form.count()) {
      await p.waitForTimeout(1200);
      const etiquettes = await p.$$eval('form input:not([type=hidden]):not([tabindex="-1"]), form textarea, form select', els => els.map(e => ({ n: e.name, ok: !!(e.labels && e.labels.length) || !!e.getAttribute('aria-label') })));
      test('Formulaire : chaque champ a une étiquette', etiquettes.length >= 3 && etiquettes.every(e => e.ok), JSON.stringify(etiquettes));
      await form.getByRole('button', { name: /Envoyer/ }).click(); await p.waitForTimeout(1200);
      const erreurs = await p.locator('form [role="alert"], form [aria-invalid="true"]').count();
      test('Formulaire vide : erreurs affichées, pas d\'envoi', erreurs > 0 && !(await p.getByText(/bien reçu|bien enregistré/i).count()), `${erreurs} erreurs`);
      const foc = await p.evaluate(() => document.activeElement?.getAttribute('name'));
      test('Formulaire vide : le focus va au premier champ en erreur', !!foc, foc);
      await p.screenshot({ path: `${out}/formulaire-erreurs.png` });
      await p.fill('[name=nom]', 'Madame Test'); await p.fill('[name=email]', 'pas-un-email'); await p.fill('[name=message]', 'Bonjour, ceci est un message de test assez long.');
      if (await p.locator('[name=accord]').count()) await p.check('[name=accord]');
      await form.getByRole('button', { name: /Envoyer/ }).click(); await p.waitForTimeout(1200);
      test('Formulaire : adresse e-mail invalide refusée', await p.locator('[name=email][aria-invalid="true"]').count() === 1);
      await p.fill('[name=email]', 'test@exemple.example');
      await form.getByRole('button', { name: /Envoyer/ }).click();
      await p.waitForTimeout(2500);
      const succes = await p.locator('[role="status"]').filter({ hasText: /reçu|enregistré/i }).count();
      test('Formulaire valide : confirmation affichée', succes > 0);
      await p.screenshot({ path: `${out}/formulaire-envoye.png` });
      // traitement serveur réel
      const api = async (corps) => { const x = await fetch(BASE + '/api/contact', { method: 'POST', headers: { 'content-type': 'application/json', origin: BASE }, body: JSON.stringify(corps) }); return { s: x.status, j: await x.json().catch(() => ({})) }; };
      const a1 = await api({ nom: '', email: 'x', message: '' });
      test('Serveur : données invalides refusées (400)', a1.s === 400, JSON.stringify(a1));
      const a2 = await api({ nom: 'Robot', email: 'r@exemple.example', message: 'Message de robot assez long pour passer.', accord: true, site: 'http://spam' });
      test('Serveur : piège à robots (champ caché rempli) → rien enregistré', a2.s === 200 && a2.j.enregistre !== true, JSON.stringify(a2));
      const a3 = await api({ nom: 'Madame Test', email: 'test@exemple.example', message: 'Message valide envoyé directement au serveur.', accord: true });
      test('Serveur : message valide accepté et enregistré', a3.s === 200 && a3.j.ok === true && a3.j.enregistre === true, JSON.stringify(a3));
      const ext = await fetch(BASE + '/api/contact', { method: 'POST', headers: { 'content-type': 'application/json', origin: 'https://autre-site.example' }, body: '{}' });
      test('Serveur : envoi venu d\'un autre site refusé (403)', ext.status === 403, ext.status);
      let s429 = 0; for (let i = 0; i < 12; i++) { const x = await api({ nom: '' }); if (x.s === 429) s429++; }
      test('Serveur : rafale d\'envois freinée (429)', s429 > 0, `${s429} refus sur 12`);
      const g = await fetch(BASE + '/api/contact');
      test('Serveur : méthode GET refusée (405)', g.status === 405, g.status);
    } else test('Formulaire de contact présent', false, `statut ${r.status()}`);
    await c.close();
  }

  // 6. Mouvement réduit et sans JavaScript
  {
    const cr = await b.newContext({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' });
    const pr = await cr.newPage(); await pr.goto(BASE + '/', { waitUntil: 'networkidle' });
    const t0 = Date.now();
    await pr.locator('header nav[aria-label="Navigation principale"]').getByRole('link', { name: 'Services', exact: true }).click();
    await pr.waitForURL('**/services', { timeout: 8000 }).catch(() => {});
    const couvertR = await pr.evaluate(() => { const r = document.querySelector('[data-rideau]')?.getBoundingClientRect(); return r ? r.top < window.innerHeight : false; });
    test('Mouvement réduit : navigation directe, sans rideau', new URL(pr.url()).pathname === '/services' && !couvertR, `${Date.now() - t0} ms`);
    await cr.close();
  }
  {
    const c = await b.newContext({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' });
    const p = await c.newPage(); await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
    test('Mouvement réduit : pas de 3D, texte visible', (await p.locator('canvas').count()) === 0 && await p.locator('h1').isVisible());
    const cach = await p.evaluate(() => [...document.querySelectorAll('[data-reveal]')].filter(e => getComputedStyle(e).opacity === '0').length);
    test('Mouvement réduit : aucun bloc caché sans défiler', cach === 0, cach);
    await c.close();
    const c2 = await b.newContext({ viewport: { width: 1280, height: 800 }, javaScriptEnabled: false });
    const p2 = await c2.newPage(); await p2.goto(BASE + '/', { waitUntil: 'load' });
    const vis = await p2.evaluate(() => [...document.querySelectorAll('[data-reveal]')].every(e => getComputedStyle(e).opacity !== '0'));
    test('Sans JavaScript : tout le contenu reste visible', vis);
    await c2.close();
  }

  // 7. 3D : animée, puis en pause hors écran
  {
    const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
    const p = await c.newPage(); await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(4500);
    const a = await p.locator('canvas').screenshot().catch(() => null); await p.waitForTimeout(900);
    const d = await p.locator('canvas').screenshot().catch(() => null);
    test('3D : le ruban est animé', a && d && !a.equals(d));
    await p.evaluate(() => window.scrollTo(0, 3000)); await p.waitForTimeout(1200);
    const img = () => p.evaluate(() => { const c = document.querySelector('canvas'); return c ? c.toDataURL().length + ':' + c.toDataURL().slice(-200) : ''; });
    const e1 = await img(); await p.waitForTimeout(900); const e2 = await img();
    test('3D : rendu en pause quand le hero est hors écran', e1 && e1 === e2);
    await c.close();
  }

  // 7 bis. Accessibilité automatique (axe-core, règles WCAG 2.1 A et AA), ordinateur et téléphone
  {
    const axe = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
    R.axe = {};
    for (const [nomT, vp] of [['portable', { width: 1280, height: 800 }], ['tel', { width: 375, height: 740 }]]) {
      const c = await b.newContext({ viewport: vp, bypassCSP: true });
      const p = await c.newPage();
      for (const chemin of PAGES) {
        const rep = await p.goto(BASE + chemin, { waitUntil: 'networkidle' }); if (rep.status() !== 200) continue;
        const h = await p.evaluate(() => document.documentElement.scrollHeight);
        for (let y = 0; y < h; y += 500) { await p.evaluate(v => window.scrollTo(0, v), y); await p.waitForTimeout(200); }
        await p.waitForTimeout(1500);
        await p.evaluate(axe);
        const v = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'best-practice'] })).violations.map(x => ({ id: x.id, impact: x.impact, n: x.nodes.length, ex: x.nodes[0].html.slice(0, 140), info: (x.nodes[0].any[0]?.message || '').slice(0, 160) })));
        R.axe[chemin + ' ' + nomT] = v;
        test(`axe ${chemin} (${nomT}) : aucune violation`, v.length === 0, v.map(x => `${x.id}×${x.n} [${x.ex}] ${x.info}`).join(' | '));
      }
      await c.close();
    }
  }

  // 8. Performance (laboratoire, sans carte graphique : valeurs indicatives)
  {
    const c = await b.newContext({ viewport: { width: 1280, height: 800 } });
    const p = await c.newPage();
    let octets = 0, js = 0; const cdp = await c.newCDPSession(p); await cdp.send('Network.enable');
    const types = {}; cdp.on('Network.responseReceived', e => { types[e.requestId] = e.type; });
    cdp.on('Network.loadingFinished', e => { octets += e.encodedDataLength; if (types[e.requestId] === 'Script') js += e.encodedDataLength; });
    await p.addInitScript(() => { window.__lcp = 0; window.__cls = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true }); });
    await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.waitForTimeout(4000);
    const m = await p.evaluate(() => ({ lcp: Math.round(window.__lcp), cls: +window.__cls.toFixed(4) }));
    R.perf = { ...m, poidsKo: Math.round(octets / 1024), jsKo: Math.round(js / 1024) };
    test('Performance accueil : LCP < 2,5 s (laboratoire)', m.lcp > 0 && m.lcp < 2500, `${m.lcp} ms`);
    test('Performance accueil : décalage de mise en page (CLS) < 0,1', m.cls < 0.1, m.cls);
    await c.close();
  }

  await b.close();
  const ko = R.tests.filter(t => !t.ok);
  fs.writeFileSync(`${out}/resultats.json`, JSON.stringify(R, null, 1));
  console.log(`TESTS : ${R.tests.length - ko.length} réussis / ${R.tests.length}`);
  console.log('ÉCHECS :'); ko.forEach(t => console.log(' ✗', t.nom, '→', t.detail));
  console.log('CONSOLE (' + R.console.length + ') :'); [...new Set(R.console)].slice(0, 15).forEach(l => console.log('  ', l));
  console.log('PERF :', JSON.stringify(R.perf));
})().catch(e => { console.error('ARRÊT', e); process.exit(1); });
