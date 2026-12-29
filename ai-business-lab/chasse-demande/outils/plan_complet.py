"""Régénère supports/Dig-Plan-complet.pdf à partir des fichiers à jour du dossier
(règle « PDF toujours à jour » : relancer après toute modification de 39, 40, 41, 42 ou 36).

Usage : python3 outils/plan_complet.py
Produit supports/plan-complet.html puis supports/Dig-Plan-complet.pdf (A4) avec Playwright.
"""

import datetime
import os
import re
import markdown
import sys
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
sys.path.insert(0, os.path.join(ICI, "marque"))
from charte_documents import FEUILLE, attendre_polices, bandeau  # noqa: E402
PARTIES = [
    ("39-business-plan-sites.md", "Business plan"),
    ("40-cadre-legal-sites.md", "Cadre légal"),
    ("41-prospection-questionnaire-et-textes.md", "Questionnaire et textes d'appel"),
    ("42-flyer-et-prompt.md", "Flyer et prompts"),
    ("36-aides-creation.md", "Aides à la création"),
]
# Long document de travail : la charte commune, un texte un peu plus serré, une partie par page nouvelle.
STYLE = """
body{font-size:9.1pt;line-height:1.48}
section{break-before:page}
h1{font-size:30pt;line-height:1;margin:0 0 5mm;letter-spacing:-.01em}h2{font-size:17pt;margin:7mm 0 1.6mm}h3{font-size:13pt;margin:4.6mm 0 1mm}
table{font-size:8.3pt}td{padding-top:1.6mm;padding-bottom:1.6mm}
blockquote{margin:2mm 0;padding:2mm 5mm;background:var(--fond-doux)}
code{font:400 .93em Geist,Arial,sans-serif;background:var(--fond-doux);padding:0 1mm;word-break:break-all}
a{word-break:break-word}del{color:var(--gris)}hr{border:0;border-top:.2mm solid var(--trait);margin:5mm 0}img{max-width:100%}
.sommaire{columns:1}
"""


def couverture(etiquette, titre, sous, parties, note):
    """Page de garde sombre commune (plan complet, campagne)."""
    return (
        bandeau(etiquette, titre, " ".join(sous))
        + ('<ol class="sommaire">' + "".join(f"<li>{t}</li>" for t in parties) + "</ol>" if parties else "")
        + f'<p class="petit" style="margin-top:6mm">{note}</p>'
    )


def main():
    jour = datetime.date.today().strftime("%d/%m/%Y")
    corps = [
        couverture(
            "Sites internet pour artisans, commerçants et indépendants",
            "Plan <em>complet</em>",
            [f"Version du {jour}, régénérée depuis les fichiers du dossier."],
            [t for _, t in PARTIES],
            "Les listes de prospects et toute donnée personnelle sont dans des documents privés séparés.",
        )
    ]
    for fichier, _ in PARTIES:
        texte = open(os.path.join(RACINE, fichier), encoding="utf-8").read()
        texte = re.sub(r"~~(.+?)~~", r"<del>\1</del>", texte)
        html = markdown.markdown(texte, extensions=["tables", "sane_lists"])
        corps.append(f"<section>{html}</section>")
    page = (
        "<!doctype html><html lang=fr><head><meta charset=utf-8>" + FEUILLE + "<style>"
        + STYLE
        + "</style></head><body>"
        + "".join(corps)
        + "</body></html>"
    )
    sortie_html = os.path.join(RACINE, "supports", "plan-complet.html")
    open(sortie_html, "w", encoding="utf-8").write(page)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = b.new_page()
        pg.goto("file://" + sortie_html)
        pg.emulate_media(media="print")
        attendre_polices(pg)
        pg.pdf(
            path=os.path.join(RACINE, "supports", "Dig-Plan-complet.pdf"),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
        )
        b.close()
    print("Plan complet régénéré :", sortie_html)


if __name__ == "__main__":
    main()
