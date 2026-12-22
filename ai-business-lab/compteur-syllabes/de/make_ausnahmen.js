// Vergleicht die Regeln (Trennmuster + Silbenregeln) mit dem deutschen Wiktionary und schreibt de/silben_daten.js.
//
//   python3 de/make_silben.py && node de/make_ausnahmen.js            # Daten neu erzeugen
//   node de/make_ausnahmen.js --stichprobe 300 --seed 7               # nur messen, Stichprobe in de/stichprobe_300.tsv
//
// Eine berechnete Trennung gilt als richtig, wenn ihre Trennstellen genau denen einer Wiktionary-Trennung entsprechen.
// Wiktionary schreibt Varianten mit einem Konsonanten allein (Fe·b·ru·ar = Feb-ru-ar oder Fe-bru-ar): beide gelten.
// Eine berechnete Silbenzahl gilt als richtig, wenn sie einer der IPA-Umschriften des Wiktionary entspricht
// (Silbenkerne: Vokale ohne « ̯ », silbische Konsonanten mit « ̩ »).
// Jedes Wort, das die Regeln falsch trennen, kommt mit der Wiktionary-Trennung ins Wörterbuch (ausnahmen).
"use strict";
const fs = require("fs"), path = require("path");
const ICI = __dirname;
const S = require("./silben.js");
const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const NUR_MESSEN = args.includes("--stichprobe");

const muster = fs.readFileSync(path.join(ICI, "quellen", "muster.txt"), "utf8");
S.laden({ muster, ausnahmen: "" });

const VOK = /[aeiouyäöüéèêáàâíìîóòôúùû]/i;
function erwartet(ref, w) {
  // -> {pflicht:Set, gruppen:[[p1,p2,…]]}: eine Folge von Teilen ohne Vokal (Ka-ta-s-t-ro-phe) erlaubt genau eine ihrer Grenzen.
  const teile = ref.split("-"), pflicht = new Set(), gruppen = [], grenzen = [];
  let pos = 0;
  teile.forEach((t, i) => { if (i) grenzen.push(pos); pos += t.length; });
  const inGruppe = new Set();
  for (let i = 1; i < teile.length - 1; i++) {
    if (VOK.test(teile[i])) continue;
    let j = i;
    while (j + 1 < teile.length - 1 && !VOK.test(teile[j + 1])) j++;
    const g = [];
    for (let k = i - 1; k <= j; k++) { g.push(grenzen[k]); inGruppe.add(grenzen[k]); }
    gruppen.push(g); i = j;
  }
  grenzen.forEach(g => { if (!inGruppe.has(g) && g > 1 && g < w.length - 1) pflicht.add(g); });
  return { pflicht, gruppen };
}
function passt(trenn, ref, w) {
  const e = erwartet(ref, w), t = new Set(trenn);
  for (const p of e.pflicht) if (!t.has(p)) return false;
  for (const g of e.gruppen) if (g.filter(p => t.has(p)).length !== 1) return false;
  const erlaubt = new Set([...e.pflicht, ...e.gruppen.flat()]);
  for (const p of t) if (!erlaubt.has(p)) return false;
  return true;
}
// Wörterbuchform einer Wiktionary-Trennung: ein Konsonant allein geht zur folgenden Silbe (Fe-bru-ar).
function wbForm(ref) {
  const teile = ref.split("-"), aus = [];
  for (let i = 0; i < teile.length; i++) {
    if (i > 0 && i < teile.length - 1 && !VOK.test(teile[i])) { teile[i + 1] = teile[i] + teile[i + 1]; continue; }
    aus.push(teile[i]);
  }
  // Ränder: ein einzelner Buchstabe wird nie abgetrennt
  return aus.join("-").toLowerCase();
}

const zeilen = fs.readFileSync(path.join(ICI, "quellen", "referenz_de.tsv"), "utf8").trim().split("\n").map(l => {
  const c = l.split("\t");
  return { w: c[0], rang: +c[1], refs: c[2].split("|"), ipa: c[3] ? c[3].split(",").map(Number) : [], pos: c[4] };
});

