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
    titre: "Stratégie et transformation",
    resume:
      "Clarifier la direction, choisir peu de priorités et les tenir. Nous aidons les comités de direction à décider, puis à faire.",
    points: ["Diagnostic en quatre semaines", "Feuille de route chiffrée", "Pilotage des premiers mois"],
  },
  {
    slug: "innovation",
    titre: "Innovation et nouveaux produits",
    resume:
      "Du besoin d’un client à un produit testé. Des prototypes rapides, mesurés sur le terrain avant tout investissement lourd.",
    points: ["Études de terrain", "Prototypes en six semaines", "Mesure avant décision"],
  },
  {
    slug: "organisation",
    titre: "Organisation et performance",
    resume:
      "Des équipes qui savent qui décide quoi. Nous simplifions les circuits, les réunions et les indicateurs qui ne servent plus.",
    points: ["Rôles et responsabilités", "Rituels de pilotage", "Indicateurs utiles"],
  },
  {
    slug: "solutions",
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
    client: "Atelier Méridien",
    secteur: "Industrie",
    titre: "Relancer une gamme en neuf mois",
    resume: "Une gamme historique repensée avec les ateliers, du premier croquis à la mise sur le marché.",
    teinte: "bronze",
  },
  {
    slug: "maison-solstice",
    client: "Maison Solstice",
    secteur: "Hôtellerie",
    titre: "Un parcours client sans couture",
    resume: "De la réservation au départ : un seul dossier, une seule équipe, un seul ton.",
    teinte: "nuit",
  },
  {
    slug: "groupe-altair",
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
