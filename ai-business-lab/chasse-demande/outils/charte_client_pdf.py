#!/usr/bin/env python3
"""Charte « Comment nous travaillons ensemble » → PDF à remettre à chaque client du service devis-factures.

Source unique : supports/service-devis-factures/charte-client.md. Aucune donnée personnelle.
Usage : python3 outils/charte_client_pdf.py → supports/service-devis-factures/DIG16-charte-client.pdf
"""
import os
import re
import sys

import markdown

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "marque"))
from charte_documents import FEUILLE, attendre_polices, bandeau  # noqa: E402

DOSSIER = os.path.normpath(os.path.join(ICI, "..", "supports", "service-devis-factures"))
SOURCE = os.path.join(DOSSIER, "charte-client.md")
HTML = os.path.join(DOSSIER, "..", "DIG16-charte-client.html")  # dans supports/ : images ../site-dig/
PDF = os.path.join(DOSSIER, "DIG16-charte-client.pdf")
CHROME = "/opt/pw-browsers/chromium"

# Une seule page, à garder sous la main : ouverture basse et rubriques en marge.
CSS = """@page{margin-bottom:12mm}body{font-size:8.35pt;line-height:1.36}
.r{grid-template-columns:36mm 1fr;column-gap:7mm;padding:2mm 0 1.6mm}.r>h2{font-size:13.5pt}
li{margin:.4mm 0}ol li::marker{font-family:"Instrument Serif",Georgia,serif;font-size:11pt}
.couv.basse{margin-bottom:3mm;padding:9mm var(--marge) 5.5mm}.couv.basse h1{margin-top:4.5mm;font-size:26pt}"""


def html_page():
    md = open(SOURCE, encoding="utf-8").read()
    md = re.sub(r"^# .*\n", "", md, count=1)
    md = re.sub(r"^Une page à garder.*?\n\n", "", md, count=1, flags=re.S)
    md = md.replace("DIG16 — dig16.fr — contact@dig16.fr", "")
    if re.search(r"\[[^\]]{0,40}\]", md):
        raise SystemExit("ALERTE : crochets restants dans la charte")
    corps = markdown.markdown(md)
    tete = bandeau("Charte du service", "Comment nous <em>travaillons ensemble</em>",
                   "Devis, factures et relances : ce que DIG16 fait pour vous, ce qu’il ne fera jamais. À garder sous la main.", basse=True)
    # chaque rubrique (h2 et sa suite) passe dans la grille « titre en marge »
    morceaux = re.split(r"(?=<h2>)", corps)
    corps = morceaux[0] + "".join(re.sub(r"^(<h2>.*?</h2>)(.*)$", r'<section class="r">\1<div>\2</div></section>', m, flags=re.S)
                                  for m in morceaux[1:])
    return (f"<!doctype html><html lang='fr'><head><meta charset='utf-8'><title>DIG16 — Charte du service</title>"
            f"{FEUILLE}<style>{CSS}</style></head><body>{tete}{corps}</body></html>")


def main():
    open(HTML, "w", encoding="utf-8").write(html_page())
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        pg = b.new_page()
        pg.goto("file://" + HTML)
        pg.emulate_media(media="print")
        attendre_polices(pg)
        pg.pdf(path=PDF, format="A4", print_background=True, prefer_css_page_size=True)
        b.close()
    os.remove(HTML)
    print("OK", PDF, os.path.getsize(PDF), "octets")


if __name__ == "__main__":
    main()
