import type { Metadata } from "next";

/** Adresse publique du site. À régler avec la variable NEXT_PUBLIC_SITE_URL le jour d'une vraie mise en ligne. */
export const URL_SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "https://nova-corporate.example";

/**
 * NOVA CORPORATE est une entreprise fictive : par défaut, le site demande aux moteurs de recherche de ne pas
 * l'indexer. Passer NEXT_PUBLIC_INDEXABLE à "true" pour un vrai site (balise robots, robots.txt et données structurées).
 */
export const INDEXABLE = process.env.NEXT_PUBLIC_INDEXABLE === "true";

export const NOM_SITE = "NOVA CORPORATE";

/** Métadonnées d'une page : titre, description, adresse canonique et balises de partage cohérentes. */
export function meta({ titre, description, chemin }: { titre: string; description: string; chemin: string }): Metadata {
  const accueil = chemin === "/";
  return {
    title: accueil ? { absolute: titre } : titre,
    description,
    alternates: { canonical: chemin },
    openGraph: {
      title: accueil ? titre : `${titre} | ${NOM_SITE}`,
      description,
      url: chemin,
      siteName: NOM_SITE,
      locale: "fr_FR",
      type: "website",
      images: [{ url: "/opengraph-image", width: 1200, height: 630, alt: "NOVA CORPORATE : décider juste, avancer net." }],
    },
    twitter: { card: "summary_large_image", title: titre, description, images: ["/opengraph-image"] },
  };
}
