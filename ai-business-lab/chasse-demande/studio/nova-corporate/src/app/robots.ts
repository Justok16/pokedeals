import type { MetadataRoute } from "next";
import { INDEXABLE, URL_SITE } from "@/lib/meta";

/** Entreprise fictive : tant que NEXT_PUBLIC_INDEXABLE n'est pas "true", les moteurs de recherche sont tenus à l'écart. */
export default function robots(): MetadataRoute.Robots {
  return INDEXABLE
    ? { rules: { userAgent: "*", allow: "/", disallow: "/api/" }, sitemap: `${URL_SITE}/sitemap.xml` }
    : { rules: { userAgent: "*", disallow: "/" } };
}
