/* Contrôle dans le navigateur (Playwright, Chromium) des pages « par mot » : syllabes, rimes, anagrammes et leurs index.
 *
 *   python3 build.py && node syllabes_mots/controle_navigateur.js [site] [dossier des captures]
 *
 * Sert site/ en local (adresses sans « .html »), puis ouvre 40 pages à 390 × 844 (mobile) et 1280 × 900 (bureau), en clair et
 * en sombre : statut 200, aucune erreur dans la console, aucune requête en échec, pas de défilement horizontal, un seul h1,
 * la feuille /commun.css appliquée, tous les liens internes de la page répondent 200. Vérifie aussi que les liens
 * « ouvrir dans l'outil » (?q=mot) remplissent bien l'outil et que celui-ci donne le même découpage que la page. */
"use strict";
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const RACINE = path.resolve(process.argv[2] || path.join(__dirname, "..", "site"));
const CAPTURES = path.resolve(process.argv[3] || "apercu_mots");
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
                ".txt": "text/plain; charset=utf-8", ".json": "application/json", ".jpg": "image/jpeg", ".xml": "application/xml" };
function trouve(u) {
  let p;
  try { p = decodeURIComponent(u.split("?")[0].split("#")[0]); } catch (e) { return null; }
  if (p.includes("..")) return null;
  if (p === "/") p = "/index.html";
  for (const c of [p, p + ".html", path.join(p, "index.html")]) {
    const f = path.join(RACINE, c);
    if (fs.existsSync(f) && fs.statSync(f).isFile()) return f;
  }
  return null;
}
const serveur = http.createServer((req, res) => {
  const f = trouve(req.url);
  if (!f) { res.writeHead(404, { "content-type": "text/plain" }); res.end("404"); return; }
  res.writeHead(200, { "content-type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});
const bilan = { controles: 0, erreurs: [], chargements: 0, captures: 0, liens: 0 };
function verifie(b, t) { bilan.controles++; if (!b) bilan.erreurs.push(t); return b; }
function auHasard(dossier, n, fixes) {
  const tous = fs.readdirSync(path.join(RACINE, dossier)).filter(x => x.endsWith(".html")).map(x => x.slice(0, -5)).sort();
  const pris = fixes.filter(x => tous.includes(x));
  let g = 12345;
  while (pris.length < n) { g = (g * 1103515245 + 12345) % 2147483648; const x = tous[g % tous.length]; if (!pris.includes(x)) pris.push(x); }
  return pris.map(x => "/" + dossier + "/" + x);
}

(async () => {
  await new Promise(r => serveur.listen(0, "127.0.0.1", r));
  const BASE = "http://127.0.0.1:" + serveur.address().port;
  const pages = [].concat(
    auHasard("it/divisione-in-sillabe", 5, ["alleanza", "ogni", "miei"]),
    auHasard("es/separar-en-silabas", 5, ["camino", "pais"]),
    auHasard("syllabes", 5, ["table", "lion"]),
    auHasard("en/syllables-in", 5, ["people", "fire"]),
    auHasard("de/silbentrennung", 5, ["abend", "zucker"]),
    ["/it/divisione-in-sillabe", "/es/separar-en-silabas", "/syllabes", "/en/syllables-in", "/de/silbentrennung-woerter"],
    auHasard("rime-avec", 1, ["amour"]), auHasard("es/rimas-con", 1, ["pan"]), auHasard("it/rime-con", 1, ["amore"]), auHasard("de/reime-auf", 1, ["liebe"]),
    auHasard("anagramme-de", 1, []), auHasard("es/anagramas-de", 1, ["camino"]), auHasard("it/anagrammi-di", 1, []),
    auHasard("en/anagrams-of", 1, ["used"]), auHasard("de/anagramme-von", 1, []), auHasard("pt/anagramas-de", 1, []));
  verifie(pages.length === 40, "40 pages attendues, " + pages.length + " choisies");
  fs.mkdirSync(CAPTURES, { recursive: true });
  const navigateur = await chromium.launch();
  const liensVus = new Map();
  for (const [nom, vue] of [["mobile", { width: 390, height: 844 }], ["bureau", { width: 1280, height: 900 }]]) {
    for (const theme of ["light", "dark"]) {
      const contexte = await navigateur.newContext({ viewport: vue, colorScheme: theme, deviceScaleFactor: 1 });
      const page = await contexte.newPage();
      const journal = [];
      page.on("console", m => { if (m.type() === "error") journal.push(m.text()); });
      page.on("pageerror", e => journal.push(String(e)));
      page.on("requestfailed", r => journal.push("requête en échec " + r.url()));
      page.on("response", r => { if (r.status() >= 400) journal.push(r.status() + " " + r.url()); });
      for (const p of pages) {
        const avant = journal.length, ou = p + " @" + nom + "/" + theme;
        const reponse = await page.goto(BASE + p, { waitUntil: "load" });
        bilan.chargements++;
        verifie(reponse.status() === 200, ou + " : statut " + reponse.status());
        const d = await page.evaluate(() => ({
          h1: document.querySelectorAll("h1").length,
          large: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          fond: getComputedStyle(document.body).backgroundColor,
          carte: getComputedStyle(document.querySelector(".page")).maxWidth,
          scripts: document.querySelectorAll("script:not([type='application/ld+json'])").length,
          commun: !!document.querySelector('link[rel=stylesheet][href^="/commun.css"]'),
          liens: [...new Set([...document.querySelectorAll("a[href^='/']")].map(a => a.getAttribute("href")))],
          deborde: [...document.querySelectorAll("main *")].filter(e => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).length
        }));
        verifie(d.h1 === 1, ou + " : " + d.h1 + " h1");
        verifie(d.large <= 0 && d.deborde === 0, ou + " : débordement horizontal (" + d.large + " px, " + d.deborde + " éléments)");
        verifie(d.commun && d.carte === "780px", ou + " : /commun.css non appliquée");
        verifie(d.scripts === 0, ou + " : " + d.scripts + " script(s) dans une page statique");
        verifie(theme === "light" ? d.fond === "rgb(246, 241, 231)" : d.fond === "rgb(18, 21, 29)", ou + " : fond " + d.fond);
        verifie(d.liens.length >= 20, ou + " : seulement " + d.liens.length + " liens internes");
        for (const l of d.liens) {
          if (!liensVus.has(l)) { liensVus.set(l, !!trouve(l)); bilan.liens++; }
          verifie(liensVus.get(l), ou + " : lien interne cassé " + l);
        }
        verifie(journal.length === avant, ou + " : " + journal.slice(avant).join(" | "));
        if ((nom === "mobile" && theme === "light") || (nom === "bureau" && theme === "dark")) {
          await page.screenshot({ path: path.join(CAPTURES, p.replace(/^\//, "").replace(/\//g, "_") + "_" + nom + "_" + (theme === "light" ? "clair" : "sombre") + ".png"), fullPage: nom === "mobile" });
          bilan.captures++;
        }
      }
      await contexte.close();
    }
  }
  // Un échantillon de liens internes est réellement suivi (réponse 200 du serveur), en plus du contrôle sur les fichiers.
  const ctx = await navigateur.newContext();
  const suivis = [...liensVus.keys()].filter((_, i) => i % 7 === 0).slice(0, 120);
  for (const l of suivis) { const r = await ctx.request.get(BASE + l); verifie(r.status() === 200, "lien " + l + " : statut " + r.status()); }
  // Les liens « ouvrir dans l'outil » : l'outil s'ouvre rempli et donne le même résultat que la page statique.
  const page = await ctx.newPage();
  const erreursOutil = [];
  page.on("pageerror", e => erreursOutil.push(String(e)));
  const OUTILS = [
    ["/it?q=alleanza", "#testo", "alleanza", "al-le-an-za"], ["/es?q=camino", "#texto", "camino", "ca-mi-no"],
    ["/?q=table", "#texte", "table", null], ["/en?q=people", "#text", "people", null], ["/de/silbentrennung?q=Zucker", "textarea, input[type=text]", "Zucker", "Zu-cker"]];
  for (const [adresse, champ, mot, attendu] of OUTILS) {
    await page.goto(BASE + adresse, { waitUntil: "load" });
    await page.waitForTimeout(adresse.startsWith("/en") || adresse.startsWith("/de") ? 1500 : 300);
    const v = await page.evaluate(sel => (document.querySelector(sel) || {}).value, champ);
    verifie(v === mot, adresse + " : champ « " + v + " » au lieu de « " + mot + " »");
    const sortie = (await page.evaluate(() => document.querySelector("main").innerText)).replace(/[­\s]+/g, " ");
    if (attendu) verifie(sortie.replace(/ ?[-‐·] ?/g, "-").includes(attendu) || sortie.includes(attendu), adresse + " : « " + attendu + " » absent du résultat de l'outil");
    if (adresse === "/?q=table") verifie(await page.evaluate(() => document.querySelector("#total").textContent) === "1", "/?q=table : total différent de 1");
    if (adresse === "/en?q=people") verifie(await page.evaluate(() => document.querySelector("#total").textContent) === "2", "/en?q=people : total différent de 2");
  }
  verifie(erreursOutil.length === 0, "erreurs dans les outils : " + erreursOutil.join(" | "));
  // Le bouton « Tous les outils » des pages par mot mène à la vitrine de l'accueil.
  for (const a of ["/", "/es", "/it", "/en", "/de", "/pt"]) {
    await page.goto(BASE + a + "#outils", { waitUntil: "load" });
    verifie(await page.evaluate(() => !!document.querySelector("section#outils.vitrine")), a + " : pas de vitrine #outils");
  }
  await navigateur.close();
  serveur.close();
  console.log(bilan.chargements + " chargements (" + pages.length + " pages × 2 tailles × 2 thèmes), " + bilan.liens + " liens internes distincts, "
    + bilan.captures + " captures dans " + CAPTURES);
  console.log(bilan.controles + " contrôles, " + bilan.erreurs.length + " en échec");
  bilan.erreurs.slice(0, 40).forEach(e => console.log("ÉCHEC " + e));
  process.exit(bilan.erreurs.length ? 1 : 0);
})();
