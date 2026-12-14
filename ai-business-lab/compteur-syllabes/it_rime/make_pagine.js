// Genera it_rime/rime_pagine.json: le rime già pronte per le pagine statiche /it/rime-con/<parola>, calcolate dal motore vero
// (rimario.js) sui dati di rime_dict.js. Non rigenera i dati: per quello c'è make_rime.py, che alla fine chiama questo script.
//
//   node it_rime/make_pagine.js
//
// 1) le parole scelte a mano di pagine_parole.txt (poesia, canzoni, auguri);
// 2) poi le parole più comuni di mots/listes/it.txt, una sola per ogni rima che non ha ancora una pagina.
// Sempre con almeno 15 rime perfette; mai parole volgari (elenco chiuso di syllabes_mots/exclus.json, oltre al filtro dei dati).
"use strict";
const fs = require("fs"), path = require("path");
const QUI = __dirname;
const R = require("./rimario.js");
R.carica(require("./rime_dict.js").RIME_DATI);
const MINIMO = 15, MASSIMO = 300, PER_GRUPPO = 60, ASSONANZE = 40, PER_GRUPPO_AUTO = 40, ASSONANZE_AUTO = 24, RANGO_MASSIMO = 12000;
const stat = JSON.parse(fs.readFileSync(path.join(QUI, "rime_stat.json"), "utf8"));
const leggi = f => fs.readFileSync(f, "utf8").split("\n").filter(l => !l.startsWith("#")).join(" ").split(/\s+/).filter(Boolean);
const scelte = leggi(path.join(QUI, "pagine_parole.txt"));
const escluse = new Set(JSON.parse(fs.readFileSync(path.join(QUI, "..", "syllabes_mots", "exclus.json"), "utf8")).it);

function pagina(w, auto) {
  const l = R.letture(w)[0]; if (!l || !l.noto) return null;
  if (auto && l.parola !== w) return null;
  const g = R.rime(l.chiave, l.parola), a = R.assonanze(l.chiave, l.parola);
  return { parola: l.parola, k: l.k, sillabe: l.sillabe, tonica: l.tonica, tipo: l.tipo, chiave: l.chiave,
    totale: g.reduce((s, x) => s + x.parole.length, 0),
    gruppi: g.map(x => ({ n: x.n, totale: x.parole.length, parole: x.parole.slice(0, auto ? PER_GRUPPO_AUTO : PER_GRUPPO).map(v => v.p) })),
    assonanze: a.slice(0, auto ? ASSONANZE_AUTO : ASSONANZE).map(v => v.p), totaleAssonanze: a.length };
}
const pagine = [], escluseMano = [], viste = new Set(), chiavi = new Set();
for (const w of scelte) {
  const p = pagina(w, false);
  if (!p) { escluseMano.push(w + " (sconosciuta)"); continue; }
  if (p.totale < MINIMO) { escluseMano.push(w + ":" + p.totale); continue; }
  if (viste.has(p.parola)) continue;
  viste.add(p.parola); chiavi.add(p.chiave); pagine.push(p);
}
const aMano = pagine.length;
const sigla = w => w.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
const sigle = new Set(pagine.map(p => sigla(p.parola)));
for (const w of leggi(path.join(QUI, "..", "mots", "listes", "it.txt")).slice(0, RANGO_MASSIMO)) {
  if (pagine.length >= MASSIMO) break;
  if (!/^[a-zàèéìòóù]{3,}$/.test(w) || escluse.has(w) || viste.has(w) || sigle.has(sigla(w))) continue;
  const ls = R.letture(w);
  if (!ls.length || !ls[0].noto || ls.length > 1 || ls[0].incerta) continue;          // niente omografi né letture incerte
  if (chiavi.has(ls[0].chiave)) continue;
  const p = pagina(w, true);
  if (!p || p.totale < MINIMO) continue;
  viste.add(w); sigle.add(sigla(w)); chiavi.add(p.chiave); pagine.push(p);
}
fs.writeFileSync(path.join(QUI, "rime_pagine.json"), JSON.stringify({ impronta: stat.impronta, parole: stat.parole, pagine }));
console.log("pagine «rime con»: " + aMano + " scelte a mano, " + (pagine.length - aMano) + " per frequenza (una per rima nuova)");
console.log("   escluse (meno di " + MINIMO + " rime perfette):", escluseMano.join(", "));
