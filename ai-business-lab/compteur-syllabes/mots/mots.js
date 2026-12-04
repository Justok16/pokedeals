// Moteur des outils de mots : anagrammes, mots formés avec des lettres, mots à trous (type Wordle, Motus, mots fléchés).
// Sans dépendance. La liste de mots est classée du plus courant au plus rare : la position d'un mot est son rang,
// et tous les résultats sortent dans cet ordre. Les accents sont ignorés à la recherche (é = e, ç = c, ñ = n, œ = oe).
(function (root) {
  "use strict";
  var DIAC = /[̀-ͯ]/g, JOKERS = /[?*_.]/g, NB = 30, LET = /[a-z{|}~]/;
  var L = null, attente = [], DE = false;
  // En allemand, ä ö ü ß sont des lettres à part : en interne elles prennent les places { | } ~ (juste après z).
  var VERS = { "{": "ä", "|": "ö", "}": "ü", "~": "ß" };

  // « Œuf », « façade », « año » → « oeuf », « facade », « ano »
  function norm(s) {
    var t = String(s == null ? "" : s).toLowerCase();
    if (DE) t = t.replace(/ä/g, "{").replace(/ö/g, "|").replace(/ü/g, "}").replace(/ß/g, "~");
    else t = t.replace(/ß/g, "ss");
    return t.replace(/œ/g, "oe").replace(/æ/g, "ae").normalize("NFD").replace(DIAC, "");
  }
  function lettres(s) { return norm(s).replace(/[^a-z{|}~]/g, ""); }
  // Lettres internes → lettres affichables (« {pfel » → « äpfel »).
  function vers(s) { return String(s).replace(/[{|}~]/g, function (c) { return VERS[c]; }); }

  function charger(d) {
    DE = d.langue === "de";
    var brut = d.mots.split(" "), n = 0, i, j, w, k, c, N = brut.length, valide = /^[a-z{|}~]{2,15}$/;
    var mots = new Array(N), cles = new Array(N), longueur = new Uint8Array(N), nb = new Uint8Array(N * NB);
    for (i = 0; i < N; i++) {
      w = brut[i]; k = norm(w);
      if (!valide.test(k)) continue;
      mots[n] = w; cles[n] = k; longueur[n] = k.length;
      for (j = 0; j < k.length; j++) { c = k.charCodeAt(j) - 97; nb[n * NB + c]++; }
      n++;
    }
    L = { mots: mots.slice(0, n), cles: cles.slice(0, n), len: longueur.subarray(0, n), nb: nb.subarray(0, n * NB), n: n, langue: d.langue };
    api.pret = true; api.total = n;
    var a = attente; attente = [];
    for (i = 0; i < a.length; i++) a[i]();
  }
  function quandPret(f) { if (L) f(); else attente.push(f); }

  // Comptes de lettres d'une saisie : { c: [26], n: lettres, j: jokers }
  function analyse(saisie) {
    var brut = String(saisie == null ? "" : saisie), j = (brut.match(JOKERS) || []).length;
    var s = lettres(brut.replace(JOKERS, "")), c = new Array(NB), i;
    for (i = 0; i < NB; i++) c[i] = 0;
    for (i = 0; i < s.length; i++) c[s.charCodeAt(i) - 97]++;
    return { c: c, n: s.length, j: Math.min(j, 4), lettres: s };
  }

  // Mots qu'on peut former avec les lettres saisies. Un joker (?) remplace n'importe quelle lettre (4 au plus).
  // exact : mots qui utilisent toutes les lettres. partiels : { longueur: [rang…] }, du plus long au plus court.
  function anagrammes(saisie, options) {
    options = options || {};
    var a = analyse(saisie), total = a.n + a.j, mini = options.mini || 2;
    var res = { lettres: a.lettres, jokers: a.j, total: total, exact: [], partiels: {}, longueurs: [], nombre: 0 };
    if (!L || total < 2) return res;
    var N = L.n, nb = L.nb, len = L.len, i, k, base, manque, l, c = a.c;
    for (i = 0; i < N; i++) {
      l = len[i];
      if (l > total || l < mini) continue;
      base = i * NB; manque = 0;
      for (k = 0; k < NB; k++) {
        if (nb[base + k] > c[k]) { manque += nb[base + k] - c[k]; if (manque > a.j) break; }
      }
      if (manque > a.j) continue;
      if (l === total) res.exact.push(i);
      else { (res.partiels[l] || (res.partiels[l] = [])).push(i); }
      res.nombre++;
    }
    res.longueurs = Object.keys(res.partiels).map(Number).sort(function (x, y) { return y - x; });
    return res;
  }

  // Mots à trous. options : { modele: "a_e__" (_ ? . = lettre inconnue), mal: "_r___" (lettre présente mais pas à cette place),
  // contient: "rt" (lettres à avoir), exclut: "xyz", debut: "pa", fin: "er", longueur: 5 }
  function motif(options) {
    options = options || {};
    var modele = norm(options.modele || "").replace(/[^a-z{|}~_?.*]/g, ""), res = [];
    if (modele.indexOf("*") !== -1) modele = modele.replace(/\*/g, "_");
    var mal = norm(options.mal || "").replace(/[^a-z{|}~_?.*]/g, "").replace(/[?.*]/g, "_");
    var longueur = +options.longueur || modele.length || mal.length || 0;
    var debut = lettres(options.debut), fin = lettres(options.fin);
    var contient = lettres(options.contient), exclut = lettres(options.exclut);
    var i, j, k, w, ok, c, besoin = new Array(NB), exc = new Array(NB);
    for (k = 0; k < NB; k++) { besoin[k] = 0; exc[k] = 0; }
    var connues = {};
    for (j = 0; j < modele.length; j++) if (LET.test(modele[j])) { besoin[modele.charCodeAt(j) - 97]++; connues[modele[j]] = 1; }
    // Lettres « mal placées » : elles s'ajoutent aux lettres déjà trouvées (A vert + A jaune = deux A au moins).
    // « contient » fixe un minimum sur le mot entier : il ne s'ajoute à rien.
    var dansMal = new Array(NB), dansCont = new Array(NB);
    for (k = 0; k < NB; k++) { dansMal[k] = 0; dansCont[k] = 0; }
    for (j = 0; j < mal.length; j++) if (LET.test(mal[j])) { dansMal[mal.charCodeAt(j) - 97]++; connues[mal[j]] = 1; }
    for (j = 0; j < contient.length; j++) { dansCont[contient.charCodeAt(j) - 97]++; connues[contient[j]] = 1; }
    for (k = 0; k < NB; k++) besoin[k] = Math.max(besoin[k] + dansMal[k], dansCont[k]);
    for (j = 0; j < exclut.length; j++) if (!connues[exclut[j]]) exc[exclut.charCodeAt(j) - 97] = 1;
    if (!L) return res;
    var N = L.n, cles = L.cles, nb = L.nb, len = L.len, base;
    for (i = 0; i < N; i++) {
      if (longueur && len[i] !== longueur) continue;
      w = cles[i];
      if (debut && w.slice(0, debut.length) !== debut) continue;
      if (fin && w.slice(w.length - fin.length) !== fin) continue;
      ok = true;
      for (j = 0; j < modele.length && ok; j++) { c = modele[j]; if (LET.test(c) && w[j] !== c) ok = false; }
      if (!ok) continue;
      for (j = 0; j < mal.length && ok; j++) { c = mal[j]; if (LET.test(c) && w[j] === c) ok = false; }
      if (!ok) continue;
      base = i * NB;
      for (k = 0; k < NB; k++) { if (nb[base + k] < besoin[k] || (exc[k] && nb[base + k])) { ok = false; break; } }
      if (ok) res.push(i);
    }
    return res;
  }

  function mot(i) { return L.mots[i]; }
  function cle(i) { return L.cles[i]; }
  function liste(indices, max) {
    var out = [], n = Math.min(indices.length, max || indices.length), i;
    for (i = 0; i < n; i++) out.push(L.mots[indices[i]]);
    return out;
  }
  // Rang (0 = le plus courant) d'un mot saisi, ou -1.
  function rang(saisie) {
    var k = norm(saisie), i;
    if (!L) return -1;
    for (i = 0; i < L.n; i++) if (L.cles[i] === k) return i;
    return -1;
  }

  var api = { pret: false, total: 0, charger: charger, quandPret: quandPret, norm: norm, lettres: lettres, vers: vers, anagrammes: anagrammes,
    motif: motif, mot: mot, cle: cle, liste: liste, rang: rang, analyse: analyse };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Mots = api;
})(typeof window !== "undefined" ? window : this);
