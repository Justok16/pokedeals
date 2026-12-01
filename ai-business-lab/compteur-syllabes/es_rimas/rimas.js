/* Diccionario de rimas en español — motor de cálculo.
   Necesita el separador de sílabas (../es/silabas.js): en el navegador, window.Silabas; en node, se carga solo.
   La rima se deduce de la ortografía: sílaba tónica -> vocal tónica -> sonidos desde esa vocal. */
(function (root) {
  "use strict";
  var S = root.Silabas;
  if (!S && typeof require !== "undefined") S = require(require("path").join(__dirname, "..", "es", "silabas.js"));

  var BASE = { "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u" };
  var VOC = "aeiouáéíóúü", TILDES = "áéíóú";
  function esVocal(c) { return c !== undefined && c !== "" && VOC.indexOf(c) !== -1; }

  // Deja solo la última palabra escrita, en minúsculas («-ción», «Tu corazón» -> «ción», «corazón»).
  function limpiar(t) {
    var m = String(t == null ? "" : t).toLowerCase().match(/[a-záéíóúüñ]+/g);
    return m ? m[m.length - 1] : "";
  }

  // Índice (desde el principio) de la sílaba tónica.
  function silabaTonica(sil, w) {
    var n = sil.length, i;
    // adverbios en -mente: el acento de rima cae siempre en «men» (rápidamente rima con gente)
    if (n > 2 && w.length > 5 && w.slice(-5) === "mente") return n - 2;
    for (i = 0; i < n; i++) if (/[áéíóú]/.test(sil[i])) return i;
    if (n === 1) return 0;
    var ult = w[w.length - 1], pen = w[w.length - 2];
    if ("aeiou".indexOf(ult) !== -1 || ult === "n") return n - 2;
    if (ult === "s") return esVocal(pen) ? n - 2 : n - 1;      // ca-sas llana; ro-bots aguda
    return n - 1;
  }

  // Transcribe la palabra en sonidos. Cada sonido: {f: sonido, v: es vocal, t: lleva tilde, d: vocal cerrada, s: sílaba, p: posición en la palabra}
  function sonidos(w, sil) {
    var out = [], lim = [], acc = 0, i, k = 0;
    for (i = 0; i < sil.length; i++) { acc += sil[i].length; lim.push(acc); }
    function pon(f, p, v, t, d) {
      while (k < lim.length - 1 && p >= lim[k]) k++;
      out.push({ f: f, v: !!v, t: !!t, d: !!d, s: k, p: p });
    }
    i = 0;
    while (i < w.length) {
      var c = w[i], n = w[i + 1], n2 = w[i + 2];
      if (esVocal(c)) { pon(BASE[c] || c, i, true, TILDES.indexOf(c) !== -1, "iuíúü".indexOf(c) !== -1); i++; continue; }
      switch (c) {
        case "y":
          if (esVocal(n)) pon("y", i); else pon("i", i, true, false, true);   // rey, muy: la y final suena i
          i++; break;
        case "h": i++; break;                                               // muda
        case "c":
          if (n === "h") { pon("ch", i); i += 2; }
          else { pon(n === "e" || n === "i" || n === "é" || n === "í" ? "z" : "k", i); i++; }
          break;
        case "z": pon("z", i); i++; break;
        case "q": pon("k", i); i += n === "u" ? 2 : 1; break;
        case "k": pon("k", i); i++; break;
        case "g":
          if (n === "e" || n === "i" || n === "é" || n === "í") { pon("j", i); i++; }
          else if (n === "u" && (n2 === "e" || n2 === "i" || n2 === "é" || n2 === "í")) { pon("g", i); i += 2; }
          else { pon("g", i); i++; }
          break;
        case "v": case "b": pon("b", i); i++; break;
        case "l":
          if (n === "l") { pon("y", i); i += 2; } else { pon("l", i); i++; }   // yeísmo: calle = raye
          break;
        case "r":
          if (n === "r") { pon("rr", i); i += 2; } else { pon("r", i); i++; }
          break;
        case "x": pon("k", i); pon("s", i); i++; break;
        default: pon(c, i); i++;
      }
    }
    // letras dobles (in-na-to, piz-za): un solo sonido
    var lim2 = [];
    for (i = 0; i < out.length; i++) if (!(i && !out[i].v && out[i - 1].f === out[i].f && out[i].f.length === 1)) lim2.push(out[i]);
    return lim2;
  }

  var EQUIS_J = { "méxico": "méjico", "mexicano": "mejicano", "mexicana": "mejicana", "mexicanos": "mejicanos", "mexicanas": "mejicanas", "oaxaca": "oajaca", "texas": "tejas" };
  var cache = null;   // pequeña memoria para no recalcular la palabra escrita

  /* Análisis de una palabra:
     silabas, tonica (índice de la sílaba tónica), tipo, terminacion (ortográfica, desde la vocal tónica),
     consonante (clave de rima consonante), asonante (clave de rima asonante: «o-a», «a»), n (número de sílabas) */
  function analizar(texto) {
    var w = limpiar(texto);
    if (!w) return null;
    if (cache && cache.palabra === w) return cache;
    var orig = w;
    if (EQUIS_J[w]) w = EQUIS_J[w];              // la x de México suena j
    var sil = S.silabear(orig), n = sil.length, ton = silabaTonica(sil, w);
    var so = sonidos(w, sil), i, vt = -1, fuerte = -1, debil = -1;
    for (i = 0; i < so.length; i++) {
      if (so[i].s !== ton || !so[i].v) continue;
      if (so[i].t && vt === -1) vt = i;
      if (!so[i].d && fuerte === -1) fuerte = i;
      if (so[i].d) debil = i;
    }
    // adverbio en -mente con tilde en la base: la tilde no está en la sílaba de rima
    if (vt === -1) vt = fuerte !== -1 ? fuerte : debil;
    if (vt === -1) {                       // sin vocal (sigla, «pst»): no hay rima
      return cache = { palabra: orig, silabas: sil, n: n, tonica: ton, tipo: "", terminacion: "", consonante: "", asonante: "", sinVocal: true };
    }
    var cons = "", ultSil = so[so.length - 1].s, v2 = "", d2 = "";
    for (i = vt; i < so.length; i++) cons += so[i].f;
    if (ultSil > ton) {
      for (i = vt + 1; i < so.length; i++) {
        if (so[i].s !== ultSil || !so[i].v) continue;
        if (!so[i].d) { v2 = so[i].f; break; }
        if (!d2) d2 = so[i].f;
      }
      if (!v2) v2 = d2 === "i" ? "e" : d2 === "u" ? "o" : d2;   // en sílaba final átona, i vale por e y u por o (cáliz, espíritu)
    }
    var desdeFinal = n - ton;
    var tipo = n === 1 ? "monosílaba" : ["", "aguda", "llana", "esdrújula", "sobresdrújula"][Math.min(desdeFinal, 4)];
    return cache = {
      palabra: orig, silabas: sil, n: n, tonica: ton, tipo: tipo,
      terminacion: orig.slice(so[vt].p),
      consonante: cons,
      asonante: so[vt].f + (v2 ? "-" + v2 : "")
    };
  }

  function sesear(clave) { return clave.replace(/z/g, "s"); }
  function claveConsonante(t, seseo) { var a = analizar(t); return a ? (seseo ? sesear(a.consonante) : a.consonante) : ""; }
  function claveAsonante(t) { var a = analizar(t); return a ? a.asonante : ""; }
  function rimanConsonante(a, b, seseo) { var x = claveConsonante(a, seseo); return !!x && x === claveConsonante(b, seseo); }
  function rimanAsonante(a, b) { var x = claveAsonante(a); return !!x && x === claveAsonante(b); }

  /* ---------- lista de palabras (rimas_dict.js) ---------- */
  var L = null;   // {palabras, n (sílabas), cons, ason, idx (palabra -> posición), porCons, porConsSeseo, porAson, info}

  // datos.p: palabras ordenadas de la más frecuente a la menos frecuente, separadas por espacio.
  // alTerminar (opcional): la lista se prepara por tandas para no bloquear la página; sin él, de una vez.
  function cargar(datos, alTerminar) {
    var ps = datos.p.split(" "), N = ps.length, i = 0;
    var l = { palabras: ps, n: new Uint8Array(N), ac: new Uint8Array(N), cons: new Array(N), ason: new Array(N), idx: Object.create(null),
              porCons: Object.create(null), porConsSeseo: null, porAson: Object.create(null), info: datos };
    function tanda(hasta) {
      for (; i < hasta; i++) {
        cache = null;
        var a = analizar(ps[i]);
        l.n[i] = a.n; l.ac[i] = a.n - a.tonica; l.cons[i] = a.consonante; l.ason[i] = a.asonante; l.idx[ps[i]] = i;
        (l.porCons[a.consonante] || (l.porCons[a.consonante] = [])).push(i);
        (l.porAson[a.asonante] || (l.porAson[a.asonante] = [])).push(i);
      }
      cache = null;
    }
    function fin() { L = l; api.lista = true; api.total = N; }
    if (!alTerminar) { tanda(N); fin(); return N; }
    (function sigue() {
      tanda(Math.min(N, i + 6000));
      if (i < N) setTimeout(sigue, 0); else { fin(); alTerminar(N); }
    })();
    return N;
  }
  function conSeseo() {
    if (L.porConsSeseo) return L.porConsSeseo;
    var m = Object.create(null), i, k;
    for (i = 0; i < L.palabras.length; i++) { k = sesear(L.cons[i]); (m[k] || (m[k] = [])).push(i); }
    return L.porConsSeseo = m;
  }
  function agrupar(ids) {         // [{n: sílabas, palabras: [...]}], de menos a más sílabas; dentro, de más a menos frecuente
    var g = {}, out = [], i, k;
    for (i = 0; i < ids.length; i++) { k = L.n[ids[i]]; (g[k] || (g[k] = [])).push(L.palabras[ids[i]]); }
    for (k in g) out.push({ n: +k, palabras: g[k] });
    out.sort(function (x, y) { return x.n - y.n; });
    return out;
  }

  /* Busca las rimas de una palabra o de una terminación.
     Devuelve {analisis, enLista, consonantes: [{n, palabras}], asonantes: [...], totalConsonantes, totalAsonantes}
     Las asonantes no repiten las consonantes. */
  function buscar(texto, opciones) {
    var a = analizar(texto), seseo = !!(opciones && opciones.seseo);
    if (!a) return null;
    var r = { analisis: a, enLista: false, consonantes: [], asonantes: [], totalConsonantes: 0, totalAsonantes: 0, lista: !!L };
    if (!L || a.sinVocal) return r;
    r.enLista = a.palabra in L.idx;
    var kc = seseo ? sesear(a.consonante) : a.consonante, yo = r.enLista ? L.idx[a.palabra] : -1;
    var c = ((seseo ? conSeseo() : L.porCons)[kc] || []).filter(function (i) { return i !== yo; });
    var as = (L.porAson[a.asonante] || []).filter(function (i) { return i !== yo && (seseo ? sesear(L.cons[i]) : L.cons[i]) !== kc; });
    // primero las de la misma acentuación (esdrújula con esdrújula), después las demás; dentro, por frecuencia
    var ac = a.n - a.tonica, igual = [], otras = [];
    as.forEach(function (i) { (L.ac[i] === ac ? igual : otras).push(i); });
    as = igual.concat(otras);
    r.consonantes = agrupar(c); r.asonantes = agrupar(as);
    r.totalConsonantes = c.length; r.totalAsonantes = as.length;
    return r;
  }

  var api = { analizar: analizar, limpiar: limpiar, claveConsonante: claveConsonante, claveAsonante: claveAsonante,
              rimanConsonante: rimanConsonante, rimanAsonante: rimanAsonante, cargar: cargar, buscar: buscar, lista: false, total: 0 };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Rimas = api;
})(typeof window !== "undefined" ? window : this);
