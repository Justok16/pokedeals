/* Rimario italiano — motore di calcolo (senza dipendenze, tranne sillabe.js per la divisione in sillabe).
   La rima perfetta parte dalla vocale tonica: il motore lavora su coppie (parola, posizione della vocale tonica).
   I dati (rime_dict.js) sono caricati a parte e passati a Rimario.carica(). */
(function (root) {
  "use strict";
  var Sillabe = root.Sillabe || (typeof require !== "undefined" ? require("../it/sillabe.js") : null);
  var VOC = "aeiouàèéìíòóùú";
  var SENZA = { "à": "a", "è": "e", "é": "e", "ì": "i", "í": "i", "ò": "o", "ó": "o", "ù": "u", "ú": "u" };
  var GRAVE = { a: "à", e: "è", i: "ì", o: "ò", u: "ù" };
  function eVoc(c) { return c !== undefined && c !== "" && VOC.indexOf(c) !== -1; }
  function piano(s) { var o = "", i; for (i = 0; i < s.length; i++) o += SENZA[s[i]] || s[i]; return o; }
  function pulisci(s) { return String(s || "").toLowerCase().replace(/[’`´]/g, "'").replace(/[^a-zàèéìíòóùú]/g, ""); }

  // Parola con l'accento segnato sulla vocale tonica (serve al motore delle sillabe per vedere gli iati: far-ma-cì-a).
  function accenta(p, k) {
    var c = p[k];
    return p.slice(0, k) + (GRAVE[c] || c) + p.slice(k + 1);
  }
  // Divisione in sillabe di una parola di cui si conosce la vocale tonica.
  // Restituisce { sillabe: [...], tonica: indice della sillaba tonica }.
  function dividi(p, k, forzate) {
    var s = Sillabe.sillabare(accenta(p, k)), out = [], pos = 0, ton = 0, i, inizio = 0;
    for (i = 0; i < s.length; i++) {
      if (k >= pos && k < pos + s[i].length) { ton = i; inizio = pos; }
      out.push(p.substr(pos, s[i].length)); pos += s[i].length;
    }
    if (forzate && forzate !== out.length) {
      // Il conteggio dei dati (Wiktionary) è diverso: si prova la grafia senza accento (vi-a-le, tri-an-go-lo),
      // poi uno iato accanto a una i o una u tonica (cir-cu-i-to, zi-i).
      var t = Sillabe.sillabare(p), sil = out[ton], j = k - inizio;
      if (t.length === forzate) {
        out = t; pos = 0;
        for (i = 0; i < t.length; i++) { if (k >= pos && k < pos + t[i].length) ton = i; pos += t[i].length; }
      } else if (forzate === out.length + 1 && j > 0 && "iu".indexOf(piano(sil[j])) !== -1 && eVoc(sil[j - 1]) && !(sil[j - 1] === "u" && sil[j - 2] === "q")) {
        out.splice(ton, 1, sil.slice(0, j), sil.slice(j)); ton++;                    // cir-cu-ì-to
      } else if (forzate === out.length + 1 && piano(sil[j]) === sil[j + 1]) {
        out.splice(ton, 1, sil.slice(0, j + 1), sil.slice(j + 1));                   // zì-i
      } else return { sillabe: out, tonica: ton, n: forzate, dallaFine: out.length - ton, incerta: true };
    }
    return { sillabe: out, tonica: ton, n: out.length, dallaFine: out.length - ton };
  }
  function tipo(n, dallaFine) {                         // dallaFine: 1 = accento sull'ultima sillaba
    var d = dallaFine;
    if (n === 1) return "monosillabo";
    return d === 1 ? "tronca" : d === 2 ? "piana" : d === 3 ? "sdrucciola" : "bisdrucciola";
  }
  // Vocale principale di una sillaba (indice nella sillaba) quando l'accento non è scritto.
  function principale(sil) {
    var i, deboli = [];
    for (i = 0; i < sil.length; i++) if ("àèéìíòóùú".indexOf(sil[i]) !== -1) return i;
    for (i = 0; i < sil.length; i++) {
      var c = sil[i];
      if ("aeo".indexOf(c) !== -1) return i;
      if (c === "i" || c === "u") {
        if (c === "u" && (sil[i - 1] === "q") && eVoc(sil[i + 1])) continue;       // qu-
        deboli.push(i);
      }
    }
    if (!deboli.length) return -1;
    var ult = deboli[deboli.length - 1];
    if (deboli.length > 1 && sil[ult] === "i" && sil[ult - 1] === "u" && sil[ult - 2] !== "g") return ult - 1;   // lui, altrui (ma guida)
    return ult;                                                                      // più, guida, fiume
  }
  // Accento supposto per una parola sconosciuta: sull'ultima sillaba se la parola finisce con una vocale accentata,
  // con una consonante (amor, cantar) o con un dittongo come -ai, -ei, -oi (andai, potei, eroi); altrimenti sulla penultima.
  function supponi(p, sillabaDallaFine) {
    var s = Sillabe.sillabare(p), n = s.length, quale, pos = 0, i, j;
    var ult = p[p.length - 1], fine = s[n - 1];
    if (sillabaDallaFine) quale = Math.max(0, n - sillabaDallaFine);
    else quale = (n === 1 || "àèéìíòóùú".indexOf(ult) !== -1 || !eVoc(ult) || /[aeou][iu]$/.test(fine)) ? n - 1 : n - 2;
    for (i = 0; i < quale; i++) pos += s[i].length;
    j = principale(s[quale]);
    if (j < 0) return -1;
    return pos + j;
  }
  // Chiave di rima: dalla vocale tonica alla fine, senza accenti; «cie, gie» dopo la tonica valgono «ce, ge» (specie, effigie).
  function chiave(p, k) {
    return piano(p.slice(k)).replace(/([cg])ie$/, "$1e");
  }
  // Vocali della chiave (per l'assonanza): senza le i e le u che servono solo alla grafia (-cia, -glio, -qua, -gue).
  function vocali(ch) {
    var s = ch.replace(/(sc|c|g)i(?=[aou])/g, "$1").replace(/gli(?=[aeou])/g, "gl").replace(/([qg])u(?=[aeio])/g, "$1");
    var o = "", i;
    for (i = 0; i < s.length; i++) if ("aeiou".indexOf(s[i]) !== -1) o += s[i];
    return o;
  }
  function consonanti(ch) {
    var o = "", i;
    for (i = 0; i < ch.length; i++) if ("aeiou".indexOf(ch[i]) === -1) o += ch[i];
    return o;
  }

  /* ---------- dati ---------- */
  var gruppi = null;      // chiave → [voce]
  var perParola = null;   // parola → [voce]
  var perVocali = null;   // vocali → [chiave]
  var totale = 0;
  // voce = { p: parola, k: indice della tonica, f: frequenza (0-25), n: numero di sillabe corretto (0 = calcolato) }
  function carica(d) {
    gruppi = Object.create(null); perParola = Object.create(null); perVocali = Object.create(null); totale = 0;
    var righe = d.rime.split("\n"), i, m, re = /([a-zàèéìòóù]*)([A-Z])(\d?)/g;
    for (i = 0; i < righe.length; i++) {
      var r = righe[i], t = r.indexOf(":");
      if (t < 0) continue;
      var coda = r.slice(0, t), resto = r.slice(t + 1);
      re.lastIndex = 0;
      while ((m = re.exec(resto))) {
        var p = m[1] + coda, v = { p: p, k: m[1].length, f: m[2].charCodeAt(0) - 65, n: m[3] ? +m[3] : 0 };
        var ch = chiave(p, v.k);
        v.c = ch;
        (gruppi[ch] || (gruppi[ch] = [])).push(v);
        (perParola[p] || (perParola[p] = [])).push(v);
        totale++;
        if (m.index === re.lastIndex) re.lastIndex++;
      }
    }
    for (var c in gruppi) { var vv = vocali(c); (perVocali[vv] || (perVocali[vv] = [])).push(c); }
    api.pronto = true; api.parole = d.parole || totale; api.letture_totali = totale;
  }
  function nSillabe(v) {
    if (!v.s) { var d = dividi(v.p, v.k, v.n); v.s = d.n; v.t = tipo(d.n, d.dallaFine); }
    return v.s;
  }
  function ordina(a) {
    return a.sort(function (x, y) { return y.f - x.f || (x.p < y.p ? -1 : x.p > y.p ? 1 : 0); });
  }
  function unici(a, escluse) {
    var visto = Object.create(null), out = [], i;
    for (i = 0; i < escluse.length; i++) visto[escluse[i]] = 1;
    for (i = 0; i < a.length; i++) if (!visto[a[i].p]) { visto[a[i].p] = 1; out.push(a[i]); }
    return out;
  }
  // Rime perfette di una chiave, raggruppate per numero di sillabe: [{ n: 2, parole: [voce…] }, …]
  function rime(ch, esclusa, fine) {
    var g = (gruppi && gruppi[ch]) || [], a = [], i;
    for (i = 0; i < g.length; i++) if (!fine || g[i].p.slice(-fine.length) === fine) a.push(g[i]);
    return perSillabe(unici(ordina(a), esclusa ? [esclusa] : []));
  }
  function perSillabe(a) {
    var per = {}, out = [], i;
    for (i = 0; i < a.length; i++) { var n = nSillabe(a[i]); (per[n] || (per[n] = [])).push(a[i]); }
    for (var n2 in per) out.push({ n: +n2, parole: per[n2] });
    return out.sort(function (x, y) { return x.n - y.n; });
  }
  // Assonanze: stesse vocali dalla tonica in poi, consonanti diverse. Elenco unico, parole più comuni prima.
  function assonanze(ch, esclusa) {
    var vv = vocali(ch), cs = (perVocali && perVocali[vv]) || [], a = [], i, j, via = [];
    for (i = 0; i < cs.length; i++) {
      var g = gruppi[cs[i]];
      if (cs[i] === ch) { for (j = 0; j < g.length; j++) via.push(g[j].p); continue; }
      for (j = 0; j < g.length; j++) a.push(g[j]);
    }
    if (esclusa) via.push(esclusa);
    return unici(ordina(a), via);
  }
  // Letture di una parola: quelle del dizionario oppure, se manca, l'accento supposto.
  // Ogni lettura: { parola, k, noto, sillabe, tonica, tipo, chiave }
  function lettura(p, k, noto, n) {
    var d = dividi(p, k, n);
    return { parola: p, k: k, noto: noto, sillabe: d.sillabe, tonica: d.tonica, n: d.n, tipo: tipo(d.n, d.dallaFine), chiave: chiave(p, k), incerta: !!d.incerta };
  }
  function letture(parola) {
    var p = pulisci(parola), out = [], i, j, visti = {};
    if (!p) return out;
    var forme = [p];
    // parola scritta senza l'accento finale (citta → città, perche → perché): si propone anche la forma accentata
    var fin = { a: ["à"], e: ["é", "è"], i: ["ì"], o: ["ò"], u: ["ù"] }[p[p.length - 1]] || [];
    for (i = 0; i < fin.length; i++) forme.push(p.slice(0, -1) + fin[i]);
    var trovate = [];
    for (j = 0; j < forme.length; j++) {
      var v = (perParola && perParola[forme[j]]) || [];
      for (i = 0; i < v.length; i++) if (!visti[forme[j] + v[i].k]) {
        visti[forme[j] + v[i].k] = 1;
        var l = lettura(forme[j], v[i].k, true, v[i].n); l.f = v[i].f;
        trovate.push(l);
      }
    }
    // la parola più comune prima; a parità, la lettura piana, poi la sdrucciola
    var ordine = { piana: 0, sdrucciola: 1, tronca: 2, monosillabo: 0, bisdrucciola: 3 };
    trovate.sort(function (x, y) { return y.f - x.f || ordine[x.tipo] - ordine[y.tipo]; });
    if (trovate.length) return trovate;
    var k = supponi(p); if (k >= 0) out.push(lettura(p, k, false, 0));
    return out;
  }
  // Lettura con l'accento su una sillaba scelta dall'utente (indice della sillaba nella divisione mostrata).
  function conSillaba(p, sillabe, quale) {
    var pos = 0, i, j;
    for (i = 0; i < quale; i++) pos += sillabe[i].length;
    j = principale(sillabe[quale]);
    if (j < 0) return null;
    return letturaLibera(p, pos + j);
  }
  // Lettura di una parola con la tonica in una posizione data (nota al rimario oppure no).
  function letturaLibera(p, k) {
    var v = (perParola && perParola[p]) || [], i;
    if (k < 0 || k >= p.length || !eVoc(p[k])) return null;
    for (i = 0; i < v.length; i++) if (v[i].k === k) return lettura(p, k, true, v[i].n);
    return lettura(p, k, false, 0);
  }
  // Terminazione («-ore», «-abile», «-zione»): la chiave più frequente tra le parole che finiscono così.
  function terminazione(t) {
    var fine = pulisci(t), conta = {}, c, i, meglio = null;
    if (!fine || !gruppi) return null;
    for (i = 0; i < fine.length; i++) {
      if (!eVoc(fine[i])) continue;
      c = chiave(fine, i);
      var g = gruppi[c], n = 0, j;
      if (!g) continue;
      for (j = 0; j < g.length; j++) if (g[j].p.slice(-fine.length) === fine) n++;
      if (n && (!meglio || n > conta[meglio])) { conta[c] = n; meglio = c; }
      else if (n) conta[c] = n;
    }
    if (!meglio) return null;
    return { fine: fine, chiave: meglio, filtro: piano(fine).replace(/([cg])ie$/, "$1e") === meglio ? "" : fine };
  }
  function rima(a, ka, b, kb) { return chiave(a, ka) === chiave(b, kb); }

  var api = { pronto: false, parole: 0, carica: carica, pulisci: pulisci, accenta: accenta, dividi: dividi, tipo: tipo, supponi: supponi,
    chiave: chiave, vocali: vocali, consonanti: consonanti, rime: rime, assonanze: assonanze, letture: letture, conSillaba: conSillaba, letturaLibera: letturaLibera,
    terminazione: terminazione, rima: rima, nSillabe: nSillabe, principale: principale };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Rimario = api;
  if (root.RIME_DATI) carica(root.RIME_DATI);
})(typeof window !== "undefined" ? window : this);
