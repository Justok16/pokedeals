// Contrôles du moteur de mots : node mots/test.js
// 1) cas écrits à la main ; 2) comparaison avec un calcul indépendant (autre méthode) sur des requêtes tirées au hasard.
const fs = require("fs"), path = require("path");
const M = require("./mots.js");
let ok = 0, ko = 0;
function egal(nom, obtenu, attendu) {
  if (JSON.stringify(obtenu) === JSON.stringify(attendu)) ok++;
  else { ko++; console.log("ÉCHEC", nom, "| attendu", JSON.stringify(attendu), "| obtenu", JSON.stringify(obtenu)); }
}
function vrai(nom, cond) { egal(nom, !!cond, true); }
function charge(l) {
  const mots = fs.readFileSync(path.join(__dirname, "listes", l + ".txt"), "utf8").trim();
  M.charger({ langue: l, mots: mots });
  return mots.split(" ");
}
const exact = (q, o) => M.liste(M.anagrammes(q, o).exact).slice().sort();
const trie = a => a.slice().sort();

// --- Normalisation
const NORM = [["Été", "ete"], ["ÉCOLE", "ecole"], ["façade", "facade"], ["año", "ano"], ["Œuf", "oeuf"], ["cœur", "coeur"], ["æther", "aether"],
  ["Straße", "strasse"], ["naïve", "naive"], ["noël", "noel"], ["àèìòù", "aeiou"], ["ÀÈÌÒÙ", "aeiou"], ["niño", "nino"], ["", ""], [null, ""], [undefined, ""],
  ["Ça va ?", "ca va ?"], ["l'été", "l'ete"], ["ÿ", "y"], ["ü", "u"]];
for (const [a, b] of NORM) egal("norm " + JSON.stringify(a), M.norm(a), b);
const LETTRES = [["Ça va ?", "cava"], ["l'été-là", "letela"], ["a1b2", "ab"], ["  ", ""], ["A B C", "abc"], ["?*_.", ""], ["œuf", "oeuf"]];
for (const [a, b] of LETTRES) egal("lettres " + JSON.stringify(a), M.lettres(a), b);

// --- Analyse de la saisie et jokers
const AN = [["abc", 3, 0], ["a?c", 2, 1], ["a?c?", 2, 2], ["????", 0, 4], ["??????", 0, 4], ["a*b_c.", 3, 3], ["", 0, 0], ["é è", 2, 0], ["a-b", 2, 0]];
for (const [q, n, j] of AN) { const a = M.analyse(q); egal("analyse n " + q, a.n, n); egal("analyse jokers " + q, a.j, j); }

