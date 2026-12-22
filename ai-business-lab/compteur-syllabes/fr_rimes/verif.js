/* Contrôles dans le navigateur (Playwright) des pages du dictionnaire de rimes.
   1. python3 fr_rimes/build_rimes.py https://syllabeo.com /un/dossier/temporaire
   2. node fr_rimes/verif.js /un/dossier/temporaire [dossier des captures]
   Sert les pages en local (adresses sans .html, comme sur Vercel), les ouvre en 390 px et 1280 px. */
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const RACINE = path.resolve(process.argv[2] || "");
const CAPTURES = path.resolve(process.argv[3] || RACINE);
const SITE = path.join(__dirname, "..", "site");
const BASE = "https://syllabeo.com";
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".txt": "text/plain; charset=utf-8" };
let retardDict = 0, panneDict = false, demandesDict = 0;

function fichier(url) {
  let p = decodeURIComponent(url.split("?")[0]);
  if (p.endsWith("/")) p += "index";
  for (const racine of [RACINE, SITE]) {               // les autres pages du site (liens du menu) viennent de ../site, en lecture seule
    for (const f of [path.join(racine, p), path.join(racine, p + ".html"), path.join(racine, p, "index.html")]) {
      if (f.startsWith(racine) && fs.existsSync(f) && fs.statSync(f).isFile()) return f;
    }
  }
  return null;
}
const serveur = http.createServer((req, res) => {
  const f = fichier(req.url);
  if (!f) { res.writeHead(404); res.end("introuvable"); return; }
  const envoi = () => { res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(res); };
  if (path.basename(f) === "rimes_dict.js") {
    demandesDict++;
    if (panneDict) { res.writeHead(503); res.end(); return; }
    if (retardDict) { setTimeout(envoi, retardDict); return; }
  }
  envoi();
});

let total = 0, ko = 0;
function verifie(ok, message) { total++; if (!ok) { ko++; console.log("KO  " + message); } }

