// Contrôles du compteur de mots et de caractères : node compteur/test.js
const C = require("./compte.js");
let ok = 0, ko = 0;
function egal(nom, obtenu, attendu) {
  if (JSON.stringify(obtenu) === JSON.stringify(attendu)) ok++;
  else { ko++; console.log("ÉCHEC", nom, "| attendu", JSON.stringify(attendu), "| obtenu", JSON.stringify(obtenu)); }
}
const a = t => C.analyser(t);

// --- Texte vide
for (const vide of ["", "   ", "\n\n", null, undefined]) {
  const r = a(vide);
  egal("vide mots " + JSON.stringify(vide), r.mots, 0);
  egal("vide phrases " + JSON.stringify(vide), r.phrases, 0);
  egal("vide lignes " + JSON.stringify(vide), r.lignes, 0);
  egal("vide paragraphes " + JSON.stringify(vide), r.paragraphes, 0);
  egal("vide lecture " + JSON.stringify(vide), r.lecture, 0);
}
egal("espaces seuls : caractères", a("   ").caracteres, 3);
egal("espaces seuls : sans espaces", a("   ").sansEspaces, 0);

// --- Mots
const MOTS = [
  ["Bonjour", 1], ["Bonjour le monde", 3], ["  Bonjour   le   monde  ", 3], ["Bonjour !", 1], ["Bonjour ! Ça va ?", 3],
  ["l'arbre", 1], ["l’arbre", 1], ["peut-être", 1], ["aujourd'hui", 1], ["arc-en-ciel", 1], ["c'est-à-dire", 1],
  ["Qu'est-ce que c'est ?", 3], ["2026", 1], ["3,5 kg", 2], ["12 h 30", 3], ["a b c d e", 5], ["- - -", 0], ["...", 0], ["« »", 0],
  ["« Bonjour »", 1], ["un\ndeux\ntrois", 3], ["un\tdeux", 2], ["un deux", 2], ["un deux", 2], ["e-mail", 1],
  ["https://syllabeo.com/haiku", 1], ["contact@exemple.fr", 1], ["Hello, world!", 2], ["don't stop", 2], ["rock 'n' roll", 3],
  ["¿Qué tal? ¡Muy bien!", 4], ["perché no", 2], ["città", 1], ["naïve café", 2], ["😀", 0], ["J'aime 😀 ça", 2],
  ["un — deux", 2], ["un—deux", 1], ["un / deux", 2], ["mot.", 1], ["(mot)", 1], ["1 000 000", 3], ["100%", 1], ["€", 0], ["5 €", 1],
  ["Le petit chat est mort.", 5], ["To be, or not to be, that is the question.", 10],
  ["Nel mezzo del cammin di nostra vita", 7], ["En un lugar de la Mancha, de cuyo nombre no quiero acordarme", 12],
  ["Longtemps, je me suis couché de bonne heure.", 8], ["日本語", 1], ["Привет мир", 2], ["ωραία", 1],
];
for (const [t, n] of MOTS) egal("mots « " + t + " »", a(t).mots, n);

// --- Caractères
const CAR = [
  ["abc", 3, 3], ["a b c", 5, 3], ["été", 3, 3], ["été", 3, 3], ["Bonjour !", 9, 8], ["a\nb", 2, 2], ["a\r\nb", 2, 2],
  ["a\n\n\nb", 2, 2], ["😀", 1, 1], ["👨‍👩‍👧", 1, 1], ["🇫🇷", 1, 1], ["a😀b", 3, 3], ["  a  ", 5, 1], ["a\tb", 3, 2], ["a b", 3, 2],
  ["l'arbre", 7, 7], ["Hello, world!", 13, 12], ["ñ", 1, 1], ["ñ", 1, 1], ["œuf", 3, 3], ["12 345", 6, 5], ["…", 1, 1], ["...", 3, 3],
];
for (const [t, c, s] of CAR) { egal("caractères " + JSON.stringify(t), a(t).caracteres, c); egal("sans espaces " + JSON.stringify(t), a(t).sansEspaces, s); }

// --- Lettres, chiffres, ponctuation, espaces
const DETAIL = [
  ["abc", 3, 0, 0, 0], ["a1b2", 2, 2, 0, 0], ["Bonjour, monde !", 12, 0, 2, 2], ["été 2026", 3, 4, 0, 1], ["é", 1, 0, 0, 0],
  ["l'arbre", 6, 0, 1, 0], ["...", 0, 0, 3, 0], ["¿Qué?", 3, 0, 2, 0], ["😀", 0, 0, 0, 0], ["a\nb", 2, 0, 0, 0], ["3,14", 0, 3, 1, 0],
  ["« oui »", 3, 0, 2, 2], ["peut-être", 8, 0, 1, 0], ["ß", 1, 0, 0, 0], ["A B", 2, 0, 0, 1],
];
for (const [t, l, c, p, e] of DETAIL) {
  const r = a(t);
  egal("lettres " + JSON.stringify(t), r.lettres, l); egal("chiffres " + JSON.stringify(t), r.chiffres, c);
  egal("ponctuation " + JSON.stringify(t), r.ponctuation, p); egal("espaces " + JSON.stringify(t), r.espaces, e);
}

