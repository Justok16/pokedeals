// Images d'aperçu de partage (1200 × 630), une par langue, rendues avec Playwright (Chromium).
//   node outils/apercu_og.js      -> assets/og/fr.png, de.png, es.png
// Aucune ressource externe : polices système, dessin en HTML/CSS.
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");

const TEXTES = {
  fr: { sur: "France · 2026 – 2028", titre: "Jours fériés, ponts<br>et vacances scolaires", bas: "Dates officielles et sources citées · Calendrier à imprimer · Numéro de semaine", mois: "Mai 2027", jours: ["L", "M", "M", "J", "V", "S", "D"], ferie: [1, 6, 8, 17], pont: [7] },
  de: { sur: "Deutschland · 2026 – 2028", titre: "Feiertage, Brückentage<br>und Schulferien", bas: "Alle 16 Bundesländer · Amtliche Quellen · Kalender zum Ausdrucken · KW", mois: "Mai 2027", jours: ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"], ferie: [1, 6, 17, 27], pont: [7] },
  es: { sur: "España · 2026 – 2028", titre: "Festivos, puentes<br>y calendario laboral", bas: "17 comunidades, Ceuta y Melilla · Fuente: BOE · Calendario para imprimir", mois: "Marzo 2027", jours: ["L", "M", "X", "J", "V", "S", "D"], ferie: [19, 25, 26, 29], pont: [] },
};

function mois(t, debut, nb) {
  let h = t.jours.map((j) => `<b>${j}</b>`).join("");
  for (let i = 0; i < debut; i++) h += "<i></i>";
  for (let d = 1; d <= nb; d++) {
    const c = t.ferie.includes(d) ? "f" : t.pont.includes(d) ? "p" : (debut + d - 1) % 7 >= 5 ? "w" : "";
    h += `<i class="${c}">${d}</i>`;
  }
  return h;
}

function html(l) {
  const t = TEXTES[l];
  const grille = l === "es" ? mois(t, 0, 31) : mois(t, 5, 31);   // mars 2027 commence un lundi, mai 2027 un samedi
  return `<!doctype html><html lang="${l}"><head><meta charset="utf-8"><style>
  *{box-sizing:border-box;margin:0}
  body{width:1200px;height:630px;background:#f6f5f1;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#17202b;position:relative;overflow:hidden}
  .g{position:absolute;left:72px;top:70px;width:600px}
  .sur{font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#b93a12;font-weight:800;margin-bottom:22px}
  h1{font-size:64px;line-height:1.06;letter-spacing:-.02em;font-weight:800}
  .bas{position:absolute;left:72px;bottom:62px;width:1056px;font-size:24px;color:#586170;border-top:2px solid #e2dfd6;padding-top:22px}
  .cal{position:absolute;right:72px;top:64px;width:400px;background:#fff;border:2px solid #17202b;border-radius:28px;padding:22px 24px 26px;box-shadow:0 30px 60px -40px rgba(20,25,40,.6)}
  .cal h2{font-size:26px;margin:0 0 12px;font-weight:800}
  .cal .grid{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;font-size:20px;text-align:center}
  .cal b{font-size:15px;color:#586170;font-weight:700}
  .cal i{font-style:normal;height:38px;line-height:38px;border-radius:9px;font-variant-numeric:tabular-nums}
  .cal i.w{color:#8a919c}
  .cal i.f{background:#fbe9e1;color:#b93a12;font-weight:800}
  .cal i.p{box-shadow:inset 0 0 0 2.5px #b93a12;font-weight:700}
  .anneaux{position:absolute;right:160px;top:44px;display:flex;gap:150px}
  .anneaux span{width:14px;height:40px;border-radius:7px;background:#17202b}
  </style></head><body>
  <div class="g"><p class="sur">${t.sur}</p><h1>${t.titre}</h1></div>
  <div class="cal"><h2>${t.mois}</h2><div class="grid">${grille}</div></div>
  <div class="anneaux"><span></span><span></span></div>
  <p class="bas">${t.bas}</p>
  </body></html>`;
}

(async () => {
  const sortie = path.join(__dirname, "..", "assets", "og");
  fs.mkdirSync(sortie, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  for (const l of Object.keys(TEXTES)) {
    await p.setContent(html(l));
    await p.screenshot({ path: path.join(sortie, l + ".png"), clip: { x: 0, y: 0, width: 1200, height: 630 } });
    console.log("assets/og/" + l + ".png");
  }
  await b.close();
})();
