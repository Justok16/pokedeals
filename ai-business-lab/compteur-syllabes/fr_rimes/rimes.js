/* Dictionnaire de rimes français — moteur (aucune dépendance). Les données viennent de rimes_dict.js. */
(function (root) {
  "use strict";
  var VOY = "aiyuoOeE3295146";
  var B36 = "0123456789abcdefghijklmnopqrstuvwxyz";
  // Écriture lisible et alphabet phonétique international de chaque son.
  var LIS = { a: "a", i: "i", y: "u", u: "ou", o: "o", O: "o", e: "é", E: "è", "3": "e", "2": "eu", "9": "eu", "5": "in", "1": "un",
    "4": "an", "6": "on", j: "y", "8": "u", w: "ou", p: "p", b: "b", t: "t", d: "d", k: "k", g: "g", f: "f", v: "v", s: "s", z: "z",
    S: "ch", Z: "j", m: "m", n: "n", N: "gn", l: "l", R: "r", G: "ng" };
  var API = { a: "a", i: "i", y: "y", u: "u", o: "o", O: "ɔ", e: "e", E: "ɛ", "3": "ə", "2": "ø", "9": "œ", "5": "ɛ̃", "1": "œ̃",
    "4": "ɑ̃", "6": "ɔ̃", j: "j", "8": "ɥ", w: "w", p: "p", b: "b", t: "t", d: "d", k: "k", g: "ɡ", f: "f", v: "v", s: "s", z: "z",
    S: "ʃ", Z: "ʒ", m: "m", n: "n", N: "ɲ", l: "l", R: "ʁ", G: "ŋ" };
  var ORALES = "aiyuoOeE29";

  var D = null;          // { mots, q, n, c, f, parMot, parRime }
  var attente = [];

  function estVoy(c) { return VOY.indexOf(c) !== -1; }

  // Début de la rime dans une fin phonétique : la dernière voyelle pleine (ou le e de « le », « que » s'il est seul).
  function debutRime(q) {
    var i, schwa = -1;
    for (i = q.length - 1; i >= 0; i--) {
      if (q[i] === "3") { if (schwa < 0) schwa = i; } else if (estVoy(q[i])) return i;
    }
    return schwa < 0 ? 0 : schwa;
  }
  function partieRime(q) { return q.slice(debutRime(q)); }
  // Fin du mot telle qu'on l'affiche : la rime, précédée de sa semi-voyelle s'il y en a une (« oi » de roi, « ui » de nuit, « ion » de passion).
  function finAffichee(q) {
    var d = debutRime(q), s = d > 0 ? q[d - 1] : "";
    var semi = s === "w" || s === "8" || (s === "j" && (d === 1 || !estVoy(q[d - 2])));      // pas le y de « voyage »
    return q.slice(semi ? d - 1 : d);
  }

  function sonsCommuns(a, b) {
    var n = 0, la = a.length, lb = b.length;
    while (n < la && n < lb && a[la - 1 - n] === b[lb - 1 - n]) n++;
    return n;
  }
  function qualite(n) { return n >= 3 ? "riche" : n === 2 ? "suffisante" : n === 1 ? "pauvre" : null; }

  function charger(d) {
    var o = d.o.split(";"), q = d.q.split(";"), N = o.length, mots = new Array(N), parMot = Object.create(null),
      parRime = Object.create(null), prec = "", i, m, r;
    for (i = 0; i < N; i++) {
      m = prec.slice(0, B36.indexOf(o[i][0])) + o[i].slice(1);
      mots[i] = m; prec = m;
      if (parMot[m]) parMot[m].push(i); else parMot[m] = [i];
      r = partieRime(q[i]);
      if (parRime[r]) parRime[r].push(i); else parRime[r] = [i];
    }
    D = { mots: mots, q: q, n: d.n, c: d.c, f: d.f, parMot: parMot, parRime: parRime, total: d.mots, source: d.source };
    api.pret = true; api.total = d.mots;
    var a = attente; attente = [];
    for (i = 0; i < a.length; i++) a[i]();
  }
  function quandPret(f) { if (D) f(); else attente.push(f); }

  function entree(i) {
    var c = B36.indexOf(D.c[i]), q = D.q[i];
    return { mot: D.mots[i], q: q, rime: partieRime(q), n: +D.n[i], cat: c & 15, fem: !!(c & 16), tr: B36.indexOf(D.f[i]), approx: false };
  }

  // Dernier mot d'un texte, en minuscules, sans ligature ni ponctuation.
  function normalise(t) {
    t = String(t || "").toLowerCase().replace(/[’ʼ`´]/g, "'").replace(/œ/g, "oe").replace(/æ/g, "ae");
    var m = t.match(/[a-zàâäçéèêëîïôöùûüÿ]+(?:['-][a-zàâäçéèêëîïôöùûüÿ]+)*/g);
    return m ? m[m.length - 1] : "";
  }
  // « coeur » → « cœur » pour l'affichage.
  function ligature(m) {
    return m.replace(/oe(?=u|il)/g, "œ").replace(/^oe(?=[sdcnt])/, "œ").replace(/foet/g, "fœt");
  }

  function variantes(mot) {
    var m = normalise(mot), l = D.parMot[m], k;
    if (!l && m.indexOf("'") !== -1) { m = m.slice(m.lastIndexOf("'") + 1); l = D.parMot[m]; }
    if (!l && m.indexOf("-") !== -1) { k = m.slice(m.lastIndexOf("-") + 1); if (D.parMot[k]) { m = k; l = D.parMot[k]; } }
    if (l) return l.map(entree).sort(function (a, b) { return a.tr - b.tr; });
    return m ? [approche(m)] : [];
  }

  // Mot absent du lexique : on cherche les mots connus qui ont les mêmes dernières lettres (le plus de lettres possible)
  // et on prend leur fin phonétique la plus courante. Les sons d'avant la rime ne sont gardés que s'ils font l'unanimité.
  function approche(m) {
    var L, i, N = D.mots.length, fin, liste, w, fem = /(e|es|ë)$/.test(m) && m.length > 3;
    for (L = Math.min(m.length - 1, 7); L >= 1; L--) {
      fin = m.slice(-L); liste = [];
      for (i = 0; i < N; i++) { w = D.mots[i]; if (w.length >= L && w.slice(-L) === fin) liste.push(i); }
      if (liste.length >= 2 || (liste.length === 1 && L <= 2)) break;
    }
    if (!liste || !liste.length) return { mot: m, q: "", rime: "", n: 0, cat: 0, fem: fem, tr: 99, approx: true, inconnu: true };
    function vote(coupe) {
      var v = Object.create(null), best = null, k, q;
      for (k = 0; k < liste.length; k++) { q = coupe(D.q[liste[k]]); v[q] = (v[q] || 0) + 1; }
      for (q in v) if (!best || v[q] > v[best]) best = q;
      return { q: best, part: v[best] / liste.length };
    }
    var r = vote(partieRime), q = r.q, v1, v2, nf = 0;
    v1 = vote(function (x) { var d = debutRime(x); return partieRime(x) === r.q ? x.slice(Math.max(0, d - 1)) : "?"; });
    if (v1.q !== "?" && v1.part >= 0.8) {
      q = v1.q;
      v2 = vote(function (x) { return x.slice(-q.length) === q ? x : "?"; });
      if (v2.q !== "?" && v2.part >= 0.8) q = v2.q;
    }
    for (i = 0; i < liste.length; i++) if (B36.indexOf(D.c[liste[i]]) & 16) nf++;
    return { mot: m, q: q, rime: r.q, n: api.compteSyllabes ? api.compteSyllabes(m) : 0, cat: 0, fem: nf * 2 > liste.length, tr: 99,
      approx: true, lettres: fin };
  }

  // Rimes d'une prononciation. opt.genre : "m", "f" ou "" ; opt.cat : 1 nom, 2 verbe, 4 adjectif, 0 tout.
  function rimesDe(v, opt) {
    opt = opt || {};
    var out = { riche: [], suffisante: [], pauvre: [] }, l = D.parRime[v.rime] || [], i, k, c, s, e, vu = Object.create(null);
    for (k = 0; k < l.length; k++) {
      i = l[k];
      if (D.mots[i] === v.mot) continue;
      c = B36.indexOf(D.c[i]);
      if (opt.genre === "m" && (c & 16)) continue;
      if (opt.genre === "f" && !(c & 16)) continue;
      if (opt.cat && !(c & opt.cat)) continue;
      s = sonsCommuns(v.q, D.q[i]);
      e = { mot: D.mots[i], n: +D.n[i], tr: B36.indexOf(D.f[i]), sons: s, fem: !!(c & 16), cat: c & 15, double: D.parMot[D.mots[i]].length > 1 };
      if (vu[e.mot] && vu[e.mot].sons >= s) continue;       // même mot, deux catégories : on garde la meilleure rime
      vu[e.mot] = e;
      out[qualite(s)].push(e);
    }
    function tri(a, b) { return a.n - b.n || a.tr - b.tr || (a.mot < b.mot ? -1 : a.mot > b.mot ? 1 : 0); }
    out.riche.sort(tri); out.suffisante.sort(tri); out.pauvre.sort(tri);
    return out;
  }

  function chercher(mot, opt) {
    var vs = variantes(mot);
    return { mot: normalise(mot), connu: vs.length > 0 && !vs[0].approx, variantes: vs.map(function (v) {
      v.rimes = v.q ? rimesDe(v, opt) : { riche: [], suffisante: [], pauvre: [] };
      return v;
    }) };
  }

  // Deux mots riment-ils ? Renvoie la meilleure rime entre leurs prononciations.
  function compare(a, b) {
    var va = variantes(a), vb = variantes(b), best = { rime: false, sons: 0, qualite: null }, i, j, s;
    for (i = 0; i < va.length; i++) for (j = 0; j < vb.length; j++) {
      if (!va[i].q || va[i].rime !== vb[j].rime) continue;
      s = sonsCommuns(va[i].q, vb[j].q);
      if (s > best.sons) best = { rime: true, sons: s, qualite: qualite(s), a: va[i], b: vb[j] };
    }
    return best;
  }

  // Schéma de rimes d'une strophe : ["…jour", "…amour"] → "AA".
  function schema(vers) {
    var fins = [], out = "", i, j, l;
    for (i = 0; i < vers.length; i++) {
      l = -1;
      for (j = 0; j < fins.length; j++) if (compare(fins[j], vers[i]).rime) { l = j; break; }
      if (l < 0) { fins.push(vers[i]); l = fins.length - 1; }
      out += String.fromCharCode(65 + l);
    }
    return out;
  }

  // « uR » → « our » : écriture approchée, lisible sans connaître l'alphabet phonétique.
  function lisible(r) {
    var s = "", i, c, suiv;
    for (i = 0; i < r.length; i++) {
      c = r[i]; suiv = r[i + 1];
      if (c === "w" && suiv === "a") { s += "oi"; i++; }
      else if (c === "w" && suiv === "5") { s += "oin"; i++; }
      else if (c === "8" && suiv === "i") { s += "ui"; i++; }
      else if (c === "j" && suiv !== undefined && estVoy(suiv)) s += "i";
      else if (c === "j") s += i > 0 && r[i - 1] === "i" ? "lle" : "il";
      else if (c === "g" && suiv !== undefined && "ieE".indexOf(suiv) !== -1) s += "gu";
      else if (c === "k" && suiv !== undefined && "ieE".indexOf(suiv) !== -1) s += "qu";
      else if ((c === "n" || c === "m") && i > 0 && ORALES.indexOf(r[i - 1]) !== -1 && suiv === undefined) s += c + "e";
      else s += LIS[c] || c;
    }
    return s;
  }
  function phonetique(r) {
    var s = "", i;
    for (i = 0; i < r.length; i++) s += API[r[i]] || r[i];
    return s;
  }

  var api = { charger: charger, recevoir: charger, quandPret: quandPret, pret: false, total: 0, normalise: normalise, ligature: ligature,
    variantes: variantes, chercher: chercher, compare: compare, schema: schema, lisible: lisible, phonetique: phonetique,
    partieRime: partieRime, finAffichee: finAffichee, sonsCommuns: sonsCommuns, qualite: qualite, compteSyllabes: null };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Rimes = api;
})(typeof window !== "undefined" ? window : this);
