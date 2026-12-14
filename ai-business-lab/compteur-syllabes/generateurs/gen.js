// Calculs des outils : pourcentages, nombres au hasard, dés, mots de passe, roue. Sans dépendance.
// Le hasard vient de crypto.getRandomValues (navigateur ou Node), jamais de Math.random, et les tirages sont sans biais
// (tirage par rejet). Chaque fonction qui tire au hasard accepte un générateur `rand32` (entiers de 32 bits) pour les tests.
(function (racine) {
  "use strict";

  // ---------------------------------------------------------------- hasard
  var source = null, reserve = null, position = 0;
  function rand32Defaut() {
    if (!source) {
      var c = (typeof crypto !== "undefined" && crypto.getRandomValues) ? crypto : null;
      if (!c && typeof require !== "undefined") { try { c = require("crypto").webcrypto; } catch (e) { c = null; } }
      if (!c) throw new Error("pas de générateur aléatoire sûr");
      source = c;
    }
    if (!reserve || position >= reserve.length) { reserve = new Uint32Array(64); source.getRandomValues(reserve); position = 0; }
    return reserve[position++];
  }
  // Entier uniforme de 0 à n - 1 (n entier, au plus 2^32), par rejet : aucune valeur n'est favorisée.
  function entierMax(n, rand32) {
    rand32 = rand32 || rand32Defaut;
    if (!(n >= 1) || n > 4294967296 || n !== Math.floor(n)) throw new Error("n doit être un entier de 1 à 2^32");
    if (n === 1) return 0;
    var limite = Math.floor(4294967296 / n) * n, x;
    do { x = rand32() >>> 0; } while (x >= limite);
    return x % n;
  }

  // ---------------------------------------------------------------- saisie de nombres
  // « 12,5 » « 12.5 » « 1 234,5 » « 1.234,5 » « 1,234.5 » « −3 » « +4 ». Un seul séparateur, une seule fois : c'est la virgule décimale.
  // Le même séparateur plusieurs fois, ou les deux séparateurs ensemble : ce sont des milliers, à condition que les groupes aient trois chiffres
  // (« 1,5,5 » et « 1.2.3,4 » sont refusés plutôt que devinés).
  // Second argument facultatif : le séparateur décimal de la langue ("," ou "."). Il ne sert qu'au cas ambigu d'un séparateur unique suivi de
  // trois chiffres (« 1.234 » vaut 1234 pour un lecteur allemand, « 1,234 » vaut 1234 pour un lecteur anglais).
  function parseNombre(s, sepDec) {
    if (s == null) return NaN;
    var t = String(s).replace(/[\s\u00a0\u202f\u2009'\u2019]/g, "").replace(/[\u2212\u2013]/g, "-");
    if (!/^[+-]?[\d.,]+$/.test(t) || !/\d/.test(t)) return NaN;
    var signe = 1;
    if (t[0] === "-") { signe = -1; t = t.slice(1); } else if (t[0] === "+") t = t.slice(1);
    var nv = (t.match(/,/g) || []).length, np = (t.match(/\./g) || []).length;
    if (sepDec && nv + np === 1) {
      var autre = sepDec === "," ? "." : ",", idx = t.indexOf(autre);
      if (idx > 0 && /^[1-9]\d{0,2}$/.test(t.slice(0, idx)) && /^\d{3}$/.test(t.slice(idx + 1))) { t = t.replace(autre, ""); nv = np = 0; }
    }
    function milliers(entier, sep) { return new RegExp("^\\d{1,3}(\\" + sep + "\\d{3})+$").test(entier); }
    if (nv && np) {
      var dec = t.lastIndexOf(",") > t.lastIndexOf(".") ? "," : ".", mil = dec === "," ? "." : ",", parts = t.split(dec);
      if (parts.length !== 2 || !/^\d*$/.test(parts[1]) || !milliers(parts[0], mil)) return NaN;
      t = parts[0].split(mil).join("") + "." + parts[1];
    } else if (nv > 1 || np > 1) {
      var sep = nv > 1 ? "," : ".";
      if (!milliers(t, sep)) return NaN;
      t = t.split(sep).join("");
    } else if (nv === 1) t = t.replace(",", ".");
    var v = parseFloat(t);
    return isFinite(v) ? (v === 0 ? 0 : signe * v) : NaN;
  }

  // Écriture d'un nombre avec au plus `max` décimales, sans zéros inutiles.
  function formater(v, locale, max) {
    if (typeof v !== "number" || !isFinite(v)) return "—";
    max = max == null ? 4 : max;
    var p = Math.pow(10, max), a = Math.abs(v), r;
    if (!(a * p < 1e15)) r = a;   // trop grand pour avoir des décimales fiables
    else r = Math.round(Number((a * p).toPrecision(15))) / p;   // arrondi symétrique, sans bruit de virgule flottante
    return (r !== 0 && v < 0 ? "-" : "") + r.toLocaleString(locale || "fr-FR", { maximumFractionDigits: max });
  }

  // ---------------------------------------------------------------- pourcentages
  var pct = {
    // x % de y
    partDe: function (x, y) { return x * y / 100; },
    // x représente quel pourcentage de y
    quelPourcentage: function (x, y) { return y === 0 ? NaN : x / y * 100; },
    // évolution en % de a à b
    evolution: function (a, b) { return a === 0 ? NaN : (b - a) / Math.abs(a) * 100; },
    // y augmenté (+1) ou diminué (-1) de x %
    appliquer: function (y, x, sens) { return y * (1 + sens * x / 100); },
    // valeur de départ si b est le résultat d'une hausse (+1) ou d'une baisse (-1) de x %
    retrouver: function (b, x, sens) { var f = 1 + sens * x / 100; return f === 0 ? NaN : b / f; },
    // baisse nécessaire pour annuler une hausse de x %, et réciproquement
    inverse: function (x, sens) { var f = 1 + sens * x / 100; return f === 0 ? NaN : (1 / f - 1) * 100; }
  };

  // ---------------------------------------------------------------- nombres au hasard
  // n nombres de min à max (entiers ou avec `decimales` décimales). Sans doublon si `unique`.
  function nombresAleatoires(o, rand32) {
    var min = o.min, max = o.max, n = o.nombre, dec = o.decimales || 0, unique = !!o.unique, tri = !!o.tri;
    if (typeof min !== "number" || typeof max !== "number" || !isFinite(min) || !isFinite(max)) return { erreur: "nombres" };
    if (min > max) { var t = min; min = max; max = t; }
    if (!(n >= 1) || n > 1000 || n !== Math.floor(n)) return { erreur: "quantite" };
    if (!(dec >= 0) || dec > 6 || dec !== Math.floor(dec)) return { erreur: "decimales" };
    var echelle = Math.pow(10, dec), bas = Math.ceil(min * echelle - 1e-9), haut = Math.floor(max * echelle + 1e-9);
    if (Math.abs(bas) > 9007199254740991 || Math.abs(haut) > 9007199254740991) return { erreur: "trop_grand" };
    var taille = haut - bas + 1;
    if (taille < 1) return { erreur: "intervalle" };
    if (taille > 4294967296) return { erreur: "trop_grand" };
    if (unique && n > taille) return { erreur: "pas_assez", disponible: taille };
    var out = [], vus = Object.create(null), v, i;
    if (unique && n * 3 > taille) {
      // mélange partiel (Fisher-Yates) quand on demande une grande part de l'intervalle (alors taille < 3 000)
      var pool = new Array(taille);
      for (i = 0; i < taille; i++) pool[i] = bas + i;
      for (i = 0; i < n; i++) {
        var j = i + entierMax(taille - i, rand32), tmp = pool[i]; pool[i] = pool[j]; pool[j] = tmp;
        out.push(pool[i]);
      }
    } else {
      while (out.length < n) {
        v = bas + entierMax(taille, rand32);
        if (unique) { if (vus[v]) continue; vus[v] = 1; }
        out.push(v);
      }
    }
    out = out.map(function (x) { return dec ? x / echelle : (x === 0 ? 0 : x); });
    if (tri) out.sort(function (a, b) { return a - b; });
    var somme = out.reduce(function (s, x) { return s + x; }, 0);
    return { valeurs: out, somme: dec ? Math.round(somme * echelle) / echelle : somme, taille: taille };
  }

  // ---------------------------------------------------------------- dés
  function lancerDes(nombre, faces, rand32) {
    if (!(nombre >= 1) || nombre > 100 || nombre !== Math.floor(nombre)) return { erreur: "nombre" };
    if (!(faces >= 2) || faces > 1000 || faces !== Math.floor(faces)) return { erreur: "faces" };
    var vals = [], i, s = 0;
    for (i = 0; i < nombre; i++) { var v = 1 + entierMax(faces, rand32); vals.push(v); s += v; }
    return { valeurs: vals, total: s, min: nombre, max: nombre * faces };
  }

  // ---------------------------------------------------------------- mots de passe
  var CLASSES = {
    minuscules: "abcdefghijklmnopqrstuvwxyz",
    majuscules: "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
    chiffres: "0123456789",
    symboles: "!@#$%^&*()-_=+[]{};:,.?/"
  };
  var AMBIGUS = /[Il1O0o|`'"]/g;
  function jeuCaracteres(o) {
    var ens = [], k;
    for (k in CLASSES) if (o[k]) {
      var c = CLASSES[k];
      if (o.sansAmbigus) c = c.replace(AMBIGUS, "");
      if (c) ens.push(c);
    }
    return ens;
  }
  // Un mot de passe de `longueur` caractères tirés au hasard, sans biais, dans l'ensemble des familles choisies, avec au moins un caractère de
  // chaque famille. On tire sans contrainte puis on recommence tant qu'une famille manque : tous les mots valables sont alors équiprobables, et
  // l'entropie est exactement le log2 de leur nombre.
  function motDePasse(o, rand32) {
    var longueur = o.longueur, ens = jeuCaracteres(o);
    if (!ens.length) return { erreur: "familles" };
    if (!(longueur >= ens.length) || longueur > 128 || longueur !== Math.floor(longueur)) return { erreur: "longueur" };
    var tout = ens.join(""), essai, i, k, out, present;
    for (essai = 0; essai < 100000; essai++) {
      out = []; present = 0;
      for (i = 0; i < longueur; i++) out.push(tout[entierMax(tout.length, rand32)]);
      for (k = 0; k < ens.length; k++) {
        for (i = 0; i < longueur; i++) if (ens[k].indexOf(out[i]) >= 0) { present++; break; }
      }
      if (present === ens.length) {
        return { mot: out.join(""), taille: tout.length, familles: ens.length,
                 entropie: entropieContrainte(longueur, ens.map(function (e) { return e.length; })) };
      }
    }
    return { erreur: "tirage" };
  }
  // Bits d'entropie d'un tirage uniforme de `longueur` caractères parmi `taille`, sans contrainte.
  function entropie(longueur, taille) { return taille > 1 ? longueur * Math.log(taille) / Math.LN2 : 0; }
  // Bits d'entropie d'un tirage uniforme parmi les mots de `longueur` caractères qui contiennent au moins un caractère de chacune des familles
  // (de tailles `tailles`, sans caractère commun). Nombre de ces mots, par inclusion-exclusion : somme sur les sous-ensembles S de familles de
  // (-1)^|S| × (total - taille des familles de S)^longueur.
  function entropieContrainte(longueur, tailles) {
    var total = tailles.reduce(function (s, x) { return s + x; }, 0), k = tailles.length, masque, i, retire, bits, compte = 0;
    if (total < 2) return 0;
    for (masque = 0; masque < (1 << k); masque++) {
      retire = 0; bits = 0;
      for (i = 0; i < k; i++) if (masque & (1 << i)) { retire += tailles[i]; bits++; }
      compte += (bits % 2 ? -1 : 1) * Math.pow(total - retire, longueur);
    }
    return compte > 1 ? Math.log(compte) / Math.LN2 : 0;
  }
  function niveau(bits) { return bits < 40 ? 0 : bits < 60 ? 1 : bits < 80 ? 2 : 3; }

  // ---------------------------------------------------------------- roue
  // La roue tourne dans le sens des aiguilles d'une montre. Au repos (angle 0), la part i occupe de i * part à (i + 1) * part,
  // mesuré depuis le haut, et le repère est en haut. Pour que le repère tombe sur la part `gagnant`, à la fraction `f` de sa largeur :
  function angleFinal(gagnant, n, f, tours) {
    var part = 2 * Math.PI / n;
    return tours * 2 * Math.PI - (gagnant + f) * part;
  }
  // Part sous le repère quand la roue est tournée de `angle`.
  function partSousRepere(angle, n) {
    var part = 2 * Math.PI / n, a = (((-angle) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
    return Math.min(n - 1, Math.floor(a / part));
  }
  function tirerRoue(n, rand32) {
    if (!(n >= 1) || n !== Math.floor(n)) return { erreur: "n" };
    var gagnant = entierMax(n, rand32), f = 0.15 + 0.7 * (entierMax(1000, rand32) / 1000), tours = 5 + entierMax(3, rand32);
    return { gagnant: gagnant, fraction: f, tours: tours, angle: angleFinal(gagnant, n, f, tours) };
  }
  // Une entrée par ligne, sans lignes vides, 100 au plus.
  function lignes(texte) {
    return String(texte || "").split(/\r\n|\r|\n/).map(function (s) { return s.trim(); }).filter(Boolean).slice(0, 100);
  }

  // ---------------------------------------------------------------- IMC (adultes, catégories de l'OMS)
  // Poids en kg et taille en cm (ou en livres et en pouces si `imperial`). Catégorie lue sur la valeur arrondie à une décimale, comme elle est affichée :
  // 0 maigreur sévère (< 16), 1 modérée (16 à 16,9), 2 légère (17 à 18,4), 3 normale (18,5 à 24,9), 4 surpoids (25 à 29,9),
  // 5 obésité de classe I (30 à 34,9), 6 classe II (35 à 39,9), 7 classe III (40 et plus).
  function imc(poids, taille, imperial) {
    if (typeof poids !== "number" || typeof taille !== "number" || !isFinite(poids) || !isFinite(taille)) return { erreur: "nombres" };
    var kg = imperial ? poids * 0.45359237 : poids, m = imperial ? taille * 0.0254 : taille / 100;
    if (kg < 20 || kg > 400) return { erreur: "poids" };
    if (m < 1 || m > 2.5) return { erreur: "taille" };
    var v = kg / (m * m), r = Math.round(Number((v * 10).toPrecision(12))) / 10;
    var cat = r < 16 ? 0 : r < 17 ? 1 : r < 18.5 ? 2 : r < 25 ? 3 : r < 30 ? 4 : r < 35 ? 5 : r < 40 ? 6 : 7;
    var bornes = [[0, 16], [16, 17], [17, 18.5], [18.5, 25], [25, 30], [30, 35], [35, 40], [40, 0]][cat];
    var unite = imperial ? 1 / 0.45359237 : 1, bas = bornes[0] ? bornes[0] * m * m * unite : 0, haut = bornes[1] ? bornes[1] * m * m * unite : 0;
    // poids d'une corpulence « normale » pour cette taille (IMC arrondi de 18,5 à 24,9, donc valeur exacte de 18,45 inclus à 24,95 exclu)
    return { imc: r, valeur: v, categorie: cat, poidsMin: bas, poidsMax: haut, normalMin: 18.45 * m * m * unite, normalMax: 24.95 * m * m * unite };
  }

  // ---------------------------------------------------------------- TVA (calculs en centimes, sans erreur d'arrondi cumulée)
  function centimes(x) { return Math.round(Number((x * 100).toPrecision(14))); }
  // sens "ht" : `montant` est hors taxe ; sens "ttc" : `montant` est toutes taxes comprises.
  function tva(montant, taux, sens) {
    if (typeof montant !== "number" || typeof taux !== "number" || !isFinite(montant) || !isFinite(taux)) return { erreur: "nombres" };
    if (montant < 0 || montant > 1e12) return { erreur: "montant" };
    if (taux < 0 || taux > 100) return { erreur: "taux" };
    var f = 1 + taux / 100, ht, ttc;
    if (sens === "ttc") { ttc = centimes(montant); ht = centimes(montant / f); }
    else { ht = centimes(montant); ttc = centimes(ht / 100 * f); }
    if (!isFinite(ht) || !isFinite(ttc)) return { erreur: "montant" };
    return { ht: ht / 100, tva: (ttc - ht) / 100, ttc: ttc / 100 };
  }

  // ---------------------------------------------------------------- dates (calendrier grégorien, tout en UTC : aucun décalage d'heure d'été)
  function joursDansMois(y, m) { return m === 2 ? (bissextile(y) ? 29 : 28) : [4, 6, 9, 11].indexOf(m) >= 0 ? 30 : 31; }
  function bissextile(y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0; }
  // « 2024-02-29 » (format des champs date) ; null si la date n'existe pas.
  function parseDate(s) {
    var r = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s == null ? "" : s).trim());
    if (!r) return null;
    var y = +r[1], m = +r[2], d = +r[3];
    if (y < 1000 || m < 1 || m > 12 || d < 1 || d > joursDansMois(y, m)) return null;
    return { y: y, m: m, d: d };
  }
  function numeroJour(dt) { var x = new Date(0); x.setUTCFullYear(dt.y, dt.m - 1, dt.d); return Math.round(x.getTime() / 86400000); }
  function dateDuJour(n) { var x = new Date(n * 86400000); return { y: x.getUTCFullYear(), m: x.getUTCMonth() + 1, d: x.getUTCDate() }; }
  function comparer(a, b) { return a.y !== b.y ? a.y - b.y : a.m !== b.m ? a.m - b.m : a.d - b.d; }
  function ajouterMois(dt, n) {
    var t = dt.y * 12 + dt.m - 1 + n, y = Math.floor(t / 12), m = t - y * 12 + 1;
    return { y: y, m: m, d: Math.min(dt.d, joursDansMois(y, m)) };
  }
  // Écart de a à b (a ne dépasse pas b) en années, mois et jours : on avance de mois entiers tant qu'on ne dépasse pas b (le 31 janvier + 1 mois
  // donne la fin février), puis on compte les jours restants.
  function ecart(a, b) {
    var n = (b.y - a.y) * 12 + b.m - a.m;
    if (comparer(ajouterMois(a, n), b) > 0) n--;
    var r = ajouterMois(a, n);
    return { annees: Math.floor(n / 12), mois: n % 12, jours: numeroJour(b) - numeroJour(r), moisTotal: n };
  }
  // Jours du lundi au vendredi dans [a, a + total jours[ ; aucun jour férié n'est retiré.
  function joursOuvres(a, total) {
    var depart = new Date(0), i, n;
    depart.setUTCFullYear(a.y, a.m - 1, a.d);
    var jsem = depart.getUTCDay();
    n = Math.floor(total / 7) * 5;
    for (i = 0; i < total % 7; i++) { var j = (jsem + i) % 7; if (j >= 1 && j <= 5) n++; }
    return n;
  }
  // Jours entre deux dates. Par défaut le jour de début compte et pas le jour de fin ; `inclure` compte aussi le jour de fin.
  function joursEntre(d1, d2, inclure) {
    if (!d1 || !d2) return { erreur: "dates" };
    var inverse = comparer(d1, d2) > 0, a = inverse ? d2 : d1, b = inverse ? d1 : d2;
    var fin = inclure ? dateDuJour(numeroJour(b) + 1) : b, jours = numeroJour(fin) - numeroJour(a), e = ecart(a, fin);
    return { jours: jours, semaines: Math.floor(jours / 7), resteJours: jours % 7, moisApprox: jours / 30.4375, annees: e.annees, mois: e.mois, joursRestants: e.jours,
             ouvres: joursOuvres(a, jours), inverse: inverse };
  }
  // Âge à la date `ref` et prochain anniversaire (un 29 février est fêté le 1er mars les années non bissextiles).
  function age(naissance, ref) {
    if (!naissance || !ref) return { erreur: "dates" };
    if (comparer(naissance, ref) > 0) return { erreur: "futur" };
    var e = ecart(naissance, ref);
    function anniv(y) {
      if (naissance.m === 2 && naissance.d === 29 && !bissextile(y)) return { y: y, m: 3, d: 1 };
      return { y: y, m: naissance.m, d: naissance.d };
    }
    var prochain = anniv(ref.y);
    if (comparer(prochain, ref) < 0 || (ref.y === naissance.y && comparer(prochain, ref) === 0)) prochain = anniv(ref.y + 1);
    return { annees: e.annees, mois: e.mois, jours: e.jours, joursVecus: numeroJour(ref) - numeroJour(naissance), prochain: prochain,
             dansJours: numeroJour(prochain) - numeroJour(ref), ageProchain: prochain.y - naissance.y };
  }

  // ---------------------------------------------------------------- heures et minutes
  // « 1:45 » « 1:45:30 » « 1h45 » « 1 h 45 » « 2h » « 45min » « 90 min » « 1h45min » (une durée écrite avec des chiffres seuls est refusée : minutes ou heures ?).
  // Renvoie des secondes, ou NaN.
  function parseDuree(s) {
    var t = String(s == null ? "" : s).trim().toLowerCase().replace(/[\s  ]+/g, " "), r, h, m, sec;
    if ((r = /^(\d{1,6}):(\d{1,2})(?::(\d{1,2}))?$/.exec(t))) { h = +r[1]; m = +r[2]; sec = r[3] ? +r[3] : 0; }
    else if ((r = /^(\d{1,6}) ?h ?(\d{1,2})$/.exec(t))) { h = +r[1]; m = +r[2]; sec = 0; }
    else if ((r = /^(?:(\d{1,6}) ?h)? ?(?:(\d{1,7}) ?(?:min|mn|m))?$/.exec(t)) && (r[1] || r[2])) { h = r[1] ? +r[1] : 0; m = r[2] ? +r[2] : 0; sec = 0; return h * 3600 + m * 60; }
    else return NaN;
    if (m > 59 || sec > 59) return NaN;
    return h * 3600 + m * 60 + sec;
  }
  function hmVersDecimal(h, m) { return h + m / 60; }
  // Heures décimales vers heures et minutes, arrondies à la minute la plus proche.
  function decimalVersHM(x) {
    if (typeof x !== "number" || !isFinite(x) || x < 0 || x > 1e7) return { erreur: "nombres" };
    var total = Math.round(Number((x * 60).toPrecision(14)));
    return { h: Math.floor(total / 60), m: total % 60, minutes: total };
  }
  function decouperSecondes(sec) { return { h: Math.floor(sec / 3600), m: Math.floor(sec % 3600 / 60), s: sec % 60 }; }
  // Somme de durées, une par ligne.
  function sommeDurees(texte) {
    var l = lignes(texte), total = 0, i, v;
    if (!l.length) return { erreur: "vide" };
    for (i = 0; i < l.length; i++) {
      v = parseDuree(l[i]);
      if (isNaN(v)) return { erreur: "ligne", ligne: i + 1, texte: l[i] };
      total += v;
    }
    var d = decouperSecondes(total);
    return { secondes: total, h: d.h, m: d.m, s: d.s, decimal: total / 3600, nombre: l.length };
  }

  var api = { entierMax: entierMax, parseNombre: parseNombre, formater: formater, pct: pct, nombresAleatoires: nombresAleatoires, lancerDes: lancerDes,
    motDePasse: motDePasse, jeuCaracteres: jeuCaracteres, entropie: entropie, entropieContrainte: entropieContrainte, niveau: niveau, angleFinal: angleFinal, partSousRepere: partSousRepere,
    tirerRoue: tirerRoue, lignes: lignes,
    imc: imc, tva: tva, parseDate: parseDate, joursDansMois: joursDansMois, bissextile: bissextile, numeroJour: numeroJour, ecart: ecart, ajouterMois: ajouterMois,
    joursEntre: joursEntre, joursOuvres: joursOuvres, age: age, parseDuree: parseDuree, hmVersDecimal: hmVersDecimal, decimalVersHM: decimalVersHM,
    decouperSecondes: decouperSecondes, sommeDurees: sommeDurees };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else racine.Gen = api;
})(typeof window !== "undefined" ? window : this);
