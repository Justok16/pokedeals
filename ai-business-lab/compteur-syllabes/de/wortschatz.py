"""Vocabulaire allemand commun à la Silbentrennung (de/) et au dictionnaire de rimes (de_reime/).

Sources (versions figées, détails dans de/LIZENZ-DATEN.txt) :
  - de/quellen/kaikki_de.tsv.gz : extrait du Wiktionary allemand (kaikki.org), produit par de/extrahiere_kaikki.py ;
  - de/quellen/frequenzen_de.tsv.gz : fréquences FrequencyWords (OpenSubtitles 2018, la source de mots/listes/de.txt),
    réduites aux mots présents dans le Wiktionary (produit par preparer_frequences() depuis mots/sources/de_freq/de_full.txt) ;
  - de/quellen/hyph-de-1996.tex : motifs de césure TeX (tex-hyphen, commit 5684c0f51c0b81133db2efbe60a408b4155a3ff5).
Le vocabulaire = les mots de mots/listes/de.txt + les mots du Wiktionary (hors noms propres) vus au moins SEUIL fois
dans les sous-titres (Geburtstag, Name, Mama manquent à la liste des outils de mots, qui passe par Hunspell).
"""
import os, re, gzip, collections, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
Q = os.path.join(ICI, "quellen")
SEUIL = 5
LETTRES = re.compile(r"^[A-Za-zÄÖÜäöüß]{2,}$")
TEX_COMMIT = "5684c0f51c0b81133db2efbe60a408b4155a3ff5"
TEX_URL = ("https://raw.githubusercontent.com/hyphenation/tex-hyphen/%s/hyph-utf8/tex/generic/hyph-utf8/patterns/tex/hyph-de-1996.tex"
           % TEX_COMMIT)


def telecharger_motifs():
    f = os.path.join(Q, "hyph-de-1996.tex")
    if not os.path.isfile(f):
        os.makedirs(Q, exist_ok=True)
        urllib.request.urlretrieve(TEX_URL, f)
    return f


def preparer_frequences():
    """Écrit quellen/frequenzen_de.tsv.gz (mot en minuscules, nombre d'occurrences) pour les mots du Wiktionary."""
    sortie = os.path.join(Q, "frequenzen_de.tsv.gz")
    if os.path.isfile(sortie):
        return sortie
    wikt = {l.split("\t", 1)[0].lower() for l in gzip.open(os.path.join(Q, "kaikki_de.tsv.gz"), "rt", encoding="utf-8")}
    src = os.path.join(RACINE, "mots", "sources", "de_freq", "de_full.txt")   # téléchargé par mots/make_liste_de.py
    with gzip.open(sortie, "wt", encoding="utf-8", compresslevel=9) as out:
        for l in open(src, encoding="utf-8"):
            w, n = l.rstrip("\n").rsplit(" ", 1)
            if w in wikt:
                out.write(w + "\t" + n + "\n")
    return sortie


def frequences():
    f = {}
    for l in gzip.open(preparer_frequences(), "rt", encoding="utf-8"):
        w, n = l.rstrip("\n").split("\t")
        f.setdefault(w, int(n))
    return f


def entrees_wiktionary():
    """{mot exact: [colonnes…]} pour les mots allemands faits de lettres."""
    E = collections.defaultdict(list)
    for l in gzip.open(os.path.join(Q, "kaikki_de.tsv.gz"), "rt", encoding="utf-8"):
        c = l.rstrip("\n").split("\t")
        c += [""] * (8 - len(c))
        if LETTRES.match(c[0]):
            E[c[0]].append(c)
    return E


def vocabulaire(E=None):
    """Liste [(forme affichée, nombre d'occurrences, dans_liste)] triée par fréquence décroissante.

    Une seule forme par graphie en minuscules : celle de mots/listes/de.txt si le mot y est, sinon le nom (majuscule)
    plutôt qu'une forme fléchie en minuscules ; un verbe à l'infinitif garde la minuscule (leben, essen)."""
    E = E if E is not None else entrees_wiktionary()
    F = frequences()
    liste = open(os.path.join(RACINE, "mots", "listes", "de.txt"), encoding="utf-8").read().split()
    forme_liste = {}
    for w in liste:
        forme_liste.setdefault(w.lower(), w)
    par_min = collections.defaultdict(list)
    for w, es in E.items():
        if any(e[1] != "name" for e in es):
            par_min[w.lower()].append(w)
    res = []
    for m, formes in par_min.items():
        n = F.get(m, 0)
        dans = m in forme_liste
        if n < SEUIL and not dans:
            continue
        nom = [x for x in formes if x[0].isupper() and any(e[1] == "noun" and e[2] == "Substantiv" for e in E[x])]
        lemme_min = [x for x in formes if x[0].islower() and any(e[1] not in ("name", "noun") and "Form" not in e[2] for e in E[x])]
        if len(formes) == 1:
            f = formes[0]
        elif lemme_min:
            f = lemme_min[0]                                 # gut, alt, sehen, leben (pas « Gut », « Sehen »)
        elif nom:
            f = nom[0]                                       # Angst, Frieden, Weihnachten (pas « angst », « frieden »)
        elif dans and forme_liste[m] in formes:
            f = forme_liste[m]
        else:
            mins = [x for x in formes if x[0].islower()]
            f = mins[0] if mins else formes[0]
        res.append((f, n, dans))
    res.sort(key=lambda x: (-x[1], x[0]))
    return res
