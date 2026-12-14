// Contrôles des calculs des outils (pourcentages, nombres au hasard, dés, mots de passe, roue) : node generateurs/test.js
const G = require("./gen.js");
let ok = 0, ko = 0;
function egal(nom, obtenu, attendu) {
  if (JSON.stringify(obtenu) === JSON.stringify(attendu)) ok++;
  else { ko++; console.log("ÉCHEC", nom, "| attendu", JSON.stringify(attendu), "| obtenu", JSON.stringify(obtenu)); }
}
function vrai(nom, condition, detail) {
  if (condition) ok++; else { ko++; console.log("ÉCHEC", nom, detail === undefined ? "" : "| " + JSON.stringify(detail)); }
}
function proche(nom, obtenu, attendu, eps) {
  vrai(nom, Math.abs(obtenu - attendu) <= (eps || 1e-9), { attendu, obtenu });
}
function leve(nom, f) {
  let lance = false;
  try { f(); } catch (e) { lance = true; }
  vrai(nom, lance);
}

// Générateur pseudo-aléatoire déterministe (splitmix32) : des entiers de 32 bits, pour des tests reproductibles.
function graine(s) {
  let a = s >>> 0;
  return function () {
    a = (a + 0x9e3779b9) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 16), 0x85ebca6b) >>> 0;
    t = Math.imul(t ^ (t >>> 13), 0xc2b2ae35) >>> 0;
    return (t ^ (t >>> 16)) >>> 0;
  };
}
// Générateur qui rend une suite donnée de valeurs, puis échoue.
function suite(valeurs) {
  let i = 0;
  const f = () => { if (i >= valeurs.length) throw new Error("suite épuisée"); return valeurs[i++]; };
  f.appels = () => i;
  return f;
}
// Valeur critique du khi-deux à 0,1 % pour 5, 6 et 9 degrés de liberté (tables usuelles).
const CRITIQUE = { 5: 20.515, 6: 22.458, 9: 27.877 };

// ------------------------------------------------------------------ parseNombre
const NOMBRES = [
  ["12", 12], ["12,5", 12.5], ["12.5", 12.5], ["1 234,5", 1234.5], ["1 234,5", 1234.5], ["1 234,5", 1234.5], ["1.234,5", 1234.5],
  ["1,234.5", 1234.5], ["-3", -3], ["−3", -3], ["+4", 4], ["-3,5", -3.5], ["−1 234,5", -1234.5], ["0", 0], ["-0", 0], ["0,5", 0.5],
  [",5", 0.5], [".5", 0.5], ["5.", 5], ["5,", 5], ["1.234.567", 1234567], ["1,234,567", 1234567], ["1.234.567,89", 1234567.89],
  ["1,234,567.89", 1234567.89], ["1'234", 1234], ["1’234,5", 1234.5], ["  42  ", 42], ["1 000", 1000], ["100", 100], ["007", 7],
  ["1.234", 1.234], ["1,234", 1.234], ["3.14159", 3.14159], ["1e3", NaN], ["abc", NaN], ["", NaN], ["   ", NaN], ["-", NaN], [",", NaN],
  [".", NaN], ["1,5,5", NaN], ["1.2.3,4", NaN], ["1,2.3,4", NaN], ["12,5%", NaN], ["--3", NaN], ["+-3", NaN], ["3-", NaN], ["1 2 3", 123],
  ["1..2", NaN], ["12,34,56", NaN], [null, NaN], [undefined, NaN], [12.5, 12.5], [0, 0], ["Infinity", NaN], ["1" + "0".repeat(400), NaN],
];
for (const [s, v] of NOMBRES) {
  const r = G.parseNombre(s);
  vrai("parseNombre " + JSON.stringify(s), (Number.isNaN(v) ? Number.isNaN(r) : r === v), { attendu: v, obtenu: r });
}

// avec le séparateur décimal de la langue : le cas ambigu « 1.234 » / « 1,234 »
const LOCALE = [["1.234", ",", 1234], ["1,234", ".", 1234], ["1,234", ",", 1.234], ["1.234", ".", 1.234], ["12.345", ",", 12345], ["123.456", ",", 123456],
  ["1234.567", ",", 1234.567], ["0.123", ",", 0.123], ["1.23", ",", 1.23], ["1.2345", ",", 1.2345], ["-1.234", ",", -1234], ["1.234,5", ",", 1234.5], ["1.234.567", ",", 1234567],
  ["12,5", ",", 12.5], ["12.5", ",", 12.5], ["1.234", undefined, 1.234]];
for (const [s, h, v] of LOCALE) egal("parseNombre " + s + " avec " + h, G.parseNombre(s, h), v);

// ------------------------------------------------------------------ formater
const FORMATS = [
  [1234.5678, "fr-FR", 4, "1 234,5678"], [1234.5678, "en-US", 2, "1,234.57"], [1234.5678, "de-DE", 2, "1.234,57"], [0.1 + 0.2, "en-US", 4, "0.3"],
  [-0.00001, "en-US", 4, "0"], [2.5, "en-US", 0, "3"], [-2.5, "en-US", 0, "-3"], [1.005, "en-US", 2, "1.01"], [100, "en-US", 4, "100"],
  [NaN, "en-US", 2, "—"], [Infinity, "en-US", 2, "—"], [-7.25, "en-US", 1, "-7.3"], [1e21, "en-US", 2, "1,000,000,000,000,000,000,000"],
];
for (const [v, loc, max, att] of FORMATS) {
  const r = G.formater(v, loc, max).replace(/[  ]/g, " ");
  egal("formater " + v + " " + loc, r, att);
}

