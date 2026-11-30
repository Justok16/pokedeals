import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    name: "NOVA CORPORATE",
    short_name: "NOVA",
    description: "Conseil, innovation et solutions professionnelles. Entreprise fictive : site de démonstration.",
    start_url: "/",
    display: "browser",
    background_color: "#101010",
    theme_color: "#101010",
    lang: "fr",
    icons: [{ src: "/icon.svg", sizes: "any", type: "image/svg+xml" }],
  };
}
