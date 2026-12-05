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
const MAXIMUM = 330, PRO_GRUPPE_AUTO = 30, UNREIN_AUTO = 20, RANG_AUTO = 12000;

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
const seiten = [], ohne = [], gesehen = new Set(), reime = new Set(), slugs = new Set();
function seite(w, auto) {
  const l = R.lesarten(w).filter(x => !x.alt)[0] || R.lesarten(w)[0];
  if (!l) { if (!auto) ohne.push(w + " (unbekannt)"); return; }
  if (auto && (reime.has(l.k) || slugs.has(slug(w)))) return;            // nur eine neue Seite pro Reim
  const g = R.reine(l.k, w), tot = R.anzahl(g);
  if (tot < MINIMUM) { if (!auto) ohne.push(w + " (" + tot + ")"); return; }
  const un = R.unreine(l.k, w);
  const si = S.wort(w);
  reime.add(l.k); slugs.add(slug(w));
  seiten.push({
    wort: w, slug: slug(w), ipa: IPA[w.toLowerCase()] || "", reim: l.k, endung: endung(w, l.k),
    silben: si.silben, n: l.n, trennung: S.trennform(si), gesamt: tot,
    gruppen: g.map(x => ({ n: x.n, gesamt: x.woerter.length, woerter: x.woerter.slice(0, auto ? PRO_GRUPPE_AUTO : PRO_GRUPPE) })),
    unrein: un.slice(0, auto ? UNREIN_AUTO : UNREIN), unreinGesamt: un.length
  });
}
for (const w of woerter) {
  if (gesehen.has(w.toLowerCase())) continue;
  gesehen.add(w.toLowerCase());
  seite(w, false);
}
// Danach die häufigsten Wörter des Reimwörterbuchs: nur eines je neuem Reim, wieder mit mindestens 15 reinen Reimen.
// Keine groben Wörter (geschlossene Liste syllabes_mots/exclus.json, zusätzlich zum Filter der Daten). Die Liste der so
// gewählten Wörter steht in seiten_auto.txt (make_reime.py liest sie für die Aussprache in seiten_ipa.json).
const vonHand = seiten.length, auto = [];
const schreibung = new Map();
fs.readFileSync(path.join(ICI, "..", "mots", "listes", "de.txt"), "utf8").split(/\s+/).forEach(x => schreibung.set(x.toLowerCase(), x));
const M = require("../syllabes_mots/moteurs.js");
for (const w of M.candidats("de").slice(0, RANG_AUTO)) {
  if (seiten.length >= MAXIMUM) break;
  if (!/^[A-Za-zÄÖÜäöüß]{3,}$/.test(w) || gesehen.has(w.toLowerCase()) || M.estExclu("de", w)) continue;
  if (schreibung.has(w.toLowerCase()) && schreibung.get(w.toLowerCase()) !== w) continue;   // „Ist“, „Habe“: Großschreibung unsicher
  gesehen.add(w.toLowerCase());
  const vorher = seiten.length;
  seite(w, true);
  if (seiten.length > vorher) auto.push(w);
}
fs.writeFileSync(path.join(ICI, "seiten_auto.txt"), "# Von make_seiten.js nach Häufigkeit gewählte Wörter (ein Wort je neuem Reim): nicht von Hand ändern.\n"
  + auto.join(" ").replace(/(.{1,110})( |$)/g, "$1\n"));
const doppelt = seiten.map(s => s.slug).filter((s, i, a) => a.indexOf(s) !== i);
if (doppelt.length) throw new Error("Adressen doppelt: " + doppelt.join(", "));
fs.writeFileSync(path.join(ICI, "reime_seiten.json"), JSON.stringify({ woerter: R.woerter, seiten }, null, 0));
console.log(vonHand + " Seiten aus seiten_liste.txt, " + (seiten.length - vonHand) + " nach Häufigkeit");
console.log(seiten.length + " Seiten; ohne Seite (weniger als " + MINIMUM + " reine Reime): " + ohne.join(", "));
