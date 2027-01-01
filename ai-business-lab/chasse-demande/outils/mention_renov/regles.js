/* Mention France Rénov' : une seule règle de lecture, utilisée par la page
   /mention-france-renov/ (copiée par construire.py), par outils/controle_site.js et par les tests. Modifier ICI seulement.
   Entrée : le code HTML d'une page. Sortie : les travaux cités, et ce qui est trouvé de la mention.
   Textes : article L. 122-26 du code de la consommation ; arrêté du 7 juillet 2026 (JO du 31/07/2026, texte 29). */
(function (racine, fabrique) {
  if (typeof module === "object" && module.exports) module.exports = fabrique();
  else racine.MentionRenov = fabrique();
})(typeof self !== "undefined" ? self : this, function () {
  const PHRASE = "avant de vous engager, le service public vous informe gratuitement pour preparer et securiser votre projet";
  // le message de l'annexe I, accents et adresse compris (la bannière de l'annexe III écrit l'adresse sans www)
  const EXACT = /avant de vous engager, le service public vous informe gratuitement pour préparer et sécuriser votre projet ?: ?(?:https?:\/\/)?(?:www\.)?france-renov\.gouv\.fr/;
  const TRAVAUX = [
    ["rénovation énergétique", /renovations? (?:energetiques?|thermiques?|globales?|d'ampleur)/],
    ["isolation", /\bisolation\b|\bisol(?:er|ons|ez|ant|ants|ees?) .{0,40}(?:combles?|murs?|toitures?|maisons?|planchers?|facades?|logements?)|\bite\b/],
    ["pompe à chaleur", /pompes? a chaleur|\bpac\b/],
    ["panneaux solaires", /photovolta|panneaux? solaires?|solaire thermique|centrales? solaires?|(?:energie|kits?|installations?|installateurs?) solaires?/],
    ["chauffe-eau solaire ou thermodynamique", /(?:chauffe[- ]eau|ballons?) (?:solaires?|thermodynamiques?)/],
    ["chauffage au bois ou aux granulés", /(?:chaudieres?|poeles?|inserts?) (?:[a-z-]{3,20} )?(?:a |au |aux )?(?:bois|granules?|pellets?|buches?|biomasse)/],
    ["ventilation double flux", /double[- ]flux/],
    ["géothermie", /geothermi/],
    ["audit énergétique", /audits? energetiques?/],
    ["aides à la rénovation", /accompagnateurs? renov|maprimerenov|ma prime renov|certificats? d'economies? d'energie|eco[- ]ptz|eco[- ]pret a taux zero/],
  ];
  // concernés seulement s'ils sont proposés comme des travaux qui économisent l'énergie (réponse de la DGCCRF sur les fenêtres)
  const DOUTE = [
    ["fenêtres", /\bfenetres?\b|(?:double|triple) vitrage/],
    ["performance énergétique", /performances? energetiques?|economies? d'energie|economiser l'energie/],
    ["ventilation", /\bvmc\b/],
    ["climatisation réversible", /climatisations? reversibles?|climatiseurs? reversibles?/],
    ["chaudière à condensation", /chaudieres? (?:gaz )?a condensation/],
  ];
  // isolation sans rapport avec l'énergie (bruit, électricité), fenêtre du navigateur : retirées du texte avant la lecture
  const AUTRE_SENS = /isolation (?:phonique|acoustique|electrique|sonore)(?! (?:et|ou|&) (?:thermique|energetique))|(?:ouvr|ferm|aer)[a-z]* (?:si possible |bien |vite |grand |en grand |aussitot )?(?:les |vos |des |une |la |toutes les )(?:portes et |portes et les )?fenetres?\b|(?:nouvelles?|autres?|dans une|cette) fenetres?\b(?! (?:en |pvc|bois|alu|double))|(?:defauts?|resistances?|mesures?|controles?|testeurs?|pertes?) d'isolation/g;
  const ENTITES = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ", rsquo: "'", lsquo: "'", eacute: "é", egrave: "è", ecirc: "ê", euml: "ë",
    agrave: "à", acirc: "â", ccedil: "ç", ocirc: "ô", icirc: "î", iuml: "ï", ucirc: "û", ugrave: "ù", oelig: "oe", Eacute: "É", Egrave: "È", Agrave: "À", Ccedil: "Ç" };
  function entites(t) {
    return t.replace(/&(?:#(\d{1,6})|#x([0-9a-f]{1,6})|([a-z]{2,8}));/gi, (tout, d, h, n) => {
      if (n) return ENTITES[n] !== undefined ? ENTITES[n] : tout;
      const c = parseInt(d || h, d ? 10 : 16);
      return c > 0 && c < 0x110000 ? String.fromCodePoint(c) : " ";
    });
  }
  const propre = (t) => entites(t).replace(/\u00ad|&shy;/g, "").replace(/[\u2018\u2019\u02bc\u00b4`]/g, "'").replace(/\u0153/g, "oe").normalize("NFC").toLowerCase()
    .replace(/[\u200b\u2060\ufeff]/g, "").replace(/\s+/g, " ").replace(/ ?, ?/g, ", ").trim();
  const sans = (t) => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const simple = (t) => sans(propre(t));
  // Retire commentaires et blocs non affichés en un seul passage (une page mal formée ne doit pas bloquer le téléphone).
  function enlever(t, noms) {
    const ouvre = new RegExp("<!--|<(" + noms + ")\\b", "gi"), bas = t.toLowerCase(); let sortie = "", i = 0, m;
    while ((ouvre.lastIndex = i, m = ouvre.exec(t))) {
      sortie += t.slice(i, m.index) + " "; const fin = m[1] ? "</" + m[1].toLowerCase() : "-->", j = bas.indexOf(fin, m.index + 4);
      if (j < 0) return sortie; // jamais refermé : le navigateur n'affiche pas la suite
      const k = m[1] ? bas.indexOf(">", j) : j + 2; if (k < 0) return sortie; i = k + 1;
    }
    return sortie + t.slice(i);
  }
  // Le même texte lu deux fois : une balise « en ligne » (span, a, b…) compte pour un espace, puis pour rien (mot coupé par une balise).
  function textes(html) {
    const t = enlever(html, "script|style|noscript|template");
    return [t.replace(/<[^<>]*>/g, " "), t.replace(/<\/?(?:span|a|b|i|em|u|s|strong|small|font|mark|sup|sub|tspan)\b[^<>]*>/gi, "").replace(/<[^<>]*>/g, " ")];
  }
  function attributs(html, nom) {
    return [...html.matchAll(new RegExp("\\s" + nom + "\\s*=\\s*(?:\"([^\"]*)\"|'([^']*)'|([^\\s\"'>]+))", "gi"))].map((m) => entites(m[1] ?? m[2] ?? m[3] ?? ""));
  }
  const clair = (t) => { try { return decodeURIComponent(t); } catch { return t; } };
  // ce que le code dit du message : « exact », « proche » (accents, adresse ou ponctuation à comparer), ou rien
  function message(html) {
    const lus = [...textes(html), ...["alt", "title", "aria-label"].flatMap((n) => attributs(html, n))].map(propre);
    return lus.some((t) => EXACT.test(t)) ? "exact" : lus.some((t) => sans(t).includes(PHRASE)) ? "proche" : "";
  }
  const OFFICIEL = /^(?:https?:)?\/\/(?:www\.)?france-renov\.gouv\.fr\/servicepublic\/?(?:[?#]|$)/i;
  function lire(html) {
    const code = enlever(html, "script|style|template");
    const lus = textes(html).map(simple), utile = lus.join(" . ").replace(AUTRE_SENS, " ");
    const chercher = (l) => l.filter(([, r]) => r.test(utile)).map(([n]) => n);
    const tous = attributs(code, "href").map((h) => h.trim());
    const liens = tous.filter((h) => /^(?:https?:)?\/\/(?:www\.)?france-renov\.gouv\.fr(?:[/?#]|$)/i.test(h));
    const indirectOk = (h) => /[?&=/](?:https?:\/\/)?(?:www\.)?france-renov\.gouv\.fr\/servicepublic/i.test(clair(h)) && !/^(?:https?:)?\/\/[^/?#]*france-renov\.gouv\.fr/i.test(h);
    const indirect = tous.some(indirectOk);
    // la bannière entière doit être cliquable : le message est cherché dans le lien officiel, puis ailleurs dans la page
    const dedans = code.split(/<(?=a\s)/i).slice(1).map((a) => "<" + a.split(/<\/a\s*>/i)[0]).filter((a) => attributs(a, "href").some((h) => OFFICIEL.test(h.trim()) || indirectOk(h.trim()))).map(message);
    const images = [...["src", "data-src", "data-lazy-src", "srcset", "data-srcset"].flatMap((n) => attributs(code, n)), ...[...html.matchAll(/url\(([^()]{1,500})\)/gi)].map((m) => m[1])].map((x) => simple(clair(x)));
    return {
      caracteres: lus[0].length, travaux: chercher(TRAVAUX), doute: chercher(DOUTE), liens: [...new Set(liens)], lien: liens.length > 0, officiel: liens.some((h) => OFFICIEL.test(h)), indirect,
      message: message(code), dansLien: dedans.includes("exact") ? "exact" : dedans.includes("proche") ? "proche" : "",
      image: images.some((x) => /france[-_. ]*(?:20)?renov/.test(x)), modele: /ADRESSE-BANNIERE/.test(code),
      vide: /<(?:div|main)\b[^<>]{0,300}?\bid\s*=\s*["']?(?:root|app|__next|__nuxt|___gatsby)["']?[^<>]*>\s*<\/(?:div|main)>/i.test(html),
    };
  }
  /* Le verdict affiché : prudent, jamais « vous êtes en règle ». Le dessin de la bannière ne se lit pas dans le code. */
  function verdict(r) {
    const trace = r.lien || r.indirect || r.message || r.image;
    if (!trace && ((r.vide && r.caracteres < (r.travaux.length ? 1000 : 2500)) || (!r.travaux.length && r.caracteres < 300))) return "illisible";
    if (r.modele) return "partielle";
    if (r.officiel && r.dansLien === "exact") return "presente";
    if (r.officiel || r.indirect) return "averifier";
    if (!r.travaux.length) return r.doute.length ? "doute" : "hors";
    return trace ? "partielle" : "absente";
  }
  return { lire, verdict, simple, TRAVAUX: TRAVAUX.map(([n]) => n) };
});