// --- Phrases
const PHRASES = [
  ["Bonjour.", 1], ["Bonjour", 1], ["Bonjour. Ça va ?", 2], ["Bonjour ! Ça va ? Oui.", 3], ["Quoi ?!", 1], ["Attends… Non.", 2],
  ["Attends... Non.", 2], ["Il pèse 3.5 kg.", 1], ["Version 2.0 sortie. Bravo !", 2], ["Un titre\nUne phrase.", 2], ["Un\n\nDeux\n\nTrois", 3],
  ["« Viens. » Il vint.", 2], ["Il dit : « Viens ! »", 1], ["...", 0], ["?", 0], ["Oui. Non. Peut-être.", 3], ["Hello world", 1],
  ["Really?! Yes!!! OK.", 3], ["¿Qué tal? Bien.", 2], ["Fin.\n", 1], ["A. B. C.", 3], ["syllabeo.com est en ligne.", 1],
  ["Première phrase. Deuxième phrase sans point", 2], ["Liste :\n- un\n- deux", 3],
];
for (const [t, n] of PHRASES) egal("phrases " + JSON.stringify(t), a(t).phrases, n);

// --- Lignes et paragraphes
const BLOCS = [
  ["a", 1, 1], ["a\nb", 2, 1], ["a\n\nb", 2, 2], ["a\n\n\n\nb", 2, 2], ["\n\na\n\n", 1, 1], ["a\nb\n\nc\nd", 4, 2], ["a\n \nb", 2, 2],
  ["a\r\n\r\nb", 2, 2], ["un\ndeux\ntrois", 3, 1], ["p1\n\np2\n\np3", 3, 3],
];
for (const [t, l, p] of BLOCS) { egal("lignes " + JSON.stringify(t), a(t).lignes, l); egal("paragraphes " + JSON.stringify(t), a(t).paragraphes, p); }

// --- Mot le plus long
egal("plus long", a("Un anticonstitutionnellement long, mot.").plusLong, "anticonstitutionnellement");
egal("plus long sans ponctuation", a("« bonjour », dit-il").plusLong, "bonjour");
egal("plus long vide", a("").plusLong, "");

// --- Temps de lecture et de parole
const cent = Array(231).join("mot ").trim(); // 230 mots
egal("230 mots", a(cent).mots, 230);
egal("lecture 230 mots = 60 s", a(cent).lecture, 60);
egal("parole 230 mots = 92 s", a(cent).parole, 92);
egal("lecture 115 mots = 30 s", a(Array(116).join("mot ")).lecture, 30);
egal("parole 150 mots = 60 s", a(Array(151).join("mot ")).parole, 60);
const DUREES = [[0, "0 s"], [45, "45 s"], [59, "59 s"], [60, "1 min"], [61, "1 min 01"], [200, "3 min 20"], [600, "10 min"], [3600, "1 h 00"], [3725, "1 h 02"]];
for (const [s, t] of DUREES) egal("durée " + s, C.duree(s), t);

// --- SMS
const SMS = [
  ["", true, 0, 160, 0], ["Bonjour", true, 7, 160, 1], ["été", true, 3, 160, 1], ["fête", false, 4, 70, 1], ["déjà", true, 4, 160, 1], ["ça", false, 2, 70, 1],
  ["Ça", true, 2, 160, 1], ["€", true, 2, 160, 1], ["[ok]", true, 6, 160, 1], ["😀", false, 2, 70, 1], ["ê", false, 1, 70, 1],
  [Array(161).join("a"), true, 160, 160, 1], [Array(162).join("a"), true, 161, 160, 2], [Array(307).join("a"), true, 306, 160, 2],
  [Array(308).join("a"), true, 307, 160, 3], [Array(71).join("ê"), false, 70, 70, 1], [Array(72).join("ê"), false, 71, 70, 2],
  [Array(135).join("ê"), false, 134, 70, 2], [Array(136).join("ê"), false, 135, 70, 3], ["a\nb", true, 3, 160, 1], ["ñ Ñ ü à è é ù ì ò", true, 17, 160, 1],
];
for (const [t, g, u, lim, m] of SMS) {
  const r = C.sms(t);
  egal("sms gsm " + JSON.stringify(t.slice(0, 12)), r.gsm, g); egal("sms unités " + JSON.stringify(t.slice(0, 12)), r.unites, u);
  egal("sms limite " + JSON.stringify(t.slice(0, 12)), r.limite, lim); egal("sms messages " + JSON.stringify(t.slice(0, 12)), r.messages, m);
}

// --- Un texte entier, compté à la main
const fable = "Maître Corbeau, sur un arbre perché,\nTenait en son bec un fromage.\nMaître Renard, par l'odeur alléché,\nLui tint à peu près ce langage :";
const f = a(fable);
egal("fable mots", f.mots, 24);
egal("fable lignes", f.lignes, 4);
egal("fable paragraphes", f.paragraphes, 1);
egal("fable phrases", f.phrases, 4);
egal("fable caractères", f.caracteres, fable.replace(/\n/g, "").length);
egal("fable sans espaces", f.sansEspaces, fable.replace(/\s/g, "").length);

console.log(ok + " contrôles réussis, " + ko + " en échec");
process.exit(ko ? 1 : 0);