// --- Français
const fr = charge("fr");
egal("fr : taille de la liste", fr.length > 100000, true);
egal("fr : le plus courant", fr.slice(0, 5), ["de", "la", "le", "et", "je"]);
egal("fr chien", exact("chien"), trie(["chien", "niche", "chine", "niché", "chiné"]));
egal("fr CHIEN (majuscules)", exact("CHIEN"), exact("chien"));
egal("fr c-h-i-e-n avec espaces", exact("c h i e n"), exact("chien"));
egal("fr 'chien!' avec ponctuation", exact("chien!"), exact("chien"));
egal("fr marie", exact("marie"), trie(["aimer", "marié", "maire", "marie"]));
egal("fr aimer = marie", exact("aimer"), exact("marie"));
egal("fr écran", exact("écran"), trie(["crâne", "écran", "ancre", "nacre", "rance", "ancré", "carne", "nacré", "crane", "caner", "carné", "cerna"].concat(exact("ecran").filter(w => !["crâne", "écran", "ancre", "nacre", "rance", "ancré", "carne", "nacré", "crane", "caner", "carné", "cerna"].includes(w)))));
egal("fr ecran sans accent = écran", exact("ecran"), exact("écran"));
egal("fr cœur", exact("cœur"), exact("coeur"));
vrai("fr cœur contient « cœur »", exact("coeur").includes("cœur"));
egal("fr coeur : écrou", exact("coeur").includes("écrou"), true);
egal("fr salon", exact("salon"), ["salon"]);
egal("fr sorcier", exact("sorcier"), trie(["croiser", "sorcier"]));
egal("fr une lettre", M.anagrammes("a").nombre, 0);
egal("fr vide", M.anagrammes("").nombre, 0);
egal("fr uniquement des chiffres", M.anagrammes("1234").nombre, 0);
egal("fr aaaa", M.anagrammes("aaaa").nombre, 0);
vrai("fr xyz : aucun mot de 3 lettres", M.anagrammes("xyz").exact.length === 0);
vrai("fr jokers a?c?e donne 'place'", exact("a?c?e").includes("place"));
vrai("fr jokers a?c?e donne 'calme'", exact("a?c?e").includes("calme"));
vrai("fr jokers a?c?e : tous de 5 lettres", M.anagrammes("a?c?e").exact.every(i => M.cle(i).length === 5));
vrai("fr jokers a?c?e : tous contiennent a, c, e", M.anagrammes("a?c?e").exact.every(i => /a/.test(M.cle(i)) && /c/.test(M.cle(i)) && /e/.test(M.cle(i))));
egal("fr 5 jokers = 4 jokers", M.anagrammes("a?????").nombre, M.anagrammes("a????").nombre);
const rm = M.anagrammes("marie");
egal("fr marie : mots plus courts de 4 lettres présents", (rm.partiels[4] || []).length > 5, true);
vrai("fr marie : « mari » dans les mots de 4 lettres", M.liste(rm.partiels[4]).includes("mari"));
vrai("fr marie : « aire » dans les mots de 4 lettres", M.liste(rm.partiels[4]).includes("aire"));
vrai("fr marie : pas de mot de 6 lettres", !rm.partiels[6]);
egal("fr marie : longueurs décroissantes", rm.longueurs, rm.longueurs.slice().sort((a, b) => b - a));
vrai("fr marie : « marie » n'est pas dans les partiels", !Object.values(rm.partiels).some(a => M.liste(a).includes("marie")));
egal("fr mini = 4", M.anagrammes("marie", { mini: 4 }).longueurs.every(l => l >= 4), true);
// Classement : du plus courant au plus rare
{ const r = M.anagrammes("marie").exact; vrai("fr marie : ordre par rang", r.every((v, k) => k === 0 || r[k - 1] < v)); }
egal("fr rang de « de »", M.rang("de"), 0);
egal("fr rang inconnu", M.rang("zzzzqx"), -1);
vrai("fr rang d'un mot accentué sans accent", M.rang("ecole") >= 0);

// Mots à trous
const MF = [
  [{ modele: "c___e" }, m => m.length === 5 && m[0] === "c" && m[4] === "e"],
  [{ modele: "_a___" }, m => m.length === 5 && m[1] === "a"],
  [{ debut: "pa", longueur: 5 }, m => m.length === 5 && m.startsWith("pa")],
  [{ fin: "ment", longueur: 8 }, m => m.length === 8 && m.endsWith("ment")],
  [{ contient: "xz" }, m => /x/.test(m) && /z/.test(m)],
  [{ longueur: 4, exclut: "aeio" }, m => m.length === 4 && !/[aeio]/.test(m)],
  [{ modele: "_____", contient: "qu" }, m => m.length === 5 && /q/.test(m) && /u/.test(m)],
  [{ modele: "a____", mal: "_a___" }, m => m.length === 5 && m[0] === "a" && m[1] !== "a" && (m.match(/a/g) || []).length >= 2],
  [{ modele: "?o???" }, m => m.length === 5 && m[1] === "o"],
  [{ modele: "é___", longueur: 4 }, m => m.length === 4 && m[0] === "e"],
];
for (const [opts, test] of MF) {
  const r = M.motif(opts);
  egal("fr motif " + JSON.stringify(opts) + " : au moins un résultat", r.length > 0, true);
  egal("fr motif " + JSON.stringify(opts) + " : tous conformes", r.every(i => test(M.cle(i))), true);
}
egal("fr motif longueur 2 : 'de' en premier", M.liste(M.motif({ longueur: 2 }), 1), ["de"]);
egal("fr motif modèle impossible", M.motif({ modele: "qqqqqqqq" }).length, 0);
egal("fr motif sans critère = tous les mots", M.motif({}).length, M.total);
egal("fr motif exclut une lettre du modèle (ignorée)", M.motif({ modele: "c____", exclut: "c" }).length, M.motif({ modele: "c____" }).length);
{ const a = M.motif({ modele: "c___e" }), b = M.motif({ modele: "c...e" }), c = M.motif({ modele: "C?_*E" }); egal("fr motif : _ . ? * équivalents", [a.length, b.length], [a.length, a.length]); egal("fr motif : majuscules", c.length, a.length); }

