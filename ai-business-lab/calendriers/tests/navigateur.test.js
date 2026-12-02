// Contrôles navigateur (Playwright, Chromium) du site généré dans site/.
//   node tests/navigateur.test.js [dossier des captures]
// Lance tests/serve.py (adresses sans .html, comme Cloudflare Pages) ; toute requête hors de 127.0.0.1 est bloquée.
// Mobile 390×844 et bureau 1280×900, en thème clair et sombre : statut 200, aucune erreur console, aucun débordement
// horizontal, un seul h1, liens internes valides ; compte à rebours et semaine ISO contrôlés avec une horloge simulée.
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const fs = require("fs");
const path = require("path");

const PORT = 8790 + Math.floor(Math.random() * 100);
const BASE = "http://127.0.0.1:" + PORT;
const RACINE = path.join(__dirname, "..");
const SORTIE = process.argv[2] || path.join(RACINE, "captures");
fs.mkdirSync(SORTIE, { recursive: true });

const PAGES = ["/", "/jours-feries-2027", "/jours-feries-2027-alsace-moselle", "/jours-feries-2026-la-reunion", "/ponts-2027",
  "/vacances-scolaires-2027", "/vacances-scolaires-2028", "/calendrier-2027", "/numero-de-semaine", "/paques-2027", "/mentions-legales",
  "/de", "/de/feiertage-2027", "/de/feiertage-2027-bayern", "/de/feiertage-2027-sachsen", "/de/brueckentage-2027", "/de/ferien-2027",
  "/de/ferien-2027-berlin", "/de/kalender-2027", "/de/kalenderwoche", "/de/ostern-2027", "/de/impressum",
  "/es", "/es/festivos-2027", "/es/festivos-2027-madrid", "/es/festivos-2027-canarias", "/es/festivos-2028", "/es/puentes-2027",
  "/es/calendario-2027", "/es/numero-de-semana", "/es/semana-santa-2027", "/es/aviso-legal"];
const CAPTURES = new Set(["/", "/jours-feries-2027", "/vacances-scolaires-2027", "/calendrier-2027", "/numero-de-semaine", "/de",
  "/de/feiertage-2027", "/de/feiertage-2027-bayern", "/de/ferien-2027", "/es", "/es/festivos-2027-madrid", "/es/festivos-2028", "/es/semana-santa-2027"]);
const VUES = [
  ["mobile-clair", { width: 390, height: 844 }, "light", true],
  ["mobile-sombre", { width: 390, height: 844 }, "dark", true],
  ["bureau-clair", { width: 1280, height: 900 }, "light", false],
  ["bureau-sombre", { width: 1280, height: 900 }, "dark", false],
];

