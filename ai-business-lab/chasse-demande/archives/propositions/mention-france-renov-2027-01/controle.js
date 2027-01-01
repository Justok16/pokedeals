/* Essai local de la page : node controle.js [dossier des captures]. Le test du site est simulé (aucun site réel appelé). */
const http = require("http"), fs = require("fs"), path = require("path"), { chromium } = require("playwright");
const ICI = __dirname; let RACINE = ICI; while (!fs.existsSync(path.join(RACINE, "site-dig"))) RACINE = path.dirname(RACINE);
const SORTIE = process.argv[2] || "/tmp/mention"; fs.mkdirSync(SORTIE, { recursive: true });
const T = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".woff2": "font/woff2", ".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".svg": "image/svg+xml" };
const plein = "<p>" + "Entreprise familiale installée à Exempleville, devis rapide et travail soigné. ".repeat(8) + "</p>";
const LIEN = '<a href="https://france-renov.gouv.fr/servicepublic">', PH = "Avant de vous engager, le service public vous informe gratuitement pour préparer et sécuriser votre projet : www.france-renov.gouv.fr";
const SITES = {
  "sans-mention.fr": "<h1>Pompe à chaleur et isolation</h1><nav><a href='/pompe-a-chaleur'>Pompes à chaleur</a><a href='/isolation-des-combles/'>Isolation des combles</a><a href='/contact'>Contact</a><a href='/panneaux-solaires'>Solaire</a></nav>" + plein,
  "sans-mention.fr/pompe-a-chaleur": "<h1>Pompe à chaleur</h1>" + plein + LIEN + "<img src='b.png' alt='" + PH + "'></a>",
  "sans-mention.fr/isolation-des-combles/": "<h1>Isolation des combles</h1>" + plein, "sans-mention.fr/panneaux-solaires": "<h1>Panneaux solaires</h1>" + plein + LIEN + "France Rénov'</a>",
  "en-regle.fr": "<h1>Isolation thermique</h1>" + plein + LIEN + PH + "</a>", "lien-seul.fr": "<h1>Poêle à granulés</h1>" + plein + "<a href='https://france-renov.gouv.fr/aides'>Aides</a>",
  "image-seule.fr": "<h1>Isolation</h1>" + plein + LIEN + "<img src='france-renov.png'></a>", "fenetres.fr": "<h1>Fenêtres sur mesure</h1>" + plein, "logo.fr": "<h1>Pompe à chaleur</h1>" + plein + "<a href='https://france-renov.gouv.fr/'><img src='logo-france-renov.png'></a>",
  "modele.fr": "<h1>Isolation</h1>" + plein + LIEN + "<img src='ADRESSE-BANNIERE-HORIZONTALE.png' alt='" + PH + "'></a>",
  "peintre.fr": "<h1>Peinture</h1>" + plein, "javascript.fr": "<div id='app'></div>",
};
const serveur = http.createServer((q, r) => {
  const u = new URL(q.url, "http://x"); let p = decodeURIComponent(u.pathname);
  if (p === "/api/test-pouce") { const a = u.searchParams.get("url").replace(/^https?:\/\//, "").replace(/\/$/, (x, i, s) => (s.includes("/") && s.split("/").length > 2 ? "/" : "")); r.setHeader("content-type", "application/json");
    if (a === "refus.fr") return r.end(JSON.stringify({ adresse: a, joignable: false, statut: 403 })); if (a === "x") { r.statusCode = 400; return r.end(JSON.stringify({ erreur: "Adresse non valable. Exemple : monentreprise.fr" })); }
    const h = SITES[a] || SITES[a + "/"]; return r.end(JSON.stringify(h ? { adresse: a.split("/")[0], joignable: true, statut: 200, https: true, html: "<!doctype html><html><body>" + h + "</body></html>" } : { adresse: a, joignable: false, erreur: "Le site ne répond pas (ou met plus de 8 secondes)." })); }
  if (p.endsWith("/")) p += "index.html"; const base = p.startsWith("/mention-france-renov/") && !fs.existsSync(path.join(RACINE, "site-dig", p)) ? ICI : path.join(RACINE, "site-dig");
  const f = path.join(base, p); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end("404"); } r.setHeader("content-type", T[path.extname(f)] || "application/octet-stream"); r.end(fs.readFileSync(f));
});
(async () => {
  await new Promise((ok) => serveur.listen(0, ok)); const nav = await chromium.launch(); let ko = 0; const dit = (n, v) => { if (!v) ko++; console.log(v ? "ok " : "KO ", n); };
  const U = "http://localhost:" + serveur.address().port + "/mention-france-renov/";
  const TAILLES = [[320, 640, 1, 0], [390, 844, 1, 0], [390, 844, 1, 1], [768, 1024, 1, 0], [1024, 768, 0, 0], [1440, 900, 0, 0], [1440, 900, 0, 1]], CHOIX = process.argv[3] ? process.argv[3].split(",").map(Number) : null;
  // accessibilité (axe-core) : AXE_JS=<axe.min.js> node controle.js <captures> axe
  if (process.env.AXE_JS) { const axe = fs.readFileSync(process.env.AXE_JS, "utf8");
    for (const l of [390, 1280]) { const p = await nav.newPage({ viewport: { width: l, height: 900 } }); await p.route(/metricool/, (x) => x.abort()); await p.goto(U); await p.waitForTimeout(1500); await p.addScriptTag({ content: axe });
      for (const s of ["", "sans-mention.fr", "en-regle.fr", "lien-seul.fr", "image-seule.fr", "fenetres.fr", "peintre.fr"]) { if (s) { await p.fill("#url", s); await p.click("#go"); await p.waitForSelector("#resultats.montre"); await p.waitForTimeout(500); if (s === "sans-mention.fr") { await p.click("#autres button"); await p.waitForSelector("#autres [role=status]"); } }
        await p.evaluate(() => document.querySelectorAll("details").forEach((d) => (d.open = true)));
        const r = await p.evaluate(() => axe.run(document, { runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"] } })); dit(`axe ${l} ${s || "arrivée"} ` + r.violations.map((v) => v.id + " " + v.nodes.slice(0, 2).map((n) => n.target.join(" "))).join(" | "), !r.violations.length); } }
    console.log(ko ? ko + " KO" : "TOUT OK"); await nav.close(); serveur.close(); return process.exit(ko ? 1 : 0); }
  for (const [l, h, mob, red] of TAILLES.filter((_, i) => !CHOIX || CHOIX.includes(i))) {
    const c = await nav.newContext({ viewport: { width: l, height: h }, hasTouch: !!mob, isMobile: !!mob, deviceScaleFactor: l === 390 || process.env.NET ? 2 : 1, reducedMotion: red ? "reduce" : "no-preference", permissions: ["clipboard-read", "clipboard-write"] });
    const p = await c.newPage(), err = []; p.on("pageerror", (x) => err.push(x.message)); p.on("console", (m) => { if (m.type() === "error" && !/metricool|404|400/.test(m.text())) err.push(m.text()); });
    await p.route(/metricool/, (x) => x.abort()); await p.goto(U); await p.waitForTimeout(1800); const n = `${l}${red ? "-reduit" : ""}`;
    dit(n + " débordement", await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth)); await p.screenshot({ path: `${SORTIE}/${n}-haut.png` });
    if (!red && (l === 390 || l === 1440)) await p.screenshot({ path: `${SORTIE}/${n}-page.png`, fullPage: true });
    for (const [s, attendu] of [["sans-mention.fr", "absente"], ["en-regle.fr", "presente"], ["lien-seul.fr", "partielle"], ["image-seule.fr", "averifier"], ["fenetres.fr", "hors"], ["logo.fr", "partielle"], ["modele.fr", "partielle"], ["peintre.fr", "hors"], ["javascript.fr", "hors"]]) {
      await p.fill("#url", s); await p.click("#go"); await p.waitForFunction((d) => document.querySelector("#resultats").classList.contains("montre") && document.querySelector("#adresse-lue").textContent.includes(d), s);
      dit(`${n} ${s}`, (await p.getAttribute(".dessin", "data-etat")) === attendu);
      if (!red && (l === 390 || l === 1440)) { await p.waitForTimeout(700); await p.screenshot({ path: `${SORTIE}/${n}-${attendu}-${s}.png` }); if (s === "sans-mention.fr") { await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(600); await p.screenshot({ path: `${SORTIE}/${n}-dessin-absente.png` }); } }
      if (s === "sans-mention.fr") { dit(n + " 3 autres pages", (await p.textContent("#autres")).includes("3 autres pages")); await p.click("#autres button"); await p.waitForSelector("#autres [role=status]"); const t = (await p.textContent("#autres ul")); dit(n + " détail des pages", /pompe-a-chaleurLien et texte/.test(t) && /combles\/Introuvable/.test(t) && /solairesÀ vérifier/.test(t) && /3 sur 3.*sur 1, à corriger.*1\./.test(await p.textContent("#autres [role=status]")));
        if (!red && (l === 390 || l === 1440)) { await p.locator("#autres").scrollIntoViewIfNeeded(); await p.waitForTimeout(500); await p.screenshot({ path: `${SORTIE}/${n}-autres.png` }); } }
      dit(n + " débordement après " + s, await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    }
    for (const [s, m] of [["refus.fr", "refuse"], ["x", "non valable"], ["rien.fr", "ne répond pas"], ["", "Entrez"]]) { await p.fill("#url", s); await p.click("#go"); await p.waitForTimeout(250); dit(`${n} message « ${s} »`, (await p.textContent("#etat")).includes(m)); }
    await p.click("[data-copier=code]"); const co = await p.evaluate(() => navigator.clipboard.readText()); dit(n + " code copié", co.startsWith("<a href=\"https://france-renov.gouv.fr/servicepublic\"") && co.includes("securiser".replace("e", "é")) && !co.includes("\u2019"));
    await p.selectOption("#support", { label: "Carte de visite" }); dit(n + " carte de visite", /3,9/.test(await p.textContent("#bandeau-mm")) && /1,1/.test(await p.textContent("#marge-mm"))); 
    await p.selectOption("#support", "libre"); await p.fill("#hauteur", "150"); dit(n + " hauteur libre", /10,5.cm/.test(await p.textContent("#bandeau-mm")) && /30.mm/.test(await p.textContent("#marge-mm")));
    await p.fill("#hauteur", "143,4"); dit(n + " arrondi au-dessus", /10,1.cm/.test(await p.textContent("#bandeau-mm"))); await p.fill("#hauteur", ""); dit(n + " hauteur vide", (await p.textContent("#bandeau-mm")) === "–");
    const coupe = await p.evaluate(() => { const r = document.createRange(), n = document.querySelector("h1").firstChild; r.setStart(n, 0); r.setEnd(n, n.data.indexOf(":") + 1); return new Set([...r.getClientRects()].map((x) => Math.round(x.top))).size; });
    dit(n + " titre : « Mention France Rénov’ : » sur une ligne", coupe === 1 || l < 390);
    const eclates = await p.evaluate(() => [...document.querySelectorAll("main .mot")].filter((e) => /flex|grid/.test(getComputedStyle(e.parentElement).display)).map((e) => e.parentElement.textContent.slice(0, 40)));
    dit(n + " phrase éclatée " + eclates.join("|"), !eclates.length);
    const petites = await p.evaluate(() => [...document.querySelectorAll("main a, main button, main select, main input, main summary")].filter((e) => e.offsetParent && !e.closest("p, li, .sources") && e.getBoundingClientRect().height < 43.5).map((e) => e.textContent.slice(0, 30)));
    dit(n + " cibles 44 px " + petites.join("|"), !petites.length); dit(n + " erreurs " + err.join("|"), !err.length); await c.close();
  }
  console.log(ko ? ko + " KO" : "TOUT OK"); await nav.close(); serveur.close(); process.exit(ko ? 1 : 0);
})();