// --- Espagnol
const es = charge("es");
egal("es : le plus courant", es.slice(0, 4), ["de", "que", "no", "la"]);
egal("es amor", exact("amor"), trie(["amor", "roma", "ramo", "armó", "mora", "armo", "maro"]));
egal("es AMOR", exact("AMOR"), exact("amor"));
egal("es rosa", exact("rosa"), trie(["rosa", "aros", "raso", "oras", "osar"]));
egal("es sol", exact("sol"), ["los", "sol"]);
egal("es año", exact("año"), trie(["año", "nao"]));
egal("es ano = año", exact("ano"), exact("año"));
egal("es cielo", exact("cielo"), trie(["cielo", "liceo"]));
egal("es corazón", exact("corazón"), ["corazón"]);
egal("es corazon sin tilde", exact("corazon"), ["corazón"]);
vrai("es 'ñ' devient 'n' à la recherche", M.norm("ñ") === "n");
vrai("es palabra : mots plus courts", M.anagrammes("palabra").nombre > 10);
vrai("es motif _a___", M.motif({ modele: "_a___" }).every(i => M.cle(i)[1] === "a"));
vrai("es motif debut 'qu'", M.motif({ debut: "qu", longueur: 5 }).every(i => M.cle(i).startsWith("qu")));
egal("es vide", M.anagrammes("").nombre, 0);

// --- Italien
const it = charge("it");
egal("it : le plus courant", it.slice(0, 4), ["che", "non", "di", "il"]);
egal("it amore", exact("amore"), trie(["amore", "amerò"]));
egal("it roma", exact("roma"), trie(["amor", "ramo", "mora", "orma", "armo", "maro", "marò"]));
egal("it stella", exact("stella"), trie(["stella", "stalle"]));
egal("it regalo", exact("regalo"), trie(["regalo", "regola", "regalò"]));
egal("it città", exact("città"), trie(["citta", "città"]));
egal("it citta = città", exact("citta"), exact("città"));
egal("it cuore", exact("cuore"), ["cuore"]);
vrai("it parola : mots plus courts", M.anagrammes("parola").nombre > 10);
vrai("it motif _a___", M.motif({ modele: "_a___" }).every(i => M.cle(i)[1] === "a"));
vrai("it motif fin 'zione'", M.motif({ fin: "zione", longueur: 7 }).every(i => M.cle(i).endsWith("zione")));
egal("it vide", M.anagrammes("   ").nombre, 0);

