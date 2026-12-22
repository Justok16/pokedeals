/* Compteur de syllabes français — moteur de calcul (aucune dépendance) */
(function (root) {
  "use strict";
  var VOY = "aeiouyàâäéèêëîïôöùûüÿœæ";
  function estVoy(c) { return c !== undefined && c !== "" && VOY.indexOf(c) !== -1; }

  // Mots dont le compte ne suit pas les règles générales : [syllabes prononcées, e final caduc ?]
  var EXC = {
    "pays": [2, 0], "paysan": [3, 0], "paysanne": [3, 1], "paysage": [3, 1], "abbaye": [3, 0],
    "août": [1, 0], "aout": [1, 0], "paon": [1, 0], "faon": [1, 0], "taon": [1, 0], "caen": [1, 0],
    "saoul": [1, 0], "soûl": [1, 0], "saône": [1, 1], "aïe": [1, 0], "poêle": [1, 1], "poêlon": [2, 0],
    "poêlée": [2, 0], "moelle": [1, 1], "moelleux": [2, 0], "moelleuse": [2, 1], "curaçao": [3, 0],
    "ouest": [1, 0], "fouet": [1, 0], "oui": [1, 0], "eh": [1, 0], "hé": [1, 0]
  };

  // Mots en -ent où la finale se prononce (noms, adjectifs, adverbes) : tout le reste est traité comme un verbe (finale muette).
  var ENT_PRONONCE = ("souvent couvent auvent évent paravent contrevent fervent absent présent omniprésent récent décent " +
    "indécent innocent adolescent accent pourcent réticent agent urgent régent diligent intelligent inintelligent négligent " +
    "indulgent sergent contingent tangent divergent convergent émergent détergent argent entregent accident incident occident " +
    "président résident évident prudent imprudent impudent ardent strident trident précédent antécédent excédent décadent " +
    "dissident confident chiendent content mécontent patent latent compétent incompétent intermittent impotent pénitent " +
    "omnipotent talent violent insolent excellent équivalent indolent somnolent turbulent corpulent opulent succulent " +
    "virulent pestilent ambivalent polyvalent relent parent apparent transparent différent indifférent cohérent incohérent " +
    "torrent concurrent récurrent adhérent inhérent afférent déférent référent continent permanent éminent imminent " +
    "proéminent pertinent impertinent abstinent incontinent serpent arpent repent fréquent éloquent conséquent inconséquent " +
    "subséquent ressent consent pressent fluent affluent confluent influent congruent client orient ingrédient expédient " +
    "gradient récipient inconvénient émollient onguent").split(" ");
  // Verbes en -ment (3e personne du pluriel) : la finale est muette, contrairement aux adverbes et noms en -ment.
  var MENT_VERBE = ("aiment dorment forment calment arment fument riment nomment sèment estiment expriment animent consument " +
    "allument enferment affirment confirment charment blâment germent hument parfument résument présument compriment " +
    "suppriment impriment oppriment répriment déciment liment miment priment acclament clament proclament réclament " +
    "déclament enflamment entament rament trament essaiment parsèment endorment informent transforment déforment réforment " +
    "conforment referment renferment désarment alarment plument assument consomment somment assomment programment " +
    "nomment renomment surnomment abîment réaniment raniment légitiment intiment millésiment " +
    "paument chôment embaument exhument inhument rallument costument accoutument périment").split(" ");
  // Verbes en -tient / -cient (3e personne du pluriel) : finale muette.
  var IENT_VERBE = ("châtient initient balbutient remercient apprécient associent dissocient négocient officient bénéficient " +
    "soucient émacient supplicient licencient différencient distancient").split(" ");
  var H_ASPIRE = ("haut haute hauts hautes héros honte haine hasard hache hibou hiboux hurler hurle hanche harpe hâte heurter " +
    "heurte hors housse huit hérisson hameau handicap haricot haricots harnais hautbois havre hennir hêtre hideux hideuse " +
    "hiérarchie hisser hocher hollande homard hongrie hoquet horde houle hublot huer hutte haie hall halte hamac hangar " +
    "hanter hante happer harceler hardi hardie harem hareng hargne hauteur héron hurlement hache halo hanneton harde").split(" ");
  var SANS_DIERESE = ("dieu dieux lieu lieux mieux vieux cieux yeux pieu pieux milieu milieux adieu adieux essieu monsieur " +
    "messieurs diable diables fiacre viande viandes liard ouest fouet oui lui nuit").split(" ");

  function dansListe(l, m) { return l.indexOf(m) !== -1; }

  function finaleEntMuette(m) {
    if (m.length < 5 || m.slice(-3) !== "ent") return false;
    if (dansListe(ENT_PRONONCE, m)) return false;
    var avant = m.slice(0, -3), aVoy = false, i;
    for (i = 0; i < avant.length; i++) if (estVoy(avant[i])) aVoy = true;
    if (!aVoy) return false;                                   // vent, dent, lent, cent…
    if (/escent$/.test(m)) return false;                       // fluorescent, convalescent…
    if (/ment$/.test(m)) return dansListe(MENT_VERBE, m);      // vraiment ≠ aiment
    if (/ient$/.test(m)) {
      if (dansListe(IENT_VERBE, m)) return true;
      if (/(vient|tient|cient)$/.test(m)) return false;        // revient, patient, conscient…
      return true;                                             // crient, oublient, vérifient…
    }
    return true;
  }

  // Compte les noyaux vocaliques d'un groupe de voyelles contigu.
  function noyauxGroupe(g, precede, suit, opt) {
    var DI = ["eau", "œu", "ai", "aî", "au", "ei", "eu", "eû", "ou", "où", "oû", "oi", "oî", "oo", "ee"];
    var u = [], i = 0, k, pris;
    while (i < g.length) {
      pris = null;
      for (k = 0; k < DI.length; k++) if (g.substr(i, DI[k].length) === DI[k]) { pris = DI[k]; break; }
      if (!pris) pris = g[i];
      u.push(pris); i += pris.length;
    }
    var groupeFort = precede.length >= 2 && "bcdfgkptv".indexOf(precede[precede.length - 2]) !== -1 &&
      "lr".indexOf(precede[precede.length - 1]) !== -1;
    var n = 0;
    for (i = 0; i < u.length; i++) {
      var a = u[i], b = u[i + 1];
      if (b === undefined) { n++; break; }
      var semi = (a === "i" || a === "y" || a === "u" || a === "ou" || a === "ï");
      if (semi) {
        var ui = (a === "u" && b[0] === "i");
        if (ui) continue;                                       // nuit, fruit, pluie : une seule syllabe
        if (i === 0 && groupeFort && a !== "ï") { n++; continue; } // cri-er, ou-bli-er, trou-er
        if (opt.dierese && !opt.sansDierese) {
          var e1 = b[0];
          if ((a === "i" || a === "y") && "eéèê".indexOf(e1) === -1) { n++; continue; } // li-on, pas-si-on
          if ((a === "u" || a === "ou")) { n++; continue; }                               // nu-age, jou-er
        }
        continue;                                               // semi-voyelle : fondue dans la voyelle suivante
      }
      if (a === "e") continue;                                  // e muet devant voyelle : Jean, asseoir
      if (b === "e") {                                          // e muet après voyelle : gaiement, paiera, féerie
        var reste = (u.slice(i + 2).join("")) + suit;
        if (u.length === i + 2 && (/^ment/.test(suit) || /^r[aeiouyéèêâîô]/.test(suit))) { n++; i++; continue; }
        void reste;
      }
      n++;                                                      // hiatus : thé-âtre, ca-ca-o, na-ïf
    }
    return n;
  }

  function noyaux(mot, opt) {
    var s = mot.replace(/([aeuœ])ill/g, "$1J").replace(/([aeuœ])il(s?)$/, "$1J$2");
    var n = 0, i = 0;
    while (i < s.length) {
      if (!estVoy(s[i])) { i++; continue; }
      var j = i;
      while (j < s.length && estVoy(s[j])) j++;
      var g = s.slice(i, j), avant = s.slice(0, i), apres = s.slice(j);
      // y entre deux voyelles : coupe le groupe (vo-yage, pa-yer, bru-yant)
      var morceaux = [], debut = 0, k;
      for (k = 1; k < g.length - 1; k++) {
        if (g[k] === "y") { morceaux.push([g.slice(debut, k), debut === 0 ? avant : "", "y"]); debut = k + 1; }
      }
      morceaux.push([g.slice(debut), debut === 0 ? avant : "", apres]);
      for (k = 0; k < morceaux.length; k++) {
        var m = morceaux[k][0];
        if (m.length > 1 && m[m.length - 1] === "y") m = m.slice(0, -1);  // boy, poney, tramway
        if (m.length) n += noyauxGroupe(m, morceaux[k][1], morceaux[k][2], opt);
      }
      i = j;
    }
    return n;
  }

  // Analyse d'un mot : { n: syllabes prononcées, caduc: e final muet qui peut compter, bloque: suivi de s/nt }
  function analyseMot(brut, opt) {
    opt = opt || {};
    var m = brut.toLowerCase().replace(/oeu/g, "œu").replace(/oeil/g, "œil");
    var aVoy = false, i;
    for (i = 0; i < m.length; i++) if (estVoy(m[i])) aVoy = true;
    if (!aVoy) return { n: 0, caduc: false, bloque: false };
    var o = { dierese: !!opt.dierese, sansDierese: dansListe(SANS_DIERESE, m) };
    var ex = EXC[m] || (m.slice(-1) === "s" ? EXC[m.slice(0, -1)] : null);
    if (ex) return { n: ex[0], caduc: !!ex[1], bloque: m.slice(-1) === "s" };
    var bloque = false, w = m;
    if (finaleEntMuette(m)) { w = m.slice(0, -2); bloque = true; }
    else if (m.length > 2 && m.slice(-2) === "es") { w = m.slice(0, -1); bloque = true; }
    w = w.replace(/qu/g, "q").replace(/gu(?=[eiéèêy])/g, "g").replace(/ge(?=[aoâôu])/g, "g");
    var caduc = false, coeur = w;
    if (w.slice(-1) === "e") {
      var c = w.slice(0, -1), cv = false;
      for (i = 0; i < c.length; i++) if (estVoy(c[i])) cv = true;
      if (!cv) return { n: 1, caduc: false, bloque: false };     // le, de, que, les, des
      coeur = c;
      caduc = !estVoy(c.slice(-1));                              // vie, joue, aimée : e jamais compté
    }
    var n = noyaux(coeur, o);
    if (n < 1) n = 1;
    return { n: n, caduc: caduc, bloque: caduc && bloque };
  }

  var UNITES = ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept", "huit", "neuf", "dix", "onze", "douze",
    "treize", "quatorze", "quinze", "seize", "dix-sept", "dix-huit", "dix-neuf"];
  var DIZAINES = ["", "", "vingt", "trente", "quarante", "cinquante", "soixante", "soixante", "quatre-vingt", "quatre-vingt"];
  function enLettres(n) {
    if (n < 20) return UNITES[n];
    if (n < 100) {
      var d = Math.floor(n / 10), u = n % 10;
      if (d === 7 || d === 9) return DIZAINES[d] + (d === 7 && u === 1 ? " et " : "-") + UNITES[10 + u];
      if (u === 0) return DIZAINES[d] + (d === 8 ? "s" : "");
      if (u === 1 && d !== 8) return DIZAINES[d] + " et un";
      return DIZAINES[d] + "-" + UNITES[u];
    }
    if (n < 1000) {
      var c = Math.floor(n / 100), r = n % 100;
      return (c > 1 ? UNITES[c] + " " : "") + "cent" + (c > 1 && r === 0 ? "s" : "") + (r ? " " + enLettres(r) : "");
    }
    if (n < 1000000) {
      var k = Math.floor(n / 1000), q = n % 1000;
      return (k > 1 ? enLettres(k) + " " : "") + "mille" + (q ? " " + enLettres(q) : "");
    }
    return String(n);
  }

  function decoupe(ligne) {
    var t = ligne.replace(/\d+/g, function (x) { return x.length <= 6 ? " " + enLettres(parseInt(x, 10)) + " " : " "; });
    return t.match(/[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+/g) || [];
  }

  // mode : "oral" (langage courant), "ecrit" (syllabes écrites, e final compté), "poesie" (métrique classique)
  function compteLigne(ligne, mode, opt) {
    opt = opt || {};
    var mots = decoupe(ligne), res = [], total = 0, i;
    for (i = 0; i < mots.length; i++) {
      var a = analyseMot(mots[i], { dierese: mode === "poesie" && opt.dierese });
      var n = a.n;
      if (a.caduc) {
        if (mode === "ecrit") n++;
        else if (mode === "poesie") {
          var suivant = mots[i + 1];
          if (suivant !== undefined) {
            var s = suivant.toLowerCase();
            var elide = !a.bloque && (estVoy(s[0]) || (s[0] === "h" && !dansListe(H_ASPIRE, s)));
            if (!elide) n++;
          }
        }
      }
      res.push({ mot: mots[i], n: n });
      total += n;
    }
    return { total: total, mots: res };
  }

  function compteTexte(texte, mode, opt) {
    var lignes = texte.split(/\r?\n/), out = [], total = 0, nbMots = 0, i;
    for (i = 0; i < lignes.length; i++) {
      var r = compteLigne(lignes[i], mode, opt);
      out.push(r); total += r.total; nbMots += r.mots.length;
    }
    return { total: total, mots: nbMots, lignes: out };
  }

  var api = { analyseMot: analyseMot, compteLigne: compteLigne, compteTexte: compteTexte, enLettres: enLettres };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Syllabes = api;
})(typeof window !== "undefined" ? window : this);
