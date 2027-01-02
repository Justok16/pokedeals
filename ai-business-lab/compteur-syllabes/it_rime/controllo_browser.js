/* Controlli nel browser delle pagine del rimario (Playwright, già installato).

     python3 it_rime/prova_build.py /cartella/di/prova
     node it_rime/controllo_browser.js /cartella/di/prova/site [cartella per le catture]

   Serve le pagine in locale con indirizzi senza «.html», poi controlla a 390 px e a 1280 px:
   stato 200, nessun errore in console, nessuno scorrimento orizzontale, collegamenti interni, JSON-LD,
   risultati di 12 parole scritte con la tastiera, caricamento differito dei dati con stato di attesa. */
"use strict";
var http = require("http"), fs = require("fs"), path = require("path");
var chromium = require("playwright").chromium;
var RADICE = path.resolve(process.argv[2] || "site");
var CATTURE = path.resolve(process.argv[3] || path.join(__dirname, "captures"));
var TIPI = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".txt": "text/plain; charset=utf-8", ".json": "application/json" };
var ALTRE_CARTELLE = ["/", "/es", "/en"];          // pagine degli altri strumenti: non fanno parte di questa prova

function trova(u) {
  var p = decodeURIComponent(u.split("?")[0].split("#")[0]);
  if (p.indexOf("..") !== -1) return null;
  var c = [p, p + ".html", path.join(p, "index.html")], i;
  for (i = 0; i < c.length; i++) { var f = path.join(RADICE, c[i]); if (fs.existsSync(f) && fs.statSync(f).isFile()) return f; }
  return null;
}
var server = http.createServer(function (req, res) {
  var f = trova(req.url);
  if (!f) { res.writeHead(404, { "content-type": "text/plain" }); res.end("404"); return; }
  res.writeHead(200, { "content-type": TIPI[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

var esito = { pagine: 0, caricamenti: 0, errori: [], console: 0, sforamenti: 0, collegamenti: 0, collegamentiRotti: 0, jsonld: 0, parole: 0, paroleOk: 0, controlli: 0 };
function verifica(cond, msg) { esito.controlli++; if (!cond) esito.errori.push(msg); return cond; }

(async function () {
  await new Promise(function (r) { server.listen(0, "127.0.0.1", r); });
  var BASE = "http://127.0.0.1:" + server.address().port;
  var pagine = ["/it/rimario"].concat(fs.readdirSync(path.join(RADICE, "it", "rime-con")).sort().map(function (f) { return "/it/rime-con/" + f.replace(/\.html$/, ""); }));
  esito.pagine = pagine.length;
  var browser = await chromium.launch();
  var visti = {}, titoli = {}, descrizioni = {};
  fs.mkdirSync(CATTURE, { recursive: true });

  for (var larghezza of [390, 1280]) {
    var ctx = await browser.newContext({ viewport: { width: larghezza, height: larghezza === 390 ? 844 : 900 }, deviceScaleFactor: larghezza === 390 ? 2 : 1 });
    var page = await ctx.newPage();
    var errori = [];
    page.on("console", function (m) { if (m.type() === "error") errori.push(m.text()); });
    page.on("pageerror", function (e) { errori.push(String(e)); });
    page.on("requestfailed", function (r) { errori.push("richiesta fallita: " + r.url()); });
    for (var p of pagine) {
      errori.length = 0;
      var risposta = await page.goto(BASE + p, { waitUntil: "load" });
      esito.caricamenti++;
      verifica(risposta.status() === 200, p + " @" + larghezza + ": stato " + risposta.status());
      if (p === "/it/rimario") await page.waitForFunction("window.Rimario && Rimario.pronto", null, { timeout: 20000 });
      var d = await page.evaluate(function () {
        var q = function (s) { var e = document.querySelector(s); return e ? (e.getAttribute("content") || e.getAttribute("href") || e.textContent) : null; };
        var larghi = [];
        document.querySelectorAll("body *").forEach(function (e) { var r = e.getBoundingClientRect(); if (r.width > 0 && r.right > document.documentElement.clientWidth + 1) larghi.push(e.tagName + "." + e.className); });
        return { lang: document.documentElement.lang, titolo: document.title, desc: q('meta[name="description"]'), canon: q('link[rel="canonical"]'),
          og: [q('meta[property="og:title"]'), q('meta[property="og:description"]'), q('meta[property="og:url"]'), q('meta[property="og:type"]')],
          sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, larghi: larghi.slice(0, 5),
          ld: Array.prototype.map.call(document.querySelectorAll('script[type="application/ld+json"]'), function (s) { return s.textContent; }),
          link: Array.prototype.map.call(document.querySelectorAll("a[href]"), function (a) { return a.getAttribute("href"); }),
          h1: document.querySelectorAll("h1").length, nav: document.querySelectorAll("nav.outils a").length, piede: document.querySelector("footer").textContent };
      });
      if (errori.length) { esito.console += errori.length; esito.errori.push(p + " @" + larghezza + ": console: " + errori.join(" | ")); }
      if (d.sw > d.cw + 1 || d.larghi.length) { esito.sforamenti++; esito.errori.push(p + " @" + larghezza + ": scorrimento orizzontale " + d.sw + ">" + d.cw + " " + d.larghi.join(",")); }
      verifica(d.lang === "it", p + ": lang");
      verifica(d.canon === "https://syllabeo.com" + p, p + ": canonico " + d.canon);
      verifica(d.og.every(Boolean) && d.og[2] === d.canon, p + ": Open Graph");
      verifica(d.h1 === 1 && d.nav === 3, p + ": h1 e navigazione");
      verifica(/DIG16/.test(d.piede) && d.link.indexOf("/it/note-legali") !== -1 && d.link.indexOf("https://dig16.fr/") !== -1 && d.link.indexOf("/es") !== -1 && d.link.indexOf("/en") !== -1 && d.link.indexOf("/") !== -1, p + ": piè di pagina");
      verifica(d.titolo.length >= 20 && d.titolo.length <= 75, p + ": titolo di " + d.titolo.length + " caratteri");
      verifica(d.desc && d.desc.length >= 70 && d.desc.length <= 260, p + ": descrizione di " + (d.desc || "").length + " caratteri");
      if (larghezza === 390) {
        verifica(!titoli[d.titolo], p + ": titolo doppio"); titoli[d.titolo] = 1;
        verifica(!descrizioni[d.desc], p + ": descrizione doppia"); descrizioni[d.desc] = 1;
        try {
          var tipi = [];
          d.ld.forEach(function (t) { JSON.parse(t)["@graph"].forEach(function (x) { tipi.push(x["@type"]); }); });
          var attesi = p === "/it/rimario" ? ["WebApplication", "FAQPage"] : ["BreadcrumbList"];
          verifica(attesi.every(function (t) { return tipi.indexOf(t) !== -1; }), p + ": JSON-LD " + tipi.join(","));
          if (p === "/it/rimario") {
            var faq = JSON.parse(d.ld[0])["@graph"][1].mainEntity;
            verifica(faq.length >= 5 && faq.length <= 7 && faq.every(function (x) { return x.name && x.acceptedAnswer.text && x.acceptedAnswer.text.indexOf("<") === -1; }), "FAQ nel JSON-LD");
          } else {
            var b = JSON.parse(d.ld[0])["@graph"][0].itemListElement;
            verifica(b.length === 3 && b[2].item === d.canon && b[1].item === "https://syllabeo.com/it/rimario", p + ": briciole");
          }
          esito.jsonld++;
        } catch (e) { esito.errori.push(p + ": JSON-LD non valido: " + e.message); }
        d.link.forEach(function (h) { if (h[0] === "/" && ALTRE_CARTELLE.indexOf(h) === -1) visti[h] = p; });
        if (p !== "/it/rimario") {
          var n = await page.evaluate(function () { return document.querySelectorAll(".pagina-rime ul.rime")[0].parentNode.querySelectorAll("ul.rime li").length; });
          verifica(n >= 15, p + ": solo " + n + " rime nell'HTML");
        }
      }
    }
    // catture
    if (larghezza === 390) await page.goto(BASE + "/it/rime-con/amore", { waitUntil: "load" }), await page.screenshot({ path: path.join(CATTURE, "telefono-rime-con-amore.png"), fullPage: false });
    await page.goto(BASE + "/it/rimario", { waitUntil: "load" });
    await page.waitForFunction("window.Rimario && Rimario.pronto");
    await page.click("#parola"); await page.keyboard.type("amore", { delay: 20 });
    await page.waitForSelector("#risultati ul.rime li");
    await page.screenshot({ path: path.join(CATTURE, larghezza === 390 ? "telefono-rimario.png" : "computer-rimario.png"), fullPage: false });
    await page.screenshot({ path: path.join(CATTURE, larghezza === 390 ? "telefono-rimario-intera.png" : "computer-rimario-intera.png"), fullPage: true });
    var s = await page.evaluate(function () { return [document.documentElement.scrollWidth, document.documentElement.clientWidth]; });
    verifica(s[0] <= s[1] + 1, "scorrimento orizzontale con i risultati @" + larghezza + ": " + s);
    await ctx.close();
  }

  // collegamenti interni
  var elenco = Object.keys(visti);
  esito.collegamenti = elenco.length;
  elenco.forEach(function (h) { if (!trova(h)) { esito.collegamentiRotti++; esito.errori.push("collegamento rotto: " + h + " (in " + visti[h] + ")"); } });

  // ---------- lo strumento: 12 parole scritte con la tastiera (telefono)
  var ctx2 = await browser.newContext({ viewport: { width: 390, height: 844 } });
  var pg = await ctx2.newPage(), err2 = [];
  pg.on("console", function (m) { if (m.type() === "error") err2.push(m.text()); });
  pg.on("pageerror", function (e) { err2.push(String(e)); });
  await pg.goto(BASE + "/it/rimario", { waitUntil: "load" });
  await pg.waitForFunction("window.Rimario && Rimario.pronto");
  async function scrivi(w) {
    await pg.click("#parola"); await pg.keyboard.press("Control+A"); await pg.keyboard.press("Backspace");
    await pg.keyboard.type(w, { delay: 15 });
    await pg.waitForTimeout(260);
    return pg.evaluate(function () {
      var tutte = function () { return Array.prototype.map.call(document.querySelectorAll("#risultati ul.rime a"), function (a) { return a.textContent; }); };
      // apre tutti i «Mostra altre» delle rime perfette (non delle assonanze)
      var giri = 0, b;
      while (giri++ < 80 && (b = Array.prototype.filter.call(document.querySelectorAll("#risultati button.altre"), function (x) {
        var h = x.parentNode.previousElementSibling; return h && h.tagName === "H4"; })[0])) b.click();
      var perfette = [], ass = [], dove = perfette;
      Array.prototype.forEach.call(document.querySelector("#risultati").children, function (e) {
        if (e.tagName === "H3" && /Assonanze/.test(e.textContent)) dove = ass;
        if (e.classList.contains("gruppo")) Array.prototype.forEach.call(e.querySelectorAll("a"), function (a) { dove.push(a.textContent); });
      });
      var sc = document.querySelector("#scheda");
      return { perfette: perfette, assonanze: ass, sillabe: Array.prototype.map.call(sc.querySelectorAll(".sil"), function (x) { return x.textContent; }).join("-"),
        tonica: (sc.querySelector(".sil.ton") || {}).textContent, dati: (sc.querySelector(".dati") || {}).textContent || "", avviso: (sc.querySelector(".avviso") || {}).textContent || "",
        letture: Array.prototype.map.call(sc.querySelectorAll(".lett"), function (x) { return x.textContent; }), titolo: (document.querySelector("#risultati h3") || {}).textContent || "",
        nascosto: sc.hidden, gruppi: Array.prototype.map.call(document.querySelectorAll("#risultati h4"), function (x) { return x.textContent; }) };
    });
  }
  var PROVE = [
    ["amore", "a-mo-re", "mo", "piana", "-ore", ["cuore", "dolore", "fiore", "signore", "ambasciatore"], ["tavolo", "amore", "sapere", "sole"]],
    ["cuore", "cuo-re", "cuo", "piana", "-ore", ["amore", "fiore", "muore"], ["cure", "cuore"]],
    ["città", "cit-tà", "tà", "tronca", "-a", ["libertà", "verità", "papà", "sarà"], ["vita", "papa", "città"]],
    ["tavolo", "ta-vo-lo", "ta", "sdrucciola", "-avolo", ["diavolo", "cavolo"], ["solo", "volo", "tavolo"]],
    ["perché", "per-ché", "ché", "tronca", "-e", ["poiché", "caffè", "me", "tre"], ["perche", "piacere"]],
    ["farmacia", "far-ma-ci-a", "ci", "piana", "-ia", ["magia", "poesia", "allegria", "mia"], ["camicia", "storia"]],
    ["sole", "so-le", "so", "piana", "-ole", ["parole", "scuole", "vuole"], ["solo", "sale"]],
    ["mare", "ma-re", "ma", "piana", "-are", ["amare", "cantare", "altare"], ["mari", "prendere"]],
    ["bellissimo", "bel-lis-si-mo", "lis", "sdrucciola", "-issimo", ["grandissimo", "carissimo"], ["primo", "ultimo"]],
    ["vita", "vi-ta", "vi", "piana", "-ita", ["partita", "smarrita", "finita", "matita"], ["città", "vite"]],
    ["più", "più", "più", "monosillabo", "-u", ["giù", "tu", "virtù", "blu"], ["piu", "due"]],
    ["musica", "mu-si-ca", "mu", "sdrucciola", "-usica", [], ["amica", "fisica"]]
  ];
  for (var t of PROVE) {
    var r = await scrivi(t[0]);
    esito.parole++;
    var bene = r.sillabe === t[1] && r.tonica === t[2] && r.dati.indexOf(t[3]) !== -1 && r.dati.indexOf("rima in " + t[4]) !== -1 &&
      t[5].every(function (w) { return r.perfette.indexOf(w) !== -1; }) && t[6].every(function (w) { return r.perfette.indexOf(w) === -1; }) &&
      r.perfette.length === new Set(r.perfette).size && (t[5].length ? r.perfette.length >= 2 : r.perfette.length === 0);
    if (bene) esito.paroleOk++; else esito.errori.push("parola «" + t[0] + "»: " + JSON.stringify({ s: r.sillabe, t: r.tonica, d: r.dati, n: r.perfette.length,
      mancano: t[5].filter(function (w) { return r.perfette.indexOf(w) === -1; }), ditroppo: t[6].filter(function (w) { return r.perfette.indexOf(w) !== -1; }) }));
    if (t[0] === "amore") verifica(r.assonanze.indexOf("sole") !== -1 && r.assonanze.indexOf("cuore") === -1 && /2 sillabe/.test(r.gruppi[0]), "amore: assonanze e gruppi");
    if (t[0] === "musica") verifica(r.assonanze.length > 5, "musica: senza rime perfette ma con assonanze");
  }
  // omografi: ancora
  var a = await scrivi("ancora");
  verifica(a.letture.length === 2 && a.perfette.indexOf("signora") !== -1 && a.tonica === "co", "ancora: due letture, ancóra per prima");
  await pg.click("#scheda .lett:not(.attiva)"); await pg.waitForTimeout(100);
  var a2 = await pg.evaluate(function () { return { ton: document.querySelector("#scheda .sil.ton").textContent, dati: document.querySelector("#scheda .dati").textContent, n: document.querySelectorAll("#risultati h4").length }; });
  verifica(a2.ton === "an" && /sdrucciola/.test(a2.dati) && a2.n === 0, "ancora: scelta di àncora → " + JSON.stringify(a2));
  // parola sconosciuta: accento supposto, poi spostato toccando una sillaba
  var z = await scrivi("zorbalino");
  verifica(/supposto/.test(z.avviso) && /rima in -ino/.test(z.dati) && z.perfette.indexOf("bambino") !== -1, "parola sconosciuta: avviso e rime in -ino");
  await pg.click("#scheda .sil:nth-of-type(2)"); await pg.waitForTimeout(100);
  var z2 = await pg.evaluate(function () { return document.querySelector("#scheda .dati").textContent + " | " + document.querySelector("#scheda .avviso").textContent; });
  verifica(/sdrucciola/.test(z2) && /rima in -alino/.test(z2) && /scelto da te/.test(z2), "accento spostato dall'utente: " + z2);
  // senza accento scritto
  var c = await scrivi("citta");
  verifica(c.letture.indexOf("cit-TÀ") !== -1, "«citta» propone «città»: " + c.letture.join(","));
  // terminazione
  var te = await scrivi("-zione");
  verifica(/Parole in -zione/.test(te.titolo) && te.perfette.length > 300 && te.perfette.every(function (w) { return /zione$/.test(w); }), "terminazione -zione: " + te.perfette.length);
  // «Mostra altre»
  await scrivi("amore");
  await pg.goto(BASE + "/it/rimario?q=amore", { waitUntil: "load" });
  await pg.waitForSelector("#risultati ul.rime li");
  var prima = await pg.evaluate(function () { return document.querySelectorAll("#risultati ul.rime li").length; });
  await pg.click("#risultati button.altre");
  var dopo = await pg.evaluate(function () { return document.querySelectorAll("#risultati ul.rime li").length; });
  verifica(prima > 30 && prima < 260 && dopo > prima, "?q=amore e «Mostra altre»: " + prima + " → " + dopo);
  // clic su una rima: cerca quella parola
  await pg.click("#risultati ul.rime a"); await pg.waitForTimeout(150);
  verifica(await pg.evaluate(function () { return document.querySelector("#parola").value === "cuore" && /q=cuore/.test(location.search); }), "clic su una rima");
  verifica(err2.length === 0, "errori in console durante le prove: " + err2.join(" | "));
  await ctx2.close();

  // ---------- caricamento differito e stato di attesa
  var ctx3 = await browser.newContext({ viewport: { width: 390, height: 844 } });
  var p3 = await ctx3.newPage(), richieste = [], caricata = false;
  p3.on("request", function (r) { if (/rime_dict/.test(r.url())) richieste.push(caricata ? "dopo" : "prima"); });
  p3.on("load", function () { caricata = true; });
  await p3.route("**/rime_dict.js*", async function (route) { await new Promise(function (r) { setTimeout(r, 1500); }); route.continue(); });
  await p3.goto(BASE + "/it/rimario", { waitUntil: "load" });
  var html = fs.readFileSync(path.join(RADICE, "it", "rimario.html"), "utf8");
  verifica(html.indexOf("\"rime\":") === -1 && html.length < 120000, "i dati non sono nell'HTML (" + html.length + " byte)");
  await p3.click("#parola"); await p3.keyboard.type("amore", { delay: 10 }); await p3.waitForTimeout(200);
  var att = await p3.evaluate(function () { return { testo: document.querySelector("#risultati").textContent, giro: !!document.querySelector("#risultati .giro"), sil: document.querySelectorAll("#scheda .sil").length, pronto: Rimario.pronto }; });
  verifica(!att.pronto && att.giro && /Carico il rimario/.test(att.testo) && att.sil === 3, "stato di attesa: " + JSON.stringify(att));
  await p3.screenshot({ path: path.join(CATTURE, "telefono-attesa.png") });
  await p3.waitForSelector("#risultati ul.rime li", { timeout: 20000 });
  verifica(richieste.length === 1 && richieste[0] === "dopo", "rime_dict.js richiesto una volta, dopo il caricamento della pagina: " + richieste.join(","));
  verifica(await p3.evaluate(function () { return !document.querySelector("#risultati .giro") && document.querySelectorAll("#risultati ul.rime li").length > 30; }), "risultati dopo l'attesa");
  await ctx3.close();
  // errore di rete, poi «Riprova»
  var ctx4 = await browser.newContext({ viewport: { width: 390, height: 844 } });
  var p4 = await ctx4.newPage(), blocca = true;
  await p4.route("**/rime_dict.js*", function (route) { if (blocca) route.abort(); else route.continue(); });
  await p4.goto(BASE + "/it/rimario?q=amore", { waitUntil: "load" });
  await p4.waitForSelector("#risultati .avviso button");
  verifica(/Non riesco a caricare/.test(await p4.textContent("#risultati")), "messaggio di errore di rete");
  blocca = false; await p4.click("#risultati .avviso button");
  await p4.waitForSelector("#risultati ul.rime li", { timeout: 20000 });
  verifica(true, "riprova");
  await ctx4.close();

  await browser.close(); server.close();
  console.log(JSON.stringify({ pagine: esito.pagine, caricamenti: esito.caricamenti, erroriConsole: esito.console, sforamentiOrizzontali: esito.sforamenti,
    collegamentiInterniDiversi: esito.collegamenti, collegamentiRotti: esito.collegamentiRotti, jsonldValidi: esito.jsonld,
    paroleProvate: esito.parole, paroleGiuste: esito.paroleOk, altriControlli: esito.controlli, falliti: esito.errori.length }, null, 1));
  esito.errori.slice(0, 60).forEach(function (e) { console.log("ERRORE: " + e); });
  process.exit(esito.errori.length ? 1 : 0);
})().catch(function (e) { console.error(e); process.exit(2); });
