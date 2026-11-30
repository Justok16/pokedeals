// Contenu de NOVA CORPORATE. Entreprise FICTIVE : tout ce qui suit est un contenu de démonstration.
// Aucun témoignage, aucun logo client, aucun chiffre présenté comme réel.

export const site = {
  nom: "NOVA CORPORATE",
  baseline: "Conseil, innovation et solutions professionnelles",
  mention: "Entreprise fictive. Site de démonstration.",
} as const;

export const navigation = [
  { href: "/services", label: "Services" },
  { href: "/expertises", label: "Expertises" },
  { href: "/realisations", label: "Réalisations" },
  { href: "/a-propos", label: "À propos" },
] as const;

export const services = [
  {
    slug: "strategie",
    pourQui: "Les comités de direction qui ont trop de projets ouverts et pas assez de résultats visibles.",
    titre: "Stratégie et transformation",
    resume:
      "Clarifier la direction, choisir peu de priorités et les tenir. Nous aidons les comités de direction à décider, puis à faire.",
    points: ["Diagnostic en quatre semaines", "Feuille de route chiffrée", "Pilotage des premiers mois"],
  },
  {
    slug: "innovation",
    pourQui: "Les entreprises qui veulent lancer une offre sans engager un budget lourd avant d’avoir une preuve.",
    titre: "Innovation et nouveaux produits",
    resume:
      "Du besoin d’un client à un produit testé. Des prototypes rapides, mesurés sur le terrain avant tout investissement lourd.",
    points: ["Études de terrain", "Prototypes en six semaines", "Mesure avant décision"],
  },
  {
    slug: "organisation",
    pourQui: "Les organisations qui ont grandi vite et où plus personne ne sait vraiment qui décide.",
    titre: "Organisation et performance",
    resume:
      "Des équipes qui savent qui décide quoi. Nous simplifions les circuits, les réunions et les indicateurs qui ne servent plus.",
    points: ["Rôles et responsabilités", "Rituels de pilotage", "Indicateurs utiles"],
  },
  {
    slug: "solutions",
    pourQui: "Les équipes qui subissent leurs outils, ou qui doivent en choisir un sans dépendre d’un vendeur.",
    titre: "Solutions numériques",
    resume:
      "Les bons outils, bien installés, vraiment utilisés. Nous choisissons, intégrons et formons, sans dépendance à un éditeur.",
    points: ["Choix d’outils indépendant", "Intégration et données", "Formation des équipes"],
  },
] as const;

export const expertises = [
  {
    titre: "Écouter avant de conseiller",
    texte:
      "Chaque mission commence sur le terrain, auprès de ceux qui font le travail. Nous ne recommandons rien que nous n’ayons vu.",
  },
  {
    titre: "Mesurer ce qui compte",
    texte:
      "Un objectif, un indicateur, une date. Nous préférons trois mesures suivies à trente tableaux que personne n’ouvre.",
  },
  {
    titre: "Transmettre pour durer",
    texte:
      "Une mission réussie se termine. Nous formons vos équipes pour qu’elles continuent sans nous.",
  },
] as const;

// Études de cas FICTIVES, écrites pour montrer la mise en page.
export const realisations = [
  {
    slug: "atelier-meridien",
    contexte: "Une gamme historique dont les ventes reculaient, et des ateliers peu consultés sur les choix de produit.",
    travail: "Des ateliers de conception avec les équipes de fabrication, trois prototypes testés auprès de clients, puis un plan de lancement par étapes.",
    resultat: "Une gamme resserrée, lancée dans les délais prévus, et une méthode de conception que les ateliers ont gardée.",
    client: "Atelier Méridien",
    secteur: "Industrie",
    titre: "Relancer une gamme en neuf mois",
    resume: "Une gamme historique repensée avec les ateliers, du premier croquis à la mise sur le marché.",
    teinte: "bronze",
  },
  {
    slug: "maison-solstice",
    contexte: "Un séjour géré par plusieurs équipes, chacune avec son outil : le client devait répéter ses demandes à chaque étape.",
    travail: "Le parcours complet observé sur place, un dossier client unique, et des règles d’accueil communes écrites avec les équipes.",
    resultat: "Un seul dossier de la réservation au départ, et des équipes qui se transmettent l’information sans la redemander.",
    client: "Maison Solstice",
    secteur: "Hôtellerie",
    titre: "Un parcours client sans couture",
    resume: "De la réservation au départ : un seul dossier, une seule équipe, un seul ton.",
    teinte: "nuit",
  },
  {
    slug: "groupe-altair",
    contexte: "Douze agences avec douze façons de suivre leur activité, et un comité mensuel trop long pour décider.",
    travail: "Un tableau de suivi commun limité à quelques indicateurs, un comité raccourci et un ordre du jour centré sur les décisions.",
    resultat: "Des décisions prises en séance, des indicateurs comparables d’une agence à l’autre, et un suivi tenu par les directeurs eux-mêmes.",
    client: "Groupe Altaïr",
    secteur: "Immobilier",
    titre: "Décider plus vite, à douze agences",
    resume: "Un comité allégé et des indicateurs communs pour douze agences qui travaillaient chacune à leur façon.",
    teinte: "pierre",
  },
] as const;

export const valeurs = [
  { titre: "Franchise", texte: "Dire ce que nous voyons, même quand ce n’est pas ce qui était attendu." },
  { titre: "Mesure", texte: "Promettre peu, vérifier tout, publier les résultats tels qu’ils sont." },
  { titre: "Soin", texte: "Un document relu, une réunion préparée, un engagement tenu." },
  { titre: "Durée", texte: "Travailler pour que le résultat tienne après notre départ." },
] as const;

// Déroulé d'une mission (page Expertises).
export const etapes = [
  { titre: "Écoute", duree: "Deux à quatre semaines", texte: "Entretiens, visites, lecture des chiffres. Nous rencontrons ceux qui décident et ceux qui font, puis nous vous disons ce que nous avons vu." },
  { titre: "Proposition", duree: "Une à deux semaines", texte: "Peu de priorités, écrites simplement, chacune avec son coût, son responsable et la mesure qui dira si elle réussit." },
  { titre: "Mise en œuvre", duree: "Trois à six mois", texte: "Nous travaillons aux côtés de vos équipes. Un point court chaque semaine, une mesure chaque mois, des ajustements dès qu’il le faut." },
  { titre: "Transmission", duree: "Le dernier mois", texte: "Méthodes, outils et tableaux de suivi passent entre les mains de vos équipes. La mission se termine quand elles n’ont plus besoin de nous." },
] as const;

export const secteurs = ["Industrie et fabrication", "Hôtellerie et tourisme", "Immobilier", "Distribution spécialisée", "Services aux entreprises", "Économie sociale"] as const;

// Équipe FICTIVE : aucun de ces profils ne correspond à une personne réelle.
export const equipe = [
  { nom: "Hélène M.", role: "Associée, stratégie", texte: "Accompagne les comités de direction dans leurs choix de priorités." },
  { nom: "Karim B.", role: "Associé, innovation", texte: "Conduit les études de terrain et les prototypes de nouveaux produits." },
  { nom: "Louise T.", role: "Associée, organisation", texte: "Simplifie les circuits de décision et les rituels de pilotage." },
  { nom: "Antoine R.", role: "Associé, solutions numériques", texte: "Choisit et intègre les outils, puis forme les équipes qui s’en servent." },
] as const;
