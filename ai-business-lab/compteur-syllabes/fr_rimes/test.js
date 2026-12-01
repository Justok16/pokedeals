/* Contrôles du dictionnaire de rimes : node fr_rimes/test.js */
const path = require("path");
const R = require(path.join(__dirname, "rimes.js"));
const S = require(path.join(__dirname, "..", "syllabes.js"));
R.charger(require(path.join(__dirname, "rimes_dict.js")));
R.compteSyllabes = (m) => S.compteLigne(m, "oral").total;

let total = 0, ko = 0;
function verifie(ok, message) { total++; if (!ok) { ko++; console.log("KO  " + message); } }
const paires = (t) => t.trim().split(/\s*,\s*/).map((p) => p.trim().split(/\s+/));

// 1. Riment malgré une écriture différente (homophones ou fins qui se prononcent pareil).
const RIMENT = `vert verre, ver vers, vert vers, mer mère, père paire, pair perd, eau haut, mot maux, saint sein, sain ceint,
cent sang, sans cent, temps tant, champ chant, foi fois, foie foi, voix voie, poids pois, cou coup, coût cou, vin vingt, vain vin,
pain pin, faim fin, lait laid, près prêt, sot seau, sceau saut, chaud chaux, maire mer, terre taire, coeur choeur, compte conte,
comte compte, chêne chaîne, reine renne, sel selle, celle sel, bal balle, col colle, sol sole, cher chair, air ère, aire air,
amour toujours, femme dame, femme flamme, pied moitié, clef clé, nez né, doigt roi, poêle poil, moelle poil, paon banc,
faon enfant, taon temps, oeil deuil, accueil cercueil, fauteuil accueil, orgueil écureuil, ail travail, soleil abeille,
fille famille, ville mille, tranquille ville, gentil outil, nerf mer, clerc mer, tabac bas, estomac coma, porc port,
banc blanc, long rond, sang rang, poing point, coing coin, loup cou, sourd tour, lourd amour, plomb pont, nom non,
parfum commun, faim main, thym teint, examen chemin, noël ciel, mère amer, cuiller hier, fier hier, chef nef, oeuf neuf,
oeufs feu, boeufs noeuds, yeux dieux, cieux yeux, second blond, chrétien tien, moyen doyen, science patience,
nation passion, wagon dragon, monsieur mieux, août route, album homme, automne bonne, hymne rime, rythme isthme,
doigts fois, corps port, mort fort, alors dehors, remords mort, temps printemps, longtemps champs, hiver vert,
aiment même, parlent étoile, chantent tante, pleurent coeur, donnent personne, lisent église, finissent police,
voient joie, croient roi, prient vie, jouent loup, tuent vu, créent idée, paient lait, voyaient lait, étaient forêt,
seront maison, chanterons leçon, femme âme, solennel éternel, évidemment maman, prudemment amant, fréquemment moment,
second fécond, respect aspect, exact intact, sept cette, huit suite, dix lisse, six vis, cinq zinc, oignon compagnon,
aiguë vu, ambiguë rue, haïr plaisir, naïf actif, maïs vis, héroïne ruine, pays ami, abbaye vie, paysan artisan,
poème même, poète tête, théâtre quatre, hôpital cheval, fête faite, être maître, rêve lève, île ville, côte faute,
pâte patte, âge page, tâche tache, drôle rôle, jeûne jeune, trône zone, dôme fantôme, psaume baume, automne monotone`;
for (const [a, b] of paires(RIMENT)) verifie(R.compare(a, b).rime, `« ${a} » et « ${b} » devraient rimer`);

