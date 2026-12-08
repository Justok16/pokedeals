/* Pages « syllabes d'un mot » : interroge les moteurs existants, sans rien recalculer soi-même.
 *
 *   node syllabes_mots/moteurs.js <langue> <nombre>            → JSON : les <nombre> mots retenus, du plus courant au plus rare
 *   require("./moteurs.js").analyser(langue, mot)               → la fiche d'un mot (ou null s'il n'a pas droit à une page)
 *
 * Moteurs : it/sillabe.js + it_rime/rimario.js (accent tonique), es/silabas.js + es_rimas/rimas.js, syllabes.js (français),
 * en/syllables.js + en/dict.js (CMUdict), de/silben.js + de/silben_daten.js. Les dictionnaires de rimes servent de filtre
 * (mots connus, sans mots grossiers) et de contrôle croisé (nombre de syllabes de la prononciation).
 * build_syllabes.py et test.js passent tous deux par ce fichier : la page affiche exactement ce que le moteur renvoie. */
"use strict";
const fs = require("fs"), path = require("path");
const RACINE = path.join(__dirname, "..");
const liste = l => fs.readFileSync(path.join(RACINE, "mots", "listes", l + ".txt"), "utf8").split(/\s+/).filter(Boolean);
const sansAccent = s => s.normalize("NFD").replace(/[̀-ͯ]/g, "");

// Garde-fou supplémentaire : mots grossiers, injurieux ou sexuels qui ne doivent pas donner de page (liste fermée, formes exactes).
// Les listes de mots et les dictionnaires de rimes ont déjà leurs propres filtres. Liste : syllabes_mots/exclus.json (lue aussi par
// mots/build_mots.py pour les nouvelles pages d'anagrammes).
const EXCLUS = JSON.parse(fs.readFileSync(path.join(__dirname, "exclus.json"), "utf8"));
const exclu = {};
for (const l in EXCLUS) exclu[l] = new Set(EXCLUS[l]);
const estExclu = (l, mot) => !!exclu[l] && exclu[l].has(String(mot).toLowerCase());

const charge = {};
function moteur(l) {
  if (charge[l]) return charge[l];
  let m;
  if (l === "it") {
    const S = require("../it/sillabe.js"), R = require("../it_rime/rimario.js");
    R.carica(require("../it_rime/rime_dict.js").RIME_DATI);
    m = { S, R };
  } else if (l === "es") {
    const S = require("../es/silabas.js"), R = require("../es_rimas/rimas.js");
    R.cargar(require("../es_rimas/rimas_dict.js"));
    m = { S, R };
  } else if (l === "fr") {
    const S = require("../syllabes.js"), R = require("../fr_rimes/rimes.js");
    R.charger(require("../fr_rimes/rimes_dict.js"));
    m = { S, R };
  } else if (l === "en") {
    const S = require("../en/syllables.js");
    S.load(require("../en/dict.js"));
    m = { S, connus: new Set(liste("en")) };
  } else if (l === "de") {
    const S = require("../de/silben.js"), R = require("../de_reime/reime.js");
    S.laden(require("../de/silben_daten.js"));
    R.laden(require("../de_reime/reime_dict.js"));
    m = { S, R };
  } else throw new Error("langue inconnue : " + l);
  return charge[l] = m;
}

const VOY_IT = "aeiouàèéìíòóùú", VOY_ES = "aeiouáéíóúüy";
const nbVoy = (w, voy) => [...w].filter(c => voy.includes(c)).length;