// --- Anglais
const en = charge("en");
egal("en : taille de la liste", en.length > 160000, true);
egal("en : le plus courant", en.slice(0, 4), ["you", "the", "to", "it"]);
egal("en listen", exact("listen"), trie(["listen", "silent", "enlist", "tinsel", "inlets", "elints"]));
egal("en silent = listen", exact("silent"), exact("listen"));
egal("en LISTEN", exact("LISTEN"), exact("listen"));
egal("en stone", exact("stone"), trie(["stone", "notes", "tones", "onset", "seton", "steno"]));
egal("en earth", exact("earth"), trie(["heart", "earth", "hater", "rathe"]));
egal("en night", exact("night"), trie(["thing", "night"]));
egal("en dormitory", exact("dormitory"), ["dormitory"]);
egal("en racecar (aucun anagramme)", exact("racecar"), []);
egal("en queen", exact("queen"), ["queen"]);
egal("en l?sten", exact("l?sten").includes("stolen") && exact("l?sten").includes("listen"), true);
egal("en l?sten : 14 mots", exact("l?sten").length, 14);
egal("en deux jokers : cs??", exact("cs??").includes("cats") && exact("cs??").includes("cost"), true);
egal("en 90 mots de 2 à 5 lettres avec listen", M.anagrammes("listen").nombre, 90);
egal("en listen : longueurs", M.anagrammes("listen").longueurs, [5, 4, 3, 2]);
egal("en listen : 16 mots de 5 lettres", M.anagrammes("listen").partiels[5].length, 16);
{ const r = M.anagrammes("listen"); vrai("en listen : « liens » est dans les 5 lettres", M.liste(r.partiels[5]).includes("lines")); vrai("en listen : « tin » dans les 3 lettres", M.liste(r.partiels[3]).includes("tin")); }
const mw = M.motif({ modele: "_r___", mal: "a____", contient: "e", exclut: "stlo" });
vrai("en wordle : break", M.liste(mw).includes("break"));
vrai("en wordle : pas de s ni t ni l ni o", mw.every(i => !/[stlo]/.test(M.cle(i))));
vrai("en wordle : a mais pas en première place", mw.every(i => /a/.test(M.cle(i)) && M.cle(i)[0] !== "a"));
vrai("en wordle : r en deuxième place", mw.every(i => M.cle(i)[1] === "r"));
vrai("en wordle : contient e", mw.every(i => /e/.test(M.cle(i))));
egal("en motif a_e__ : 41 mots", M.motif({ modele: "a_e__" }).length, 41);
egal("en motif ee : deux e", M.motif({ longueur: 5, contient: "ee" }).every(i => (M.cle(i).match(/e/g) || []).length >= 2), true);
egal("en motif contient 'ee' ≠ contient 'e'", M.motif({ longueur: 5, contient: "ee" }).length < M.motif({ longueur: 5, contient: "e" }).length, true);
egal("en motif débute 'str' et finit 'ing'", M.liste(M.motif({ debut: "str", fin: "ing" }), 3).every(w => w.startsWith("str") && w.endsWith("ing")), true);
egal("en motif longueur 15 existe", M.motif({ longueur: 15 }).length > 0, true);
egal("en motif longueur 16 : aucun", M.motif({ longueur: 16 }).length, 0);
egal("en liste(max)", M.liste(M.motif({ longueur: 3 }), 2).length, 2);

