"""Textes des cinq outils (pourcentage, nombre au hasard, dés, mot de passe, roue) dans les six langues.

Un fichier par langue (textes_*.py pour les cinq premiers outils, textes2_*.py pour les cinq calculateurs suivants) : textes_fr.py, textes_en.py, textes_es.py, textes_it.py, textes_de.py, textes_pt.py. Chacun définit TX avec les mêmes clés :
pc, outils_titre, outils_intro, pied, ui (libellés de l'interface, par outil) et pages (une entrée par outil : chemin, nav, titre, desc, h1, chapo,
carte, sections, note, faq). Ce module ne dépend de rien d'autre : langues.py l'importe pour les adresses et les cartes.
"""
import os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
if ICI not in sys.path:
    sys.path.insert(0, ICI)
import textes_fr, textes_en, textes_es, textes_it, textes_de, textes_pt
import textes2_fr, textes2_en, textes2_es, textes2_it, textes2_de, textes2_pt

OUTILS = ["pct", "nombre", "des", "mdp", "roue", "imc", "tva", "jours", "age", "heures"]
TX = {"fr": textes_fr.TX, "en": textes_en.TX, "es": textes_es.TX, "it": textes_it.TX, "de": textes_de.TX, "pt": textes_pt.TX}
# Les cinq calculateurs (IMC, TVA, jours entre deux dates, âge, heures et minutes) sont dans textes2_*.py : on les ajoute aux mêmes tables.
for _l, _m in {"fr": textes2_fr, "en": textes2_en, "es": textes2_es, "it": textes2_it, "de": textes2_de, "pt": textes2_pt}.items():
    TX[_l]["ui"].update(_m.TX["ui"])
    TX[_l]["pages"].update(_m.TX["pages"])
# Séparateur décimal de chaque langue : sert à lire « 1.234 » (1234 en allemand) et « 1,234 » (1234 en anglais).
SEP_DEC = {"fr": ",", "es": ",", "it": ",", "de": ",", "pt": ",", "en": "."}
