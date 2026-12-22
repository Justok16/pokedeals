/* Divisione in sillabe e contatore di sillabe in italiano — motore di calcolo (senza dipendenze) */
(function (root) {
  "use strict";
  var FORTI = "aeoàèéòó", DEBOLI = "iu", ACCENTATE_DEBOLI = "ìù";
  var VOCALI = FORTI + DEBOLI + ACCENTATE_DEBOLI;
  function eVocale(c) { return c !== undefined && c !== "" && VOCALI.indexOf(c) !== -1; }

  // Parole con iato non deducibile dalla grafia (i o u tonica): divisione scritta per esteso.
  var LESSICO_TESTO = "pa-u-ra pa-u-re pa-u-ro-so pa-u-ro-sa ba-u-le ba-u-li vi-a-le vi-a-li vi-o-la vi-o-le vi-o-len-to vi-o-len-ta " +
    "vi-o-len-za pi-o-lo pi-o-li spi-a-re spi-o-ne sci-a-re sci-a-to-re sci-a-to-ri sci-a-tri-ce sci-an-do sci-a-to sci-a sci-o " +
    "in-vi-a-re in-vi-a in-vi-o in-vi-a-no in-vi-a-to av-vi-a-re av-vi-a av-vi-o av-vi-a-to rin-vi-a-re rin-vi-a rin-vi-o rin-vi-a-to " +
    "di-ur-no di-ur-na cli-en-te cli-en-ti su-i-no su-i-ni " +
    "far-ma-ci-a bu-gi-a ma-gi-a e-ner-gi-a al-ler-gi-a no-stal-gi-a stra-te-gi-a chi-rur-gi-a li-tur-gi-a po-li-zi-a pu-li-zi-a " +
    "ma-lat-ti-a al-le-gri-a com-pa-gni-a fan-ta-si-a po-e-si-a cor-te-si-a ge-lo-si-a i-po-cri-si-a e-re-si-a bor-ghe-si-a fre-ne-si-a " +
    "am-ne-si-a a-ne-ste-si-a me-lo-di-a pa-ro-di-a ma-lin-co-ni-a ar-mo-ni-a i-ro-ni-a a-go-ni-a si-gno-ri-a ca-te-go-ri-a te-o-ri-a " +
    "sim-pa-ti-a an-ti-pa-ti-a pro-fe-zi-a paz-zi-a fol-li-a fer-ro-vi-a trat-to-ri-a ab-ba-zi-a u-to-pi-a te-ra-pi-a mi-o-pi-a eu-fo-ri-a " +
    "a-pa-ti-a ga-ran-zi-a bat-te-ri-a a-na-to-mi-a e-co-no-mi-a a-stro-no-mi-a au-to-no-mi-a ga-stro-no-mi-a sin-fo-ni-a po-li-fo-ni-a " +
    "fo-to-gra-fi-a ge-o-gra-fi-a bi-o-gra-fi-a or-to-gra-fi-a cal-li-gra-fi-a bi-blio-gra-fi-a fi-lo-so-fi-a bi-o-lo-gi-a ge-o-lo-gi-a " +
    "psi-co-lo-gi-a tec-no-lo-gi-a te-o-lo-gi-a e-co-lo-gi-a an-to-lo-gi-a zo-o-lo-gi-a mi-to-lo-gi-a a-stro-lo-gi-a ar-che-o-lo-gi-a " +
    "de-mo-cra-zi-a bu-ro-cra-zi-a a-ri-sto-cra-zi-a mo-nar-chi-a a-nar-chi-a ge-rar-chi-a ge-o-me-tri-a sim-me-tri-a a-ne-mi-a " +
    "ac-ca-de-mi-a e-pi-de-mi-a pan-de-mi-a no-stal-gi-a ne-vral-gi-a a-ller-gi-a " +
    "ma-ri-a lu-ci-a so-fi-a ro-sa-li-a " +
    "ad-di-o pen-di-o bru-si-o mor-mo-ri-o fru-sci-o cal-pe-sti-o ron-zi-o leg-gi-o o-bli-o rin-vi-o de-si-o na-ti-o re-sti-o stan-ti-o " +
    "si-a si-a-no sti-a sti-a-no di-a di-a-no " +
    "su-i-ci-dio su-i-ci-da flu-i-re ga-bri-e-le ga-bri-el-la da-ni-e-le da-ni-e-la lu-i-gi lu-i-sa lu-i-gia " +
    "bi-o-chi-mi-ca bi-o-sfe-ra bi-o-tec-no-lo-gi-a bi-o-di-ver-si-tà bi-o-e-ti-ca bi-en-nio tri-en-nio";
  var LESSICO = {};
  (function () {
    var p = LESSICO_TESTO.split(" "), i;
    function metti(div) { LESSICO[div.replace(/-/g, "")] = div; }
    for (i = 0; i < p.length; i++) {
      var d = p[i]; metti(d);
      if (/-a$/.test(d) && /i-a$/.test(d)) metti(d.replace(/-a$/, "-e"));          // farmacia → farmacie
      if (/i-o$/.test(d)) metti(d.replace(/-o$/, "-i"));                            // addio → addii
    }
  })();
  // Suffissi dotti con i tonica: -ìa
  var SUFFISSI = /(eria|logia|grafia|fonia|mania|nomia|sofia|patia|tomia|scopia|crazia|archia|metria|fobia|filia|algia|urgia|ergia|trofia|plegia|emia)$/;
  var SUFFISSI_PL = /(erie|logie|grafie|fonie|manie|nomie|sofie|patie|tomie|scopie|crazie|archie|metrie|fobie|filie|algie|urgie|ergie|trofie|plegie|emie)$/;
  // Verbi in -uire con u e i in sillabe diverse (co-stru-i-re)
  var UIRE = /^(ri)?(costru|istru|distru|distribu|contribu|attribu|retribu|diminu|sostitu|restitu|costitu|istitu|destitu|influ|conflu|deflu)i/;

  // Posizioni (indice della vocale debole) dopo le quali la grafia non basta e serve uno iato.
  function iati(w) {
    var h = {}, m;
    if (SUFFISSI.test(w) || SUFFISSI_PL.test(w)) h[w.length - 2] = 1;                // …i | a
    if (/^[^aeiouàèéìòóù]{0,3}[iu][aeo]$/.test(w) && !/^(q|g)u/.test(w) && !/(c|g|sc|gl)i[aeo]$/.test(w)) h[w.length - 2] = 1; // mio, zio, due
    if (/^[^aeiouàèéìòóù]{1,3}ii$/.test(w)) h[w.length - 2] = 1;                     // zii, pii
    if (/^(ri|tri)[aeou]/.test(w) && w.length > 3) h[w.indexOf("i")] = 1;            // ri-a-pri-re, tri-an-go-lo
    if ((m = UIRE.exec(w))) h[m[0].length - 2] = 1;                                  // co-stru-i-re
    return h;
  }

  // Unità: vocali (v) e consonanti (c, anche digrammi, trigrammi e i diacritica).
  function unita(par, h) {
    var w = par.toLowerCase(), u = [], i = 0, n = w.length;
    function prende(k, t) { u.push({ t: t, s: par.substr(i, k), i: i }); i += k; }
    while (i < n) {
      var c = w[i], d = w[i + 1], e = w[i + 2], f = w[i + 3];
      if (eVocale(c)) { prende(1, "v"); continue; }
      if (c === "q" && d === "u" && eVocale(e)) { prende(2, "c"); continue; }
      if (c === "g" && d === "u" && eVocale(e) && !h[i + 1]) { prende(2, "c"); continue; }
      if (c === "s" && d === "c" && e === "i" && eVocale(f) && !h[i + 2]) { prende(3, "c"); continue; }
      if (c === "g" && d === "l" && e === "i" && eVocale(f) && !h[i + 2]) { prende(3, "c"); continue; }
      if ((c === "c" || c === "g") && d === "i" && eVocale(e) && !h[i + 1]) { prende(2, "c"); continue; }
      if (c === "s" && d === "c" && (e === "e" || e === "i" || e === "è" || e === "é" || e === "ì")) { prende(2, "c"); continue; }
      if (c === "g" && d === "l" && (e === "i" || e === "ì")) { prende(2, "c"); continue; }
      if ((c === "c" || c === "g") && d === "h") { prende(2, "c"); continue; }
      if (c === "g" && d === "n") { prende(2, "c"); continue; }
      prende(1, "c");
    }
    return u;
  }

  function forte(x) { return FORTI.indexOf(x.s.toLowerCase()) !== -1 || ACCENTATE_DEBOLI.indexOf(x.s.toLowerCase()) !== -1; }

  function sillabare(par) {
    var w = par.toLowerCase();
    if (LESSICO[w]) {                                    // rispetta maiuscole dell'originale
      var parti = LESSICO[w].split("-"), out = [], pos = 0, a;
      for (a = 0; a < parti.length; a++) { out.push(par.substr(pos, parti[a].length)); pos += parti[a].length; }
      return out;
    }
    var h = iati(w), u = unita(par, h), n = u.length, i, k;
    // 1) nuclei vocalici
    var nuclei = [];
    i = 0;
    while (i < n) {
      if (u[i].t !== "v") { i++; continue; }
      var ini = i, fin = i;
      while (fin + 1 < n && u[fin + 1].t === "v") {
        var a1 = u[fin], b1 = u[fin + 1], c1 = u[fin + 2];
        if (h[a1.i]) break;                                              // iato lessicale: mi-o, far-ma-ci-a
        if (forte(a1) && forte(b1)) break;                               // pa-e-se, po-e-ta
        if (b1.s.toLowerCase() === "i" && c1 && c1.t === "v") break;     // i tra due vocali: no-ia, ma-ia-le, bu-io
        var forti = 0;
        for (k = ini; k <= fin; k++) if (forte(u[k])) forti++;
        if (forti >= 1 && forte(b1)) break;
        fin++;
      }
      nuclei.push([ini, fin]); i = fin + 1;
    }
    if (!nuclei.length) return [par];
    // 2) consonanti tra un nucleo e l'altro
    var tagli = [];
    for (i = 0; i < nuclei.length - 1; i++) {
      var a = nuclei[i][1] + 1, b = nuclei[i + 1][0], cs = b - a, resta = 0;
      if (cs >= 2) {
        var p0 = u[a].s.toLowerCase(), p1 = u[a + 1].s.toLowerCase();
        if (p0.length === 1 && (p1[0] === p0 || (p0 === "c" && p1[0] === "q"))) resta = 1;      // doppie, cq
        else if (p0 === "s") resta = 0;                                                         // s impura
        else if ("lmnr".indexOf(p0) !== -1) resta = 1;                                          // al-to, cam-po
        else if (cs === 2 && (p1 === "l" || p1 === "r") && "bcdfgkptv".indexOf(p0) !== -1) resta = 0; // pa-dre, a-tle-ta
        else resta = 1;                                                                         // tec-ni-ca, rit-mo
      }
      tagli.push(a + resta);
    }
    tagli.push(n);
    var sil = [], da = 0;
    for (i = 0; i < tagli.length; i++) { var s = ""; for (k = da; k < tagli[i]; k++) s += u[k].s; sil.push(s); da = tagli[i]; }
    return sil;
  }

  function parole(riga) { return riga.match(/[A-Za-zÀ-ÖØ-öø-ÿ]+/g) || []; }
  function haVocale(p) { for (var i = 0; i < p.length; i++) if (eVocale(p[i].toLowerCase())) return true; return false; }

  function riga(r) {
    var ps = parole(r), det = [], tot = 0, i;
    for (i = 0; i < ps.length; i++) {
      var s = haVocale(ps[i]) ? sillabare(ps[i]) : [ps[i]];
      var n = haVocale(ps[i]) ? s.length : 0;                 // l', d', un' : nessuna sillaba propria
      det.push({ parola: ps[i], sillabe: s, n: n }); tot += n;
    }
    return { parole: det, totale: tot };
  }
  function testo(t) {
    var rs = t.split(/\r?\n/), out = [], tot = 0, np = 0, i;
    for (i = 0; i < rs.length; i++) { var x = riga(rs[i]); out.push(x); tot += x.totale; np += x.parole.length; }
    return { righe: out, totale: tot, parole: np };
  }
  function nome(n) { return n === 1 ? "monosillabo" : n === 2 ? "bisillabo" : n === 3 ? "trisillabo" : n === 4 ? "quadrisillabo" : "polisillabo"; }

  var api = { sillabare: sillabare, riga: riga, testo: testo, nome: nome };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Sillabe = api;
})(typeof window !== "undefined" ? window : this);
