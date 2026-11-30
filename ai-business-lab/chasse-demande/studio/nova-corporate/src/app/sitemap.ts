import type { MetadataRoute } from "next";
import { URL_SITE } from "@/lib/meta";

const PAGES = ["", "/services", "/expertises", "/realisations", "/a-propos", "/contact"];

export default function sitemap(): MetadataRoute.Sitemap {
  return PAGES.map((chemin) => ({ url: `${URL_SITE}${chemin}`, changeFrequency: "monthly", priority: chemin === "" ? 1 : 0.7 }));
}
