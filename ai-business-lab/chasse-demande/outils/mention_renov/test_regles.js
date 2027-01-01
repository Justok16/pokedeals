// Tests de la règle de lecture : node outils/mention_renov/test_regles.js
const fs = require("fs"), path = require("path"), assert = require("assert");
const R = require("./regles.js"), ici = path.join(__dirname, "..", "..");
const plein = "<p>" + "Entreprise de chauffage installée depuis vingt ans, devis rapide. ".repeat(8) + "</p>";
const v = (h) => R.verdict(R.lire(plein + h));
const LIEN = '<a href="https://france-renov.gouv.fr/servicepublic">', PH = "Avant de vous engager, le service public vous informe gratuitement pour préparer et sécuriser votre projet : <b>france-renov.gouv.fr</b>";
const NU = PH.replace(/<\/?b>/g, ""), IMG = '<img src="/b.png" alt="' + NU + '">';
const cas = [
  // travaux reconnus ou non
  ["travaux sans mention", "<h1>Pompe à chaleur</h1>", "absente"],
  ["accents en entités", "<h1>Pompe &agrave; chaleur</h1>", "absente"],
  ["mot coupé par une balise", "<h1>Iso<span>lation</span> des combles</h1>", "absente"],
  ["deux mots dans deux balises collées", "<nav><span>Isolation</span><span>Solaire</span></nav>", "absente"],
  ["isoler vos combles", "<p>Nous venons isoler vos combles</p>", "absente"], ["ITE", "<h2>ITE et ravalement</h2>", "absente"],
  ["PAC air/eau", "<h2>PAC air/eau</h2>", "absente"], ["centrale solaire", "<h2>Votre centrale solaire</h2>", "absente"], ["audit", "<h2>Audit énergétique</h2>", "absente"],
  ["aucun de ces travaux", "<h1>Peinture</h1>", "hors"],
  ["isolation phonique seule", "<p>Isolation phonique de studios</p>", "hors"],
  ["isolation électrique", "<p>Recherche d’un défaut d’isolation, isolation électrique des câbles</p>", "hors"],
  ["isolation des combles et phonique", "<p>Isolation phonique et isolation des combles</p>", "absente"],
  ["isolation phonique et thermique", "<p>Isolation phonique et thermique des murs</p>", "absente"], ["PAC seule", "<p>Pose et entretien de PAC</p>", "absente"],
  ["rénovation globale", "<p>Rénovation globale de maisons</p>", "absente"], ["rénovation d'ampleur", "<p>Rénovation d’ampleur</p>", "absente"], ["installateur solaire", "<p>Installateur solaire</p>", "absente"],
  ["chaudière automatique", "<p>Chaudière automatique à granulés</p>", "absente"], ["accompagnateur", "<p>Mon Accompagnateur Rénov’</p>", "absente"],
  ["lien qui ouvre une nouvelle fenêtre", '<h1>Peinture</h1><a href="/x">Nos avis (nouvelle fenêtre)</a>', "hors"], ["conseil gaz", "<h1>Plombier</h1><p>Odeur de gaz : ouvrez si possible les fenêtres, sortez. Ouvrez les portes et les fenêtres.</p>", "hors"], ["ouvrir puis poser", "<p>Fermez les fenêtres. Pose de fenêtres PVC.</p>", "doute"], ["nouvelles fenêtres en bois", "<p>Vos nouvelles fenêtres en bois</p>", "doute"],
  ["fenêtres", "<h2>Fenêtres en bois</h2>", "doute"], ["double vitrage", "<h2>Double vitrage</h2>", "doute"], ["VMC", "<p>Pose de VMC</p>", "doute"], ["économies d'énergie", "<p>Des économies d’énergie</p>", "doute"],
  ["peintre avec un logo France Rénov'", '<h1>Peinture</h1><img src="logo-france-renov.png">', "hors"],
  // mention complète
  ["message dans le lien", "<p>Isolation</p>" + LIEN + PH + "</a>", "presente"],
  ["adresse avec www", "<p>Isolation</p>" + LIEN + NU.replace("france", "www.france") + "</a>", "presente"],
  ["message coupé en lignes", "<p>Isolation</p>" + LIEN + "Avant de vous engager,<br>le service public vous informe<br>gratuitement pour préparer<br>et sécuriser votre projet&nbsp;:<br><strong>france-renov.gouv.fr</strong></a>", "presente"],
  ["message avec césures et mot coupé", "<p>Isolation</p>" + LIEN + NU.replace("gratuitement", "gratui&shy;tement").replace("engager", "eng<span>ager</span>") + "</a>", "presente"],
  ["image avec texte de remplacement", "<p>Isolation</p>" + LIEN + IMG + "</a>", "presente"],
  ["image en SVG avec titre", "<p>Isolation</p>" + LIEN + "<svg><title>" + NU + "</title></svg></a>", "presente"],
  // à vérifier à l'œil : jamais « présente »
  ["bon lien, image sans texte", "<p>Isolation</p>" + LIEN + '<img src="/img/bandeau_France-Renov.png"></a>', "averifier"],
  ["bon lien, image au nom inconnu", "<p>Isolation</p>" + LIEN + '<img src="/img/b2.png"></a>', "averifier"],
  ["bon lien, image de fond", '<style>.b{background:url("/img/France-R%C3%A9nov.png")}</style><p>Isolation</p><a class="b" href="https://france-renov.gouv.fr/servicepublic"></a>', "averifier"],
  ["message hors du lien", "<p>Isolation</p><p>" + PH + "</p>" + LIEN + "ici</a>", "averifier"],
  ["message sans accents", "<p>Isolation</p>" + LIEN + NU.replace(/é/g, "e") + "</a>", "averifier"],
  ["message détourné", "<p>Isolation</p>" + LIEN + NU.replace(/ : .*/, " avec Dupont") + "</a>", "averifier"],
  ["message sans adresse", "<p>Isolation</p>" + LIEN + NU.replace(/ : .*/, "") + "</a>", "averifier"],
  ["redirection", '<p>Isolation</p><a href="/out?url=https%3A%2F%2Ffrance-renov.gouv.fr%2Fservicepublic">' + NU + "</a>", "averifier"],
  // incomplète
  ["lien vers une autre page et logo", "<p>Isolation</p><a href='https://france-renov.gouv.fr/aides'><img src='logo-france-renov.png'></a>", "partielle"],
  ["lien seul vers les aides", "<p>MaPrimeRénov’</p><a href='https://www.france-renov.gouv.fr/aides'>les aides</a>", "partielle"],
  ["message sans lien", "<p>Isolation</p><p>" + PH + "</p>", "partielle"],
  ["code collé sans changer les adresses", "<p>Isolation</p>" + LIEN + '<img src="ADRESSE-BANNIERE-HORIZONTALE.png" alt="' + NU + '"></a>', "partielle"],
  // absente
  ["mention en commentaire", "<p>Isolation</p><!-- " + LIEN + PH + "</a> -->", "absente"],
  ["mention dans un script", "<p>Isolation</p><script>var a='" + LIEN + "'</script>", "absente"],
  ["faux domaine", "<p>Isolation</p><a href='https://france-renov.gouv.fr.exemple.com/servicepublic'>x</a>", "absente"],
  ["domaine qui finit pareil", "<p>Isolation</p><a href='https://faux-france-renov.gouv.fr/servicepublic'>x</a>", "absente"],
];
let ko = 0;
for (const [nom, h, attendu] of [["page vide", "<div id=app></div>"], ["page vide et cookies", '<div id="root"></div><div class="cookies">' + "Nous utilisons des cookies pour mesurer les visites de ce site. ".repeat(8) + "</div>"], ["page vide au titre parlant", "<title>Pompe à chaleur</title><div id=root></div>"]].map((x) => [...x, "illisible"]))
  { const r = R.verdict(R.lire(h)); if (r !== attendu) { ko++; console.log("KO", nom, r); } }
