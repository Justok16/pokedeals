// Contrôles navigateur (Playwright, Chromium) d'un site servi par tests/serve.py.
//   node tests/navigateur.test.js <port> <site> <dossier de sortie des captures>
// Aucune requête hors de 127.0.0.1 : tout le reste est bloqué, /api/demande est simulé.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const [port, cle, sortie] = [process.argv[2], process.argv[3], process.argv[4]];
const BASE = "http://127.0.0.1:" + port;
const racine = path.join(__dirname, "..", "site", cle);
const BESOINS = {
  fuite: ["Compteur qui tourne", "Tache ou humidité au plafond ou au mur", "Dégât des eaux (assurance)", "Facture élevée ou consommation anormale", "Fuite extérieure ou enterrée", "Autre"],
  electricien: ["Panne de courant", "Disjoncteur qui saute", "Tableau électrique", "Prise ou interrupteur défaillant", "Mise en sécurité ou remise aux normes", "Autre"]
};
const besoins = cle.indexOf("electricien") >= 0 ? BESOINS.electricien : BESOINS.fuite;
fs.mkdirSync(sortie, { recursive: true });
let echecs = 0;
const ko = (m) => { echecs++; console.log("ECHEC " + m); };

const sitemap = fs.readFileSync(path.join(racine, "sitemap.xml"), "utf8");
const chemins = [...sitemap.matchAll(/<loc>https?:\/\/[^/]+(\/[^<]*)<\/loc>/g)].map((m) => m[1]).concat(["/mentions-legales"]);

