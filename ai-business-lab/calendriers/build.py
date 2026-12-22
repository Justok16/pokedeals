#!/usr/bin/env python3
"""Génère le site de calendriers (FR, DE, ES) dans site/ :

    python3 build.py https://exemple.com

L'adresse du site est un paramètre : le nom de domaine n'est pas encore choisi.
Bibliothèque standard de Python seulement. Le build échoue si un titre dépasse 70 signes,
si une description sort de 50 à 160 signes, si deux pages ont le même titre ou si un .ics est invalide.
"""
import datetime, os, re, shutil, sys
from urllib.parse import urlparse

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from moteur import rendu as R, ics as ICS, pages_fr, pages_de, pages_es  # noqa: E402

SORTIE = os.path.join(ICI, "site")


class Site:
    def __init__(self, base, sortie):
        self.base, self.sortie = base, sortie
        self.urls, self.titres, self.fichiers_ics = [], {}, []
        self.horodatage = datetime.datetime.combine(R.Contexte.aujourdhui, datetime.time(0, 0))

    def _chemin_fichier(self, chemin):
        return os.path.join(self.sortie, "index.html" if chemin == "/" else chemin.strip("/") + ".html")

    def page(self, lang, chemin, titre, desc, *a, index=True, **k):
        assert chemin == "/" or re.fullmatch(r"(/[a-z0-9-]+)+", chemin), chemin
        assert titre not in self.titres, "titre en double : %s (%s et %s)" % (titre, self.titres.get(titre), chemin)
        self.titres[titre] = chemin
        h = R.page(lang, chemin, titre, desc, *a, index=index, **k)
        f = self._chemin_fichier(chemin)
        assert not os.path.exists(f), "page écrite deux fois : " + chemin
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(h)
        if index:
            self.urls.append(R.url(chemin) if chemin != "/" else self.base + "/")

    def ics(self, chemin, nom, evenements, lang):
        f = os.path.join(self.sortie, chemin.strip("/"))
        if os.path.exists(f):
            return
        texte = ICS.calendrier(nom, evenements, urlparse(self.base).hostname or "exemple.com", self.horodatage, lang)
        ICS.valider(texte)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, "w", encoding="utf-8", newline="") as fh:
            fh.write(texte)
        self.fichiers_ics.append(chemin)


FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect x="3" y="5" width="26" height="24" rx="5" fill="#fff" stroke="#17202b" stroke-width="2"/>'
           '<path d="M3 12h26" stroke="#17202b" stroke-width="2"/><path d="M10 3v5M22 3v5" stroke="#17202b" stroke-width="2.4" stroke-linecap="round"/>'
           '<rect x="17" y="17" width="7" height="7" rx="2" fill="#b93a12"/></svg>\n')

PAGE_404 = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Page introuvable</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f5f1;color:#17202b;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#1d4f91;font-weight:700}@media (prefers-color-scheme:dark){body{background:#111418;color:#ece9e2}a{color:#8db8f5}}</style>
</head>
<body>
<main>
<h1>Page introuvable</h1>
<p>Cette page n'existe pas ou a changé d'adresse.</p>
<p><a href="/">Jours fériés et calendriers</a></p>
<p><a href="/de" lang="de">Seite nicht gefunden: zu den Feiertagen</a> · <a href="/es" lang="es">Página no encontrada: ver festivos</a></p>
</main>
</body>
</html>
"""


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage : python3 build.py https://adresse-du-site")
    base = sys.argv[1].rstrip("/")
    if not re.match(r"^https?://[^/\s]+$", base):
        sys.exit("L'adresse doit être de la forme https://domaine (sans chemin).")
    R.Contexte.base = base
    R.Contexte.aujourdhui = datetime.date.fromisoformat(os.environ["CAL_AUJOURDHUI"]) if os.environ.get("CAL_AUJOURDHUI") else datetime.date.today()
    css = open(os.path.join(ICI, "gabarit", "style.css"), encoding="utf-8").read()
    js = open(os.path.join(ICI, "gabarit", "app.js"), encoding="utf-8").read()
    import hashlib
    R.Contexte.css_version = hashlib.sha1((css + js).encode()).hexdigest()[:8]

    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(os.path.join(SORTIE, "assets"))
    site = Site(base, SORTIE)
    pages_fr.construire(site)
    pages_de.construire(site)
    pages_es.construire(site)

    with open(os.path.join(SORTIE, "assets", "style.css"), "w", encoding="utf-8") as f:
        f.write(css)
    with open(os.path.join(SORTIE, "assets", "app.js"), "w", encoding="utf-8") as f:
        f.write(js)
    with open(os.path.join(SORTIE, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)
    os.makedirs(os.path.join(SORTIE, "og"))
    for l in ("fr", "de", "es"):
        src = os.path.join(ICI, "assets", "og", l + ".png")
        if os.path.exists(src):
            shutil.copyfile(src, os.path.join(SORTIE, "og", l + ".png"))
        else:
            print("Attention : image de partage manquante assets/og/%s.png (node outils/apercu_og.js)" % l, file=sys.stderr)
    jour = R.Contexte.aujourdhui.isoformat()
    with open(os.path.join(SORTIE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (u, jour) for u in site.urls) + "</urlset>\n")
    with open(os.path.join(SORTIE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: %s/sitemap.xml\n" % base)
    # Cloudflare Pages : en-têtes de sécurité ; .ics servis comme calendriers ; fichiers versionnés mis en cache longtemps.
    with open(os.path.join(SORTIE, "_headers"), "w", encoding="utf-8") as f:
        f.write("/*\n  X-Content-Type-Options: nosniff\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
                "  Permissions-Policy: interest-cohort=(), camera=(), microphone=(), geolocation=()\n"
                "\nhttps://:project.pages.dev/*\n  X-Robots-Tag: noindex\n"
                "\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
                "\n/ics/*\n  Content-Type: text/calendar; charset=utf-8\n  Cache-Control: public, max-age=86400\n")
    with open(os.path.join(SORTIE, "404.html"), "w", encoding="utf-8") as f:
        f.write(PAGE_404)
    # /de et /es : Cloudflare Pages sert de.html pour /de (sans redirection) ; les sous-pages restent dans de/.
    nb = {l: 0 for l in ("fr", "de", "es")}
    for racine, _, fics in os.walk(SORTIE):
        for n in fics:
            if n.endswith(".html") and n != "404.html":
                rel = os.path.relpath(os.path.join(racine, n), SORTIE)
                nb["de" if rel.startswith("de") else "es" if rel.startswith("es") else "fr"] += 1
    print("Site construit pour %s : %d pages (fr %d, de %d, es %d), %d fichiers .ics, %d adresses dans le sitemap." % (
        base, sum(nb.values()), nb["fr"], nb["de"], nb["es"], len(site.fichiers_ics), len(site.urls)))


if __name__ == "__main__":
    main()
    # Clé IndexNow (OpenSEO) : le fichier doit rester à la racine du site après chaque construction.
    import os as _os
    open(_os.path.join(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site'), "c858e2c0d1a04aba86ed7b1523c4caac.txt"), "w").write("c858e2c0d1a04aba86ed7b1523c4caac")
