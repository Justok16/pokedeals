// Erzeugt de_reime/reime_seiten.json: die Reime der Seiten /de/reime-auf/<wort>, mit demselben Rechenkern wie das Werkzeug.
//
//   python3 de_reime/make_reime.py && node de_reime/make_seiten.js
"use strict";
const fs = require("fs"), path = require("path");
const ICI = __dirname;
const R = require("./reime.js");
const S = require("../de/silben.js");
R.laden(require("./reime_dict.js"));
S.laden(require("../de/silben_daten.js"));
const IPA = JSON.parse(fs.readFileSync(path.join(ICI, "seiten_ipa.json"), "utf8"));
const MINIMUM = 15, PRO_GRUPPE = 40, UNREIN = 30;

function slug(w) {
  return w.toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
    .normalize("NFKD").replace(/[^a-z0-9]/g, "");
}
// Anzahl der Silbenkerne im Reimteil (Vokale ohne « ̯ »)
function kerne(k) {
  let n = 0;
  for (let i = 0; i < k.length; i++) if ("aɐeɛəiɪoɔuʊyʏøœæ".includes(k[i]) && k[i + 1] !== "̯") n++;
  return n;
}
// Geschriebene Reimendung: ab dem Vokal der ersten Reimsilbe (Herz → erz, Liebe → iebe)
function endung(wort, k) {
  const r = S.wort(wort), n = kerne(k);
  const teil = r.silben.slice(Math.max(0, r.silben.length - n)).join("");
  const m = /[aeiouyäöü].*$/i.exec(teil);
  return (m ? m[0] : teil).toLowerCase();
}

const woerter = fs.readFileSync(path.join(ICI, "seiten_liste.txt"), "utf8").split("\n")
  .filter(l => !l.startsWith("#")).join(" ").split(/\s+/).filter(Boolean);
const seiten = [], ohne = [], gesehen = new Set();
for (const w of woerter) {
  if (gesehen.has(w.toLowerCase())) continue;
  gesehen.add(w.toLowerCase());
  const l = R.lesarten(w).filter(x => !x.alt)[0] || R.lesarten(w)[0];
  if (!l) { ohne.push(w + " (unbekannt)"); continue; }
  const g = R.reine(l.k, w), tot = R.anzahl(g);
  if (tot < MINIMUM) { ohne.push(w + " (" + tot + ")"); continue; }
  const un = R.unreine(l.k, w);
  const si = S.wort(w);
  seiten.push({
    wort: w, slug: slug(w), ipa: IPA[w.toLowerCase()] || "", reim: l.k, endung: endung(w, l.k),
    silben: si.silben, n: l.n, trennung: S.trennform(si), gesamt: tot,
    gruppen: g.map(x => ({ n: x.n, gesamt: x.woerter.length, woerter: x.woerter.slice(0, PRO_GRUPPE) })),
    unrein: un.slice(0, UNREIN), unreinGesamt: un.length
  });
}
const doppelt = seiten.map(s => s.slug).filter((s, i, a) => a.indexOf(s) !== i);
if (doppelt.length) throw new Error("Adressen doppelt: " + doppelt.join(", "));
fs.writeFileSync(path.join(ICI, "reime_seiten.json"), JSON.stringify({ woerter: R.woerter, seiten }, null, 0));
console.log(seiten.length + " Seiten; ohne Seite (weniger als " + MINIMUM + " reine Reime): " + ohne.join(", "));
