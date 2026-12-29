"""Charte imprimée de DIG16 (08/10/2026), commune à tous les documents A4 : même rendu que dig16.fr.

Papier clair pour l'impression, couverture noir chaud et laiton, titres Instrument Serif, texte Geist,
étiquettes Geist Mono. Importé par documents_commerciaux.py, plan_complet.py, plaquette.py et
les autres générateurs ; tout se refait avec outils/marque/regenerer_supports.py.
Les images sont appelées depuis supports/ (chemin relatif « ../site-dig/img/marque/ »).
"""

import base64
import os
import re

# Édition 2 (29/12/2026) : le style vit dans UN fichier, supports/charte/dig16.css, appelé par chaque document
# (plus aucune copie, plus aucune police chargée chez Google). `autonome()` l'intègre quand le rendu se fait en mémoire.
SUPPORTS = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "supports"))
FEUILLE = '<link rel="stylesheet" href="charte/dig16.css">'
POLICES = FEUILLE

MARQUE = "../site-dig/img/marque/"

# Couleurs de la charte (60-charte-dig16.md)
NUIT, IVOIRE, DOUX, OR, OR_CLAIR = "#0f0e0c", "#efe9df", "#a8a093", "#c8a46e", "#d9bb8a"
TEXTE, GRIS, TRAIT, FOND_DOUX, BRONZE = "#1a1814", "#655e54", "#e0d8cb", "#f6f2ea", "#7a5a2c"

# Noms gardés pour les générateurs plus anciens : tout est maintenant dans la feuille.
BASE = COUVERTURE = ""


def bandeau(quoi, titre, sous="", basse=False):
    """Ouverture d'un document : plein bord, empreinte gravée, marque composée en texte (nette à toute taille)."""
    return (
        f'<div class="couv{" basse" if basse else ""}"><div class="haut"><span class="marque">DIG<i>16</i></span>'
        f'<span class="quoi">{quoi}</span></div><div><h1>{titre}</h1>'
        + (f"<p>{sous}</p>" if sous else "")
        + "</div></div>"
    )


def _donnee(chemin):
    genre = {".woff2": "font/woff2", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg",
             ".webp": "image/webp"}[os.path.splitext(chemin)[1].lower()]
    with open(chemin, "rb") as f:
        return f"data:{genre};base64," + base64.b64encode(f.read()).decode()


def feuille_en_ligne(nom="dig16.css"):
    """La feuille de style avec ses polices et son empreinte intégrées."""
    dossier = os.path.join(SUPPORTS, "charte")
    css = open(os.path.join(dossier, nom), encoding="utf-8").read()
    return re.sub(r"url\((?!data:|#)([^)]+)\)",
                  lambda m: f"url({_donnee(os.path.normpath(os.path.join(dossier, m.group(1))))})", css)


def autonome(html):
    """Document sans fichier extérieur : feuilles et images (chemins relatifs à supports/) intégrées."""
    html = re.sub(r'<link rel="stylesheet" href="charte/([\w.-]+)">',
                  lambda m: "<style>" + feuille_en_ligne(m.group(1)) + "</style>", html)
    return re.sub(r'src="((?:\.\./site-dig|charte)/[^"]+\.(?:png|jpg|webp|svg))"',
                  lambda m: f'src="{_donnee(os.path.normpath(os.path.join(SUPPORTS, m.group(1))))}"', html)


def attendre_polices(pg):
    """Polices chargées avant le PDF (leçon du 02/10 : titres en police de secours) et espaces insécables françaises.

    La typographie se corrige ici, au rendu : les modèles gardent des espaces simples, car documents_client.py et
    modeles_docuseal.py y cherchent des phrases exactes à remplacer."""
    pg.evaluate(r"""() => {
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      while (w.nextNode()) {
        const n = w.currentNode;
        if (n.parentElement.closest('script,style') || n.data.includes('{{')) continue;
        const t = n.data.replace(/ ([:;?!»])/g, '\u00a0$1').replace(/« /g, '«\u00a0')
          .replace(/(\d) (€|mois|jours?|heures?|h|minutes|km|%|modifications?|pages|janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)(?![a-zà-ü])/g, '$1\u00a0$2').replace(/(\d) (\d{3})(?!\d)/g, '$1\u00a0$2')
          .replace(/\bn° /g, 'n°\u00a0').replace(/\b([LRD]\d+)-(\d)/g, '$1-\u2060$2');  // L221-3 ne se coupe pas
        if (t !== n.data) n.data = t;
      }
    }""")
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(400)
    charge = pg.evaluate("[...new Set([...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family))]")
    manque = {"Instrument Serif", "Geist"} - set(charge)
    if manque:
        raise SystemExit(f"ALERTE polices non chargées : {manque}")