(async () => {
  const navigateur = await chromium.launch();
  for (const [nomVue, vue] of [["bureau", { width: 1280, height: 900 }], ["mobile", { width: 375, height: 800 }]]) {
    const ctx = await navigateur.newContext({ viewport: vue, deviceScaleFactor: 1, isMobile: nomVue === "mobile", hasTouch: nomVue === "mobile" });
    await ctx.route("**/*", (route) => {
      const u = route.request().url();
      if (u.startsWith(BASE) || u.startsWith("data:")) return route.continue();
      ko("requête externe bloquée : " + u);
      return route.abort();
    });
    for (const chemin of chemins) {
      const page = await ctx.newPage();
      const erreurs = [];
      const reponses = {};
      page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") erreurs.push(m.type() + " " + m.text()); });
      page.on("pageerror", (e) => erreurs.push("pageerror " + e.message));
      page.on("response", (r) => { reponses[new URL(r.url()).pathname] = r.status(); });
      const rep = await page.goto(BASE + chemin, { waitUntil: "load" });
      const id = nomVue + " " + chemin;
      if (rep.status() !== 200) ko(id + " statut " + rep.status());
      const h1 = await page.locator("h1").count();
      if (h1 !== 1) ko(id + " h1=" + h1);
      if (erreurs.length) ko(id + " console : " + erreurs.join(" | "));
      const debord = await page.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
      if (debord.sw > debord.cw) ko(id + " débordement horizontal " + debord.sw + ">" + debord.cw);
      const meta = await page.evaluate(() => ({
        titre: document.title, desc: (document.querySelector('meta[name=description]') || {}).content || "",
        canon: (document.querySelector('link[rel=canonical]') || {}).href || "",
        ld: document.querySelectorAll('script[type="application/ld+json"]').length,
        bg: getComputedStyle(document.querySelector(".hero")).backgroundImage
      }));
      if (meta.titre.length > 70) ko(id + " titre " + meta.titre.length);
      if (meta.desc.length > 160 || meta.desc.length < 50) ko(id + " description " + meta.desc.length);
      if (!meta.canon || !meta.ld) ko(id + " canonical/ld manquant");
      const attendu = nomVue === "mobile" ? "fond-m.webp" : "fond.webp";
      if (!meta.bg.includes(attendu)) ko(id + " fond non appliqué : " + meta.bg.slice(0, 120));
      if (reponses["/" + attendu] !== 200) ko(id + " image de fond non chargée " + reponses["/" + attendu]);
      // L'image de fond a-t-elle une taille réelle et est-elle visible dans la zone du hero ?
      if (chemin === "/") {
        const dim = await page.evaluate(async (f) => { const i = new Image(); i.src = "/" + f; await i.decode(); return [i.naturalWidth, i.naturalHeight]; }, attendu);
        if (dim[0] < 300) ko(id + " image trop petite " + dim);
        await page.screenshot({ path: path.join(sortie, cle + "-" + nomVue + "-accueil.png"), clip: { x: 0, y: 0, width: vue.width, height: Math.min(vue.height, 900) } });
        await page.screenshot({ path: path.join(sortie, cle + "-" + nomVue + "-accueil-pleine.png"), fullPage: true });
      }
      if (chemin.indexOf("urgence") >= 0) {
        await page.screenshot({ path: path.join(sortie, cle + "-" + nomVue + "-urgence.png"), fullPage: true });
      }
      // Liens internes
      const liens = await page.evaluate(() => [...document.querySelectorAll("a[href^='/']")].map((a) => a.getAttribute("href").split("#")[0]).filter(Boolean));
      for (const l of new Set(liens)) {
        const r = await ctx.request.get(BASE + l);
        if (r.status() !== 200) ko(id + " lien " + l + " -> " + r.status());
      }
      await page.close();
    }
    // 404
    const p404 = await ctx.newPage();
    const r404 = await p404.goto(BASE + "/n-existe-pas");
    if (r404.status() !== 404) ko(nomVue + " 404 attendu, reçu " + r404.status());
    await p404.close();

    // Formulaire : envoi simulé avec urgent true puis false, sur l'accueil et sur la page d'urgence.
    const pages = ["/", chemins.find((c) => c.indexOf("urgence") >= 0), chemins.find((c) => /\/(recherche-fuite|electricien)-[a-z-]+$/.test(c) && c.indexOf("partenaire") < 0)];
    for (const chemin of pages) {
      for (const urgent of [true, false]) {
        const page = await ctx.newPage();
        const posts = [];
        const erreurs = [];
        page.on("console", (m) => { if (m.type() === "error") erreurs.push(m.text()); });
        await page.route("**/api/demande", async (route) => {
          posts.push(JSON.parse(route.request().postData()));
          await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ ok: true }) });
        });
        await page.goto(BASE + chemin);
        const options = await page.$$eval("#besoin option", (o) => o.map((x) => x.textContent).filter((t) => t !== "Choisir…"));
        if (JSON.stringify(options) !== JSON.stringify(besoins)) ko("options du formulaire " + JSON.stringify(options));
        await page.selectOption("#besoin", { label: besoins[1] });
        await page.fill("#commune", "Lagord");
        await page.fill("#description", "Description de test\nsur deux lignes.");
        await page.fill("#nom", "Jean Test");
        await page.fill("#telephone", "06 12 34 56 78");
        if (urgent) await page.check("#urgent");
        await page.check("#accord");
        await page.click("#envoyer");
        await page.waitForSelector("#retour:not([hidden])");
        const msg = await page.textContent("#retour");
        if (!/Demande bien reçue/.test(msg)) ko(nomVue + " " + chemin + " confirmation absente : " + msg.slice(0, 80));
        if (/24\s?h|heures?\b|minutes?\b/i.test(msg)) ko("promesse de délai dans la confirmation : " + msg);
        if (posts.length !== 1 || posts[0].urgent !== urgent || posts[0].besoin !== besoins[1] || posts[0].accord !== true) ko(nomVue + " " + chemin + " corps envoyé " + JSON.stringify(posts));
        if (erreurs.length) ko("console formulaire " + erreurs.join("|"));
        if (urgent && nomVue === "mobile" && chemin === "/") await page.screenshot({ path: path.join(sortie, cle + "-mobile-formulaire-confirme.png") });
        await page.close();
      }
    }
    // Échec de l'API : le secours email doit apparaître.
    {
      const page = await ctx.newPage();
      await page.route("**/api/demande", (route) => route.fulfill({ status: 502, contentType: "application/json", body: "{}" }));
      await page.goto(BASE + "/");
      await page.selectOption("#besoin", { label: besoins[0] });
      await page.fill("#commune", "Aytré"); await page.fill("#description", "test"); await page.fill("#nom", "Jean Test"); await page.fill("#telephone", "0612345678");
      await page.check("#urgent"); await page.check("#accord"); await page.click("#envoyer");
      await page.waitForSelector("#lien-email");
      const href = await page.getAttribute("#lien-email", "href");
      if (!href.startsWith("mailto:contact@dig16.fr") || !decodeURIComponent(href).includes("[URGENT]")) ko("secours email : " + href);
      await page.close();
    }
    // Clic sur une carte de besoin : sélection du formulaire.
    {
      const page = await ctx.newPage();
      await page.goto(BASE + "/");
      await page.click('[data-besoin="' + besoins[2] + '"]');
      const sel = await page.$eval("#besoin", (s) => s.options[s.selectedIndex].text);
      if (sel !== besoins[2]) ko("carte besoin -> " + sel);
      await page.close();
    }
    await ctx.close();
  }
  await navigateur.close();
  console.log(cle + " : " + chemins.length + " pages x 2 vues, " + (echecs ? echecs + " échec(s)" : "aucun échec"));
  process.exit(echecs ? 1 : 0);
})();