let okT = 0, okS = 0, mitIpa = 0;
const ausnahmen = [];
const ergebnis = new Map();
for (const z of zeilen) {
  const r = S.wort(z.w);
  const t = z.refs.some(ref => passt(r.trenn, ref, z.w));
  const s = z.ipa.length ? z.ipa.includes(r.n) : null;
  ergebnis.set(z.w, { r, t, s });
  if (t) okT++; else ausnahmen.push(z);
  if (s !== null) { mitIpa++; if (s) okS++; }
}
const pc = (a, b) => (100 * a / b).toFixed(2) + " %";
const liste = zeilen.filter(z => z.rang > 0);
console.log(`Regeln ohne Wörterbuch, davon ${liste.length} Wörter aus mots/listes/de.txt: Trennstellen ${pc(liste.filter(z => ergebnis.get(z.w).t).length, liste.length)}, Silben ${pc(liste.filter(z => ergebnis.get(z.w).s).length, liste.filter(z => z.ipa.length).length)}`);
console.log(`Regeln ohne Wörterbuch, alle ${zeilen.length} Wörter mit Wiktionary-Trennung:`);
console.log(`  Trennstellen richtig: ${okT} (${pc(okT, zeilen.length)})`);
console.log(`  Silbenzahl richtig:   ${okS} von ${mitIpa} mit IPA (${pc(okS, mitIpa)})`);

// Zufallsstichprobe (fester Seed), Regeln ohne Wörterbuch = Wörter, die das Wörterbuch nicht kennt
function zufall(seed) { let x = seed >>> 0; return () => { x = (x * 1664525 + 1013904223) >>> 0; return x / 4294967296; }; }
const n = +opt("--stichprobe", 300), seed = +opt("--seed", 7), rnd = zufall(seed);
const mitBeidem = zeilen.filter(z => z.ipa.length && z.rang > 0);   // Stichprobe aus mots/listes/de.txt
const probe = [], gesehen = new Set();
while (probe.length < n) { const z = mitBeidem[Math.floor(rnd() * mitBeidem.length)]; if (!gesehen.has(z.w)) { gesehen.add(z.w); probe.push(z); } }
let pT = 0, pS = 0;
const tsv = ["wort\trang\twiktionary\tipa_silben\tberechnet_trennung\tberechnet_silben\tanzahl\ttrennung_ok\tsilben_ok"];
for (const z of probe) {
  const e = ergebnis.get(z.w);
  if (e.t) pT++; if (e.s) pS++;
  tsv.push([z.w, z.rang, z.refs.join("|"), z.ipa.join(","), S.trennform(e.r), S.silbenform(e.r), e.r.n, e.t ? "ja" : "NEIN", e.s ? "ja" : "NEIN"].join("\t"));
}
console.log(`Stichprobe ${n} Wörter (Seed ${seed}), Regeln ohne Wörterbuch: Trennstellen ${pT}/${n} (${pc(pT, n)}), Silben ${pS}/${n} (${pc(pS, n)})`);
fs.writeFileSync(path.join(ICI, `stichprobe_${n}_seed${seed}.tsv`), tsv.join("\n") + "\n");
if (args.includes("--fehler")) fs.writeFileSync(opt("--fehler"), ausnahmen.map(z => [z.rang, z.w, z.refs.join("|"), S.trennform(ergebnis.get(z.w).r)].join("\t")).join("\n") + "\n");
if (NUR_MESSEN) process.exit(0);

