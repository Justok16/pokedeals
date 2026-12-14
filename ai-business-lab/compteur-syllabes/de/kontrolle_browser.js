/* Kontrollen im Browser (Playwright, Chromium) der deutschen Seiten Silbentrennung und Reime.

     python3 build.py && node de/kontrolle_browser.js [site] [Ordner für Bildschirmfotos]

   Stellt site/ lokal bereit (Adressen ohne « .html »), prüft bei 390 × 844 (Handy) und 1280 × 900 (Desktop), hell und dunkel:
   Status 200, keine Fehler in der Konsole, kein waagrechtes Scrollen, genau ein h1, Menü „Alle Werkzeuge“ mit allen Werkzeugen,
   Vitrine der Startseite, Ergebnisse des Werkzeugs nach Eingabe über die Tastatur. */
"use strict";
const http = require("http"), fs = require("fs"), path = require("path");
const { chromium } = require("playwright");
const WURZEL = path.resolve(process.argv[2] || "site");
const FOTOS = path.resolve(process.argv[3] || "apercu_de");
const TYPEN = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".txt": "text/plain; charset=utf-8",
                ".json": "application/json", ".css": "text/css; charset=utf-8", ".jpg": "image/jpeg", ".xml": "application/xml" };
function finde(u) {
  const p = decodeURIComponent(u.split("?")[0].split("#")[0]);
  if (p.includes("..")) return null;
  for (const c of [p, p + ".html", path.join(p, "index.html")]) {
    const f = path.join(WURZEL, c);
    if (fs.existsSync(f) && fs.statSync(f).isFile()) return f;
  }
  return null;
}
const server = http.createServer((req, res) => {
  const f = finde(req.url);
  if (!f) { res.writeHead(404, { "content-type": "text/plain" }); res.end("404"); return; }
  res.writeHead(200, { "content-type": TYPEN[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});
const ergebnis = { kontrollen: 0, fehler: [], aufrufe: 0, fotos: 0 };
function pruefe(b, t) { ergebnis.kontrollen++; if (!b) ergebnis.fehler.push(t); return b; }

(async () => {
  await new Promise(r => server.listen(0, "127.0.0.1", r));
  const BASE = "http://127.0.0.1:" + server.address().port;
  const reimSeiten = fs.readdirSync(path.join(WURZEL, "de", "reime-auf")).sort().map(f => "/de/reime-auf/" + f.replace(/\.html$/, ""));
  const seiten = ["/de", "/de/silbentrennung", "/de/reime", "/de/impressum", "/de/anagramm", "/de/wortzaehler", "/de/prozentrechner"].filter(p => finde(p)).concat(reimSeiten);
  const nWerkzeuge = +/data-outils="(\d+)"/.exec(fs.readFileSync(path.join(WURZEL, "de.html"), "utf8"))[1];
  fs.mkdirSync(FOTOS, { recursive: true });
  const browser = await chromium.launch();
  const fehlerLog = [];

  for (const [name, breite, hoehe] of [["mobil", 390, 844], ["desktop", 1280, 900]]) {
    for (const schema of ["light", "dark"]) {
      const ctx = await browser.newContext({ viewport: { width: breite, height: hoehe }, deviceScaleFactor: breite === 390 ? 2 : 1, colorScheme: schema });
      const page = await ctx.newPage();
      page.on("console", m => { if (m.type() === "error") fehlerLog.push(page.url() + " " + m.text()); });
      page.on("pageerror", e => fehlerLog.push(page.url() + " " + String(e)));
      page.on("requestfailed", r => fehlerLog.push("Anfrage fehlgeschlagen: " + r.url()));
      // alle Reimseiten nur einmal (mobil hell), die Hauptseiten in allen vier Varianten
      const liste = name === "mobil" && schema === "light" ? seiten : seiten.slice(0, 7).concat(reimSeiten.filter(p => /\/(herz|liebe|zeit|fuss)$/.test(p)));
      for (const p of liste) {
        const vorher = fehlerLog.length;
        const antwort = await page.goto(BASE + p, { waitUntil: "load" });
        ergebnis.aufrufe++;
        pruefe(antwort.status() === 200, p + ": Status " + antwort.status());
        const d = await page.evaluate(() => ({
          h1: document.querySelectorAll("h1").length,
          breit: document.documentElement.scrollWidth - document.documentElement.clientWidth,
          menue: (document.querySelector(".menu-nb") || {}).textContent,
          poesie: [...document.querySelectorAll(".menu a")].map(a => a.getAttribute("href")),     // Seiten „Reime auf …“: leichtes Menü ohne Aufklappfeld
          vitrine: (document.querySelector(".vitrine") || { dataset: {} }).dataset.outils,
          lang: document.documentElement.lang,
          hintergrund: getComputedStyle(document.body).backgroundColor
        }));
        pruefe(d.h1 === 1, p + ": " + d.h1 + " h1");
        pruefe(d.breit <= 0, p + " @" + name + "/" + schema + ": waagrechtes Scrollen (" + d.breit + " px)");
        pruefe(+d.menue === nWerkzeuge, p + ": Menü zeigt " + d.menue + " statt " + nWerkzeuge);
        pruefe(d.poesie.includes("/de/silbentrennung") && d.poesie.includes("/de/reime"), p + ": Menü ohne Silbentrennung/Reime");
        pruefe(d.lang === "de", p + ": lang=" + d.lang);
        pruefe(schema === "light" ? d.hintergrund === "rgb(246, 241, 231)" : d.hintergrund === "rgb(18, 21, 29)", p + ": Hintergrund " + d.hintergrund + " in " + schema);
        if (p === "/de") pruefe(+d.vitrine === nWerkzeuge && nWerkzeuge === 17, "/de: Vitrine " + d.vitrine + " Werkzeuge");
        pruefe(fehlerLog.length === vorher, p + " @" + name + "/" + schema + ": Konsolenfehler " + fehlerLog.slice(vorher).join(" | "));
        const foto = { "/de": "start", "/de/silbentrennung": "silbentrennung", "/de/reime": "reime", "/de/reime-auf/herz": "reime-auf-herz" }[p];
        if (foto && !(name === "mobil" && schema === "light" && false)) {
          await page.screenshot({ path: path.join(FOTOS, `${foto}_${name}_${schema}.png`), fullPage: false });
          ergebnis.fotos++;
        }
      }

      // Werkzeug Silbentrennung: Eingabe über die Tastatur
      await page.goto(BASE + "/de/silbentrennung", { waitUntil: "load" });
      await page.waitForFunction(() => window.Silben && Silben.geladen());
      await page.click("#text");
      await page.keyboard.type("Abend");
      await page.waitForFunction(() => document.querySelector("#liste li"));
      let w = await page.evaluate(() => ({ n: document.getElementById("gesamt").textContent, t: document.querySelector("#liste .trenn").textContent,
                                           s: document.querySelector("#liste .silben").textContent, grund: document.querySelector("#liste .tipo").textContent }));
      pruefe(w.n === "2" && w.s === "A·bend" && /^Abend/.test(w.t) && /Wortanfang/.test(w.grund), "Abend: " + JSON.stringify(w));
      await page.fill("#text", "");
      await page.keyboard.type("Silbentrennung Zucker Kiste");
      await page.waitForTimeout(150);
      w = await page.evaluate(() => [...document.querySelectorAll("#liste .trenn")].map(e => e.textContent));
      pruefe(w.join(" ") === "Sil-ben-tren-nung Zu-cker Kis-te", "drei Wörter: " + w.join(" "));
      pruefe(await page.evaluate(() => document.getElementById("gesamt").textContent) === "8", "drei Wörter: 8 Silben");
      await page.click("#beispiel");
      for (let i = 0; i < 7; i++) await page.click("#beispiel");             // bis zum Gedicht (8. Beispiel)
      w = await page.evaluate(() => ({ ansicht: document.getElementById("ansicht").value, zeilen: [...document.querySelectorAll("#liste .pastille")].map(e => e.textContent).join(",") }));
      pruefe(w.ansicht === "zeilen" && w.zeilen === "9,6,9,7", "Gedicht Zeile für Zeile: " + JSON.stringify(w));
      if (schema === "light") { await page.screenshot({ path: path.join(FOTOS, `silbentrennung_gedicht_${name}.png`) }); ergebnis.fotos++; }
      await page.fill("#text", "Nation");
      await page.waitForTimeout(150);
      w = await page.evaluate(() => document.querySelector("#liste .tipo").textContent);
      pruefe(/Na-ti-on/.test(w) && /zweisilbig/.test(w), "Nation: " + w);
      if (schema === "light") { await page.screenshot({ path: path.join(FOTOS, `silbentrennung_wort_${name}.png`) }); ergebnis.fotos++; }
      pruefe(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), "Silbentrennung mit Ergebnis: kein waagrechtes Scrollen");

      // Werkzeug Reime
      await page.goto(BASE + "/de/reime", { waitUntil: "load" });
      await page.waitForFunction(() => window.Reime && Reime.pronto, null, { timeout: 30000 });
      await page.click("#wort");
      await page.keyboard.type("Herz");
      await page.keyboard.press("Enter");
      await page.waitForFunction(() => document.querySelector("#ergebnisse ul.rime a"));
      w = await page.evaluate(() => ({ erstes: document.querySelector("#ergebnisse ul.rime a").textContent, h3: document.querySelector("#ergebnisse h3").textContent,
                                       karte: document.getElementById("karte").textContent }));
      pruefe(w.erstes === "Schmerz" && /Reine Reime auf „Herz“/.test(w.h3) && /-erz/.test(w.karte), "Herz: " + JSON.stringify(w));
      if (schema === "light") { await page.screenshot({ path: path.join(FOTOS, `reime_herz_${name}.png`) }); ergebnis.fotos++; }
      await page.click("#ergebnisse ul.rime a");                               // Klick auf „Schmerz“
      await page.waitForTimeout(250);
      pruefe(await page.inputValue("#wort") === "Schmerz" && /q=Schmerz/.test(page.url()), "Klick auf ein Reimwort");
      await page.fill("#wort", "Liebeskummerherz");
      await page.waitForTimeout(300);
      w = await page.evaluate(() => document.getElementById("karte").textContent);
      pruefe(/nicht im Reimwörterbuch/.test(w) && /„Herz“/.test(w), "unbekanntes Wort: " + w.slice(0, 120));
      pruefe(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), "Reime mit Ergebnis: kein waagrechtes Scrollen");
      await page.goto(BASE + "/de/reime?q=modern", { waitUntil: "load" });
      await page.waitForFunction(() => window.Reime && Reime.pronto && document.querySelector("#ergebnisse h3"), null, { timeout: 30000 });
      pruefe(await page.evaluate(() => document.querySelectorAll("#karte .lett").length) === 2, "modern: zwei Aussprachen zur Wahl");
      await ctx.close();
    }
  }
  await browser.close();
  server.close();
  console.log(JSON.stringify({ seiten: seiten.length, aufrufe: ergebnis.aufrufe, kontrollen: ergebnis.kontrollen, fehler: ergebnis.fehler.length, fotos: ergebnis.fotos }));
  ergebnis.fehler.slice(0, 40).forEach(f => console.log("FEHLER", f));
  process.exit(ergebnis.fehler.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
