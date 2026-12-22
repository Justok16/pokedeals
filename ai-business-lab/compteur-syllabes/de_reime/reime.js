/* Deutsches Reimwörterbuch — Rechenkern ohne Abhängigkeiten.
 * Ein Reim beginnt beim Vokal der letzten betonten Silbe: Herz [hɛʁts] → ɛʁts, Liebe [ˈliːbə] → iːbə,
 * Sonnenschein [ˈzɔnənˌʃaɪ̯n] → aɪ̯n. Die Aussprache stammt aus dem deutschen Wiktionary (Daten in reime_dict.js).
 *   reine Reime   : gleiche Laute ab diesem Vokal, Vokallänge eingeschlossen (Herz – Schmerz, Liebe – Diebe);
 *   unreine Reime : gleiche Laute bis auf die Rundung der Vokale (ü/i, ö/e, eu/ei) und langes ä/e (Glück – Blick, Bären – Beeren).
 * Identische Reime (Schein – Sonnenschein, Herz – Lebkuchenherz) werden nicht angezeigt.
 */
(function (root) {
  "use strict";
  var gruppen = null, index = null, nah = null, R = { pronto: false };

  function naheForm(k) {
    return k.replace(/ɔʏ̯/g, "aɪ̯").replace(/yː/g, "iː").replace(/ʏ/g, "ɪ").replace(/y/g, "i")
            .replace(/øː/g, "eː").replace(/ø/g, "e").replace(/œ/g, "ɛ").replace(/ɛː/g, "eː");
  }
  function sauber(s) { return String(s || "").trim().replace(/[’'`´]/g, "").replace(/[^A-Za-zÄÖÜäöüßÀ-ÖØ-öø-ÿ-]/g, "").replace(/^-+|-+$/g, ""); }

  function laden(d) {
    gruppen = new Map(); index = new Map(); nah = new Map();
    d.daten.split("\n").forEach(function (zeile) {
      var t = zeile.indexOf("\t"), k = zeile.slice(0, t), liste = [];
      zeile.slice(t + 1).split(" ").forEach(function (x) {
        var alt = x.slice(-1) === "*"; if (alt) x = x.slice(0, -1);
        var m = /^(.*?)(\d+)([a-z])$/.exec(x); if (!m) return;
        var e = { w: m[1], n: +m[2], k: k, alt: alt, f: m[3] };
        liste.push(e);
        var l = m[1].toLowerCase(), v = index.get(l);
        if (!v) index.set(l, v = []);
        v.push(e);
      });
      gruppen.set(k, liste);
      var nk = naheForm(k);
      if (!nah.has(nk)) nah.set(nk, []);
      nah.get(nk).push(k);
    });
    R.woerter = d.woerter; R.pronto = true;
    return R;
  }

  // Lesarten eines Wortes: [{w, n, k, alt}] — leer, wenn das Wort unbekannt ist.
  function lesarten(eingabe) {
    var w = sauber(eingabe).toLowerCase();
    if (!w || !index) return [];
    var v = (index.get(w) || []).slice();
    v.sort(function (a, b) { return (a.alt ? 1 : 0) - (b.alt ? 1 : 0); });
    return v;
  }
  // Unbekanntes Wort: das längste bekannte Wort, auf das es endet (Liebeskummerherz → Herz), mindestens 3 Buchstaben.
  function ableiten(eingabe) {
    var w = sauber(eingabe).toLowerCase().replace(/^.*-/, "");
    if (!index) return null;
    for (var i = 1; i <= w.length - 3; i++) {
      var v = index.get(w.slice(i));
      if (v) return { basis: v.filter(function (e) { return !e.alt; })[0] || v[0], rest: w.slice(0, i) };
    }
    return null;
  }

  function identisch(a, b) {                       // Schein – Sonnenschein: identischer Reim
    a = a.toLowerCase(); b = b.toLowerCase();
    return a === b || (a.length > b.length ? a.slice(-b.length) === b : b.slice(-a.length) === a);
  }

  // Reine Reime auf den Reimteil k, ohne das Wort selbst: [{n, woerter:[…]}] nach Silbenzahl
  function reine(k, eigen) {
    var g = gruppen && gruppen.get(k);
    if (!g) return [];
    var nach = {}, gesehen = {};
    g.forEach(function (e) {
      var l = e.w.toLowerCase();
      if (gesehen[l] || (eigen && identisch(e.w, eigen))) return;
      gesehen[l] = 1;
      (nach[e.n] = nach[e.n] || []).push(e.w);
    });
    return Object.keys(nach).map(Number).sort(function (a, b) { return a - b; }).map(function (n) { return { n: n, woerter: nach[n] }; });
  }
  // Unreine Reime: andere Reimteile mit derselben „nahen“ Form, nach Häufigkeit gemischt
  function unreine(k, eigen, max) {
    var andere = (nah && nah.get(naheForm(k))) || [], aus = [], gesehen = {};
    andere.forEach(function (k2) {
      if (k2 === k) return;
      gruppen.get(k2).forEach(function (e) {
        var l = e.w.toLowerCase();
        if (gesehen[l] || (eigen && identisch(e.w, eigen))) return;
        gesehen[l] = 1; aus.push(e);
      });
    });
    // stabil nach Häufigkeitsklasse (a = sehr häufig): innerhalb einer Klasse bleibt die Reihenfolge der Wortliste
    aus = aus.map(function (e, i) { return [e, i]; }).sort(function (a, b) { return a[0].f < b[0].f ? -1 : a[0].f > b[0].f ? 1 : a[1] - b[1]; });
    return aus.map(function (x) { return x[0].w; }).slice(0, max || 1e9);
  }
  function anzahl(gs) { var t = 0; gs.forEach(function (g) { t += g.woerter.length; }); return t; }

  R.laden = laden; R.lesarten = lesarten; R.ableiten = ableiten; R.reine = reine; R.unreine = unreine;
  R.anzahl = anzahl; R.naheForm = naheForm; R.sauber = sauber;
  if (typeof module !== "undefined" && module.exports) module.exports = R;
  else root.Reime = R;
})(this);
