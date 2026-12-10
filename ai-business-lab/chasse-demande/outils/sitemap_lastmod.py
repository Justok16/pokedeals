#!/usr/bin/env python3
"""Dates <lastmod> du sitemap de dig16.fr tirées de la date du dernier commit de chaque page (10/12/2026).
Google ne se fie à lastmod que s'il est exact d'une fois sur l'autre : plus de date tenue à la main.
  python3 outils/sitemap_lastmod.py            -> met le sitemap à jour (après le commit des pages)
  python3 outils/sitemap_lastmod.py --verifier -> « ALERTE » pour chaque date fausse, code 1 s'il y en a
Une page modifiée mais pas encore commitée prend la date du jour."""
import datetime, os, re, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ICI, "..", "site-dig")
SITEMAP = os.path.join(SITE, "sitemap.xml")


def fichier(loc):
    chemin = re.sub(r"^https://dig16\.fr", "", loc) or "/"
    if chemin.endswith("/"):
        return os.path.join(SITE, chemin.lstrip("/"), "index.html")
    for cand in (chemin.lstrip("/") + ".html", chemin.lstrip("/"), chemin.lstrip("/") + "/index.html"):
        if os.path.isfile(os.path.join(SITE, cand)):
            return os.path.join(SITE, cand)
    return None


def date_page(f):
    modifie = subprocess.run(["git", "status", "--porcelain", "--", f], capture_output=True, text=True, cwd=SITE).stdout.strip()
    if modifie:
        return datetime.date.today().isoformat()
    return subprocess.run(["git", "log", "-1", "--format=%cs", "--", f], capture_output=True, text=True, cwd=SITE).stdout.strip()


def main():
    verifier = "--verifier" in sys.argv
    texte = open(SITEMAP, encoding="utf-8").read()
    erreurs = 0

    def remplace(m):
        nonlocal erreurs
        loc, ancien = m.group(1), m.group(2)
        f = fichier(loc)
        if not f:
            print("ALERTE sitemap : fichier introuvable pour", loc)
            erreurs += 1
            return m.group(0)
        bonne = date_page(f) or ancien
        if bonne != ancien:
            erreurs += 1
            if verifier:
                print(f"ALERTE sitemap : {loc} lastmod {ancien} au lieu de {bonne}")
        return m.group(0).replace(f"<lastmod>{ancien}</lastmod>", f"<lastmod>{bonne}</lastmod>")

    nouveau = re.sub(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", remplace, texte)
    # 10/12/2026 : chaque page du sitemap doit aussi figurer dans llms.txt (lu par les moteurs à réponses IA)
    llms = open(os.path.join(SITE, "llms.txt"), encoding="utf-8").read()
    for loc in re.findall(r"<loc>([^<]+)</loc>", texte):
        if f"]({loc})" not in llms:
            print("ALERTE llms.txt : page absente,", loc)
            erreurs += 1
    if verifier:
        print("sitemap : dates exactes" if not erreurs else f"sitemap : {erreurs} date(s) à corriger (python3 outils/sitemap_lastmod.py)")
        sys.exit(1 if erreurs else 0)
    if nouveau != texte:
        open(SITEMAP, "w", encoding="utf-8").write(nouveau)
    print(f"sitemap : {erreurs} date(s) mise(s) à jour")


if __name__ == "__main__":
    main()
