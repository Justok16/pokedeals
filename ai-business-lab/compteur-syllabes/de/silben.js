/* Silbentrennung und Silbenzähler für das Deutsche — Rechenkern ohne Abhängigkeiten.
 *
 * Zwei getrennte Ergebnisse je Wort:
 *   silben : die Sprechsilben, wie man das Wort in der Standardaussprache spricht
 *            (A·bend zwei Silben, I·dee zwei, Na·tion zwei, Fa·mi·lie drei);
 *   trenn  : die Trennstellen am Zeilenende nach der amtlichen Regelung (§§ 107–113):
 *            Abend und Idee werden nicht getrennt (kein einzelner Vokalbuchstabe am Rand), Na-ti-on darf man trennen.
 * Methode, in dieser Reihenfolge:
 *   1. Wörterbuch (SilbenDaten.ausnahmen): Wörter, die das deutsche Wiktionary anders trennt oder anders ausspricht,
 *      als die Regeln es berechnen. Zeichen: « - » Trennstelle und Silbengrenze, « · » nur Silbengrenze,
 *      « ~ » nur Trennstelle (na-ti~on: man trennt ti-on, spricht aber eine Silbe).
 *   2. TeX-Trennmuster der Deutschsprachigen Trennmustermannschaft (hyph-de-1996, Version 2024-02-28, MIT-Lizenz),
 *      Algorithmus von F. M. Liang: sie finden vor allem die Fugen der Zusammensetzungen (Schiff-fahrt, Erd-öl, be-inhalten)
 *      und lassen unsichere Stellen aus.
 *   3. Silbenregeln innerhalb jedes Stücks: ein Konsonant kommt auf die neue Zeile, von mehreren der letzte (Kis-te, Fens-ter);
 *      ch, ck, sch, ph, th, rh bleiben zusammen (Zu-cker, Fla-sche); ei, ai, au, äu, eu, ie und Doppelvokale bilden einen Kern.
 *   4. Sprechsilben: unbetontes i vor a, o, u, ä, ö wird mit dem folgenden Vokal gesprochen (Na·tion, so·zial, Stu·dium).
 */