// ------------------------------------------------------------------ pourcentages
const P = G.pct;
proche("partDe 20 % de 150", P.partDe(20, 150), 30);
proche("partDe 0 % de 150", P.partDe(0, 150), 0);
proche("partDe 100 % de 7", P.partDe(100, 7), 7);
proche("partDe 12,5 % de 80", P.partDe(12.5, 80), 10);
proche("partDe négatif", P.partDe(-10, 50), -5);
proche("partDe sur négatif", P.partDe(10, -50), -5);
proche("partDe 150 %", P.partDe(150, 40), 60);
proche("quel % : 30 de 150", P.quelPourcentage(30, 150), 20);
proche("quel % : 150 de 30", P.quelPourcentage(150, 30), 500);
proche("quel % : 0 de 5", P.quelPourcentage(0, 5), 0);
proche("quel % : -5 de 20", P.quelPourcentage(-5, 20), -25);
proche("quel % : 5 de -20", P.quelPourcentage(5, -20), -25);
vrai("quel % : division par zéro", Number.isNaN(P.quelPourcentage(5, 0)));
vrai("quel % : 0 de 0", Number.isNaN(P.quelPourcentage(0, 0)));
proche("évolution 80 → 100", P.evolution(80, 100), 25);
proche("évolution 100 → 80", P.evolution(100, 80), -20);
proche("évolution 50 → 50", P.evolution(50, 50), 0);
proche("évolution 100 → 0", P.evolution(100, 0), -100);
proche("évolution 100 → 200", P.evolution(100, 200), 100);
proche("évolution négatif -100 → -50 (hausse)", P.evolution(-100, -50), 50);
proche("évolution négatif -50 → -100 (baisse)", P.evolution(-50, -100), -100);
proche("évolution -10 → 10", P.evolution(-10, 10), 200);
vrai("évolution depuis 0", Number.isNaN(P.evolution(0, 10)));
proche("appliquer +20 % à 100", P.appliquer(100, 20, 1), 120);
proche("appliquer -20 % à 100", P.appliquer(100, 20, -1), 80);
proche("appliquer +0 %", P.appliquer(55, 0, 1), 55);
proche("appliquer -100 %", P.appliquer(55, 100, -1), 0);
proche("appliquer +100 %", P.appliquer(55, 100, 1), 110);
proche("appliquer -150 % (négatif)", P.appliquer(100, 150, -1), -50);
proche("appliquer sur négatif", P.appliquer(-100, 10, 1), -110);
proche("retrouver : 120 après +20 %", P.retrouver(120, 20, 1), 100);
proche("retrouver : 80 après -20 %", P.retrouver(80, 20, -1), 100);
proche("retrouver : 121 après +21 %", P.retrouver(121, 21, 1), 100);
proche("retrouver : 0 après -20 %", P.retrouver(0, 20, -1), 0);
vrai("retrouver : après -100 %", Number.isNaN(P.retrouver(10, 100, -1)));
vrai("retrouver : après +100 % ok", P.retrouver(10, 100, 1) === 5);
proche("inverse : +25 % → -20 %", P.inverse(25, 1), -20);
proche("inverse : -20 % → +25 %", P.inverse(20, -1), 25);
proche("inverse : +100 % → -50 %", P.inverse(100, 1), -50);
proche("inverse : -50 % → +100 %", P.inverse(50, -1), 100);
proche("inverse : 0 %", P.inverse(0, 1), 0);
vrai("inverse : -100 % impossible", Number.isNaN(P.inverse(100, -1)));
vrai("inverse : +x % puis inverse revient au départ", (() => {
  for (const x of [5, 12.5, 33, 80, 250]) {
    const aller = P.appliquer(100, x, 1);
    // inverse renvoie un pourcentage négatif : le prix après la baisse correspondante vaut 100
    if (Math.abs(P.appliquer(aller, Math.abs(P.inverse(x, 1)), -1) - 100) > 1e-9) return false;
  }
  return true;
})());
vrai("évolution et appliquer sont réciproques", (() => {
  for (const [a, b] of [[80, 100], [100, 80], [3, 7], [250, 10], [40, -20]]) {
    if (Math.abs(P.appliquer(a, P.evolution(a, b), 1) - b) > 1e-9) return false;
  }
  return true;
})());

// ------------------------------------------------------------------ entierMax
egal("entierMax(1)", G.entierMax(1, suite([])), 0);
leve("entierMax(0) lève", () => G.entierMax(0, graine(1)));
leve("entierMax(-3) lève", () => G.entierMax(-3, graine(1)));
leve("entierMax(2,5) lève", () => G.entierMax(2.5, graine(1)));
leve("entierMax(2^32+1) lève", () => G.entierMax(4294967297, graine(1)));
leve("entierMax(NaN) lève", () => G.entierMax(NaN, graine(1)));
egal("entierMax(2^32) accepte le maximum", G.entierMax(4294967296, suite([4294967295])), 4294967295);
{
  // rejet : avec n = 3, la valeur 4294967295 (≥ 3 × 1431655765) est écartée
  const r = suite([4294967295, 7]);
  egal("rejet n=3 : valeur écartée", G.entierMax(3, r), 1); egal("rejet n=3 : deux appels", r.appels(), 2);
  const r6 = suite([4294967295, 4294967292, 4294967293, 4294967294, 13]);
  egal("rejet n=6 : quatre valeurs écartées", G.entierMax(6, r6), 1); egal("rejet n=6 : cinq appels", r6.appels(), 5);
  const r6b = suite([4294967291]);
  egal("rejet n=6 : dernière valeur acceptée", G.entierMax(6, r6b), 4294967291 % 6); egal("rejet n=6 : un appel", r6b.appels(), 1);
  const r7 = suite([4294967292, 4294967293, 4294967294, 4294967295, 20]);
  egal("rejet n=7", G.entierMax(7, r7), 6); egal("rejet n=7 : appels", r7.appels(), 5);
  egal("n=2 sans rejet", G.entierMax(2, suite([4294967295])), 1);
  egal("n=10 : valeur 0", G.entierMax(10, suite([0])), 0);
  egal("n=10 : 4294967289 → 9", G.entierMax(10, suite([4294967289])), 9);
}
// Absence de biais : khi-deux sur 100 000 tirages
for (const n of [6, 7, 10]) {
  const r = graine(12345 + n), N = 100000, compte = new Array(n).fill(0);
  for (let i = 0; i < N; i++) compte[G.entierMax(n, r)]++;
  const attendu = N / n;
  const khi2 = compte.reduce((s, c) => s + (c - attendu) * (c - attendu) / attendu, 0);
  vrai("khi-deux n=" + n + " (" + khi2.toFixed(2) + " < " + CRITIQUE[n - 1] + ")", khi2 < CRITIQUE[n - 1], { khi2, compte });
  vrai("toutes les valeurs de 0 à " + (n - 1) + " apparaissent", compte.every(c => c > 0));
  vrai("aucune valeur hors bornes n=" + n, compte.length === n);
}
{
  // Même contrôle par une autre voie : lancerDes sur 600 000 dés à six faces, et dé à sept faces
  for (const faces of [6, 7]) {
    const r = graine(777 + faces), compte = new Array(faces).fill(0);
    for (let i = 0; i < 6000; i++) for (const v of G.lancerDes(100, faces, r).valeurs) compte[v - 1]++;
    const attendu = 600000 / faces, khi2 = compte.reduce((s, c) => s + (c - attendu) * (c - attendu) / attendu, 0);
    vrai("khi-deux dés à " + faces + " faces (" + khi2.toFixed(2) + ")", khi2 < CRITIQUE[faces - 1], { khi2 });
  }
}
{
  // Le générateur par défaut (crypto) donne des entiers dans les bornes et couvre l'intervalle
  const vus = new Set();
  for (let i = 0; i < 2000; i++) { const v = G.entierMax(6); vus.add(v); }
  vrai("crypto : valeurs entre 0 et 5", [...vus].every(v => v >= 0 && v <= 5 && Number.isInteger(v)));
  egal("crypto : les six valeurs sortent", vus.size, 6);
}

