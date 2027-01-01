/* Ouvre une page, comme un visiteur, et dit si la mention France Rénov' y est (règle : regles.js, la même que la page publique).
   node outils/mention_renov/lire_page.js <dossier des captures> A=https://… B=https://… [--html <dossier de A.html, B.html>]
   Une page à la fois, seulement les quelques pages des mails du jour (jamais un relevé en masse, refusé le 01/01/2027).
   Rend du JSON : { A: { statut, adresse, titre, verdict, travaux, doute, courriels, capture } }.
   --html : lit des pages déjà enregistrées (Firecrawl), sans réseau ; la mention dessinée par un script n'y est peut-être pas. */
const fs = require("fs"), path = require("path"), R = require("./regles.js");
const BLOCAGE = /just a moment|un instant|ralentissez|too many requests|attention required|access denied|captcha|accès refusé|vérification de sécurité|host not in allowlist/i;
const MAIL = /[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}/gi;

function juger(html, statut, titre) {
  const r = R.lire(html);
  const visible = html.replace(/<(script|style|template)\b[\s\S]*?<\/\1>/gi, " ");
  return { statut, titre, verdict: statut >= 400 || BLOCAGE.test(titre) ? "illisible" : R.verdict(r), travaux: r.travaux, doute: r.doute, caracteres: r.caracteres,
    courriels: [...new Set((visible.replace(/&#64;|&commat;/g, "@").match(MAIL) || []).map((x) => x.toLowerCase()).filter((x) => !/\.(png|jpe?g|webp|svg|gif)$|sentry|example|wixpress/.test(x)))].slice(0, 8) };
}

(async () => {
  const a = process.argv.slice(2), i = a.indexOf("--html"), dossier = i < 0 ? "" : a.splice(i, 2)[1], sortie = a.shift(), r = {};
  const pages = a.map((x) => [x.slice(0, x.indexOf("=")), x.slice(x.indexOf("=") + 1)]);
  if (dossier) {
    for (const [l, u] of pages) {
      const f = path.join(dossier, l + ".html");
      if (!fs.existsSync(f)) { r[l] = { adresse: u, verdict: "illisible", erreur: "page non enregistrée" }; continue; }
      const html = fs.readFileSync(f, "utf8");
      r[l] = { adresse: u, ...juger(html, 200, (html.match(/<title[^>]*>([^<]*)/i) || [, ""])[1].trim()) };
    }
  } else {
    const { chromium } = require("playwright"), px = process.env.HTTPS_PROXY || process.env.https_proxy;
    fs.mkdirSync(sortie, { recursive: true });
    const nav = await chromium.launch(px ? { proxy: { server: px } } : {});
    const c = await nav.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, locale: "fr-FR" });
    for (const [l, u] of pages) {
      const p = await c.newPage();
      try {
        const rep = await p.goto(u, { waitUntil: "domcontentloaded", timeout: 20000 });
        await p.waitForLoadState("load", { timeout: 6000 }).catch(() => {});
        await p.waitForTimeout(1200);          // bannière ajoutée par un script
        // défiler comme au pouce : sinon les zones qui apparaissent au défilement restent blanches, dans la capture comme dans la page
        for (let y = 0, h = 1; y < h && y < 16000; y += 300) { h = await p.evaluate((y) => (scrollTo(0, y), document.body.scrollHeight), y); await p.waitForTimeout(110); }
        await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(400);
        // le contenu des cadres (« iframe ») compte aussi : la bannière peut y être
        const html = (await Promise.all(p.frames().map((f) => f.content().catch(() => "")))).join("\n");
        const capture = path.join(sortie, l + ".png");
        await p.screenshot({ path: capture, fullPage: true }).catch(() => p.screenshot({ path: capture }));
        r[l] = { adresse: p.url(), ...juger(html, rep ? rep.status() : 0, await p.title()), capture };
      } catch (e) { r[l] = { adresse: u, verdict: "illisible", erreur: String(e.message).split("\n")[0].slice(0, 160) }; }
      await p.close();
    }
    await nav.close();
  }
  console.log(JSON.stringify(r));
})();