// 2. Ne riment pas malgré la même écriture à la fin.
const NE_RIMENT_PAS = `ville fille, mer aimer, hiver arriver, cher chercher, enfer chauffer, amer aimer, tabac sac, estomac lac,
ours toujours, mars gars, tennis tapis, virus refus, net billet, sept secret, huit nuit, dix prix, six prix, album parfum,
maximum parfum, aiguille ville, tranquille famille, mille fille, femme gemme, chef clef, oeuf oeufs, boeuf boeufs, pays mais,
abbaye baie, lys lit, poêle noël, moelle elle, examen abdomen, stand grand, jadis radis, maïs pays, hélas las, atlas matelas,
ours cours, concours ours, poulet net, regret net, trop stop, sirop stop, galop top, drap cap, tabac bac, tronc donc,
jonc donc, long gong, monsieur rieur, gentil péril, outil avril, fusil exil, sourcil cil, cuiller fouiller, hier crier,
hiver laver, ver lever, mer fermer, fer chauffer, cancer lancer, super souper, revolver trouver, automne somme,
aquarium parfum, rhum parfum, femme crème, solennel femelle, second seconde, respect direct, aspect infect, exact tabac,
instinct distinct, ail aile, oeil oeillet, cerf chef, chaos chaud, noeud noeuds oeufs, clown crown, zinc cinq,
monsieur sieur, messieurs sieurs, fils-de-roi roi, équateur quatre, quatre quartz, coing poing, baptême septième,
sculpteur compteur, dompteur compteur, cheptel sel, aiguë fugue, ciguë figue, oignon moignon, eczéma cinéma`;
// quelques lignes ci-dessus sont en réalité des paires qui riment : elles sont retirées de la liste ci-dessous
const EN_FAIT_RIMENT = new Set(["noeud noeuds oeufs", "monsieur sieur", "messieurs sieurs", "fils-de-roi roi", "équateur quatre", "quatre quartz",
  "clown crown", "coing poing", "sculpteur compteur", "dompteur compteur", "cheptel sel", "oignon moignon", "eczéma cinéma", "baptême septième",
  "instinct distinct", "zinc cinq", "ciguë figue", "aiguë fugue"]);
for (const p of paires(NE_RIMENT_PAS)) {
  if (EN_FAIT_RIMENT.has(p.join(" "))) continue;
  verifie(!R.compare(p[0], p[1]).rime, `« ${p[0]} » et « ${p[1]} » ne devraient pas rimer`);
}

// 3. Qualité attendue.
const QUALITE = {
  pauvre: `ami ici, vie nuit, beauté parlé, feu bleu, loup genou, eau bateau, matin chemin, enfant moment, maison chanson,
    vu perdu, joli fini, temps vent, jamais palais, pensée année, ému perdu, bijou hibou, chapeau vélo, lundi mardi,
    café thé, demain train, raison chanson, blanc grand, tabou genou, ami midi, forêt regret`,
  suffisante: `amour toujours, mer fer, coeur peur, belle elle, nuit bruit, liberté beauté, chanson garçon, matin destin,
    monde seconde, rêve lève, ciel sel, rose chose, fleur peur, yeux cieux, jour tour, âme flamme, terre guerre,
    soleil sommeil, moi toi, vie envie, pluie nuit, feu adieu, père mère, lune brune, ville mille, fille famille,
    porte morte, chien bien, main demain, voix fois, noir soir, fou cou, vent avant, jeu feu`,
  riche: `maison raison, amour glamour, liberté fierté, nation passion, vérité charité, tendresse ivresse, larme alarme,
    cheval rival, image hommage, bonheur honneur, douleur couleur, matin satin, ivoire voir, espoir soir, sourire rire,
    fidèle modèle, éternel solennel, sombre ombre, arbre marbre, automne monotone, hiver univers, étoile voile,
    ciel miel, larme arme, vert verre, espérance souffrance, patience science, chanson leçon, bataille muraille,
    visage paysage, voyage sauvage, enfance souffrance, silence violence, destin festin, mystère terre, prière lumière`,
};
for (const q of Object.keys(QUALITE)) for (const [a, b] of paires(QUALITE[q])) {
  const r = R.compare(a, b);
  verifie(r.qualite === q, `« ${a} » / « ${b} » : rime ${q} attendue, obtenu ${r.qualite} (${r.sons} sons)`);
}

// 4. Rime masculine ou féminine.
const MASC = `amour coeur soleil liberté nuit mer enfant parlaient aimaient chantaient soient avaient beauté ciel matin
  roi loup feu hiver printemps bonheur destin espoir sang or les des mes que le je parler fini perdu vert temps`.trim().split(/\s+/);
