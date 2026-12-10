/* Separador y contador de sílabas en español — motor de cálculo (sin dependencias) */
(function (root) {
  "use strict";
  var FUERTES = "aeoáéó", DEBILES = "iuü", DEBILES_TILDE = "íú";
  var VOCALES = FUERTES + DEBILES + DEBILES_TILDE;
  var GRUPOS = ["pr", "br", "tr", "dr", "cr", "gr", "fr", "kr", "pl", "bl", "cl", "gl", "fl", "kl", "tl"];
  var LETRA = /[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]/;

  function esVocal(c) { return c !== undefined && c !== "" && VOCALES.indexOf(c) !== -1; }

  // Convierte la palabra en unidades: cada unidad es una vocal (v) o una consonante (c, puede ser dígrafo).
  function unidades(pal) {
    var w = pal.toLowerCase(), u = [], i = 0, c, n;
    while (i < w.length) {
      c = w[i]; n = w[i + 1];
      if (c === "q" && n === "u") { u.push({ t: "c", s: pal.substr(i, 2) }); i += 2; continue; }
      if (c === "g" && n === "u" && (w[i + 2] === "e" || w[i + 2] === "i" || w[i + 2] === "é" || w[i + 2] === "í")) { u.push({ t: "c", s: pal.substr(i, 2) }); i += 2; continue; }
      if ((c === "c" && n === "h") || (c === "l" && n === "l") || (c === "r" && n === "r")) { u.push({ t: "c", s: pal.substr(i, 2) }); i += 2; continue; }
      if (c === "y") {
        var sigVocal = esVocal(n);
        // «y» es vocal al final de palabra o entre consonantes (rey, muy, y); consonante ante vocal (yo, playa).
        u.push({ t: sigVocal ? "c" : "v", s: pal[i], y: !sigVocal }); i++; continue;
      }
      u.push({ t: esVocal(c) ? "v" : "c", s: pal[i] }); i++;
    }
    return u;
  }

  function clase(u) {           // F fuerte, D débil átona, T débil tónica con tilde
    var c = u.s.toLowerCase();
    if (u.y) return "D";
    if (FUERTES.indexOf(c) !== -1) return "F";
    if (DEBILES_TILDE.indexOf(c) !== -1) return "T";
    return "D";
  }

  // ¿Hay hiato entre dos vocales contiguas? (la h intercalada no impide el diptongo)
  function hiato(a, b) {
    var x = clase(a), y = clase(b);
    if ((x === "T" && y === "F") || (x === "F" && y === "T")) return true;   // dí-a, ba-úl, re-ír
    if (x === "F" && y === "F") return true;                 // po-e-ta, ca-er
    if (x !== "F" && y !== "F") {                             // dos débiles: «ui», «iu» son diptongo (cuí-da-te, lin-güís-ti-ca)
      var p = a.s.toLowerCase().replace("í", "i").replace("ú", "u").replace("ü", "u");
      var q = b.s.toLowerCase().replace("í", "i").replace("ú", "u").replace("ü", "u");
      return p === q;                                          // chi-i-ta
    }
    return false;                                            // ai, ia, ue, au…
  }

  function silabear(pal) {
    var u = unidades(pal), n = u.length, i;
    // 1) núcleos vocálicos: se agrupan las vocales contiguas (con h muda en medio) que forman diptongo o triptongo
    var nucleos = [], k = 0;
    while (k < n) {
      if (u[k].t !== "v") { k++; continue; }
      var ini = k, fin = k, j = k + 1;
      for (;;) {
        var sig = j, hMuda = false;
        if (sig < n && u[sig].t === "c" && u[sig].s.toLowerCase() === "h" && sig + 1 < n && u[sig + 1].t === "v") { sig++; hMuda = true; }
        if (sig >= n || u[sig].t !== "v") break;
        if (hiato(u[fin], u[sig])) break;
        // h intercalada seguida de diptongo creciente: la sílaba empieza en la h (ca-ca-hue-te, ma-ri-hua-na)
        if (hMuda && clase(u[sig]) !== "F" && sig + 1 < n && u[sig + 1].t === "v" && !hiato(u[sig], u[sig + 1])) break;
        // triptongo: débil + fuerte + débil ; no más de una vocal fuerte por sílaba
        var fuertes = 0, m;
        for (m = ini; m <= fin; m++) if (u[m].t === "v" && clase(u[m]) === "F") fuertes++;
        if (clase(u[sig]) === "F" && fuertes >= 1) break;
        if (fuertes === 0 && clase(u[sig]) === "D" && fin > ini) break;   // tres débiles seguidas
        if (fuertes >= 1 && clase(u[fin]) === "D" && fin > ini && clase(u[sig]) === "D") break;
        if (fuertes >= 1 && clase(u[fin]) === "D" && clase(u[ini]) === "F" && fin > ini) break;
        void hMuda; fin = sig; j = sig + 1;
      }
      nucleos.push([ini, fin]); k = fin + 1;
    }
    if (!nucleos.length) return [pal];
    // 2) reparto de consonantes entre núcleos
    var cortes = [];
    for (i = 0; i < nucleos.length - 1; i++) {
      var a = nucleos[i][1] + 1, b = nucleos[i + 1][0];   // consonantes en [a, b)
      var cs = b - a, corte;
      if (cs === 0) corte = b;
      else if (cs === 1) corte = a;
      else {
        var par = (u[b - 2].s + u[b - 1].s).toLowerCase();
        var inseparable = u[b - 2].s.length === 1 && u[b - 1].s.length === 1 && GRUPOS.indexOf(par) !== -1;
        corte = inseparable ? b - 2 : b - 1;
        if (cs === 2 && !inseparable) corte = a + 1;
      }
      cortes.push(corte);
    }
    var sil = [], desde = 0;
    cortes.push(n);
    for (i = 0; i < cortes.length; i++) {
      var s = "";
      for (k = desde; k < cortes[i]; k++) s += u[k].s;
      sil.push(s); desde = cortes[i];
    }
    return sil;
  }

  // Índice (desde el final: 1 aguda, 2 llana, 3 esdrújula, 4 sobresdrújula) de la sílaba tónica
  function tonica(sil) {
    var i, n = sil.length;
    for (i = 0; i < n; i++) if (/[áéíóú]/i.test(sil[i])) return n - i;
    if (n === 1) return 1;
    var pal = sil.join("").toLowerCase(), ult = pal[pal.length - 1];
    if ("aeiouns".indexOf(ult) !== -1) return 2;
    return 1;
  }
  function tipo(sil) { return ["", "aguda", "llana", "esdrújula", "sobresdrújula"][Math.min(tonica(sil), 4)]; }

  function palabras(linea) { return linea.match(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g) || []; }
  function empiezaVocal(p) {
    var w = p.toLowerCase();
    if (/^h(ie|ue|ui|ia)/.test(w)) return false;              // la hierba, el hueso: sin sinalefa
    if (w[0] === "h") w = w.slice(1);
    if (w[0] === "y") return w.length === 1;
    return esVocal(w[0]);
  }
  function terminaVocal(p) {
    var w = p.toLowerCase(), c = w.slice(-1);
    if (c === "y") return w.length === 1;                      // soy, hoy, rey: la «y» final no hace sinalefa
    return esVocal(c);
  }

  // Análisis de un verso: sílabas gramaticales, sinalefas y sílabas métricas (ley del acento final)
  function verso(linea) {
    var ps = palabras(linea), det = [], gram = 0, sinalefas = 0, i;
    for (i = 0; i < ps.length; i++) {
      var s = silabear(ps[i]); gram += s.length;
      var une = i > 0 && terminaVocal(ps[i - 1]) && empiezaVocal(ps[i]);
      // la conjunción «y» entre vocales se une a un solo lado (ro-sa-ya-zu-ce-na)
      if (une && i > 1 && ps[i - 1].toLowerCase() === "y" && det[i - 1].sinalefa) une = false;
      if (une) sinalefas++;
      det.push({ palabra: ps[i], silabas: s, sinalefa: une });
    }
    var ajuste = 0, final = "";
    if (ps.length) {
      var t = tonica(det[det.length - 1].silabas);
      final = t === 1 ? "aguda" : t === 2 ? "llana" : "esdrújula";
      ajuste = t === 1 ? 1 : t === 2 ? 0 : -1;
    }
    return { palabras: det, gramaticales: gram, sinalefas: sinalefas, ajuste: ajuste, final: final, metricas: ps.length ? gram - sinalefas + ajuste : 0 };
  }

  function texto(t) {
    var ls = t.split(/\r?\n/), out = [], g = 0, m = 0, np = 0, i;
    for (i = 0; i < ls.length; i++) { var v = verso(ls[i]); out.push(v); g += v.gramaticales; m += v.metricas; np += v.palabras.length; }
    return { versos: out, gramaticales: g, metricas: m, palabras: np };
  }

  var api = { silabear: silabear, tipo: tipo, verso: verso, texto: texto, LETRA: LETRA };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.Silabas = api;
})(typeof window !== "undefined" ? window : this);