const ANALYSE = {
  // Italien : la division vient du rimario (qui connaît l'accent) ; on ne garde le mot que si l'outil principal
  // (sillabe.js, sans l'accent) donne la même division, et si toutes les lectures connues s'accordent.
  it(w) {
    const { S, R } = moteur("it");
    if (!/^[a-zàèéìòóù]{2,18}$/.test(w)) return null;
    const ls = R.letture(w).filter(x => x.noto && x.parola === w);
    if (!ls.length || ls.some(x => x.incerta)) return null;
    if (R.letture(w).some(x => x.parola !== w)) return null;                                    // perche / perché, citta / città
    const a = ls[0], div = a.sillabe.join("-");
    if (ls.some(x => x.sillabe.join("-") !== div)) return null;
    // omografi con la stessa divisione ma accento diverso (àncora, ancóra): la pagina lo dice, senza scegliere
    const tons = [...new Set(ls.map(x => x.tonica))], tipi = [...new Set(ls.map(x => x.tipo))];
    if (S.sillabare(w).join("-") !== div) return null;
    if (a.n === 1 && nbVoy(w, VOY_IT) < 2) return null;                                         // monosillabi senza interesse
    return { mot: w, slug: sansAccent(w), n: a.n, sil: a.sillabe, ton: tons.length === 1 ? a.tonica : -1, tons, tipi,
      tipo: tipi.length === 1 ? a.tipo : "", k: tons.length === 1 ? a.k : -1, rime: tons.length === 1 ? a.chiave : "" };
  },
  // Espagnol : silabas.js (la graphie suffit) ; le mot doit figurer dans la liste du dictionnaire de rimes.
  es(w) {
    const { S, R } = moteur("es");
    if (!/^[a-zñáéíóúü]{2,18}$/.test(w) || /[kw]/.test(w)) return null;
    const r = R.buscar(w);
    if (!r || !r.enLista || r.analisis.sinVocal) return null;
    const a = r.analisis, sil = S.silabear(w);
    if (sil.join("-") !== a.silabas.join("-")) return null;
    if (sil.length === 1 && nbVoy(w.replace(/[qg]u(?=[eiéí])/g, "q").replace(/y$/, "i"), "aeiouáéíóúü") < 2) return null;   // monosílabos sin diptongo
    const tipo = sil.length === 1 ? "monosílaba" : S.tipo(sil);
    if (tipo !== a.tipo) return null;
    return { mot: w, slug: sansAccent(w.replace(/ñ/g, "n")), n: sil.length, sil, ton: a.tonica, tipo, rime: a.consonante, term: a.terminacion };
  },
  // Français : syllabes.js ne découpe pas, il compte. Trois comptes (oral, écrit, poésie) ; contrôle croisé avec la
  // prononciation du Lexique (dictionnaire de rimes) : le mot n'a de page que si les deux sources donnent le même compte oral.
  fr(w) {
    const { S, R } = moteur("fr");
    if (!/^[a-zàâäçéèêëîïôöùûüÿœæ]{2,20}$/.test(w)) return null;
    const vs = R.variantes(w);
    if (!vs.length || vs[0].approx) return null;
    const a = S.analyseMot(w), n = a.n;
    if (vs.some(v => v.n !== n)) return null;
    const pos = (ctx, mode) => S.compteLigne(ctx, mode).mots[0].n;
    const f = { mot: w, slug: sansAccent(w.replace(/œ/g, "oe").replace(/æ/g, "ae")), n,
      oral: pos(w, "oral"), ecrit: pos(w, "ecrit"), fin: pos(w, "poesie"), cons: pos(w + " table", "poesie"), voy: pos(w + " arbre", "poesie"),
      die: S.analyseMot(w, { dierese: true }).n, caduc: !!a.caduc, bloque: !!a.bloque, rime: vs[0].rime, fem: !!vs[0].fem };
    if (f.oral !== n) return null;
    if (n === 1 && f.ecrit === 1 && f.die === 1) return null;                                    // monosyllabes sans question
    return f;
  },
  // Anglais : nombre de syllabes du dictionnaire de prononciation (CMUdict) ; pas d'estimation par les règles.
  en(w) {
    const { S, connus } = moteur("en");
    if (!/^[a-z]{2,18}$/.test(w) || !connus.has(w)) return null;
    const r = S.word(w);
    if (r.src !== "dict" || !r.n) return null;
    const groupes = (w.match(/[aeiouy]+/g) || []);
    if (r.n === 1 && groupes.length < 2 && !r.opts) return null;
    return { mot: w, slug: w, n: r.n, opts: r.opts || null, regles: S.wordRules(w), rime: "" };
  },
  // Allemand : silben.js (syllabes parlées et coupures) ; contrôle croisé avec le nombre de syllabes de la prononciation
  // (dictionnaire de rimes). La graphie (majuscule des noms) vient du dictionnaire de rimes.
  de(w) {
    const { S, R } = moteur("de");
    if (!/^[A-Za-zÄÖÜäöüß]{3,24}$/.test(w)) return null;
    const ls = R.lesarten(w).filter(x => !x.alt);
    if (!ls.length) return null;
    // Graphie : celle du dictionnaire de rimes. Quand la liste des outils de mots écrit le même mot avec une autre casse
    // (« Liebe » et « liebe », « Abend » et « abend »), la page prend la majuscule et signale les deux ; la coupure est la même.
    const m = moteur("de"); if (!m.casse) { m.casse = new Map(); liste("de").forEach(x => m.casse.set(x.toLowerCase(), x)); }
    const bas = w.toLowerCase(), autre = m.casse.get(bas);
    let mot = ls[0].w, deux = false;
    if (autre && autre !== mot) { deux = true; mot = bas[0].toUpperCase() + bas.slice(1); }
    const r = S.wort(mot);
    if (ls.some(x => x.n !== r.n) || r.n < 2) return null;
    const slug = bas.replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss");
    return { mot, slug, n: r.n, sil: r.silben, trenn: S.trennform(r), pos: r.trenn.slice().sort((a, b) => a - b), quelle: r.quelle,
      rime: ls[0].k, deux };
  }
};