(async () => {
  await new Promise((r) => serveur.listen(0, "127.0.0.1", r));
  const origine = "http://127.0.0.1:" + serveur.address().port;
  const pages = ["/dictionnaire-de-rimes"].concat(fs.readdirSync(path.join(RACINE, "rime-avec")).sort().map((f) => "/rime-avec/" + f.replace(/\.html$/, "")));
  const nav = await chromium.launch();
  const bilan = { pages: pages.length, vues: 0, erreursConsole: 0, debordements: 0, liens: 0, liensCasses: 0, jsonld: 0 };
  const titres = new Map(), descriptions = new Map(), liensVus = new Map();

  for (const largeur of [390, 1280]) {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur === 390 ? 844 : 900 }, deviceScaleFactor: largeur === 390 ? 2 : 1 });
    const page = await ctx.newPage();
    let erreurs = [];
    page.on("console", (m) => { if (m.type() === "error") erreurs.push(m.text()); });
    page.on("pageerror", (e) => erreurs.push(String(e)));
    for (const chemin of pages) {
      erreurs = [];
      const rep = await page.goto(origine + chemin, { waitUntil: "load" });
      bilan.vues++;
      verifie(rep.status() === 200, `${chemin} (${largeur}) : statut ${rep.status()}`);
      if (chemin === "/dictionnaire-de-rimes") await page.waitForFunction(() => window.Rimes && Rimes.pret, null, { timeout: 15000 });
      const d = await page.evaluate(() => ({
        lang: document.documentElement.lang, large: document.documentElement.scrollWidth, vue: window.innerWidth,
        titre: document.title, desc: (document.querySelector('meta[name="description"]') || {}).content || "",
        canon: (document.querySelector('link[rel="canonical"]') || {}).href || "",
        og: ["og:title", "og:description", "og:url", "og:type"].map((p) => (document.querySelector(`meta[property="${p}"]`) || {}).content || ""),
        ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((s) => s.textContent),
        liens: [...document.querySelectorAll("a[href]")].map((a) => a.getAttribute("href")),
        h1: document.querySelectorAll("h1").length, nav: [...document.querySelectorAll("nav.outils a")].map((a) => a.getAttribute("href")).join(" "),
        pied: (document.querySelector("footer") || {}).textContent || "",
        puces: document.querySelectorAll(".qual.riche .liste li, .qual.suffisante .liste li").length,
        deborde: [...document.querySelectorAll("body *")].filter((e) => e.getBoundingClientRect().right > window.innerWidth + 1).length,
      }));
      verifie(erreurs.length === 0, `${chemin} (${largeur}) : erreurs console ${erreurs.join(" | ")}`); bilan.erreursConsole += erreurs.length;
      const deb = d.large > d.vue || d.deborde > 0;
      verifie(!deb, `${chemin} (${largeur}) : débordement horizontal (${d.large} > ${d.vue}, ${d.deborde} éléments)`); if (deb) bilan.debordements++;
      if (largeur === 390) {
        verifie(d.lang === "fr", `${chemin} : lang ${d.lang}`);
        verifie(d.canon === BASE + chemin, `${chemin} : canonique ${d.canon}`);
        verifie(d.og.every(Boolean) && d.og[2] === BASE + chemin, `${chemin} : Open Graph ${d.og}`);
        verifie(d.h1 === 1, `${chemin} : ${d.h1} h1`);
        verifie(d.nav === "/ /haiku /alexandrin /compteur-de-pieds /dictionnaire-de-rimes", `${chemin} : menu ${d.nav}`);
        verifie(/DIG16/.test(d.pied) && /Mentions légales et confidentialité/.test(d.pied) && /English/.test(d.pied), `${chemin} : pied de page`);
        verifie(d.titre.length >= 25 && d.titre.length <= 75, `${chemin} : titre de ${d.titre.length} caractères`);
        verifie(d.desc.length >= 90 && d.desc.length <= 200, `${chemin} : description de ${d.desc.length} caractères`);
        verifie(!titres.has(d.titre), `${chemin} : titre en double avec ${titres.get(d.titre)}`); titres.set(d.titre, chemin);
        verifie(!descriptions.has(d.desc), `${chemin} : description en double avec ${descriptions.get(d.desc)}`); descriptions.set(d.desc, chemin);
        let types = [];
        try { for (const t of d.ld) { const j = JSON.parse(t); verifie(j["@context"] === "https://schema.org", `${chemin} : @context`); types = types.concat(j["@graph"].map((g) => g["@type"])); bilan.jsonld++; } }
        catch (e) { verifie(false, `${chemin} : JSON-LD invalide ${e}`); }
        if (chemin === "/dictionnaire-de-rimes") {
          verifie(types.includes("WebApplication") && types.includes("FAQPage"), `${chemin} : types JSON-LD ${types}`);
          const faq = JSON.parse(d.ld[0])["@graph"].find((g) => g["@type"] === "FAQPage");
          verifie(faq.mainEntity.length >= 5 && faq.mainEntity.length <= 7 && faq.mainEntity.every((q) => q.name && q.acceptedAnswer.text && !/[<>]/.test(q.acceptedAnswer.text)), `${chemin} : FAQ JSON-LD`);
        } else {
          verifie(types.includes("BreadcrumbList"), `${chemin} : types JSON-LD ${types}`);
          const fil = JSON.parse(d.ld[0])["@graph"].find((g) => g["@type"] === "BreadcrumbList");
          verifie(fil.itemListElement.length === 3 && fil.itemListElement[2].item === BASE + chemin, `${chemin} : fil d'Ariane`);
          verifie(d.puces >= 15, `${chemin} : seulement ${d.puces} rimes riches ou suffisantes dans la page`);
          verifie(d.liens.some((h) => h.startsWith("/dictionnaire-de-rimes")), `${chemin} : pas de lien vers l'outil`);
        }
        for (const h of d.liens) if (h.startsWith("/")) liensVus.set(h, chemin);
      }
    }
    await ctx.close();
  }
  // liens internes : chaque adresse doit répondre 200 (pages de l'aperçu, ou pages déjà publiées lues dans ../site)
  for (const [h, source] of liensVus) {
    bilan.liens++;
    const ok = !!fichier(h);
    verifie(ok, `lien cassé ${h} (dans ${source})`); if (!ok) bilan.liensCasses++;
  }

  // ---------------- l'outil : chargement différé, état d'attente, 12 mots tapés au clavier
  for (const largeur of [390, 1280]) {
    const ctx = await nav.newContext({ viewport: { width: largeur, height: largeur === 390 ? 844 : 900 }, deviceScaleFactor: largeur === 390 ? 2 : 1 });
    const page = await ctx.newPage();
    const erreurs = [];
    page.on("console", (m) => { if (m.type() === "error") erreurs.push(m.text()); });
    page.on("pageerror", (e) => erreurs.push(String(e)));
    // a) le fichier de données n'est pas dans le HTML et n'est demandé qu'après l'affichage
    retardDict = 1500; demandesDict = 0;
    const html = fs.readFileSync(path.join(RACINE, "dictionnaire-de-rimes.html"), "utf8");
    verifie(!html.includes('src="/rimes_dict.js') && html.includes('data-dict="/rimes_dict.js?v='), "le lexique n'est pas chargé par une balise script du HTML");
    await page.goto(origine + "/dictionnaire-de-rimes", { waitUntil: "domcontentloaded" });
    verifie(demandesDict === 0, `(${largeur}) lexique demandé avant la fin du chargement de la page`);
    verifie(await page.evaluate(() => !window.RimesDict && !Rimes.pret), `(${largeur}) lexique absent au premier affichage`);
    await page.click("#mot");
    await page.keyboard.type("amour", { delay: 20 });
    await page.waitForSelector("#etat.charge", { timeout: 3000 });
    const attente = await page.evaluate(() => ({ t: document.getElementById("etat").textContent, vide: !document.getElementById("resultats").children.length }));
    verifie(/Chargement du dictionnaire/.test(attente.t) && attente.vide, `(${largeur}) état d'attente : ${attente.t}`);
    await page.waitForSelector(".qual.riche", { timeout: 15000 });
    verifie(demandesDict === 1, `(${largeur}) lexique demandé ${demandesDict} fois`);
    verifie(await page.evaluate(() => document.getElementById("etat").hidden), `(${largeur}) l'état d'attente disparaît`);
    retardDict = 0;
    // b) panne de réseau : message propre et bouton « Réessayer »
    panneDict = true;
    await page.goto(origine + "/dictionnaire-de-rimes?mot=nuit", { waitUntil: "load" });
    await page.waitForFunction(() => /n'a pas pu être chargé/.test(document.getElementById("etat").textContent), null, { timeout: 8000 });
    panneDict = false; erreurs.length = 0;                       // l'erreur 503 voulue apparaît dans la console : on repart de zéro
    await page.click("#etat button");
    await page.waitForSelector(".qual.suffisante", { timeout: 15000 });
    verifie(await page.evaluate(() => [...document.querySelectorAll(".qual.suffisante a")].some((a) => a.textContent === "bruit")), `(${largeur}) après « Réessayer » : bruit rime avec nuit`);

    // c) douze mots tapés au clavier
    await page.goto(origine + "/dictionnaire-de-rimes", { waitUntil: "load" });
    await page.waitForFunction(() => window.Rimes && Rimes.pret, null, { timeout: 15000 });
    async function tape(mot) {
      await page.click("#mot"); await page.keyboard.press("Control+A"); await page.keyboard.press("Backspace");
      await page.keyboard.type(mot, { delay: 15 }); await page.keyboard.press("Enter");
      await page.waitForFunction((m) => new URL(location.href).searchParams.get("mot") === m, Rimes_normalise(mot), { timeout: 5000 }).catch(() => {});
      await page.waitForTimeout(80);
      return page.evaluate(() => {
        const liste = (q) => [...document.querySelectorAll(".qual." + q + " .liste a")].map((a) => a.getAttribute("data-mot"));
        return { fiche: document.getElementById("fiche").innerText.replace(/[  ]/g, " "), etat: document.getElementById("etat").hidden ? "" : document.getElementById("etat").textContent,
          riche: liste("riche"), suffisante: liste("suffisante"), pauvre: liste("pauvre"), bilan: (document.querySelector(".bilan") || {}).textContent || "",
          groupes: [...document.querySelectorAll(".qual.suffisante .nb")].map((e) => e.textContent.replace(/[  ]/g, " ")),
          large: document.documentElement.scrollWidth, vue: window.innerWidth, approx: !!document.querySelector(".note.approx"), prononciations: document.querySelectorAll("button.prononciation").length };
      });
    }
    const Rimes_normalise = (m) => m.toLowerCase().replace(/œ/g, "oe");
    const CAS = [
      ["amour", { fiche: /« amour ».*« our » \[uʁ\].*2 syllabes.*rime masculine/s, riche: ["humour", "glamour"], suffisante: ["toujours", "jour", "tour"], pas: ["mer", "amour"] }],
      ["cœur", { fiche: /« cœur ».*« eur » \[œʁ\].*1 syllabe .*rime masculine/s, riche: ["choeur", "vainqueur"], suffisante: ["peur", "fleur", "heure"], pas: ["coeur", "dur"] }],
      ["liberté", { fiche: /« é » \[e\].*3 syllabes.*rime masculine/s, riche: ["fierté", "clarté"], suffisante: ["beauté", "vérité"], pauvre: ["aimer"], pas: ["lait", "liberté"] }],
      ["nuit", { fiche: /« ui » \[ɥi\].*1 syllabe .*rime masculine/s, riche: ["minuit", "ennui"], suffisante: ["bruit", "lui"], pauvre: ["vie"], pas: ["huit"] }],
      ["étoile", { fiche: /« oil » \[wal\].*2 syllabes.*rime féminine/s, riche: ["toile", "voile", "poil"], suffisante: ["cheval", "mal"], pas: ["ville", "elle"] }],
      ["vert", { fiche: /« èr » \[ɛʁ\].*1 syllabe .*rime masculine/s, riche: ["verre", "vers", "hiver"], suffisante: ["mer", "terre"], pas: ["aimer", "lever"] }],
      ["soleil", { fiche: /« èil » \[ɛj\].*2 syllabes.*rime masculine/s, riche: ["soleils"], suffisante: ["sommeil", "abeille", "pareil"], pas: ["ville", "ciel"] }],
      ["femme", { fiche: /« ame » \[am\].*1 syllabe .*rime féminine/s, riche: ["infâme"], suffisante: ["dame", "flamme", "âme"], pas: ["gemme", "crème", "même"] }],
      ["monde", { fiche: /« ond » \[ɔ̃d\].*1 syllabe .*rime féminine/s, riche: ["immonde"], suffisante: ["seconde", "ronde", "blonde"], pas: ["second", "monte"] }],
      ["enfant", { fiche: /« an » \[ɑ̃\].*2 syllabes.*rime masculine/s, riche: ["enfants"], suffisante: ["éléphant", "triomphant", "fend"], pauvre: ["temps", "maman"], pas: ["enfin", "fin"] }],
      ["tiktokeur", { fiche: /« eur » \[œʁ\]/s, approx: true, suffisante: ["coeur", "bonheur"], pas: [] }],
      ["couvent", { fiche: /2 façons.*« an » \[ɑ̃\].*2 syllabes.*rime masculine.*« ouv » \[uv\].*1 syllabe .*rime féminine/s, prononciations: 2, riche: ["souvent"], suffisante: ["avant", "vent"], pas: ["trouvent", "trouve"] }],
    ];
    for (const [mot, att] of CAS) {
      const r = await tape(mot);
      const tous = r.riche.concat(r.suffisante, r.pauvre);
      verifie(att.fiche.test(r.fiche), `(${largeur}) ${mot} : fiche « ${r.fiche.replace(/\n/g, " / ")} »`);
      for (const q of ["riche", "suffisante", "pauvre"]) for (const w of att[q] || []) {
        // le mot attendu peut être plus bas que les premiers affichés : on le cherche alors dans le moteur
        const ok = r[q].includes(w) || await page.evaluate(([m, q, w, i]) => Rimes.chercher(m).variantes[i].rimes[q].some((e) => e.mot === w), [mot, q, w, 0]);
        verifie(ok, `(${largeur}) ${mot} : « ${w} » attendu parmi les rimes ${q}s`);
      }
      for (const w of att.pas) verifie(!(await page.evaluate(([m, w]) => { const v = Rimes.chercher(m).variantes[0].rimes; return v.riche.concat(v.suffisante, v.pauvre).some((e) => e.mot === w); }, [mot, w])) && !tous.includes(w), `(${largeur}) ${mot} : « ${w} » ne doit pas rimer`);
      verifie(!!att.approx === r.approx, `(${largeur}) ${mot} : mention « rimes approchées » ${r.approx}`);
      if (att.prononciations) verifie(r.prononciations === att.prononciations, `(${largeur}) ${mot} : ${r.prononciations} prononciations affichées`);
      verifie(r.large <= r.vue, `(${largeur}) ${mot} : débordement horizontal avec les résultats (${r.large} > ${r.vue})`);
      verifie(r.groupes.length === 0 || r.groupes.every((g, i) => i === 0 || parseInt(g) > parseInt(r.groupes[i - 1])), `(${largeur}) ${mot} : groupes par syllabes ${r.groupes}`);
    }
    // d) seconde prononciation de « couvent », filtres, « voir plus », clic sur une rime
    await page.click("button.prononciation:nth-of-type(2)");
    let s = await page.evaluate(() => [...document.querySelectorAll(".qual.suffisante .liste a")].map((a) => a.getAttribute("data-mot")));
    verifie(s.includes("trouvent") && s.includes("trouve") && !s.includes("vent"), `(${largeur}) couvent (verbe) : ${s.slice(0, 6)}`);
    await tape("amour");
    await page.selectOption("#genre", "f");
    s = await page.evaluate(() => [...document.querySelectorAll(".qual .liste a")].map((a) => a.getAttribute("data-mot")));
    verifie(s.includes("courent") && !s.includes("jour") && !s.includes("toujours"), `(${largeur}) amour, rimes féminines : ${s.slice(0, 6)}`);
    await page.selectOption("#genre", "m"); await page.selectOption("#cat", "2");
    s = await page.evaluate(() => [...document.querySelectorAll(".qual .liste a")].map((a) => a.getAttribute("data-mot")));
    verifie(s.includes("court") && !s.includes("jour") && !s.includes("courent"), `(${largeur}) amour, verbes à rime masculine : ${s.slice(0, 6)}`);
    await page.selectOption("#genre", ""); await page.selectOption("#cat", "0");
    await tape("liberté");
    const avant = await page.evaluate(() => document.querySelectorAll(".qual.pauvre .gr:first-of-type .liste a").length);
    await page.click(".qual.pauvre .gr:first-of-type button.plus");
    const apres = await page.evaluate(() => document.querySelectorAll(".qual.pauvre .gr:first-of-type .liste a").length);
    verifie(avant === 24 && apres === 96, `(${largeur}) « voir plus » : ${avant} puis ${apres} mots`);
    await page.click('.qual.riche a[data-mot="fierté"]');
    await page.waitForTimeout(100);
    verifie(await page.evaluate(() => document.getElementById("mot").value === "fierté" && /fierté/.test(document.getElementById("fiche").textContent)), `(${largeur}) clic sur une rime : nouvelle recherche`);
    await page.click("#effacer");
    verifie(await page.evaluate(() => document.getElementById("mot").value === "" && !document.getElementById("resultats").children.length && /Tapez un mot/.test(document.getElementById("etat").textContent)), `(${largeur}) bouton Effacer`);
    await tape("bcdf");
    verifie(await page.evaluate(() => /Aucune rime trouvée/.test(document.getElementById("etat").textContent)), `(${largeur}) suite de lettres sans voyelle : message clair`);
    verifie(erreurs.length === 0, `(${largeur}) erreurs console pendant l'usage de l'outil : ${erreurs.join(" | ")}`);

    // e) même résultat dans les pages « rime avec » et dans l'outil
    for (const mot of ["amour", "coeur", "liberte", "nuit", "etoile", "soleil", "femme", "monde", "enfant", "mer", "reve", "yeux"]) {
      await page.goto(origine + "/rime-avec/" + mot, { waitUntil: "load" });
      const st = await page.evaluate(() => ({ mot: document.querySelector(".carte-mot strong").textContent.replace(/[«» ]/g, ""),
        q: ["riche", "suffisante", "pauvre"].map((q) => [...document.querySelectorAll(".qual." + q + " .gr")].map((g) => [...g.querySelectorAll("li")].map((l) => l.textContent))) }));
      await page.goto(origine + "/dictionnaire-de-rimes", { waitUntil: "load" });
      await page.waitForFunction(() => window.Rimes && Rimes.pret, null, { timeout: 15000 });
      const pareil = await page.evaluate((st) => {
        const v = Rimes.chercher(st.mot).variantes[0].rimes, lim = { riche: 40, suffisante: 40, pauvre: 24 };
        return ["riche", "suffisante", "pauvre"].every((q, k) => {
          const g = {}; v[q].forEach((e) => { const n = Math.min(e.n, 5); (g[n] = g[n] || []).push(Rimes.ligature(e.mot)); });
          const att = Object.keys(g).sort().map((n) => g[n].slice(0, lim[q]));
          return JSON.stringify(att) === JSON.stringify(st.q[k]);
        });
      }, st);
      verifie(pareil, `(${largeur}) /rime-avec/${mot} : les rimes de la page diffèrent de celles de l'outil`);
    }
    // captures
    await page.goto(origine + "/dictionnaire-de-rimes", { waitUntil: "load" });
    await page.waitForFunction(() => window.Rimes && Rimes.pret, null, { timeout: 15000 });
    await tape("amour");
    await page.evaluate(() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0, 0); });
    const nom = largeur === 390 ? "telephone" : "ordinateur";
    await page.screenshot({ path: path.join(CAPTURES, `capture-${nom}-outil.png`), fullPage: false });
    await page.screenshot({ path: path.join(CAPTURES, `capture-${nom}-outil-entier.png`), fullPage: true });
    await page.goto(origine + "/rime-avec/amour", { waitUntil: "load" });
    await page.screenshot({ path: path.join(CAPTURES, `capture-${nom}-rime-avec.png`), fullPage: true });
    await ctx.close();
  }
  await nav.close(); serveur.close();
  console.log(JSON.stringify(bilan));
  console.log(`${total} contrôles navigateur, ${ko} en échec`);
  process.exit(ko ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