for (const [nom, h, attendu] of cas) { const r = v(h); if (r !== attendu) { ko++; console.log("KO", nom, r, "au lieu de", attendu); } }
assert.strictEqual(R.lire('<a href="/out?url=https%3A%2F%2Ffrance-renov.gouv.fr%2Fservicepublic">' + NU + "</a>").dansLien, "exact"); assert.strictEqual(R.lire(LIEN + "</a>").officiel, true); assert.strictEqual(R.lire('<a href="https://france-renov.gouv.fr/aides">x</a>').officiel, false);
// pages énormes ou mal formées : lecture en moins de 1,5 s chacune
for (const [n, h] of [["attributs sans fin", "<" + "a ".repeat(2e5) + "href='" + "x".repeat(1e5)], ["liens jamais fermés", "<a href=x>".repeat(6e4)], ["url( sans fin", "url(".repeat(1e5)], ["isoler en série", "isoler les ".repeat(6e4)], ["virgules", " ,".repeat(3e5)], ["div vides", "<div id=app ".repeat(4e4)]]) { const t0 = Date.now(); R.lire(h); const d = Date.now() - t0; if (d > 1500) { ko++; console.log("KO lecture trop lente :", n, d, "ms"); } }
for (const d of ["site-dig", "propositions/mention-france-renov-2027-01"]) { const f = path.join(ici, d, "mention-france-renov/regles.js"); if (fs.existsSync(f) && fs.readFileSync(f, "utf8") !== fs.readFileSync(path.join(__dirname, "regles.js"), "utf8")) { ko++; console.log("KO copie différente :", f); } }
console.log(ko ? ko + " erreur(s)" : cas.length + 3 + " cas OK"); process.exit(ko ? 1 : 0);
