/* Contrôle des pages « syllabes d'un mot » déjà construites dans site/ (lancer python3 build.py d'abord) :
 *
 *   node syllabes_mots/test.js [graine]
 *
 * Pour chaque langue, 200 pages tirées au hasard (graine affichée, rejouable) : le découpage affiché, le nombre de syllabes
 * et la syllabe accentuée doivent être exactement ceux du moteur d'origine, interrogé ici directement (sillabe.js, silabas.js,
 * syllabes.js, syllables.js + CMUdict, silben.js), sans passer par le code qui a fabriqué les pages.
 * Contrôle aussi le découpage montré en tête des pages de rimes (es, it, de), l'absence de mots de la liste fermée
 * et l'absence de script dans les pages. */
"use strict";
const fs = require("fs"), path = require("path");
const RACINE = path.join(__dirname, ".."), SITE = path.join(RACINE, "site");
const M = require("./moteurs.js");
const ECHANTILLON = +process.env.ECHANTILLON || 200;      // ECHANTILLON=100000 : toutes les pages
const graine = +process.argv[2] || (Date.now() % 1000000);
let etat = graine >>> 0;
function hasard() { etat = (etat + 0x6D2B79F5) >>> 0; let t = etat; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
function tirage(liste, n) { const a = liste.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(hasard() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a.slice(0, n); }

let ok = 0, ko = 0;
function verifie(cond, msg) { if (cond) ok++; else { ko++; if (ko <= 40) console.log("ÉCHEC " + msg); } }
const decode = s => s.replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const texte = h => decode(h.replace(/<[^>]+>/g, ""));
const un = (h, re) => { const m = re.exec(h); return m ? m[1] : null; };

const It = require("../it/sillabe.js"), Rimario = require("../it_rime/rimario.js");
Rimario.carica(require("../it_rime/rime_dict.js").RIME_DATI);
const Es = require("../es/silabas.js");
const Fr = require("../syllabes.js");
const En = require("../en/syllables.js"); En.load(require("../en/dict.js"));
const De = require("../de/silben.js"); De.laden(require("../de/silben_daten.js"));

const DOSSIERS = { it: "it/divisione-in-sillabe", es: "es/separar-en-silabas", fr: "syllabes", en: "en/syllables-in", de: "de/silbentrennung" };
const exclus = JSON.parse(fs.readFileSync(path.join(__dirname, "exclus.json"), "utf8"));
const CONTROLE = {
  it(h, mot, f) {
    const sil = It.sillabare(mot), div = texte(un(h, /<p class="sy-div">(.*?)<\/p>/s));
    verifie(div === sil.join("-"), `it ${f} : page « ${div} », moteur « ${sil.join("-")} »`);
    verifie(+un(h, /data-n="(\d+)"/) === sil.length, `it ${f} : nombre de syllabes`);
    const ls = Rimario.letture(mot).filter(x => x.noto && x.parola === mot);
    verifie(ls.length > 0 && ls.every(x => x.sillabe.join("-") === sil.join("-")), `it ${f} : division du rimario`);
    const ton = un(h, /<p class="sy-div">.*?<b>(.*?)<\/b>/s), tons = [...new Set(ls.map(x => x.tonica))];
    if (ton !== null) verifie(tons.length === 1 && decode(ton) === sil[tons[0]], `it ${f} : syllabe accentuée « ${ton} »`);
    else verifie(sil.length === 1 || tons.length > 1, `it ${f} : accent non indiqué`);
    const tipi = [...new Set(ls.map(x => x.tipo))];
    if (tipi.length === 1 && sil.length > 1) verifie(h.includes("<li>parola " + tipi[0] + "</li>"), `it ${f} : type ${tipi[0]}`);
    verifie(un(h, /<title>(.*?)<\/title>/).includes(sil.length + " sillab"), `it ${f} : titre`);
  },
  es(h, mot, f) {
    const sil = Es.silabear(mot), div = texte(un(h, /<p class="sy-div">(.*?)<\/p>/s));
    verifie(div === sil.join("-"), `es ${f} : page « ${div} », moteur « ${sil.join("-")} »`);
    verifie(+un(h, /data-n="(\d+)"/) === sil.length, `es ${f} : nombre de syllabes`);
    const ton = un(h, /<p class="sy-div">.*?<b>(.*?)<\/b>/s);
    if (sil.length > 1) {
      const tipo = Es.tipo(sil), pos = sil.length - ["", "aguda", "llana", "esdrújula", "sobresdrújula"].indexOf(tipo);
      verifie(ton !== null && decode(ton) === sil[pos], `es ${f} : sílaba tónica « ${ton} », motor « ${sil[pos]} »`);
      verifie(h.includes("<li>" + tipo + "</li>"), `es ${f} : type ${tipo}`);
    } else verifie(ton === null, `es ${f} : monosílaba`);
  },
  fr(h, mot, f) {
    const n = ctx => Fr.compteLigne(ctx, "poesie").mots[0].n;
    const lignes = [...h.matchAll(/<tr><td>(.*?)<\/td><td class="n">(\d+)<\/td><\/tr>/g)].map(m => +m[2]);
    const oral = Fr.compteLigne(mot, "oral").mots[0].n, ecrit = Fr.compteLigne(mot, "ecrit").mots[0].n;
    const attendu = [oral, ecrit, n(mot + " table"), n(mot + " arbre"), n(mot)];
    verifie(JSON.stringify(lignes.slice(0, 5)) === JSON.stringify(attendu), `fr ${f} : page ${lignes}, moteur ${attendu}`);
    verifie(+un(h, /data-n="(\d+)"/) === oral, `fr ${f} : nombre de syllabes à l'oral`);
    const a = Fr.analyseMot(mot), die = Fr.analyseMot(mot, { dierese: true }).n;
    verifie((lignes.length === 6) === (die > a.n) && (lignes.length < 6 || lignes[5] === die + attendu[2] - a.n), `fr ${f} : diérèse`);
  },
  en(h, mot, f) {
    const r = En.word(mot), aff = texte(un(h, /<p class="sy-div">.*?<small>(.*?)<\/small>/s));
    verifie(r.src === "dict", `en ${f} : mot absent du dictionnaire de prononciation`);
    const attendu = r.opts && r.opts.length > 1 ? r.opts.join(" or ") + " syllables" : r.n + (r.n === 1 ? " syllable" : " syllables");
    verifie(aff === attendu, `en ${f} : page « ${aff} », dictionnaire « ${attendu} »`);
    verifie(+un(h, /data-n="(\d+)"/) === r.n, `en ${f} : nombre de syllabes`);
  },
  de(h, mot, f) {
    const r = De.wort(mot), tr = texte(un(h, /<p class="sy-div">(.*?)<small>/s)), sp = texte(un(h, /<strong class="sy-sprech">(.*?)<\/strong>/));
    verifie(tr === De.trennform(r), `de ${f} : page « ${tr} », moteur « ${De.trennform(r)} »`);
    verifie(sp === r.silben.join("·"), `de ${f} : Sprechsilben « ${sp} », moteur « ${r.silben.join("·")} »`);
    verifie(+un(h, /data-n="(\d+)"/) === r.n, `de ${f} : nombre de syllabes`);
  }
};

console.log("graine :", graine);
for (const l of Object.keys(DOSSIERS)) {
  const dossier = path.join(SITE, DOSSIERS[l]);
  const tous = fs.readdirSync(dossier).filter(x => x.endsWith(".html"));
  verifie(tous.length >= 400, `${l} : ${tous.length} pages`);
  // aucune page pour un mot de la liste fermée
  for (const x of tous) verifie(!exclus[l].includes(x.replace(/\.html$/, "")), `${l} : page pour un mot exclu (${x})`);
  const pris = tirage(tous, ECHANTILLON);
  for (const x of pris) {
    const h = fs.readFileSync(path.join(dossier, x), "utf8");
    const mot = decode(un(h, /<section class="outil sy" data-mot="([^"]*)"/) || "");
    verifie(!!mot, `${l} ${x} : mot introuvable`);
    if (!mot) continue;
    verifie(!/<script(?! type="application\/ld\+json")/.test(h), `${l} ${x} : script dans la page`);
    verifie(Buffer.byteLength(h) <= 25000, `${l} ${x} : plus de 25 Ko`);
    verifie((h.match(/<h1[ >]/g) || []).length === 1, `${l} ${x} : un seul h1`);
    const liens = (h.match(new RegExp('href="/' + DOSSIERS[l] + '/[^"]+"', "g")) || []).length;
    verifie(liens >= 6 && liens <= 12, `${l} ${x} : ${liens} mots voisins liés`);
    const fiche = M.analyser(l, mot);
    verifie(!!fiche && fiche.slug + ".html" === x, `${l} ${x} : le mot n'a plus droit à une page`);
    CONTROLE[l](h, mot, x);
  }
  console.log(l + " : " + pris.length + " pages contrôlées sur " + tous.length);
}

// Découpage affiché en tête des pages de rimes : même moteur.
const RIMES = {
  es: ["es/rimas-con", /<p class="palabra">(.*?)<\/p>/s, /Se divide así: <em class="ex">(.*?)<\/em>/, w => Es.silabear(w).join("·")],
  it: ["it/rime-con", /<p class="div">(.*?)<\/p>/s, /<h1>Rime con «(.*?)»<\/h1>/, null],
  de: ["de/reime-auf", /<p class="div">(.*?)<\/p>/s, /<h1>Reime auf „(.*?)“<\/h1>/, w => De.wort(w).silben.join("·")]
};
for (const l of Object.keys(RIMES)) {
  const [d, reDiv, reMot, calc] = RIMES[l];
  const tous = fs.readdirSync(path.join(SITE, d)).filter(x => x.endsWith(".html"));
  for (const x of tirage(tous, ECHANTILLON)) {
    const h = fs.readFileSync(path.join(SITE, d, x), "utf8"), div = texte(un(h, reDiv) || "");
    if (l === "es") { const mot = texte(un(h, reMot)).replace(/-/g, ""); verifie(div === calc(mot), `rimes es ${x} : « ${div} » / « ${calc(mot)} »`); }
    else if (l === "de") { const mot = texte(un(h, reMot)); verifie(div === calc(mot), `rimes de ${x} : « ${div} » / « ${calc(mot)} »`); }
    else { const mot = texte(un(h, reMot)), ls = Rimario.letture(mot); verifie(ls.length > 0 && div === ls[0].sillabe.join("-"), `rimes it ${x} : « ${div} »`); }
    verifie(Buffer.byteLength(h) <= 25000, `rimes ${l} ${x} : plus de 25 Ko`);
  }
  console.log("rimes " + l + " : " + Math.min(ECHANTILLON, tous.length) + " pages contrôlées sur " + tous.length);
}

console.log(ok + " contrôles réussis, " + ko + " en échec");
process.exit(ko ? 1 : 0);