// Wörterbuch: für jedes Wort, das die Regeln falsch trennen oder falsch zählen, ein Eintrag mit Wiktionary-Trennung
// und der Silbenzahl der IPA-Umschrift. Zeichen: « - » Trennstelle und Silbengrenze, « · » nur Silbengrenze, « ~ » nur Trennstelle.
function eintrag(z, r) {
  const w = z.w.toLowerCase(), g = S._berechnet(w);
  const ref = z.refs[0];
  const e = erwartet(ref, z.w), T = new Set(e.pflicht);
  for (const gr of e.gruppen) T.add(gr[0]);        // Variante: die Konsonanten kommen zusammen auf die neue Zeile (Fe-bru-ar, Pä-da-go-gik)
  // Rechtschreibsilben: Trennstellen + Grenzen, die man nicht trennt (einzelner Vokal am Rand oder an der Fuge)
  const B = new Set(T);
  for (const p of g) if (p === 1 || p === w.length - 1 || (g.nurSilbe && g.nurSilbe[p])) B.add(p);
  let Sp = S._gesprochen(w, [...B].sort((x, y) => x - y));
  if (z.ipa.length) {
    const ziel = z.ipa.slice().sort((x, y) => Math.abs(x - Sp.length - 1) - Math.abs(y - Sp.length - 1))[0];
    const vok = c => /[aeiouyäöü]/.test(c || "");
    const rang = c => "iuyeoaäöü".indexOf(c);
    while (Sp.length + 1 > ziel) {                                   // zu viele Silben: einen Hiat zusammenziehen
      const k = Sp.filter(p => vok(w[p - 1]) && vok(w[p])).sort((x, y) => rang(w[x - 1]) - rang(w[y - 1]))[0];
      if (k === undefined) break;
      Sp = Sp.filter(p => p !== k);
    }
    const mehr = g.filter(p => !Sp.includes(p)).concat([...B].filter(p => !Sp.includes(p)));
    while (Sp.length + 1 < ziel && mehr.length) { Sp.push(mehr.shift()); Sp = [...new Set(Sp)].sort((x, y) => x - y); }
  }
  const SS = new Set(Sp);
  let out = "";
  for (let i = 0; i < w.length; i++) {
    if (i) out += SS.has(i) && T.has(i) ? "-" : SS.has(i) ? "·" : T.has(i) ? "~" : "";
    out += w[i];
  }
  return out;
}
const formen = [];
for (const z of zeilen) {
  const e = ergebnis.get(z.w);
  if (e.t && e.s !== false) continue;
  formen.push(eintrag(z, e.r));
}
// Beispiele des Amtlichen Regelwerks (2024, §§ 84–90), die die Regeln allein anders trennen würden.
const AMTLICH = ["ju-li-a·bend", "fa-shion"];
for (const a of AMTLICH) {
  const k = a.replace(/[-·~]/g, ""), i = formen.findIndex(f => f.replace(/[-·~]/g, "") === k);
  if (i >= 0) formen[i] = a; else formen.push(a);
}
const daten = "/* Daten der Silbentrennung: TeX-Trennmuster hyph-de-1996 (Deutschsprachige Trennmustermannschaft, Version 2024-02-28, MIT-Lizenz)\n"
  + " * und Wörterbuch der Wörter, die die Regeln anders trennen als das deutsche Wiktionary (CC BY-SA 4.0). Quellen: /de/LIZENZ-DATEN.txt */\n"
  + "var SilbenDaten={muster:" + JSON.stringify(muster.trim().split("\n").join(" ")) + ",\nausnahmen:" + JSON.stringify(formen.join(" ")) + "};\n"
  + "if(typeof module!==\"undefined\"&&module.exports)module.exports=SilbenDaten;\n";
fs.writeFileSync(path.join(ICI, "silben_daten.js"), daten);
console.log(`Wörterbuch: ${formen.length} Ausnahmen; silben_daten.js: ${(daten.length / 1024).toFixed(0)} KiB`);
// Kontrolle mit Wörterbuch
S.laden(require(path.join(ICI, "silben_daten.js")));
let kT = 0, kS = 0, kI = 0;
for (const z of zeilen) {
  const r = S.wort(z.w);
  if (z.refs.some(ref => passt(r.trenn, ref, z.w))) kT++;
  if (z.ipa.length) { kI++; if (z.ipa.includes(r.n)) kS++; }
}
console.log(`Mit Wörterbuch: Trennstellen ${kT}/${zeilen.length} (${pc(kT, zeilen.length)}), Silben ${kS}/${kI} (${pc(kS, kI)})`);
const ls = liste.filter(z => ergebnis.get(z.w).t).length, li = liste.filter(z => z.ipa.length), lsi = li.filter(z => ergebnis.get(z.w).s).length;
fs.writeFileSync(path.join(ICI, "silben_stat.json"), JSON.stringify({
  woerter_referenz: zeilen.length, woerter_liste: liste.length, ausnahmen: formen.length,
  regeln_trenn_liste: +(100 * ls / liste.length).toFixed(2), regeln_silben_liste: +(100 * lsi / li.length).toFixed(2),
  regeln_trenn_alle: +(100 * okT / zeilen.length).toFixed(2), regeln_silben_alle: +(100 * okS / mitIpa).toFixed(2),
  stichprobe: { n, seed, trenn: pT, silben: pS }, mit_wb_trenn: +(100 * kT / zeilen.length).toFixed(2), mit_wb_silben: +(100 * kS / kI).toFixed(2)
}, null, 1) + "\n");