let echecs = 0, controles = 0;
const ko = (m) => { echecs++; console.log("ECHEC " + m); };
const ok = (cond, m) => { controles++; if (!cond) ko(m); };
const nomFichier = (vue, p) => vue + (p === "/" ? "_accueil" : p.replace(/\//g, "_")) + ".png";

async function attendreServeur() {
  for (let i = 0; i < 50; i++) {
    try { const r = await fetch(BASE + "/"); if (r.ok) return; } catch (e) { /* pas encore prêt */ }
    await new Promise((r) => setTimeout(r, 100));
  }
  throw new Error("serveur local injoignable");
}

async function nouveauContexte(nav, vue, schema, mobile) {
  const ctx = await nav.newContext({ viewport: vue, colorScheme: schema, isMobile: mobile, hasTouch: mobile, deviceScaleFactor: mobile ? 2 : 1, locale: "fr-FR", timezoneId: "Europe/Paris" });
  await ctx.route("**/*", (route) => {
    const u = route.request().url();
    if (u.startsWith(BASE) || u.startsWith("data:")) return route.continue();
    ko("requête externe bloquée : " + u);
    return route.abort();
  });
  return ctx;
}

async function compte(nav, chemin, horloge, attendu) {
  const ctx = await nouveauContexte(nav, { width: 390, height: 844 }, "light", true);
  const page = await ctx.newPage();
  await page.clock.setFixedTime(new Date(horloge));
  await page.goto(BASE + chemin);
  const r = await page.evaluate(() => {
    const b = document.querySelector("[data-compte]");
    return { jours: b.getAttribute("data-jours"), prochain: b.getAttribute("data-prochain"), n: b.querySelector(".n").textContent, texte: b.querySelector(".t").textContent };
  });
  const id = `compte ${chemin} @${horloge}`;
  ok(r.prochain === attendu.prochain, `${id} : prochain ${r.prochain} ≠ ${attendu.prochain}`);
  if (attendu.jours === null) ok(r.n === "–", `${id} : aucune date attendue, affiché ${r.n}`);
  else ok(r.jours === String(attendu.jours) && r.n === String(attendu.jours), `${id} : ${r.jours} jours ≠ ${attendu.jours}`);
  if (attendu.texte) ok(r.texte.includes(attendu.texte), `${id} : texte « ${r.texte} » sans « ${attendu.texte} »`);
  await ctx.close();
  return r;
}

(async () => {
  const serveur = spawn("python3", [path.join(__dirname, "serve.py"), path.join(RACINE, "site"), String(PORT)], { stdio: "ignore" });
  try {
    await attendreServeur();
    const nav = await chromium.launch();
    const liensVus = new Map();
    for (const [nomVue, vue, schema, mobile] of VUES) {
      const ctx = await nouveauContexte(nav, vue, schema, mobile);
      for (const chemin of PAGES) {
        const page = await ctx.newPage();
        const erreurs = [];
        page.on("console", (m) => { if (m.type() === "error" || m.type() === "warning") erreurs.push(m.type() + " " + m.text()); });
        page.on("pageerror", (e) => erreurs.push("pageerror " + e.message));
        const rep = await page.goto(BASE + chemin, { waitUntil: "load" });
        const id = nomVue + " " + chemin;
        ok(rep.status() === 200, id + " statut " + rep.status());
        ok((await page.locator("h1").count()) === 1, id + " nombre de h1");
        ok(erreurs.length === 0, id + " console : " + erreurs.join(" | "));
        const d = await page.evaluate(() => {
          const larges = [...document.querySelectorAll("body *")].filter((e) => {
            const r = e.getBoundingClientRect();
            return r.right > document.documentElement.clientWidth + 1 && !e.closest(".defile, nav.menu ul, .cache");
          }).map((e) => e.tagName + "." + e.className).slice(0, 3);
          return { sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, larges,
                   theme: getComputedStyle(document.body).backgroundColor };
        });
        ok(d.sw <= d.cw, `${id} débordement horizontal ${d.sw}>${d.cw}`);
        ok(d.larges.length === 0, `${id} éléments qui dépassent : ${d.larges.join(", ")}`);
        ok(schema === "dark" ? d.theme === "rgb(17, 20, 24)" : d.theme === "rgb(246, 245, 241)", `${id} thème ${schema} non appliqué (${d.theme})`);
        const liens = await page.evaluate(() => [...document.querySelectorAll("a[href^='/']")].map((a) => a.getAttribute("href").split("#")[0]));
        for (const l of liens) if (!liensVus.has(l)) liensVus.set(l, chemin);
        if (CAPTURES.has(chemin)) {
          await page.screenshot({ path: path.join(SORTIE, nomFichier(nomVue, chemin)), fullPage: nomVue === "mobile-clair" });
        }
        await page.close();
      }
      await ctx.close();
    }
    // Liens internes : chacun une fois
    const req = await nav.newContext();
    for (const [l, depuis] of liensVus) {
      const r = await req.request.get(BASE + l);
      ok(r.status() === 200, `lien ${l} (depuis ${depuis}) -> ${r.status()}`);
    }
    await req.close();

    // Compte à rebours avec horloge simulée (heure de Paris)
    await compte(nav, "/jours-feries-2027", "2027-05-01T10:00:00+02:00", { prochain: "2027-05-01", jours: 0, texte: "C'est aujourd'hui" });
    await compte(nav, "/jours-feries-2027", "2027-05-02T08:00:00+02:00", { prochain: "2027-05-06", jours: 4, texte: "Ascension" });
    await compte(nav, "/jours-feries-2027", "2027-05-05T23:30:00+02:00", { prochain: "2027-05-06", jours: 1, texte: "C'est demain" });
    await compte(nav, "/", "2026-12-02T12:00:00+01:00", { prochain: "2026-12-25", jours: 23, texte: "Noël" });
    await compte(nav, "/jours-feries-2026-la-reunion", "2026-12-02T12:00:00+01:00", { prochain: "2026-12-20", jours: 18, texte: "Abolition" });
    await compte(nav, "/jours-feries-2027-alsace-moselle", "2027-12-25T12:00:00+01:00", { prochain: "2027-12-25", jours: 0 });
    await compte(nav, "/jours-feries-2027-alsace-moselle", "2027-12-26T09:00:00+01:00", { prochain: "2027-12-26", jours: 0, texte: "Saint-Étienne" });
    await compte(nav, "/de/feiertage-2027-bayern", "2027-05-02T08:00:00+02:00", { prochain: "2027-05-06", jours: 4, texte: "In 4 Tagen" });
    await compte(nav, "/de/feiertage-2027-sachsen", "2027-11-01T08:00:00+01:00", { prochain: "2027-11-17", jours: 16, texte: "Buß- und Bettag" });
    await compte(nav, "/de/feiertage-2027-berlin", "2027-03-01T08:00:00+01:00", { prochain: "2027-03-08", jours: 7, texte: "Frauentag" });
    await compte(nav, "/es/festivos-2027-madrid", "2027-03-24T12:00:00+01:00", { prochain: "2027-03-25", jours: 1, texte: "Mañana es" });
    await compte(nav, "/es/festivos-2027", "2027-03-24T12:00:00+01:00", { prochain: "2027-03-26", jours: 2, texte: "Viernes Santo" });
    await compte(nav, "/jours-feries-2028", "2028-12-27T12:00:00+01:00", { prochain: null, jours: null });

    // Semaine ISO du jour, horloge simulée : 1er janvier 2027 = semaine 53 de 2026 ; 4 janvier 2027 = semaine 1
    for (const [chemin, horloge, s, a] of [["/numero-de-semaine", "2027-01-01T12:00:00+01:00", "53", "2026"], ["/de/kalenderwoche", "2027-01-04T12:00:00+01:00", "1", "2027"],
                                         ["/es/numero-de-semana", "2028-12-31T12:00:00+01:00", "52", "2028"], ["/numero-de-semaine", "2026-12-28T12:00:00+01:00", "53", "2026"]]) {
      const ctx = await nouveauContexte(nav, { width: 390, height: 844 }, "light", true);
      const page = await ctx.newPage();
      await page.clock.setFixedTime(new Date(horloge));
      await page.goto(BASE + chemin);
      const r = await page.evaluate(() => ({ s: document.querySelector("[data-semaine-iso]").textContent, a: document.querySelector("[data-semaine-annee]").textContent,
                                             ligne: !!document.querySelector("tr.courante") }));
      ok(r.s === s && r.a === a, `semaine ${chemin} @${horloge} : ${r.s}/${r.a} ≠ ${s}/${a}`);
      ok(r.ligne || a === "2029", `semaine ${chemin} : ligne courante non surlignée`);
      await ctx.close();
    }
    // Jour courant dans le calendrier
    {
      const ctx = await nouveauContexte(nav, { width: 1280, height: 900 }, "light", false);
      const page = await ctx.newPage();
      await page.clock.setFixedTime(new Date("2027-07-14T12:00:00+02:00"));
      await page.goto(BASE + "/calendrier-2027");
      ok(await page.locator('td[data-d="2027-07-14"][aria-current="date"].f').count() === 1, "calendrier : 14 juillet 2027 non marqué comme aujourd'hui et férié");
      // Impression : A4 paysage, le calendrier tient sur la première page
      await page.setViewportSize({ width: 1047, height: 718 });   // zone imprimable d'une page A4 paysage (marges 10 mm) en px CSS
      await page.emulateMedia({ media: "print" });
      const pdf = await page.pdf({ preferCSSPageSize: true, printBackground: true });
      fs.writeFileSync(path.join(SORTIE, "impression_calendrier-2027.pdf"), pdf);
      const nbPages = (pdf.toString("latin1").match(/\/Type\s*\/Page[^s]/g) || []).length;
      ok(nbPages >= 1 && nbPages <= 3, "impression calendrier : " + nbPages + " pages");
      const bas = await page.evaluate(() => document.querySelector(".mois-grille").getBoundingClientRect().bottom);
      ok(bas <= 718, "impression : la grille des 12 mois dépasse une page A4 paysage (" + Math.round(bas) + " px)");
      await page.screenshot({ path: path.join(SORTIE, "impression_calendrier-2027.png"), fullPage: true });
      await ctx.close();
    }
    // Fichier .ics servi avec le bon type
    const r = await fetch(BASE + "/ics/jours-feries-2027-france.ics");
    ok(r.status === 200 && (r.headers.get("content-type") || "").startsWith("text/calendar"), "ics : type " + r.headers.get("content-type"));
    const t = await r.text();
    ok(t.startsWith("BEGIN:VCALENDAR\r\n") && (t.match(/BEGIN:VEVENT/g) || []).length === 11, "ics France 2027 : 11 événements attendus");
    // 404
    const r404 = await fetch(BASE + "/page-inexistante");
    ok(r404.status === 404, "404 attendu");
    await nav.close();
  } finally {
    serveur.kill();
  }
  console.log(`${controles} contrôles, ${echecs} échec(s). Captures : ${SORTIE}`);
  process.exit(echecs ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