function analyser(l, mot) {
  if (exclu[l].has(mot.toLowerCase())) return null;
  return ANALYSE[l](mot);
}

// Candidats, du plus courant au plus rare.
function candidats(l) {
  if (l !== "de") return liste(l);
  // Allemand : graphies du dictionnaire de rimes (majuscules), dans l'ordre de fréquence de la liste des outils de mots,
  // puis classe de fréquence du dictionnaire pour les mots absents de cette liste.
  const d = require("../de_reime/reime_dict.js"), formes = new Map(), reste = [];
  d.daten.split("\n").forEach(z => z.slice(z.indexOf("\t") + 1).split(" ").forEach(x => {
    const m = /^(.*?)(\d+)([a-z])\*?$/.exec(x); if (!m) return;
    const k = m[1].toLowerCase();
    if (!formes.has(k) || m[3] < formes.get(k)[1]) formes.set(k, [m[1], m[3]]);
  }));
  const out = [], vus = new Set();
  liste("de").forEach(w => { const k = w.toLowerCase(); if (formes.has(k) && !vus.has(k)) { vus.add(k); out.push(formes.get(k)[0]); } });
  formes.forEach((v, k) => { if (!vus.has(k)) reste.push(v); });
  reste.sort((a, b) => a[1] < b[1] ? -1 : a[1] > b[1] ? 1 : a[0].localeCompare(b[0], "de"));
  return out.concat(reste.map(v => v[0]));
}

// Mots vus dans la Search Console (requêtes « <mot> divisione in sillabe », « anagramas de … », « con que rima … ») : servis d'abord.
const DEMANDES = {
  it: ["ogni", "alleanza", "miei", "aiuola", "acqua", "famiglia", "scuola", "maestra", "aereo", "poesia", "paura", "buio", "fiore", "quadro"],
  es: ["camino", "pan", "dinero", "agua", "ciudad", "país", "poeta", "aéreo", "búho", "cuidado", "viento", "día"],
  fr: ["table", "lion", "poésie", "oiseau", "famille", "école"],
  en: ["used", "people", "fire", "every", "beautiful", "different", "orange", "poem"],
  de: ["Abend", "Zucker", "Wasser", "Familie", "Fenster", "Schule"]
};
// 08/12 : mots réellement cherchés avec « combien de syllabes dans … » (suggestions Google, vocabulaire d'école).
// Ajoutés EN PLUS des pages existantes : NB.fr a été augmenté d'autant dans build_syllabes.py (aucune page retirée).
const ECOLE = {
  fr: ["abeille", "alphabet", "ami", "ampoule", "ananas", "arbre", "ardoise", "armoire", "arrosoir", "automne", "avion", "balançoire", "baleine", "ballon", "banane", "biberon", "bicyclette", "bouche", "bouteille", "calendrier", "camion", "caravane", "carotte", "cartable", "casserole", "chat", "chaussette", "chaussure", "cheval", "chien", "citrouille", "classe", "coccinelle", "confiture", "coq", "crocodile", "danse", "dentifrice", "dictionnaire", "dinosaure", "domino", "dossier", "dromadaire", "écriture", "écureuil", "éléphant", "enveloppe", "escalier", "escargot", "étoile", "exercice", "fantôme", "farine", "femme", "fenêtre", "feuille", "fille", "fleur", "fourchette", "fourmi", "fraise", "framboise", "fromage", "girafe", "glace", "gomme", "gorille", "gourde", "grammaire", "grenouille", "guitare", "hélicoptère", "herbe", "hippocampe", "hippopotame", "hirondelle", "histoire", "homme", "horloge", "igname", "île", "image", "jardin", "jaune", "jouet", "journal", "jumelle", "jupe", "kangourou", "koala", "lapin", "lecture", "libellule", "limonade", "lit", "livre", "locomotive", "loup", "lumière", "lune", "lunettes", "maison", "maîtresse", "maman", "marmite", "maternelle", "miel", "miroir", "monde", "montagne", "mouche", "moustique", "mur", "musique", "nature", "navire", "neige", "niche", "noir", "nounours", "nourriture", "nuage", "olive", "orange", "ordinateur", "oreille", "ours", "panier", "papillon", "parachute", "parapluie", "piano", "pied", "pirate", "poire", "poisson", "pomme", "porte", "poubelle", "poule", "quilles", "radio", "renard", "robe", "rose", "rouge", "sac", "salade", "sanglier", "serpent", "serviette", "singe", "sirène", "soleil", "stylo", "tableau", "tablier", "téléphone", "télévision", "terre", "tigre", "tomate", "tortue", "train", "trompette", "trottinette", "trousse", "tulipe", "vacances", "vache", "valise", "vanille", "verre", "village", "ville", "visage", "voiture", "xylophone", "yaourt", "yeux", "zèbre", "zoo"]
};
const PART_FREQUENCE = 0.35;     // part des pages données aux mots les plus courants, quels qu'ils soient
const RANG_MAX = 20000;          // au-delà, les mots sont trop rares pour mériter une page

