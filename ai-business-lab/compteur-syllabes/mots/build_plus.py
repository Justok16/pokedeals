#!/usr/bin/env python3
"""Pages d'accueil et pages légales de l'allemand et du portugais (le reste est construit par build_mots et build_compte)."""
import json, os, sys
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
import langues


def page(code, LG, p, index, BASE, css, favicon, ld=""):
    t = LG["mots"]
    canon = BASE + p["chemin"]
    nav = f'<nav class="outils" aria-label="{escape(t["aria_nav"])}">' + "".join(
        f'<a href="{c}"' + (' aria-current="page"' if c == p["chemin"] else "") + f">{n}</a>" for c, n in langues.NAVS[code]) + "</nav>"
    alt = langues.hreflang(BASE, p["chemin"]) if index else ""
    return f"""<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(p["titre"])}</title>
<meta name="description" content="{escape(p["desc"])}">
{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="{t["og"]}">
<meta property="og:title" content="{escape(p["titre"])}">
<meta property="og:description" content="{escape(p["desc"])}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}</style>
</head>
<body>
<div class="page">
{langues.selecteur(code, p["chemin"])}
<header>
  <p class="sur">{t["sur"]}</p>
  <h1>{escape(p["h1"])}</h1>
  <p class="chapo">{escape(p["chapo"])}</p>
</header>
{nav}
<main>
{p["contenu"]}</main>
<footer>
  <p>{t["pied"]}</p>
  <p>{LG["pied_compteurs"]}<a href="{LG["legal"]["chemin"]}">{escape(LG["legal"]["h1"])}</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""


def construire(BASE, css, favicon, dossier="site"):
    urls = []
    for code, LG in langues.PLUS.items():
        for cle, index in (("accueil", True), ("legal", False)):
            p = LG[cle]
            if index:
                # cartes des cinq outils pratiques (pourcentage, nombre au hasard, dés, mot de passe, roue), ajoutées ici
                p = dict(p, contenu=p["contenu"] + langues.section_outils(code))
            ld = ""
            if index:
                ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": "Syllabeo",
                    "url": BASE + p["chemin"], "inLanguage": code}, ensure_ascii=False) + "</script>"
            fichier = os.path.join(dossier, p["chemin"].lstrip("/") + ".html")
            os.makedirs(os.path.dirname(fichier), exist_ok=True)
            open(fichier, "w", encoding="utf-8").write(page(code, LG, p, index, BASE, css, favicon, ld))
            if index:
                urls.append(BASE + p["chemin"])
    return urls