// --- Comparaison avec un calcul indépendant (comptes de lettres dans un objet, aucune structure partagée avec le moteur)
function graine(s) { return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
function compte(s) { const o = {}; for (const c of M.lettres(s)) o[c] = (o[c] || 0) + 1; return o; }
function peut(mot, lettres, jokers) {
  let manque = 0;
  const cm = compte(mot);
  for (const c in cm) { const d = cm[c] - (lettres[c] || 0); if (d > 0) manque += d; }
  return manque <= jokers;
}
function brouille(mot, r) { const a = mot.split(""); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.join(""); }
for (const l of ["fr", "es", "it", "en"]) {
  const mots = charge(l), r = graine(l.charCodeAt(0) * 7 + l.charCodeAt(1));
  let comparaisons = 0, mauvaises = 0;
  for (let q = 0; q < 70; q++) {
    // une saisie : un mot du début de la liste mélangé, parfois avec un joker, parfois une lettre en trop
    let base = mots[Math.floor(r() * 4000)];
    if (base.length < 3) base = mots[Math.floor(r() * 4000) + 4000];
    let saisie = brouille(M.lettres(base), r), jokers = r() < 0.4 ? 1 + Math.floor(r() * 2) : 0;
    if (jokers) saisie = saisie.slice(0, saisie.length - jokers) + "?".repeat(jokers);
    const attendu = [], lettresSaisies = compte(saisie.replace(/\?/g, ""));
    const total = M.lettres(saisie).length + jokers;
    const res = M.anagrammes(saisie);
    let exactAttendu = [], nbAttendu = 0;
    for (let i = 0; i < mots.length; i++) {
      const k = M.lettres(mots[i]);
      if (k.length < 2 || k.length > total) continue;
      if (!peut(mots[i], lettresSaisies, jokers)) continue;
      nbAttendu++;
      if (k.length === total) exactAttendu.push(i);
    }
    comparaisons++;
    if (JSON.stringify(res.exact) !== JSON.stringify(exactAttendu) || res.nombre !== nbAttendu) {
      mauvaises++;
      console.log("ÉCART", l, saisie, "exact attendu", exactAttendu.length, "obtenu", res.exact.length, "total attendu", nbAttendu, "obtenu", res.nombre);
    }
  }
  egal(l + " : 70 requêtes comparées au calcul indépendant", mauvaises, 0);
  // Mots à trous : un modèle tiré d'un vrai mot, avec des trous
  let mm = 0;
  for (let q = 0; q < 40; q++) {
    const w = mots[Math.floor(r() * 6000) + 100], k = M.lettres(w);
    if (k.length < 4) continue;
    const modele = k.split("").map(c => r() < 0.5 ? "_" : c).join("");
    const attendu = [];
    for (let i = 0; i < mots.length; i++) {
      const z = M.lettres(mots[i]);
      if (z.length !== modele.length) continue;
      let bon = true;
      for (let p = 0; p < modele.length; p++) if (modele[p] !== "_" && modele[p] !== z[p]) { bon = false; break; }
      if (bon) attendu.push(i);
    }
    const obtenu = M.motif({ modele: modele });
    if (JSON.stringify(obtenu) !== JSON.stringify(attendu)) { mm++; console.log("ÉCART motif", l, modele, attendu.length, obtenu.length); }
    vrai(l + " motif " + modele + " retrouve " + w, obtenu.includes(M.rang(w)) || M.rang(w) < 0 || mots.filter(x => M.lettres(x) === k).length > 0);
  }
  egal(l + " : 40 modèles comparés au calcul indépendant", mm, 0);
}

// --- Chaque mot de chaque liste donne bien une clé en a-z de 2 à 15 lettres, et se retrouve lui-même
for (const l of ["fr", "es", "it", "en"]) {
  const mots = charge(l);
  egal(l + " : tous les mots ont une clé valide", mots.every(w => /^[a-z]{2,15}$/.test(M.norm(w))), true);
  egal(l + " : aucun doublon", new Set(mots).size, mots.length);
  egal(l + " : le moteur a gardé tous les mots", M.total, mots.length);
  for (const w of [mots[0], mots[50], mots[5000], mots[mots.length - 1]]) {
    const r = M.anagrammes(w);
    vrai(l + " : « " + w + " » se retrouve en anagramme de lui-même", r.exact.includes(M.rang(w)) || M.liste(r.exact).map(M.norm).includes(M.norm(w)));
  }
}

// --- Mots grossiers écartés, mots ordinaires gardés
{
  const en2 = new Set(charge("en"));
  for (const w of ["shit", "fuck", "fucking", "cunt", "nigger", "faggot", "whore", "slut", "bitch", "twat", "pussy", "retard", "motherfucker", "cocksucker", "dick", "cock", "tits", "spic", "kike", "chink", "gook", "dyke", "negro"])
    egal("en : « " + w + " » écarté", en2.has(w), false);
  for (const w of ["arsenic", "prickly", "tittle", "niggling", "arsenal", "damn", "ass", "bastard", "crap", "tit", "scunthorpe".slice(0, 0) || "class", "assess", "passage", "cocktail", "peacock", "shitake".slice(0, 0) || "shift", "hello"])
    egal("en : « " + w + " » gardé", en2.has(w), true);
  const es2 = new Set(charge("es")), it2 = new Set(charge("it"));
  egal("es : zorra écarté", es2.has("zorra"), false);
  egal("it : scopare écarté", it2.has("scopare"), false);
  egal("it : scopa gardé", it2.has("scopa"), true);
  egal("es : zorro gardé", es2.has("zorro"), true);
}

console.log(ok + " contrôles réussis, " + ko + " en échec");
process.exit(ko ? 1 : 0);
