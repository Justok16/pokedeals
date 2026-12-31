#!/usr/bin/env python3
"""Refait les PDF (et le visuel PNG) des supports écrits à la main (feuille commune supports/charte/dig16.css).

Usage : python3 outils/marque/pdf_supports.py
Supports à pages fixes (section.page) : contrôle de débordement de outils/pdf_pages.py.
Autres : PDF A4 après chargement des polices. Affiche le nombre de pages de chaque PDF.
"""

import os
import sys

import pymupdf
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(ICI, ".."))
from charte_documents import attendre_polices  # noqa: E402
from pdf_pages import MESURE  # noqa: E402
from pdf_remplissable import marquer, rendre_remplissable, verifier  # noqa: E402

SUP = os.path.normpath(os.path.join(ICI, "..", "..", "supports"))
CHROME = "/opt/pw-browsers/chromium"

PDF = {
    "antiseche-reponses.html": "Dig-Antiseche-reponses.pdf",
    "guide-prospection.html": "Dig-Guide-prospection.pdf",
    "questionnaire-decouverte.html": "Dig-Questionnaire-decouverte.pdf",
    "questionnaire-lancement-site.html": "Dig-Questionnaire-lancement-site.pdf",
    "guide-jarvis.html": "Dig-Guide-Jarvis.pdf",
    "guide-minimax-h3.html": "Dig-Guide-MiniMax-H3.pdf",
}
# Remplis pendant l'échange avec un client : toujours remplissables au clavier (consigne du 28/10, oubliée à l'édition 2, refaite le 31/12).
A_REMPLIR = {"questionnaire-decouverte.html", "questionnaire-lancement-site.html"}
PNG = {"visuel-lancement.html": ("visuel-lancement-v2.png", 1080, 1350)}


def main():
    erreurs = 0
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CHROME)
        for html, pdf in PDF.items():
            pg = nav.new_page()
            source, noms = os.path.join(SUP, html), []
            if html in A_REMPLIR:
                with open(source, encoding="utf-8") as f:
                    marque, noms = marquer(f.read())
                source = os.path.join(SUP, "_a-remplir.html")      # à côté de la source : la feuille de style est relative
                with open(source, "w", encoding="utf-8") as f:
                    f.write(marque)
            pg.goto("file://" + source)
            pg.emulate_media(media="print")
            attendre_polices(pg)
            fautes = [r for r in pg.evaluate(MESURE) if r["depasse_px"] > 0 or r["scroll"] > 1]
            for r in fautes:
                print(f"ALERTE {html} page {r['page']} déborde de {r['depasse_px']} px : {r['quoi']!r}")
            erreurs += len(fautes)
            pg.pdf(path=os.path.join(SUP, pdf), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            if noms:
                os.remove(source)
                fini = os.path.join(SUP, pdf)
                champs = rendre_remplissable(fini, fini + ".tmp", noms=noms)
                os.replace(fini + ".tmp", fini)
                manques = verifier(fini, len(noms))
                print(f"{pdf} : {champs} champs", *("\nALERTE " + m for m in manques), sep="")
                erreurs += len(manques)
            print(f"{pdf} : {len(pymupdf.open(os.path.join(SUP, pdf)))} pages")
        for html, (png, l, h) in PNG.items():
            pg = nav.new_page(viewport={"width": l, "height": h})
            pg.goto("file://" + os.path.join(SUP, html))
            attendre_polices(pg)
            pg.screenshot(path=os.path.join(SUP, png))
            pg.close()
            print(f"{png} : {l} × {h}")
        nav.close()
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