// ------------------------------------------------------------------ nombresAleatoires
{
  const r = graine(1);
  const a = G.nombresAleatoires({ min: 1, max: 10, nombre: 1000 }, r);
  vrai("bornes entières", a.valeurs.every(v => Number.isInteger(v) && v >= 1 && v <= 10));
  vrai("les deux bornes sortent", a.valeurs.includes(1) && a.valeurs.includes(10));
  egal("nombre de valeurs", a.valeurs.length, 1000); egal("taille de l'intervalle", a.taille, 10);
  egal("somme", a.somme, a.valeurs.reduce((s, x) => s + x, 0));
  const b = G.nombresAleatoires({ min: 10, max: 1, nombre: 50 }, r);
  vrai("min et max inversés : échangés", b.valeurs.every(v => v >= 1 && v <= 10));
  const c = G.nombresAleatoires({ min: 5, max: 5, nombre: 3 }, r);
  egal("min = max", c.valeurs, [5, 5, 5]);
  egal("min = max, taille 1", c.taille, 1);
  const d = G.nombresAleatoires({ min: -5, max: 5, nombre: 500 }, r);
  vrai("négatifs", d.valeurs.every(v => v >= -5 && v <= 5) && d.valeurs.some(v => v < 0) && d.valeurs.includes(-5) && d.valeurs.includes(5));
  vrai("pas de -0", !d.valeurs.some(v => Object.is(v, -0)));
  const e = G.nombresAleatoires({ min: 1, max: 100, nombre: 100, unique: true }, r);
  egal("unique : 100 sur 100", [...e.valeurs].sort((x, y) => x - y), Array.from({ length: 100 }, (_, i) => i + 1));
  const f = G.nombresAleatoires({ min: 1, max: 1000000, nombre: 500, unique: true }, r);
  egal("unique grand intervalle : sans doublon", new Set(f.valeurs).size, 500);
  vrai("unique grand intervalle : bornes", f.valeurs.every(v => v >= 1 && v <= 1000000));
  const g = G.nombresAleatoires({ min: 1, max: 49, nombre: 6, unique: true, tri: true }, r);
  egal("tri : six numéros", g.valeurs.length, 6);
  vrai("tri : croissant", g.valeurs.every((v, i) => i === 0 || v > g.valeurs[i - 1]));
  const h = G.nombresAleatoires({ min: 1, max: 100, nombre: 200, tri: true }, r);
  vrai("tri avec doublons : croissant", h.valeurs.every((v, i) => i === 0 || v >= h.valeurs[i - 1]));
  const i1 = G.nombresAleatoires({ min: 0, max: 1, nombre: 200, decimales: 2 }, r);
  vrai("décimales : au plus 2", i1.valeurs.every(v => Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 && v >= 0 && v <= 1));
  egal("décimales : 101 valeurs possibles", i1.taille, 101);
  vrai("décimales : pas que des entiers", i1.valeurs.some(v => !Number.isInteger(v)));
  const j = G.nombresAleatoires({ min: 0.1, max: 0.3, nombre: 100, decimales: 1 }, r);
  vrai("0,1 à 0,3 avec 1 décimale", j.valeurs.every(v => [0.1, 0.2, 0.3].includes(v)) && j.taille === 3);
  const k = G.nombresAleatoires({ min: 0.1, max: 0.3, nombre: 100, decimales: 1 }, r);
  egal("somme de décimales arrondie", k.somme, Math.round(k.valeurs.reduce((s, x) => s + x, 0) * 10) / 10);
  const l = G.nombresAleatoires({ min: 1.5, max: 4.5, nombre: 200 }, r);
  vrai("bornes décimales, sortie entière : 2 à 4", l.valeurs.every(v => Number.isInteger(v) && v >= 2 && v <= 4));
  const m = G.nombresAleatoires({ min: -0.4, max: 0.4, nombre: 5 }, r);
  egal("-0,4 à 0,4 sans décimale : que 0", m.valeurs, [0, 0, 0, 0, 0]);
  const n1 = G.nombresAleatoires({ min: 0, max: 4294967295, nombre: 10 }, r);
  vrai("plus grand intervalle accepté", n1.valeurs.length === 10 && n1.valeurs.every(v => v >= 0 && v <= 4294967295));
  const o = G.nombresAleatoires({ min: 1, max: 6, nombre: 1000 }, graine(2));
  const compte = [0, 0, 0, 0, 0, 0]; o.valeurs.forEach(v => compte[v - 1]++);
  vrai("1 à 6 sur 1000 tirages : chaque face sort", compte.every(x => x > 100 && x < 240), compte);
  // reproductibilité avec le même générateur
  egal("même graine, même résultat", G.nombresAleatoires({ min: 1, max: 99, nombre: 20 }, graine(9)).valeurs, G.nombresAleatoires({ min: 1, max: 99, nombre: 20 }, graine(9)).valeurs);
  egal("mélange partiel : les valeurs viennent de la suite", G.nombresAleatoires({ min: 1, max: 3, nombre: 3, unique: true }, suite([0, 0, 0])).valeurs, [1, 2, 3]);
}
const ERREURS = [
  [{ min: NaN, max: 5, nombre: 1 }, "nombres"], [{ min: 1, max: Infinity, nombre: 1 }, "nombres"], [{ max: 5, nombre: 1 }, "nombres"], [{ min: "1", max: 5, nombre: 1 }, "nombres"],
  [{ min: 1, max: 5, nombre: 0 }, "quantite"], [{ min: 1, max: 5, nombre: 1001 }, "quantite"], [{ min: 1, max: 5, nombre: 2.5 }, "quantite"],
  [{ min: 1, max: 5, nombre: -1 }, "quantite"], [{ min: 1, max: 5 }, "quantite"],
  [{ min: 1, max: 5, nombre: 1, decimales: 7 }, "decimales"], [{ min: 1, max: 5, nombre: 1, decimales: -1 }, "decimales"], [{ min: 1, max: 5, nombre: 1, decimales: 1.5 }, "decimales"],
  [{ min: 1.2, max: 1.8, nombre: 1 }, "intervalle"],
  [{ min: 0, max: 5e9, nombre: 1 }, "trop_grand"], [{ min: -1e300, max: 1e300, nombre: 1 }, "trop_grand"], [{ min: 0, max: 1e10, nombre: 1, decimales: 6 }, "trop_grand"],
  [{ min: 1, max: 5, nombre: 6, unique: true }, "pas_assez"], [{ min: 1, max: 1, nombre: 2, unique: true }, "pas_assez"],
];
for (const [o, code] of ERREURS) egal("erreur " + JSON.stringify(o), G.nombresAleatoires(o, graine(3)).erreur, code);
egal("pas_assez donne le disponible", G.nombresAleatoires({ min: 1, max: 5, nombre: 6, unique: true }, graine(3)).disponible, 5);
egal("1000 uniques sur 1000 possibles", new Set(G.nombresAleatoires({ min: 1, max: 1000, nombre: 1000, unique: true }, graine(4)).valeurs).size, 1000);

// ------------------------------------------------------------------ lancerDes
{
  const r = graine(5);
  const a = G.lancerDes(2, 6, r);
  vrai("2d6 : valeurs de 1 à 6", a.valeurs.length === 2 && a.valeurs.every(v => v >= 1 && v <= 6));
  egal("2d6 : total", a.total, a.valeurs[0] + a.valeurs[1]); egal("2d6 : min", a.min, 2); egal("2d6 : max", a.max, 12);
  const b = G.lancerDes(100, 1000, r);
  vrai("100d1000 : bornes", b.valeurs.every(v => v >= 1 && v <= 1000) && b.valeurs.length === 100);
  egal("100d1000 : max", b.max, 100000);
  egal("100d1000 : total", b.total, b.valeurs.reduce((s, x) => s + x, 0));
  egal("1d2", G.lancerDes(1, 2, suite([0])).valeurs, [1]); egal("1d2 haut", G.lancerDes(1, 2, suite([1])).valeurs, [2]);
  egal("suite connue", G.lancerDes(3, 6, suite([0, 1, 5])).valeurs, [1, 2, 6]);
  egal("suite connue : total", G.lancerDes(3, 6, suite([0, 1, 5])).total, 9);
  egal("1d20 couvre 1 à 20", (() => { const s = new Set(); for (let i = 0; i < 4000; i++) s.add(G.lancerDes(1, 20, r).valeurs[0]); return s.size; })(), 20);
  // 2d6 : le 7 est la somme la plus fréquente (6 combinaisons sur 36)
  const cnt = {}; for (let i = 0; i < 36000; i++) { const t = G.lancerDes(2, 6, r).total; cnt[t] = (cnt[t] || 0) + 1; }
  const sommeMax = Object.keys(cnt).sort((x, y) => cnt[y] - cnt[x])[0];
  egal("2d6 : somme la plus fréquente", sommeMax, "7");
  vrai("2d6 : le 7 sort environ une fois sur six", cnt[7] > 5400 && cnt[7] < 6600, cnt[7]);
  vrai("2d6 : 2 et 12 sont rares", cnt[2] < 1500 && cnt[12] < 1500);
}
for (const [n, f, code] of [[0, 6, "nombre"], [101, 6, "nombre"], [1.5, 6, "nombre"], [-1, 6, "nombre"], [NaN, 6, "nombre"], [2, 1, "faces"], [2, 1001, "faces"],
    [2, 6.5, "faces"], [2, 0, "faces"], [2, NaN, "faces"], [2, -6, "faces"]])
  egal("lancerDes(" + n + "," + f + ") erreur", G.lancerDes(n, f, graine(1)).erreur, code);