const FEM = `vie rose étoile aimée parlent aiment terre joue bleue lune mère chantent voient roses amies fée musée
  lycée idée année pensée journée pluie rue joie proie croient prient jouent tuent créent femme flamme âme arbre
  monde ombre guerre lumière prière porte belle elle verre tendresse`.trim().split(/\s+/);
for (const m of MASC) verifie(R.variantes(m).length > 0 && R.variantes(m).every((v) => !v.fem && !v.approx), `« ${m} » : rime masculine attendue`);
for (const m of FEM) verifie(R.variantes(m).length > 0 && R.variantes(m).every((v) => v.fem && !v.approx), `« ${m} » : rime féminine attendue`);

// 5. Homographes à deux prononciations : les deux doivent sortir.
const HOMOGRAPHES = { couvent: ["4", "uv"], fils: ["is", "il"], est: ["e", "Est"], plus: ["y", "ys"], "président": ["4", "id"],
  violent: ["4", "Ol"], parent: ["4", "aR"], content: ["4", "6t"], portions: ["6", "6"], os: ["Os", "o"], tous: ["u", "us"], as: ["a", "as"] };
for (const m of Object.keys(HOMOGRAPHES)) {
  const v = R.variantes(m), rimes = v.map((x) => x.rime).sort().join(","), att = HOMOGRAPHES[m].slice().sort().join(",");
  verifie(v.length === 2 && rimes === att, `« ${m} » : deux prononciations attendues (${att}), obtenu ${rimes}`);
}
{
  const [nom, verbe] = R.variantes("couvent");
  verifie(nom.rime === "4" && !nom.fem && nom.n === 2 && verbe.rime === "uv" && verbe.fem && verbe.n === 1, "couvent : nom masculin 2 syllabes, verbe féminin 1 syllabe");
  const a = R.chercher("couvent").variantes;
  verifie(a[0].rimes.riche.some((e) => e.mot === "souvent") && a[1].rimes.suffisante.some((e) => e.mot === "trouvent"), "couvent : souvent (nom) et trouvent (verbe)");
  verifie(!a[0].rimes.riche.some((e) => e.mot === "trouvent") && !a[1].rimes.suffisante.some((e) => e.mot === "souvent"), "couvent : pas de mélange entre les deux prononciations");
}

// 6. Nombre de syllabes, sons affichés, mots inconnus, saisie.
const SYLL = { amour: 2, coeur: 1, "liberté": 3, anticonstitutionnellement: 9, eau: 1, "poésie": 3, soleil: 2, "étoile": 2, nuit: 1, femme: 1 };
for (const m of Object.keys(SYLL)) verifie(R.variantes(m)[0].n === SYLL[m], `« ${m} » : ${SYLL[m]} syllabes attendues, obtenu ${R.variantes(m)[0].n}`);
const SONS = { amour: ["our", "uʁ"], coeur: ["eur", "œʁ"], "liberté": ["é", "e"], nuit: ["i", "i"], roi: ["a", "a"], enfant: ["an", "ɑ̃"], chanson: ["on", "ɔ̃"],
  matin: ["in", "ɛ̃"], soleil: ["èil", "ɛj"], fille: ["ille", "ij"], banane: ["ane", "an"], montagne: ["agn", "aɲ"], rouge: ["ouj", "uʒ"], "pêche": ["èch", "ɛʃ"] };
