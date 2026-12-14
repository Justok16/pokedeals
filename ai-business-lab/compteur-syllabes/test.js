const S = require("./syllabes.js");
const oral = `maison 2, table 1, tables 1, chocolat 3, ordinateur 4, bonjour 2, famille 2, fille 1, feuille 1, soleil 2, travail 2, travailler 3, œil 1, oeil 1, yeux 1, oiseau 2, eau 1, beau 1, beauté 2, théâtre 2, créer 2, poète 2, poésie 3, océan 3, lion 1, nation 2, pied 1, hier 1, crier 2, oublier 3, client 2, nuit 1, fruit 1, bruit 1, pluie 1, jouer 1, trouer 2, voyage 2, payer 2, pays 2, paysage 3, crayon 2, bruyant 2, naïf 2, maïs 2, Noël 2, aïeul 2, parlent 1, parlaient 2, souvent 2, moment 2, aiment 1, vraiment 2, rapidement 4, gaiement 2, joue 1, vie 1, aimée 2, que 1, le 1, les 1, longue 1, guerre 1, guitare 2, mangeons 2, pigeon 2, qui 1, quatre 1, quatrième 3, ouvrier 3, février 3, grenouille 2, brouillard 2, juillet 2, accueil 2, fauteuil 2, cacao 3, chaos 2, zoo 1, alcool 2, août 1, yaourt 2, monsieur 2, science 1, patient 2, étudient 3, oublient 2, vient 1, serpent 2, président 3, anticonstitutionnellement 9, samedi 3, médecin 3, appeler 3, école 2, élève 2, université 5, bibliothèque 4, papillon 3, billet 2, fillette 2, vieille 1, vieux 1, dieu 1, mieux 1, feu 1, heureux 2, cœur 1, coeur 1, sœur 1, œuf 1, bœuf 1, œuvre 1, écureuil 3, orgueil 2, cueillir 2, fouet 1, oui 1, ouest 1, huit 1, lui 1, aiguille 2, tranquille 2, ville 1, mille 1, haïr 2, héroïne 3, poêle 1, moelle 1, asseoir 2, européen 4, réel 2, idée 2, musée 2, lycée 2, géant 2, réunion 3, cruel 2, duel 1, actuel 2, nuage 1, rythme 1, style 1, système 2, synonyme 3, eux 1, eu 1, a 1, à 1, y 1, où 1, et 1, est 1, un 1, hôpital 3, aéroport 4, cohérent 3, véhicule 3, ahuri 3, trahison 3, cahier 2, envahir 3, examen 3, femme 1, monstre 1, arbre 1, quelque 1, puisque 1, lorsque 1, presque 1, employé 3, royaume 2, joyeux 2, moyen 2, noyau 2, essuyer 3, mayonnaise 3, lyon 1, pyjama 3, bicyclette 3, restaurant 3, extraordinaire 5, ferment 2, dorment 1, forment 1, chantent 1, content 2, parent 2, différent 3, excellent 3, violent 2, argent 2, urgent 2, agent 2, accident 3, continent 3, fréquent 2, manquent 1, disent 1, absent 2, présent 2, ressent 2, expriment 2, comment 2, appartement 4, gouvernement 4, événement 4, doucement 3, lentement 3, seulement 3, jouent 1, tuent 1, créent 1, rient 1, prient 1, sourient 2, voient 1, croient 1, fuient 1, essaient 2, paient 1, vérifient 3, remercient 3, apprécient 3, viennent 1, tiennent 1, prennent 1, donnent 1, fier 1, million 2, milliard 2, meilleur 2, ailleurs 2, bouteille 2, abeille 2, taille 1, bataille 2, gentille 2, gentil 2, outil 2, avril 2, oignon 2, poignée 2, soin 1, loin 1, point 1, radio 2, piano 2, avion 2, camion 2, question 2, attention 3, télévision 4, région 2, religion 3, passion 2, Europe 2, heure 1, peur 1, jeu 1, bleu 1, queue 1, aigu 2, aiguë 2, deuil 1, cercueil 2, ail 1, cruauté 3, priorité 4, propriétaire 4, sanglier 3, plusieurs 2, peuplier 3, trois 1, croire 1, éblouir 3, clouer 2, prouesse 2, Jean 1, poney 2, tu 1, es 1, êtes 1, faites 1, pâtes 1, raclette 2, fromage 2, haïku 3, alexandrin 4, syllabe 2, syllabes 2, voyelle 2, consonne 2, poème 2, rime 1, vers 1, strophe 1, mot 1, phrase 1, anagramme 3, élision 3, diérèse 2, hiatus 2, liaison 2, enfant 2, enfants 2, école 2, maîtresse 2, cahiers 2, écrire 2, lecture 2, lire 1, chanson 2, musique 2, rap 1, couplet 2, refrain 2`;
let ko = 0, tot = 0;
for (const item of oral.split(",")) {
  const p = item.trim().split(" "); const exp = +p.pop(); const w = p.join(" ");
  const got = S.compteLigne(w, "oral").total; tot++;
  if (got !== exp) { ko++; console.log("ORAL  KO", w, "attendu", exp, "obtenu", got); }
}
const vers = [
 ["Je suis le Ténébreux, – le Veuf, – l'Inconsolé", 12, 0],
 ["Demain, dès l'aube, à l'heure où blanchit la campagne", 12, 0],
 ["Je partirai. Vois-tu, je sais que tu m'attends.", 12, 0],
 ["Sous le pont Mirabeau coule la Seine", 10, 0],
 ["Heureux qui, comme Ulysse, a fait un beau voyage", 12, 0],
 ["Pour qui sont ces serpents qui sifflent sur vos têtes", 12, 0],
 ["Mon enfant, ma sœur, songe à la douceur", 10, 0],
 ["La nature est un temple où de vivants piliers", 12, 0],
 ["Ô rage ! ô désespoir ! ô vieillesse ennemie !", 12, 0],
 ["Mignonne, allons voir si la rose", 8, 0],
 ["Qui ce matin avait déclose", 8, 0],
 ["Il pleure dans mon cœur", 6, 0],
 ["Comme il pleut sur la ville", 6, 0],
 ["Le ciel est, par-dessus le toit, si bleu, si calme", 12, 0],
 ["Mon âme a son secret, ma vie a son mystère", 12, 0],
 ["Et rose elle a vécu ce que vivent les roses", 12, 0],
 ["Ainsi, toujours poussés vers de nouveaux rivages", 12, 0],
 ["Ô temps ! suspends ton vol, et vous, heures propices", 12, 0],
 ["J'irai par la forêt, j'irai par la montagne", 12, 0],
 ["Je ne puis demeurer loin de toi plus longtemps", 12, 0],
 ["La Nature t'attend dans un silence austère", 12, 0],
 ["Souvent, pour s'amuser, les hommes d'équipage", 12, 0],
 ["Prennent des albatros, vastes oiseaux des mers", 12, 0],
 ["Le navire glissant sur les gouffres amers", 12, 0],
 ["Va, je ne te hais point", 6, 0],
 ["Les sanglots longs des violons de l'automne", 11, 1],
 ["Il n'y a pas d'amour heureux", 8, 0],
 ["Voici des fruits, des fleurs, des feuilles et des branches", 12, 0],
 ["Vous êtes mon lion superbe et généreux", 12, 1],
 ["Va, cours, vole, et nous venge", 6, 0],
];
for (const [v, exp, di] of vers) {
  const got = S.compteLigne(v, "poesie", { dierese: !!di }); tot++;
  if (got.total !== exp) { ko++; console.log("VERS  KO", v, "attendu", exp, "obtenu", got.total, got.mots.map(m => m.mot + ":" + m.n).join(" ")); }
}
const nb = [[0,"zéro"],[21,"vingt et un"],[71,"soixante et onze"],[80,"quatre-vingts"],[81,"quatre-vingt-un"],[91,"quatre-vingt-onze"],[100,"cent"],[200,"deux cents"],[201,"deux cent un"],[1000,"mille"],[1999,"mille neuf cent quatre-vingt-dix-neuf"],[2026,"deux mille vingt-six"]];
for (const [n, e] of nb) { tot++; if (S.enLettres(n) !== e) { ko++; console.log("NB KO", n, S.enLettres(n)); } }
const ecrit = [["table",2],["samedi",3],["école",3],["une petite fille",7],["les tables",3]];
for (const [w,e] of ecrit) { tot++; const g = S.compteLigne(w,"ecrit").total; if (g!==e){ko++;console.log("ECRIT KO",w,e,g);} }
console.log(`${tot - ko}/${tot} réussis`);
