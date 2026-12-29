#!/usr/bin/env python3
"""Les deux feuilles remises au client du service devis-factures, en PDF d'une page à la charte DIG16.

Sources uniques : supports/service-devis-factures/fiche-service.md (avant le contrat : ce que fait le service, à quel prix)
et charte-client.md (avec le contrat : « Comment nous travaillons ensemble »). Aucune donnée personnelle.
Usage : python3 outils/charte_client_pdf.py → DIG16-fiche-service.pdf et DIG16-charte-client.pdf dans le même dossier
"""
import os
import re
import sys

import markdown

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "marque"))
from charte_documents import FEUILLE, attendre_polices, bandeau  # noqa: E402

SUP = os.path.normpath(os.path.join(ICI, "..", "supports"))
DOSSIER = os.path.join(SUP, "service-devis-factures")
CHROME = "/opt/pw-browsers/chromium"

# Une seule page, à garder sous la main : ouverture basse et rubriques en marge.
CSS = """@page{margin-bottom:12mm}body{font-size:8.35pt;line-height:1.36}
.r{grid-template-columns:36mm 1fr;column-gap:7mm;padding:2mm 0 1.6mm}.r>h2{font-size:13.5pt}
li{margin:.4mm 0}ol li::marker{font-family:"Instrument Serif",Georgia,serif;font-size:11pt}
.couv.basse{margin-bottom:3mm;padding:9mm var(--marge) 5.5mm}.couv.basse h1{margin-top:4.5mm;font-size:26pt}"""
# La fiche a moins de texte : plus d'air, et le prix en grand.
CSS_FICHE = """body{font-size:9.9pt;line-height:1.45}.r{padding:3.1mm 0 2.6mm;grid-template-columns:41mm 1fr}.r>h2{font-size:16pt}
li{margin:.9mm 0}.r:last-of-type p{font-size:11.5pt}.r:last-of-type strong{font:400 19pt/1.1 "Instrument Serif",Georgia,serif;color:#7a5a2c}
.couv.basse{padding:12mm var(--marge) 8mm}.couv.basse h1{font-size:31pt}"""

FEUILLES = {
    "fiche-service": ("DIG16-fiche-service.pdf", CSS + CSS_FICHE, "Fiche du service", (
        "Service devis et factures", "Vos devis, vos factures et vos relances : <em>DIG16 s’en occupe</em>",
        "Vous travaillez sur le chantier. Les papiers sont prêts sous 24 h ouvrées, à votre nom.")),
    "charte-client": ("DIG16-charte-client.pdf", CSS, "Charte du service", (
        "Charte du service", "Comment nous <em>travaillons ensemble</em>",
        "Devis, factures et relances : ce que DIG16 fait pour vous, ce qu’il ne fera jamais.")),
}


def html_page(nom):
    _, css, titre, tete = FEUILLES[nom]
    with open(os.path.join(DOSSIER, nom + ".md"), encoding="utf-8") as f:
        md = f.read()
    md = md[md.index("\n## ") + 1:].replace("DIG16 — dig16.fr — contact@dig16.fr", "")
    if re.search(r"\[[^\]]{0,40}\]", md):
        raise SystemExit(f"ALERTE : crochets restants dans {nom}.md")
    # chaque rubrique (h2 et sa suite) passe dans la grille « titre en marge »
    corps = "".join(re.sub(r"^(<h2>.*?</h2>)(.*)$", r'<section class="r">\1<div>\2</div></section>', m, flags=re.S)
                    for m in re.split(r"(?=<h2>)", markdown.markdown(md)) if m.strip())
    return (f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><title>DIG16 — {titre}</title>"
            f"{FEUILLE}<style>{css}</style></head><body>{bandeau(*tete, basse=True)}{corps}</body></html>")


def main():
    import pymupdf
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for nom, (pdf, *_reste) in FEUILLES.items():
            page = os.path.join(SUP, f"DIG16-{nom}.html")  # dans supports/ : la feuille de style y est relative
            with open(page, "w", encoding="utf-8") as f:
                f.write(html_page(nom))
            pg = b.new_page()
            pg.goto("file://" + page)
            pg.emulate_media(media="print")
            attendre_polices(pg)
            sortie = os.path.join(DOSSIER, pdf)
            pg.pdf(path=sortie, format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            os.remove(page)
            print("OK", sortie, len(pymupdf.open(sortie)), "page(s)")
        b.close()


if __name__ == "__main__":
    main()