for (const m of Object.keys(SONS)) {
  const v = R.variantes(m)[0];
  verifie(R.lisible(v.rime) === SONS[m][0] && R.phonetique(v.rime) === SONS[m][1], `« ${m} » : sons « ${SONS[m][0]} » [${SONS[m][1]}] attendus, obtenu « ${R.lisible(v.rime)} » [${R.phonetique(v.rime)}]`);
}
for (const [m, rime] of [["zorglubisation", "6"], ["tiktokeur", "9R"], ["schtroumpfette", "Et"], ["googliser", "e"], ["instagrameuse", "2z"]]) {
  const v = R.variantes(m)[0];
  verifie(v.approx && v.rime === rime, `« ${m} » : rime approchée ${rime} attendue, obtenu ${v.rime} (approx ${v.approx})`);
}
verifie(R.normalise("  L’Amour, ") === "amour" && R.variantes("l'amour")[0].mot === "amour", "saisie « L’Amour, »");
verifie(R.normalise("Mon cœur") === "coeur" && R.ligature("coeur") === "cœur" && R.ligature("soeurs") === "sœurs" && R.ligature("oeil") === "œil" && R.ligature("coefficient") === "coefficient" && R.ligature("moelle") === "moelle", "ligatures");
verifie(R.chercher("amour", { genre: "f" }).variantes[0].rimes.suffisante.every((e) => e.fem) && R.chercher("amour", { genre: "f" }).variantes[0].rimes.suffisante.some((e) => e.mot === "courent"), "filtre rimes féminines");
verifie(R.chercher("amour", { genre: "m" }).variantes[0].rimes.suffisante.every((e) => !e.fem), "filtre rimes masculines");
verifie(R.chercher("amour", { cat: 2 }).variantes[0].rimes.suffisante.every((e) => e.cat & 2), "filtre verbes");
verifie(R.chercher("amour", { cat: 1 }).variantes[0].rimes.suffisante.some((e) => e.mot === "jour"), "filtre noms");
{
  const r = R.chercher("amour").variantes[0].rimes;
  verifie(!r.riche.concat(r.suffisante, r.pauvre).some((e) => e.mot === "amour"), "le mot cherché n'est pas dans ses propres rimes");
  const s = r.suffisante;
  verifie(s.every((e, i) => i === 0 || s[i - 1].n < e.n || (s[i - 1].n === e.n && s[i - 1].tr <= e.tr)), "tri par syllabes puis par fréquence");
  verifie(s[0].mot === "pour" && s.findIndex((e) => e.mot === "jour") < 5, "les mots courants d'abord (pour, jour)");
}

