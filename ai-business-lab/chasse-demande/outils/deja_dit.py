#!/usr/bin/env python3
"""Cherche si l'utilisateur a déjà donné une information, avant de lui poser une question.

Créé le 13/12/2026 après une remarque de l'utilisateur (« tu me dis ça à chaque fois mais il y a toujours un
problème ») : une information déjà donnée (accord du couvreur partenaire, 04/12) avait été présentée comme un doute.
Le crochet Stop `question_sans_recherche.py` exige que cet outil ait tourné dans le même tour avant toute question.

Usage : python3 ai-business-lab/chasse-demande/outils/deja_dit.py mot1 [mot2 ...]
Cherche (sans tenir compte des majuscules ni des accents) dans : la liste unique 64, les archives de 64, les fiches
numérotées, les leçons, CLAUDE.md, la réserve, et le journal privé ETAT.md du scratchpad. Le Drive « Dig » et Gmail se
cherchent à part, avec leurs outils (le dire dans la réponse).
"""
import glob
import os
import sys
import unicodedata

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CD = os.path.join(RACINE, "ai-business-lab", "chasse-demande")


def plat(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


def fichiers():
    f = [os.path.join(RACINE, ".claude", "CLAUDE.md")]
    f += sorted(glob.glob(os.path.join(CD, "[0-9][0-9]-*.md")))
    f += sorted(glob.glob(os.path.join(CD, "archives", "*.md")))
    f += sorted(glob.glob(os.path.join(CD, "connaissances", "*.md")))
    f += glob.glob("/tmp/claude-0/s/*/scratchpad/appels/ETAT.md")
    return [x for x in f if os.path.isfile(x)]


def main():
    mots = [plat(m) for m in sys.argv[1:] if m.strip()]
    if not mots:
        print(__doc__)
        return 1
    total = 0
    for chemin in fichiers():
        try:
            lignes = open(chemin, encoding="utf-8", errors="replace").read().splitlines()
        except OSError:
            continue
        for n, ligne in enumerate(lignes, 1):
            p = plat(ligne)
            if all(m in p for m in mots):
                total += 1
                if total <= 25:
                    nom = os.path.relpath(chemin, RACINE) if chemin.startswith(RACINE) else "ETAT.md (privé)"
                    print(f"{nom}:{n}: {ligne.strip()[:260]}")
    print(f"--- {total} ligne(s) trouvée(s) pour : {' + '.join(sys.argv[1:])}")
    if total == 0:
        print("Rien trouvé ici : chercher aussi le Drive « Dig » et Gmail avant de poser la question.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