// ------------------------------------------------------------------ mots de passe
const TOUT = { minuscules: true, majuscules: true, chiffres: true, symboles: true };
const AMB = /[Il1O0o|`'"]/;
{
  const r = graine(42);
  for (const L of [4, 8, 12, 16, 24, 64, 128]) {
    const m = G.motDePasse(Object.assign({ longueur: L }, TOUT), r);
    egal("longueur " + L, m.mot.length, L);
    vrai("familles présentes, longueur " + L, /[a-z]/.test(m.mot) && /[A-Z]/.test(m.mot) && /\d/.test(m.mot) && /[^a-zA-Z0-9]/.test(m.mot), m.mot);
  }
  // les familles obligatoires, même quand la longueur est minimale (rejet souvent nécessaire)
  let bon = true;
  for (let i = 0; i < 300; i++) {
    const m = G.motDePasse(Object.assign({ longueur: 4 }, TOUT), r).mot;
    if (!(/[a-z]/.test(m) && /[A-Z]/.test(m) && /\d/.test(m) && /[^a-zA-Z0-9]/.test(m))) bon = false;
  }
  vrai("300 mots de 4 caractères avec les 4 familles", bon);
  const seuls = [["minuscules", /^[a-z]+$/], ["majuscules", /^[A-Z]+$/], ["chiffres", /^\d+$/], ["symboles", /^[^a-zA-Z0-9]+$/]];
  for (const [fam, re] of seuls) {
    const m = G.motDePasse({ longueur: 30, [fam]: true }, r);
    vrai("famille seule : " + fam, re.test(m.mot) && m.mot.length === 30, m.mot);
  }
  const sa = G.motDePasse({ longueur: 128, minuscules: true, majuscules: true, chiffres: true, symboles: true, sansAmbigus: true }, r);
  vrai("sans ambigus : aucun caractère ambigu", !AMB.test(sa.mot), sa.mot);
  let aucun = true;
  for (let i = 0; i < 200; i++) if (AMB.test(G.motDePasse(Object.assign({ longueur: 20, sansAmbigus: true }, TOUT), r).mot)) aucun = false;
  vrai("sans ambigus sur 200 mots", aucun);
  egal("sans ambigus : taille du jeu (24 + 24 + 8 + 24)", sa.taille, 80);
  egal("jeu complet : 86 caractères", G.jeuCaracteres(TOUT).join("").length, 86);
  egal("jeu minuscules : 26", G.jeuCaracteres({ minuscules: true }).join("").length, 26);
  egal("jeu chiffres sans ambigus : 8", G.jeuCaracteres({ chiffres: true, sansAmbigus: true }).join(""), "23456789");
  egal("jeu minuscules sans ambigus : sans l ni o", G.jeuCaracteres({ minuscules: true, sansAmbigus: true }).join(""), "abcdefghijkmnpqrstuvwxyz");
  egal("jeu majuscules sans ambigus : sans I ni O", G.jeuCaracteres({ majuscules: true, sansAmbigus: true }).join(""), "ABCDEFGHJKLMNPQRSTUVWXYZ");
  egal("aucune famille : 0 jeu", G.jeuCaracteres({}).length, 0);
  egal("un mot de passe est une chaîne", typeof G.motDePasse(Object.assign({ longueur: 10 }, TOUT), r).mot, "string");
  // deux mots de passe consécutifs diffèrent (crypto)
  vrai("deux tirages crypto différents", G.motDePasse(Object.assign({ longueur: 20 }, TOUT)).mot !== G.motDePasse(Object.assign({ longueur: 20 }, TOUT)).mot);
  // les erreurs
  egal("aucune famille", G.motDePasse({ longueur: 10 }, r).erreur, "familles");
  egal("longueur 0", G.motDePasse(Object.assign({ longueur: 0 }, TOUT), r).erreur, "longueur");
  egal("longueur 3 pour 4 familles", G.motDePasse(Object.assign({ longueur: 3 }, TOUT), r).erreur, "longueur");
  egal("longueur 129", G.motDePasse(Object.assign({ longueur: 129 }, TOUT), r).erreur, "longueur");
  egal("longueur 10,5", G.motDePasse(Object.assign({ longueur: 10.5 }, TOUT), r).erreur, "longueur");
  egal("longueur NaN", G.motDePasse(Object.assign({ longueur: NaN }, TOUT), r).erreur, "longueur");
  egal("longueur 1, une famille", G.motDePasse({ longueur: 1, chiffres: true }, r).mot.length, 1);
  egal("longueur 2, deux familles", G.motDePasse({ longueur: 2, chiffres: true, minuscules: true }, r).mot.length, 2);
  egal("générateur qui ne produit jamais toutes les familles", G.motDePasse(Object.assign({ longueur: 8 }, TOUT), () => 0).erreur, "tirage");
}
{
  // entropie
  proche("entropie 16 × 86", G.entropie(16, 86), 16 * Math.log2(86), 1e-9);
  proche("entropie 8 × 10", G.entropie(8, 10), 8 * Math.log2(10), 1e-9);
  egal("entropie jeu de 1", G.entropie(10, 1), 0); egal("entropie jeu de 0", G.entropie(10, 0), 0);
  proche("entropie 2 caractères parmi 2 = 2 bits", G.entropie(2, 2), 2, 1e-12);
  proche("contrainte : une seule famille = sans contrainte", G.entropieContrainte(12, [26]), G.entropie(12, 26), 1e-9);
  // dénombrement brut sur de petits jeux : familles de tailles 2, 2, 1, mots de 4 caractères
  function brut(longueur, tailles) {
    const fam = []; let cle = 0;
    for (const t of tailles) { fam.push(Array.from({ length: t }, () => cle++)); }
    const total = cle; let compte = 0;
    const mot = [];
    (function rec(i) {
      if (i === longueur) { if (fam.every(f => mot.some(c => f.includes(c)))) compte++; return; }
      for (let c = 0; c < total; c++) { mot.push(c); rec(i + 1); mot.pop(); }
    })(0);
    return compte;
  }
  for (const [L, t] of [[3, [2, 1]], [4, [2, 2, 1]], [5, [2, 2, 1]], [4, [1, 1, 1, 1]], [5, [3, 2]], [6, [2, 1, 1]]]) {
    proche("entropie contrainte " + L + " " + t, G.entropieContrainte(L, t), Math.log2(brut(L, t)), 1e-9);
  }
  egal("4 familles, 4 caractères, tailles 1 : 24 mots", Math.round(Math.pow(2, G.entropieContrainte(4, [1, 1, 1, 1]))), 24);
  const complet = G.motDePasse({ longueur: 16, minuscules: true, majuscules: true, chiffres: true, symboles: true }, graine(8));
  vrai("entropie annoncée ≤ entropie sans contrainte", complet.entropie <= G.entropie(16, 86) && complet.entropie > G.entropie(16, 86) - 1, complet.entropie);
  proche("entropie annoncée = contrainte", complet.entropie, G.entropieContrainte(16, [26, 26, 10, 24]), 1e-9);
  const seul = G.motDePasse({ longueur: 10, chiffres: true }, graine(8));
  proche("entropie 10 chiffres = 33,2 bits", seul.entropie, 10 * Math.log2(10), 1e-9);
  const court = G.motDePasse({ longueur: 4, minuscules: true, majuscules: true, chiffres: true, symboles: true }, graine(9));
  vrai("l'entropie contrainte est bien inférieure sur 4 caractères", court.entropie < G.entropie(4, 86) - 1, court.entropie);
  const long = G.motDePasse({ longueur: 128, minuscules: true, majuscules: true, chiffres: true, symboles: true }, graine(9));
  vrai("128 caractères : entropie finie et élevée", isFinite(long.entropie) && long.entropie > 800 && long.entropie <= 128 * Math.log2(86), long.entropie);
  egal("niveau 20 bits", G.niveau(20), 0); egal("niveau 39,9", G.niveau(39.9), 0); egal("niveau 40", G.niveau(40), 1); egal("niveau 59", G.niveau(59), 1);
  egal("niveau 60", G.niveau(60), 2); egal("niveau 79", G.niveau(79), 2); egal("niveau 80", G.niveau(80), 3); egal("niveau 300", G.niveau(300), 3);
  // sans biais : sur une seule famille, chaque caractère sort avec la même fréquence (khi-deux, 25 degrés de liberté, seuil 0,1 % : 52,6)
  const r = graine(99), cnt = {};
  for (let i = 0; i < 2000; i++) for (const ch of G.motDePasse({ longueur: 50, minuscules: true }, r).mot) cnt[ch] = (cnt[ch] || 0) + 1;
  const att = 100000 / 26, khi2 = Object.values(cnt).reduce((s, c) => s + (c - att) * (c - att) / att, 0);
  egal("26 lettres sorties", Object.keys(cnt).length, 26);
  vrai("khi-deux des lettres (" + khi2.toFixed(1) + " < 52,6)", khi2 < 52.6, khi2);
}

// ------------------------------------------------------------------ roue
{
  const PI2 = 2 * Math.PI;
  let toutBon = true, detail = null;
  for (let n = 2; n <= 100; n++) {
    let bon = true;
    for (let g = 0; g < n && bon; g++) for (const f of [0.15, 0.3, 0.5, 0.7, 0.85]) for (const tours of [5, 6, 7]) {
      const ang = G.angleFinal(g, n, f, tours);
      if (G.partSousRepere(ang, n) !== g) { bon = false; detail = { n, g, f, tours }; break; }
    }
    egal("angleFinal et partSousRepere cohérents, n = " + n, bon, true);
    if (!bon) toutBon = false;
  }
  vrai("toutes les roues de 2 à 100 parts", toutBon, detail);
  // tirerRoue, avec un générateur déterministe : le gagnant tiré est celui que montre le repère
  for (let n = 2; n <= 100; n++) {
    const r = graine(n * 31);
    let bon = true;
    for (let i = 0; i < 100; i++) {
      const t = G.tirerRoue(n, r);
      if (!(t.gagnant >= 0 && t.gagnant < n) || G.partSousRepere(t.angle, n) !== t.gagnant || t.fraction < 0.15 || t.fraction > 0.85 || t.tours < 5 || t.tours > 7) { bon = false; break; }
      if (t.angle <= 0) { bon = false; break; }
    }
    egal("tirerRoue cohérent, n = " + n, bon, true);
  }
  // angle au repos : la part 0 est sous le repère, la roue tourne dans le sens horaire
  egal("repos : part 0", G.partSousRepere(0, 8), 0);
  egal("repos : quart de tour horaire amène la dernière part du quart gauche", G.partSousRepere(PI2 / 4, 8), 6);
  egal("repos : demi-tour", G.partSousRepere(PI2 / 2, 4), 2);
  egal("angle négatif (sens inverse)", G.partSousRepere(-PI2 / 4 * 1.01, 8), 2);
  egal("angle très grand", G.partSousRepere(1000 * PI2 + 0.1, 5), 4);
  egal("tout juste avant un tour", G.partSousRepere(-0.0001, 6), 0);
  vrai("jamais hors bornes", (() => { for (let i = 0; i < 2000; i++) { const p = G.partSousRepere(i * 0.7371 - 600, 13); if (p < 0 || p > 12) return false; } return true; })());
  proche("angleFinal : gagnant 0, f = 0,5, 5 tours, n = 4", G.angleFinal(0, 4, 0.5, 5), 5 * PI2 - 0.5 * PI2 / 4, 1e-12);
  proche("angleFinal : dernier gagnant", G.angleFinal(3, 4, 0.5, 5), 5 * PI2 - 3.5 * PI2 / 4, 1e-12);
  // répartition des gagnants : khi-deux sur 100 000 tirages de roue à 7 parts
  const r = graine(2024), cnt = new Array(7).fill(0);
  for (let i = 0; i < 100000; i++) cnt[G.tirerRoue(7, r).gagnant]++;
  const att = 100000 / 7, khi2 = cnt.reduce((s, c) => s + (c - att) * (c - att) / att, 0);
  vrai("roue à 7 parts : khi-deux (" + khi2.toFixed(2) + ")", khi2 < CRITIQUE[6], cnt);
  const cnt2 = new Array(3).fill(0);
  for (let i = 0; i < 30000; i++) cnt2[G.tirerRoue(10, r).tours - 5]++;
  vrai("tours entre 5 et 7, tous utilisés", cnt2.every(c => c > 9000 && c < 11000), cnt2);
  egal("tirerRoue(0) erreur", G.tirerRoue(0, r).erreur, "n"); egal("tirerRoue(2,5) erreur", G.tirerRoue(2.5, r).erreur, "n");
  egal("tirerRoue(1) : un seul gagnant", G.tirerRoue(1, r).gagnant, 0);
  egal("tirerRoue avec le crypto", (() => { const t = G.tirerRoue(12); return t.gagnant >= 0 && t.gagnant < 12 && G.partSousRepere(t.angle, 12) === t.gagnant; })(), true);
}

// ------------------------------------------------------------------ lignes
egal("lignes simple", G.lignes("a\nb\nc"), ["a", "b", "c"]);
egal("lignes : espaces autour", G.lignes("  a  \n\tb\t"), ["a", "b"]);
egal("lignes : lignes vides", G.lignes("a\n\n\nb\n   \n"), ["a", "b"]);
egal("lignes : retours Windows", G.lignes("a\r\nb\r\nc"), ["a", "b", "c"]);
egal("lignes : retours Mac", G.lignes("a\rb"), ["a", "b"]);
egal("lignes : vide", G.lignes(""), []); egal("lignes : null", G.lignes(null), []); egal("lignes : undefined", G.lignes(undefined), []);
egal("lignes : espaces dans une ligne conservés", G.lignes("Jean Dupont\nMarie"), ["Jean Dupont", "Marie"]);
egal("lignes : doublons conservés", G.lignes("a\na"), ["a", "a"]);
egal("lignes : 100 au plus", G.lignes(Array.from({ length: 250 }, (_, i) => "n" + i).join("\n")).length, 100);
egal("lignes : les 100 premières", G.lignes(Array.from({ length: 250 }, (_, i) => "n" + i).join("\n"))[99], "n99");
egal("lignes : nombre converti en chaîne", G.lignes(42), ["42"]);
egal("lignes : accents et émojis", G.lignes("été\n😀"), ["été", "😀"]);


// ------------------------------------------------------------------ IMC
{
  const I = G.imc;
  const CAS = [[70, 175, 22.9, 3], [50, 175, 16.3, 1], [45, 175, 14.7, 0], [55, 175, 18, 2], [60, 175, 19.6, 3], [80, 175, 26.1, 4], [95, 175, 31, 5],
    [110, 175, 35.9, 6], [130, 175, 42.4, 7], [56.7, 175, 18.5, 3], [56.5, 175, 18.4, 2], [76.6, 175, 25, 4], [76.5, 175, 25, 4], [76, 175, 24.8, 3],
    [64, 160, 25, 4], [90, 180, 27.8, 4], [100, 200, 25, 4], [72, 180, 22.2, 3], [40, 150, 17.8, 2], [150, 170, 51.9, 7], [20, 100, 20, 3]];
  for (const [p, t, v, c] of CAS) { const r = I(p, t); egal("imc " + p + " kg " + t + " cm", [r.imc, r.categorie], [v, c]); }
  // frontières exactes des catégories, sur une taille de 1 m (poids = IMC)
  for (const [v, c] of [[15.9, 0], [16, 1], [16.9, 1], [17, 2], [18.4, 2], [18.5, 3], [24.9, 3], [25, 4], [29.9, 4], [30, 5], [34.9, 5], [35, 6], [39.9, 6], [40, 7], [60, 7]])
    egal("catégorie de l'IMC " + v, I(v * 2.25, 150).categorie, c);   // 1,50 m : poids = IMC × 2,25
  const imp = I(154.3236, 68.8976, true); egal("IMC en livres et pouces", [imp.imc, imp.categorie], [22.9, 3]);
  proche("IMC impérial = métrique", I(154.3236, 68.8976, true).valeur, I(70, 175).valeur, 1e-3);
  proche("poids normal minimum à 1,75 m", I(70, 175).poidsMin, 18.5 * 1.75 * 1.75, 1e-9); proche("poids normal maximum à 1,75 m", I(70, 175).poidsMax, 25 * 1.75 * 1.75, 1e-9);
  egal("maigreur sévère : pas de minimum", I(45, 175).poidsMin, 0); egal("obésité III : pas de maximum", I(130, 175).poidsMax, 0);
  proche("poids normal en livres", I(154.3236, 68.8976, true).poidsMin, 18.5 * 1.75 * 1.75 / 0.45359237, 0.1);
  for (const [p, t, e] of [[10, 175, "poids"], [19.9, 175, "poids"], [401, 175, "poids"], [70, 99, "taille"], [70, 251, "taille"], [70, 5, "taille"], [NaN, 175, "nombres"], [70, NaN, "nombres"],
      ["70", 175, "nombres"], [70, "175", "nombres"], [Infinity, 175, "nombres"], [null, 175, "nombres"], [undefined, 175, "nombres"]])
    egal("IMC erreur " + p + "/" + t, I(p, t).erreur, e);
  egal("IMC : 20 kg accepté", I(20, 175).erreur, undefined); egal("IMC : 400 kg accepté", I(400, 175).erreur, undefined);
  egal("IMC : 1 m accepté", I(70, 100).erreur, undefined); egal("IMC : 2,5 m accepté", I(70, 250).erreur, undefined);
  vrai("IMC croît avec le poids", I(60, 170).valeur < I(61, 170).valeur); vrai("IMC décroît avec la taille", I(70, 170).valeur > I(70, 171).valeur);
}

// ------------------------------------------------------------------ TVA
{
  const T = G.tva;
  const CAS = [[100, 20, "ht", 100, 20, 120], [120, 20, "ttc", 100, 20, 120], [100, 5.5, "ht", 100, 5.5, 105.5], [100, 10, "ht", 100, 10, 110], [100, 2.1, "ht", 100, 2.1, 102.1],
    [19.99, 20, "ht", 19.99, 4, 23.99], [23.99, 20, "ttc", 19.99, 4, 23.99], [0, 20, "ht", 0, 0, 0], [0, 20, "ttc", 0, 0, 0], [100, 0, "ht", 100, 0, 100], [100, 0, "ttc", 100, 0, 100],
    [100, 100, "ht", 100, 100, 200], [200, 100, "ttc", 100, 100, 200], [0.05, 10, "ht", 0.05, 0.01, 0.06], [1, 5.5, "ht", 1, 0.06, 1.06], [105.5, 5.5, "ttc", 100, 5.5, 105.5],
    [110, 10, "ttc", 100, 10, 110], [102.1, 2.1, "ttc", 100, 2.1, 102.1], [1000000, 20, "ht", 1000000, 200000, 1200000], [49.9, 20, "ht", 49.9, 9.98, 59.88],
    [59.88, 20, "ttc", 49.9, 9.98, 59.88], [9.99, 19, "ht", 9.99, 1.9, 11.89], [1, 20, "ttc", 0.83, 0.17, 1], [100, 20, undefined, 100, 20, 120]];
  for (const [m, t, s, ht, v, ttc] of CAS) { const r = T(m, t, s); egal("tva " + m + " à " + t + " % (" + s + ")", [r.ht, r.tva, r.ttc], [ht, v, ttc]); }
  vrai("TVA : ht + tva = ttc, aller-retour (1 000 montants)", (() => {
    const r = graine(5);
    for (let i = 0; i < 1000; i++) {
      const m = G.entierMax(1000000, r) / 100, t = G.entierMax(300, r) / 10, a = T(m, t, "ht"), b = T(m, t, "ttc");
      if (Math.round((a.ht + a.tva) * 100) !== Math.round(a.ttc * 100) || Math.round((b.ht + b.tva) * 100) !== Math.round(b.ttc * 100)) return false;
      if (a.ttc < a.ht || b.ttc < b.ht) return false;
    }
    return true;
  })());
  for (const [m, t, e] of [[-1, 20, "montant"], [100, -1, "taux"], [100, 100.1, "taux"], [NaN, 20, "nombres"], [100, NaN, "nombres"], ["100", 20, "nombres"], [100, "20", "nombres"],
      [Infinity, 20, "nombres"], [1e300, 20, "montant"]]) egal("TVA erreur " + m + "/" + t, T(m, t, "ht").erreur, e);
}

// ------------------------------------------------------------------ dates
{
  const D = G.parseDate, d = s => D(s);
  for (const [s, ok1] of [["2024-02-29", true], ["2023-02-29", false], ["2000-02-29", true], ["1900-02-29", false], ["2024-13-01", false], ["2024-00-10", false], ["2024-04-31", false],
      ["2024-04-30", true], ["24-01-01", false], ["", false], [null, false], [undefined, false], ["2024-1-1", false], ["0999-01-01", false], ["1000-01-01", true], ["9999-12-31", true],
      [" 2024-05-06 ", true], ["2024/05/06", false], ["2024-05-06T10:00", false], ["abcd-ef-gh", false], ["2024-02-30", false], ["2024-12-00", false]])
    egal("parseDate " + JSON.stringify(s), D(s) !== null, ok1);
  egal("parseDate valeur", D("2024-02-29"), { y: 2024, m: 2, d: 29 });
  for (const [y, c] of [[1900, false], [2000, true], [2024, true], [2023, false], [2100, false], [2400, true], [1996, true], [1999, false]]) egal("bissextile " + y, G.bissextile(y), c);
  const MOIS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];
  MOIS.forEach((n, i) => egal("jours de 2023-" + (i + 1), G.joursDansMois(2023, i + 1), n));
  egal("février 2024", G.joursDansMois(2024, 2), 29); egal("février 1900", G.joursDansMois(1900, 2), 28); egal("février 2000", G.joursDansMois(2000, 2), 29);
  egal("numéro du 1970-01-01", G.numeroJour(d("1970-01-01")), 0); egal("numéro du 1970-01-02", G.numeroJour(d("1970-01-02")), 1); egal("numéro du 2000-01-01", G.numeroJour(d("2000-01-01")), 10957);
  egal("28 février → 1er mars, année bissextile", G.numeroJour(d("2024-03-01")) - G.numeroJour(d("2024-02-28")), 2);
  egal("28 février → 1er mars, année ordinaire", G.numeroJour(d("2023-03-01")) - G.numeroJour(d("2023-02-28")), 1);
  egal("changement d'heure sans effet (mars)", G.numeroJour(d("2024-04-02")) - G.numeroJour(d("2024-03-30")), 3);
  egal("changement d'heure sans effet (octobre)", G.numeroJour(d("2024-10-30")) - G.numeroJour(d("2024-10-26")), 4);
  const E = (a, b, inc) => G.joursEntre(d(a), d(b), inc);
  egal("2026-01-01 → 2026-12-31", E("2026-01-01", "2026-12-31").jours, 364); egal("… jour de fin compté", E("2026-01-01", "2026-12-31", true).jours, 365);
  egal("année bissextile entière", E("2024-01-01", "2025-01-01").jours, 366); egal("année ordinaire entière", E("2023-01-01", "2024-01-01").jours, 365);
  egal("même date", E("2024-05-05", "2024-05-05").jours, 0); egal("même date, fin comptée", E("2024-05-05", "2024-05-05", true).jours, 1);
  egal("ordre inversé : même durée", E("2026-12-31", "2026-01-01").jours, 364); egal("ordre inversé signalé", E("2026-12-31", "2026-01-01").inverse, true); egal("ordre normal", E("2026-01-01", "2026-12-31").inverse, false);
  egal("2024-02-28 → 2024-03-01", E("2024-02-28", "2024-03-01").jours, 2);
  egal("décomposition 31 janv. → 1er mars 2024", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2024-01-31", "2024-03-01")), [0, 1, 1]);
  egal("décomposition 31 janv. → 1er mars 2023", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2023-01-31", "2023-03-01")), [0, 1, 1]);
  egal("décomposition 2020-01-15 → 2023-04-20", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2020-01-15", "2023-04-20")), [3, 3, 5]);
  egal("décomposition 2024-02-29 → 2025-02-28", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2024-02-29", "2025-02-28")), [1, 0, 0]);
  egal("décomposition d'un an pile", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2023-06-15", "2024-06-15")), [1, 0, 0]);
  egal("décomposition 2025-12-31 → 2026-01-01", (({ annees, mois, joursRestants }) => [annees, mois, joursRestants])(E("2025-12-31", "2026-01-01")), [0, 0, 1]);
  egal("15 jours en semaines", [E("2026-03-01", "2026-03-16").semaines, E("2026-03-01", "2026-03-16").resteJours], [2, 1]);
  proche("mois approximatifs sur un an", E("2023-01-01", "2024-01-01").moisApprox, 365 / 30.4375, 1e-9);
  egal("ouvrés : un lundi → lundi suivant", E("2026-01-05", "2026-01-12").ouvres, 5); egal("ouvrés : lundi → samedi (exclu)", E("2026-01-05", "2026-01-10").ouvres, 5);
  egal("ouvrés : lundi → samedi (inclus)", E("2026-01-05", "2026-01-10", true).ouvres, 5); egal("ouvrés : un samedi seul", E("2026-01-10", "2026-01-11").ouvres, 0);
  egal("ouvrés : un dimanche seul", E("2026-01-11", "2026-01-12").ouvres, 0); egal("ouvrés : un lundi seul", E("2026-01-05", "2026-01-06").ouvres, 1);
  egal("ouvrés : jeudi → jeudi suivant", E("2026-01-01", "2026-01-08").ouvres, 5); egal("ouvrés : 52 semaines pleines", E("2026-01-01", "2026-12-31").ouvres, 260);
  egal("ouvrés : vendredi → lundi", E("2026-01-09", "2026-01-12").ouvres, 1); egal("ouvrés : vendredi → lundi, fin comptée", E("2026-01-09", "2026-01-12", true).ouvres, 2);
  egal("ouvrés : même jour", E("2026-01-05", "2026-01-05").ouvres, 0); egal("ouvrés : même jour, fin comptée (lundi)", E("2026-01-05", "2026-01-05", true).ouvres, 1);
  vrai("ouvrés = comptage jour par jour (500 couples)", (() => {
    const r = graine(77);
    for (let i = 0; i < 500; i++) {
      const n0 = 10000 + G.entierMax(20000, r), len = G.entierMax(800, r), a = (() => { const x = new Date(n0 * 86400000); return { y: x.getUTCFullYear(), m: x.getUTCMonth() + 1, d: x.getUTCDate() }; })();
      let c = 0; for (let k = 0; k < len; k++) { const j = new Date((n0 + k) * 86400000).getUTCDay(); if (j >= 1 && j <= 5) c++; }
      if (G.joursOuvres(a, len) !== c) return false;
    }
    return true;
  })());
  egal("dates manquantes", G.joursEntre(null, d("2024-01-01")).erreur, "dates");
  // âge
  const A = (n, r) => G.age(d(n), d(r)), ymj = x => [x.annees, x.mois, x.jours];
  egal("âge 1990-05-15 au 2026-05-14", ymj(A("1990-05-15", "2026-05-14")), [35, 11, 29]); egal("… prochain anniversaire", [A("1990-05-15", "2026-05-14").prochain, A("1990-05-15", "2026-05-14").dansJours, A("1990-05-15", "2026-05-14").ageProchain], [{ y: 2026, m: 5, d: 15 }, 1, 36]);
  egal("âge le jour de l'anniversaire", ymj(A("1990-05-15", "2026-05-15")), [36, 0, 0]); egal("… anniversaire aujourd'hui : 0 jour", [A("1990-05-15", "2026-05-15").dansJours, A("1990-05-15", "2026-05-15").ageProchain], [0, 36]);
  egal("lendemain de l'anniversaire", [A("1990-05-15", "2026-05-16").dansJours, A("1990-05-15", "2026-05-16").prochain.y, A("1990-05-15", "2026-05-16").ageProchain], [364, 2027, 37]);
  egal("né un 29 février, veille du 1er mars 2025", [ymj(A("2000-02-29", "2025-02-28")), A("2000-02-29", "2025-02-28").dansJours, A("2000-02-29", "2025-02-28").prochain], [[25, 0, 0], 1, { y: 2025, m: 3, d: 1 }]);
  egal("né un 29 février, année bissextile", [A("2000-02-29", "2024-02-29").dansJours, A("2000-02-29", "2024-02-29").prochain.d], [0, 29]); egal("né un 29 février : âge 2024-02-29", ymj(A("2000-02-29", "2024-02-29")), [24, 0, 0]);
  egal("né un 29 février : prochain en 2027 → 1er mars", A("2000-02-29", "2026-03-02").prochain, { y: 2027, m: 3, d: 1 });
  egal("âge d'un nouveau-né (même jour)", [ymj(A("2026-05-15", "2026-05-15")), A("2026-05-15", "2026-05-15").joursVecus, A("2026-05-15", "2026-05-15").prochain.y], [[0, 0, 0], 0, 2027]);
  egal("âge : 3 mois et 10 jours", ymj(A("2026-01-05", "2026-04-15")), [0, 3, 10]); egal("âge : 31 janvier → 1er mars", ymj(A("2025-01-31", "2025-03-01")), [0, 1, 1]);
  egal("jours vécus depuis 2000-01-01 jusqu'à 2026-01-01", A("2000-01-01", "2026-01-01").joursVecus, 9497);
  egal("âge : 100 ans", ymj(A("1926-03-10", "2026-03-10")), [100, 0, 0]); egal("naissance après la date de référence", G.age(d("2027-01-01"), d("2026-01-01")).erreur, "futur");
  egal("dates manquantes (âge)", G.age(null, d("2026-01-01")).erreur, "dates");
  vrai("âge : années × 12 + mois = mois entiers écoulés (400 cas)", (() => {
    const r = graine(3);
    for (let i = 0; i < 400; i++) {
      const n0 = 5000 + G.entierMax(15000, r), n1 = n0 + G.entierMax(20000, r), f = n => { const x = new Date(n * 86400000); return { y: x.getUTCFullYear(), m: x.getUTCMonth() + 1, d: x.getUTCDate() }; };
      const a = G.age(f(n0), f(n1)); if (a.jours < 0 || a.jours > 30 || a.mois < 0 || a.mois > 11 || a.dansJours < 0 || a.dansJours > 366) return false;
      const rec = G.ajouterMois(f(n0), a.annees * 12 + a.mois); if (G.numeroJour(rec) + a.jours !== n1) return false;
    }
    return true;
  })());
}

// ------------------------------------------------------------------ heures et minutes
{
  const DUR = [["1:45", 6300], ["1:45:30", 6330], ["1h45", 6300], ["1 h 45", 6300], ["2h", 7200], ["45min", 2700], ["45 min", 2700], ["90 min", 5400], ["1h45min", 6300], ["1h 45min", 6300],
    ["0:30", 1800], ["10:00", 36000], ["25:10", 90600], ["1:5", 3900], ["1h30m", 5400], ["1H30", 5400], ["45m", 2700], ["0h", 0], ["0:00", 0], ["1 h", 3600], ["  2:30  ", 9000],
    ["1:75", NaN], ["1h75", NaN], ["175", NaN], ["abc", NaN], ["", NaN], ["   ", NaN], ["-1:30", NaN], ["1.5h", NaN], ["1,75", NaN], ["1:30:60", NaN], ["h", NaN], ["min", NaN],
    ["1:2:3:4", NaN], [null, NaN], [undefined, NaN], ["1h45xyz", NaN]];
  for (const [s, v] of DUR) { const r = G.parseDuree(s); vrai("parseDuree " + JSON.stringify(s), Number.isNaN(v) ? Number.isNaN(r) : r === v, { attendu: v, obtenu: r }); }
  proche("1 h 45 = 1,75 h", G.hmVersDecimal(1, 45), 1.75); proche("20 min = 1/3 h", G.hmVersDecimal(0, 20), 1 / 3); proche("0 h 0", G.hmVersDecimal(0, 0), 0); proche("8 h 30 = 8,5", G.hmVersDecimal(8, 30), 8.5);
  proche("7 h 15 = 7,25", G.hmVersDecimal(7, 15), 7.25); proche("100 h 6 min = 100,1", G.hmVersDecimal(100, 6), 100.1);
  for (const [x, h, m] of [[1.75, 1, 45], [0.5, 0, 30], [1 / 3, 0, 20], [2.999, 3, 0], [0, 0, 0], [0.0083, 0, 0], [24.5, 24, 30], [8.25, 8, 15], [0.1, 0, 6], [0.9999, 1, 0], [100.1, 100, 6], [7.9, 7, 54], [0.0084, 0, 1]])
    egal("décimal " + x + " h", [G.decimalVersHM(x).h, G.decimalVersHM(x).m], [h, m]);
  egal("minutes totales de 1,75 h", G.decimalVersHM(1.75).minutes, 105);
  for (const x of [-1, NaN, "1", Infinity, 1e8, null, undefined]) egal("décimal invalide " + x, G.decimalVersHM(x).erreur, "nombres");
  vrai("aller-retour heures ↔ décimal (1 440 cas)", (() => { for (let h = 0; h < 24; h++) for (let m = 0; m < 60; m++) { const r = G.decimalVersHM(G.hmVersDecimal(h, m)); if (r.h !== h || r.m !== m) return false; } return true; })());
  egal("découper 3725 s", G.decouperSecondes(3725), { h: 1, m: 2, s: 5 }); egal("découper 0 s", G.decouperSecondes(0), { h: 0, m: 0, s: 0 }); egal("découper 86400 s", G.decouperSecondes(86400), { h: 24, m: 0, s: 0 });
  const S = G.sommeDurees;
  egal("somme 1h45 + 2:30", [S("1h45\n2:30").h, S("1h45\n2:30").m, S("1h45\n2:30").decimal], [4, 15, 4.25]); egal("somme 45min × 2", [S("45min\n45min").h, S("45min\n45min").m], [1, 30]);
  egal("somme avec secondes", [S("1:30:30\n0:29:30").h, S("1:30:30\n0:29:30").m, S("1:30:30\n0:29:30").s], [2, 0, 0]); egal("somme 24 h pile", S("23:59:59\n0:00:01").h, 24);
  egal("somme : lignes vides ignorées", S("1h\n\n  \n30min").secondes, 5400); egal("somme d'une seule durée", [S("2h15").nombre, S("2h15").secondes], [1, 8100]);
  egal("somme : 10 fois 1h15", S(Array(10).fill("1h15").join("\n")).h, 12); egal("somme : 10 fois 1h15 (minutes)", S(Array(10).fill("1h15").join("\n")).m, 30);
  egal("somme vide", S("").erreur, "vide"); egal("somme d'espaces", S("  \n ").erreur, "vide");
  egal("somme : ligne illisible", [S("1h\nabc").erreur, S("1h\nabc").ligne, S("1h\nabc").texte], ["ligne", 2, "abc"]); egal("somme : ligne 1 illisible", S("175\n1h").ligne, 1);
  egal("somme : minutes hors plage", S("1:75").erreur, "ligne");
}

console.log(ok + " contrôles réussis, " + ko + " en échec");
process.exit(ko ? 1 : 0);