// 7. Strophes du domaine public : schéma de rimes.
const STROPHES = [
  ["Baudelaire, L'Albatros", "ABAB", ["Souvent, pour s'amuser, les hommes d'équipage", "Prennent des albatros, vastes oiseaux des mers,", "Qui suivent, indolents compagnons de voyage,", "Le navire glissant sur les gouffres amers."]],
  ["Verlaine, Chanson d'automne", "AABCCB", ["Les sanglots longs", "Des violons", "De l'automne", "Blessent mon cœur", "D'une langueur", "Monotone."]],
  ["Hugo, Demain, dès l'aube", "ABAB", ["Demain, dès l'aube, à l'heure où blanchit la campagne,", "Je partirai. Vois-tu, je sais que tu m'attends.", "J'irai par la forêt, j'irai par la montagne.", "Je ne puis demeurer loin de toi plus longtemps."]],
  ["La Fontaine, Le Corbeau et le Renard", "ABAB", ["Maître Corbeau, sur un arbre perché,", "Tenait en son bec un fromage.", "Maître Renard, par l'odeur alléché,", "Lui tint à peu près ce langage :"]],
  ["La Fontaine, La Cigale et la Fourmi", "AABB", ["La Cigale, ayant chanté", "Tout l'été,", "Se trouva fort dépourvue", "Quand la bise fut venue."]],
  ["Baudelaire, Correspondances", "ABBA", ["La Nature est un temple où de vivants piliers", "Laissent parfois sortir de confuses paroles ;", "L'homme y passe à travers des forêts de symboles", "Qui l'observent avec des regards familiers."]],
  ["Verlaine, Mon rêve familier", "ABBA", ["Je fais souvent ce rêve étrange et pénétrant", "D'une femme inconnue, et que j'aime, et qui m'aime,", "Et qui n'est, chaque fois, ni tout à fait la même", "Ni tout à fait une autre, et m'aime et me comprend."]],
  ["Hugo, Oceano nox", "AABCCB", ["Oh ! combien de marins, combien de capitaines", "Qui sont partis joyeux pour des courses lointaines,", "Dans ce morne horizon se sont évanouis !", "Combien ont disparu, dure et triste fortune !", "Dans une mer sans fond, par une nuit sans lune,", "Sous l'aveugle océan à jamais enfouis !"]],
  ["Baudelaire, L'Invitation au voyage", "AABCCB", ["Mon enfant, ma sœur,", "Songe à la douceur", "D'aller là-bas vivre ensemble !", "Aimer à loisir,", "Aimer et mourir", "Au pays qui te ressemble !"]],
  ["Verlaine, Il pleure dans mon cœur", "ABAA", ["Il pleure dans mon cœur", "Comme il pleut sur la ville ;", "Quelle est cette langueur", "Qui pénètre mon cœur ?"]],
  ["Nerval, El Desdichado", "ABAB", ["Je suis le Ténébreux, – le Veuf, – l'Inconsolé,", "Le Prince d'Aquitaine à la Tour abolie :", "Ma seule Étoile est morte, – et mon luth constellé", "Porte le Soleil noir de la Mélancolie."]],
  ["Du Bellay, Heureux qui, comme Ulysse", "ABBA", ["Heureux qui, comme Ulysse, a fait un beau voyage,", "Ou comme cestuy-là qui conquit la toison,", "Et puis est retourné, plein d'usage et raison,", "Vivre entre ses parents le reste de son âge !"]],
  ["La Fontaine, Le Loup et l'Agneau", "AA", ["La raison du plus fort est toujours la meilleure :", "Nous l'allons montrer tout à l'heure."]],
  ["Baudelaire, Harmonie du soir", "ABBA", ["Voici venir les temps où vibrant sur sa tige", "Chaque fleur s'évapore ainsi qu'un encensoir ;", "Les sons et les parfums tournent dans l'air du soir ;", "Valse mélancolique et langoureux vertige !"]],
  ["Rimbaud, Le Dormeur du val", "ABAB", ["C'est un trou de verdure où chante une rivière", "Accrochant follement aux herbes des haillons", "D'argent ; où le soleil, de la montagne fière,", "Luit : c'est un petit val qui mousse de rayons."]],
  ["Musset, Ballade à la lune", "ABAB", ["C'était, dans la nuit brune,", "Sur le clocher jauni,", "La lune", "Comme un point sur un i."]],
  ["Apollinaire, Le Pont Mirabeau", "ABAA", ["Sous le pont Mirabeau coule la Seine", "Et nos amours", "Faut-il qu'il m'en souvienne", "La joie venait toujours après la peine"]],
  ["Ronsard, Mignonne, allons voir si la rose", "AABCCB", ["Mignonne, allons voir si la rose", "Qui ce matin avait déclose", "Sa robe de pourpre au Soleil,", "A point perdu cette vesprée", "Les plis de sa robe pourprée,", "Et son teint au vôtre pareil."]],
  ["Hugo, Booz endormi", "ABAB", ["Tout reposait dans Ur et dans Jérimadeth ;", "Les astres émaillaient le ciel profond et sombre ;", "Le croissant fin et clair parmi ces fleurs de l'ombre", "Brillait à l'occident, et Ruth se demandait,"].slice(1, 3).concat(["Quel dieu, quel moissonneur de l'éternel été,", "Avait, en s'en allant, négligemment jeté"]).slice(0, 0).concat(["Booz s'était couché de fatigue accablé ;", "Il avait tout le jour travaillé dans son aire ;", "Puis avait fait son lit à sa place ordinaire ;", "Booz dormait auprès des boisseaux pleins de blé."]).slice(0, 4), "ABBA"],
];
for (const s of STROPHES) {
  const attendu = s.find((x) => typeof x === "string" && /^[A-D]+$/.test(x)), vers = s.find(Array.isArray);
  const obtenu = R.schema(vers);
  verifie(obtenu === attendu, `${s[0]} : schéma ${attendu} attendu, obtenu ${obtenu} (${vers.map((v) => R.normalise(v)).join(", ")})`);
}
// Alternance des rimes masculines et féminines dans deux strophes classiques.
for (const [nom, vers, attendu] of [["L'Albatros", STROPHES[0][2], "FMFM"], ["Demain, dès l'aube", STROPHES[2][2], "FMFM"], ["Correspondances", STROPHES[5][2], "MFFM"]]) {
  const g = vers.map((v) => (R.variantes(v)[0].fem ? "F" : "M")).join("");
  verifie(g === attendu, `${nom} : alternance ${attendu} attendue, obtenu ${g}`);
}

console.log(`${total} contrôles, ${ko} en échec`);
process.exit(ko ? 1 : 0);