(function (root) {
  "use strict";
  var VOKALE = "aeiouyäöüéèêáàâíìîóòôúùû";
  var KERNE = ["aa", "ee", "oo", "ei", "ai", "ey", "ay", "au", "äu", "eu", "ie", "ou"];
  var EINHEITEN = ["sch", "ch", "ck", "ph", "th", "rh", "sh"];
  var muster = null, maxLaenge = 0, ausnahmen = null;

  function istVokal(c) { return !!c && VOKALE.indexOf(c) !== -1; }
  function hatVokal(t) { return /[aeiouyäöüéèêáàâíìîóòôúùû]/.test(t); }

  function laden(daten) {
    muster = new Map(); maxLaenge = 0; ausnahmen = new Map();
    String(daten.muster || "").split(/\s+/).forEach(function (t) {
      if (!t) return;
      var b = t.replace(/\d/g, ""), z = [], i, k = 0;
      for (i = 0; i <= b.length; i++) z.push(0);
      for (i = 0; i < t.length; i++) {
        var c = t[i];
        if (c >= "0" && c <= "9") z[k] = +c; else k++;
      }
      muster.set(b, z);
      if (b.length > maxLaenge) maxLaenge = b.length;
    });
    String(daten.ausnahmen || "").split(/\s+/).forEach(function (t) {
      if (t) ausnahmen.set(t.replace(/[-·~]/g, ""), t);
    });
    return Silben;
  }
  function geladen() { return muster !== null && muster.size > 0; }

  // Liang: Positionen i (2 … n-2), vor denen die Muster eine Trennung erlauben.
  function liang(w) {
    if (!muster || !muster.size) return [];
    var s = "." + w + ".", n = s.length, v = new Array(n + 1).fill(0), i, j, k, p;
    for (i = 0; i < n; i++) {
      for (j = i + 1; j <= Math.min(n, i + maxLaenge); j++) {
        p = muster.get(s.slice(i, j));
        if (p) for (k = 0; k < p.length; k++) if (p[k] > v[i + k]) v[i + k] = p[k];
      }
    }
    var r = [];
    for (i = 2; i <= w.length - 2; i++) if (v[i + 1] % 2) r.push(i);
    return r;
  }

  // Silbenkerne eines Stücks: Liste [anfang, ende) der Vokalgruppen, die je eine Silbe tragen.
  function kerne(w, wortEnde) {
    var k = [], i = 0, n = w.length;
    while (i < n) {
      var c = w[i];
      if (c === "y" && istVokal(w[i + 1])) { i++; continue; }            // Yacht, Boykott: y vor Vokal ist Konsonant
      if (c === "u" && i > 0 && w[i - 1] === "q") { i++; continue; }      // qu
      if (!istVokal(c)) { i++; continue; }
      var zwei = w.substr(i, 2), l = 1;
      if (KERNE.indexOf(zwei) !== -1) l = 2;
      // Me-lo-di-en, Stu-di-en: -ien am Wortende nach Konsonant hat zwei Silben (nicht schien, Wien)
      if (zwei === "ie" && wortEnde && i + 3 === n && w[i + 2] === "n" && i >= 1 && !istVokal(w[i - 1]) && "hw".indexOf(w[i - 1]) === -1 && n >= 4) l = 1;
      // I-de-en, Fe-en, Ar-me-en: -een am Wortende hat zwei Silben
      if (zwei === "ee" && wortEnde && i + 3 === n && w[i + 2] === "n") l = 1;
      k.push([i, i + l]); i += l;
    }
    return k;
  }

  // Konsonanteneinheiten zwischen a und b: [[anfang, ende), …]
  function einheiten(w, a, b) {
    var e = [], i = a;
    while (i < b) {
      var l = 1, j;
      for (j = 0; j < EINHEITEN.length; j++) {
        var x = EINHEITEN[j];
        if (w.substr(i, x.length) === x && i + x.length <= b) { l = x.length; break; }
      }
      e.push([i, i + l]); i += l;
    }
    return e;
  }

  // Silbengrenzen innerhalb eines Stücks (Positionen relativ zum Stück).
  function regelGrenzen(w, wortEnde) {
    var k = kerne(w, wortEnde), g = [], i;
    for (i = 0; i + 1 < k.length; i++) {
      var a = k[i][1], b = k[i + 1][0];
      if (w[b - 1] === "u" && w[b - 2] === "q") b -= 2;                    // qu bleibt beim folgenden Vokal (Bou-tique)
      if (a === b) { g.push(a); continue; }                              // Hiat: The-a-ter
      var e = einheiten(w, a, b);
      // Vorsilbe ge-/be- vor Konsonant + l oder r: ge-bracht, be-kla-gen (nicht geb-racht)
      if (i === 0 && a === 2 && /^[gb]e$/.test(w.slice(0, 2)) && /^(sch|[bdfgkpt])[lr]$/.test(w.slice(a, b))) { g.push(a); continue; }
      g.push(e[e.length - 1][0]);                                         // der letzte Konsonant kommt auf die neue Zeile
    }
    return g;
  }

  // Alle Silbengrenzen nach Muster und Regeln (Rechtschreibsilben, einschließlich A|bend).
  function berechnet(w) {
    var stuecke = [], von = 0, g = [];
    liang(w).forEach(function (p) { stuecke.push([von, p]); von = p; });
    stuecke.push([von, w.length]);
    var sauber = [];                                                     // ein Stück ohne Vokal wird angehängt
    stuecke.forEach(function (s) {
      var letzt = sauber[sauber.length - 1];
      if (letzt && (!hatVokal(w.slice(s[0], s[1])) || !hatVokal(w.slice(letzt[0], letzt[1])))) letzt[1] = s[1];
      else sauber.push(s.slice());
    });
    var nurSilbe = {};
    sauber.forEach(function (s, j) {
      if (j) g.push(s[0]);
      regelGrenzen(w.slice(s[0], s[1]), s[1] === w.length).forEach(function (p) {
        g.push(s[0] + p);
        // ein einzelner Vokal am Anfang oder Ende eines Wortteils wird nicht abgetrennt (gegen-über, er-obern, re-agieren)
        // (Fuge erkannt: das Stück beginnt mit einem Vokal und das vorige endet mit einem Konsonanten)
        if (p === 1 && j && istVokal(w[s[0]]) && !istVokal(w[s[0] - 1])) nurSilbe[s[0] + p] = 1;
      });
    });
    g.nurSilbe = nurSilbe;
    return g;
  }

  // Sprechsilben aus den Rechtschreibsilben: unbetontes i vor a, o, u, ä, ö gehört zur folgenden Silbe (Na·tion, so·zial).
  function gesprochen(w, grenzen) {
    var raus = {};
    grenzen.forEach(function (p, j) {
      var links = w.slice(j ? grenzen[j - 1] : 0, p);
      if (j === 0 || links.length < 2) return;                          // nicht in der ersten Silbe (Bi-o-lo-gie, Di-ät)
      if (links[links.length - 1] === "i" && !istVokal(links[links.length - 2]) && "aouäö".indexOf(w[p]) !== -1) raus[p] = 1;
    });
    return grenzen.filter(function (p) { return !raus[p]; });
  }

  // Ein Wort ohne Bindestrich: {wort, silben[], trenn[], n, quelle}
  function wort(original) {
    var w = original.toLowerCase(), silbe, trenn, quelle;
    if (!hatVokal(w)) return { wort: original, silben: [original], trenn: [], n: 0, quelle: "regeln" };
    var a = ausnahmen && ausnahmen.get(w);
    if (a) {
      silbe = []; trenn = []; var pos = 0;
      for (var i = 0; i < a.length; i++) {
        var c = a[i];
        if (c === "-") { silbe.push(pos); trenn.push(pos); }
        else if (c === "·") silbe.push(pos);
        else if (c === "~") trenn.push(pos);
        else pos++;
      }
      quelle = "wörterbuch";
    } else {
      var g = berechnet(w);
      trenn = g.filter(function (p) { return p > 1 && p < w.length - 1 && !g.nurSilbe[p]; });
      silbe = gesprochen(w, g);
      quelle = "regeln";
    }
    var silben = [], von = 0;
    silbe.forEach(function (p) { silben.push(original.slice(von, p)); von = p; });
    silben.push(original.slice(von));
    return { wort: original, silben: silben, trenn: trenn, n: silben.length, quelle: quelle };
  }

  // Wort mit Bindestrichen (E-Mail-Adresse): Teile einzeln; am Bindestrich darf man immer trennen.
  function wortMitBindestrich(original) {
    var teile = original.split("-").filter(Boolean);
    if (teile.length < 2) return wort(original);
    var gruppen = teile.map(wort), n = 0, silben = [];
    gruppen.forEach(function (g, i) { n += g.n; silben = silben.concat(g.silben.map(function (s, j) { return (i && !j ? "-" : "") + s; })); });
    return { wort: original, silben: silben, trenn: [], n: n, teile: gruppen,
             quelle: gruppen.every(function (g) { return g.quelle === "wörterbuch"; }) ? "wörterbuch" : "regeln" };
  }

  // "Sil-ben-tren-nung": das Wort mit seinen Trennstellen.
  function trennform(r, zeichen) {
    zeichen = zeichen || "-";
    if (r.teile) return r.teile.map(function (g) { return trennform(g, zeichen); }).join("-");
    var w = r.wort, out = "", von = 0;
    r.trenn.slice().sort(function (a, b) { return a - b; }).forEach(function (p) { out += w.slice(von, p) + zeichen; von = p; });
    return out + w.slice(von);
  }
  // "A·bend": das Wort in Sprechsilben.
  function silbenform(r, zeichen) {
    zeichen = zeichen || "·";
    if (r.teile) return r.teile.map(function (g) { return silbenform(g, zeichen); }).join("-");
    return r.silben.join(zeichen);
  }

  var WORT = /[A-Za-zÄÖÜäöüßÀ-ÖØ-öø-ÿ]+(?:-[A-Za-zÄÖÜäöüßÀ-ÖØ-öø-ÿ]+)*/g;
  function woerter(zeile) { return zeile.match(WORT) || []; }
  function zeile(z) {
    var ws = woerter(z).map(wortMitBindestrich), t = 0;
    ws.forEach(function (r) { t += r.n; });
    return { woerter: ws, gesamt: t };
  }
  function text(s) {
    var zeilen = String(s).split(/\r?\n/).map(zeile), t = 0, w = 0;
    zeilen.forEach(function (z) { t += z.gesamt; w += z.woerter.length; });
    return { zeilen: zeilen, gesamt: t, woerter: w };
  }
  function name(n) {
    return ["", "einsilbig", "zweisilbig", "dreisilbig", "viersilbig", "fünfsilbig", "sechssilbig", "siebensilbig", "achtsilbig"][n] || n + "-silbig";
  }

  var Silben = { laden: laden, geladen: geladen, wort: wortMitBindestrich, trennform: trennform, silbenform: silbenform,
                 zeile: zeile, text: text, name: name,
                 _liang: function (w) { return liang(w.toLowerCase()); },
                 _berechnet: function (w) { return berechnet(w.toLowerCase()); },
                 _regel: function (w, ende) { return regelGrenzen(w.toLowerCase(), ende !== false); },
                 _gesprochen: function (w, g) { return gesprochen(w.toLowerCase(), g); } };
  if (typeof module !== "undefined" && module.exports) module.exports = Silben;
  else root.Silben = Silben;
})(this);