// Le mot pose-t-il une vraie question de découpage ? (hiatus, diphtongue, digramme, e muet, coupure qui diffère des syllabes…)
// Après les mots les plus courants, seuls ces mots-là ont une page : pas de pages creuses sur des mots sans difficulté.
function interet(l, f) {
  const w = f.mot.toLowerCase();
  if (l === "it") return /[aeiouàèéìòóù]{2}|gn|gl|sc[eièéì]|cq|[aeiou]s[bcdfglmnpqrtv]/.test(w);
  if (l === "es") return /[aeiouáéíóúü]h?[aeiouáéíóúü]|[aeiouáéíóú]y$|[^aeiouáéíóúü]{3}/.test(w.replace(/[qg]u(?=[eiéí])/g, "q").replace(/ch|ll|rr/g, "c"));
  if (l === "fr") return f.ecrit !== f.oral || f.die > f.n || f.n >= 3;
  if (l === "en") {
    // les monosyllabes à « e » final muet (gate, code, size…) se ressemblent tous : seuls les plus courants ont une page
    const g = (w.replace(/qu/g, "q").match(/[aeiouy]+/g) || []).length;
    return !!f.opts || f.n >= 3 || f.n > g || /(ed|[^aeiouy]le)$/.test(w) || (f.n < g && !/[^aeiouy]es?$/.test(w));
  }
  if (l === "de") return f.n >= 3 || f.pos.length !== f.sil.length - 1 || /ck|tz|pf|[aeiouäöü]s[tp]/.test(w);
  return true;
}

function choisir(l, nombre) {
  const out = [], slugs = new Set();
  const prend = (mot, rang) => {
    const f = analyser(l, mot);
    if (!f || slugs.has(f.slug)) return null;
    f.rang = rang; return f;
  };
  const cs = candidats(l), rangDe = new Map();
  cs.forEach((w, i) => { if (!rangDe.has(w.toLowerCase())) rangDe.set(w.toLowerCase(), i); });
  for (const w of DEMANDES[l] || []) {
    const f = prend(w, rangDe.has(w.toLowerCase()) ? rangDe.get(w.toLowerCase()) : RANG_MAX);
    if (f) { slugs.add(f.slug); out.push(f); }
  }
  let ecole = 0;
  for (const w of ECOLE[l] || []) {
    const f = prend(w, rangDe.has(w.toLowerCase()) ? rangDe.get(w.toLowerCase()) : RANG_MAX);
    if (f) { slugs.add(f.slug); out.push(f); ecole++; }
  }
  const courants = ecole + Math.round((nombre - ecole) * PART_FREQUENCE);
  for (let i = 0; i < cs.length && i < RANG_MAX && out.length < nombre; i++) {
    const f = prend(cs[i], i);
    if (!f) continue;
    if (out.length >= courants && !interet(l, f)) continue;
    slugs.add(f.slug); out.push(f);
  }
  out.sort((a, b) => a.rang - b.rang);
  return out;
}

module.exports = { analyser, choisir, candidats, estExclu, interet };
if (require.main === module) {
  const l = process.argv[2], n = +process.argv[3] || 100;
  process.stdout.write(JSON.stringify(choisir(l, n)));
}
