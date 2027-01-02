// Compteur de mots et de caractères. Sans dépendance, tout se calcule dans le navigateur.
// Règles (les mêmes dans toutes les langues) :
//  - un mot est une suite de caractères sans espace qui contient au moins une lettre ou un chiffre
//    (« l'arbre », « peut-être » et « 2026 » comptent pour un mot ; un « ! » isolé ne compte pas) ;
//  - un caractère est ce que le lecteur voit comme un seul signe (une lettre accentuée ou un émoji = 1) ;
//  - les retours à la ligne ne sont pas des caractères ;
//  - une phrase finit par un point, un point d'exclamation, d'interrogation ou de suspension, ou par la fin de la ligne.
(function (racine) {
  "use strict";
  var LETTRE = /\p{L}/gu, CHIFFRE = /\p{Nd}/gu, PONCT = /\p{P}/gu, UTILE = /[\p{L}\p{N}]/u;
  var PHRASE = /[^.!?…]*[.!?…]+["»”’')\]]*(?=\s|$)|[^.!?…]+$/gu;
  var decoupeur = (typeof Intl !== "undefined" && Intl.Segmenter) ? new Intl.Segmenter(undefined, { granularity: "grapheme" }) : null;

  // Alphabet GSM 7 bits des SMS : hors de cet alphabet, un SMS ne contient plus que 70 caractères.
  var GSM = "@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà";
  var GSM_DOUBLE = "^{}\\[~]|€";

  function signes(t) {
    if (!t) return 0;
    if (decoupeur) { var n = 0, it = decoupeur.segment(t)[Symbol.iterator](); while (!it.next().done) n++; return n; }
    return Array.from(t).length;
  }
  function nombre(t, re) { var m = t.match(re); return m ? m.length : 0; }

  function sms(texte) {
    var t = String(texte == null ? "" : texte).replace(/\r\n?/g, "\n"), unites = 0, gsm = true, i, c;
    for (i = 0; i < t.length; i++) {
      c = t[i];
      if (GSM.indexOf(c) !== -1) unites += 1;
      else if (GSM_DOUBLE.indexOf(c) !== -1) unites += 2;
      else { gsm = false; break; }
    }
    if (!gsm) unites = t.length; // en Unicode, on compte en unités UTF-16 (un émoji en prend 2)
    var seul = gsm ? 160 : 70, parPartie = gsm ? 153 : 67;
    var messages = unites === 0 ? 0 : (unites <= seul ? 1 : Math.ceil(unites / parPartie));
    return { gsm: gsm, unites: unites, limite: seul, messages: messages };
  }

  function analyser(texte) {
    var t = String(texte == null ? "" : texte).replace(/\r\n?/g, "\n").normalize("NFC");
    var lignes = t.split("\n"), i, l, mots = 0, phrases = 0, nonVides = 0, paragraphes = 0, dansBloc = false, plusLong = "";
    for (i = 0; i < lignes.length; i++) {
      l = lignes[i].trim();
      if (!l) { dansBloc = false; continue; }
      nonVides++;
      if (!dansBloc) { paragraphes++; dansBloc = true; }
      var jetons = l.split(/\s+/), j;
      for (j = 0; j < jetons.length; j++) {
        if (UTILE.test(jetons[j])) {
          mots++;
          var nu = jetons[j].replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, "");
          if (signes(nu) > signes(plusLong)) plusLong = nu;
        }
      }
      var morceaux = l.match(PHRASE) || [];
      for (j = 0; j < morceaux.length; j++) if (UTILE.test(morceaux[j])) phrases++;
    }
    var sansRetour = t.replace(/\n/g, "");
    var sansEspace = sansRetour.replace(/\s/gu, "");
    return {
      caracteres: signes(sansRetour),
      sansEspaces: signes(sansEspace),
      lettres: nombre(t, LETTRE),
      chiffres: nombre(t, CHIFFRE),
      ponctuation: nombre(t, PONCT),
      espaces: signes(sansRetour) - signes(sansEspace),
      mots: mots,
      phrases: phrases,
      lignes: nonVides,
      paragraphes: paragraphes,
      plusLong: plusLong,
      lecture: Math.round(mots / 230 * 60), // secondes, lecture silencieuse à 230 mots par minute
      parole: Math.round(mots / 150 * 60),  // secondes, à voix haute à 150 mots par minute
      sms: sms(t)
    };
  }

  // « 45 s », « 3 min 20 » : même écriture dans les quatre langues.
  function duree(secondes) {
    if (secondes < 60) return secondes + " s";
    var m = Math.floor(secondes / 60), s = secondes % 60;
    if (m >= 60) { var h = Math.floor(m / 60); m = m % 60; return h + " h " + (m < 10 ? "0" : "") + m; }
    return m + " min" + (s ? " " + (s < 10 ? "0" : "") + s : "");
  }

  var api = { analyser: analyser, sms: sms, duree: duree, signes: signes };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else racine.Compte = api;
})(typeof window !== "undefined" ? window : this);
