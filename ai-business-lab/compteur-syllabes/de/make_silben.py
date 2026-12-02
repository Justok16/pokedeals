#!/usr/bin/env python3
"""Prépare les données de la Silbentrennung allemande.

    python3 de/make_silben.py        # puis : node de/make_ausnahmen.js

Écrit :
  de/quellen/muster.txt       les 36 709 motifs TeX de hyph-de-1996.tex (version 2024-02-28, licence MIT), un par ligne
  de/quellen/referenz_de.tsv  pour chaque mot du vocabulaire (de/wortschatz.py) qui a une césure dans le Wiktionary allemand :
                                0 mot  1 rang dans mots/listes/de.txt (0 si absent)
                                2 césures du Wiktionary (« Fe-b-ru-ar », variantes séparées par « | »)
                                3 nombre de syllabes d'après chaque IPA (« 2,2 »)  4 catégories (pos)  5 occurrences (FrequencyWords)
make_ausnahmen.js compare ensuite les règles (motifs + règles de syllabes) à cette référence et écrit silben_daten.js.
Sources : voir de/LIZENZ-DATEN.txt.
"""
import os, re, gzip, collections

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
Q = os.path.join(ICI, "quellen")
VOY_IPA = set("aɐeɛəiɪoɔuʊyʏøœæɑɒ")
NON_SYLL = "̯"   # ̯
SYLL = ("̩", "̍")


def muster():
    t = open(os.path.join(Q, "hyph-de-1996.tex"), encoding="utf-8").read()
    corps = t[t.index("\\patterns{") + len("\\patterns{"):]
    corps = corps[:corps.index("}")]
    pats = [x for l in corps.splitlines() for x in l.split("%")[0].split() if x]
    assert len(pats) == 36709, len(pats)
    open(os.path.join(Q, "muster.txt"), "w", encoding="utf-8").write("\n".join(pats) + "\n")
    return pats


def silben_ipa(ipa):
    """Nombre de noyaux syllabiques d'une transcription : voyelles non marquées « ̯ », consonnes syllabiques « ̩ »."""
    s = ipa.split("{")[0].strip("[]/ ")
    if not s or "…" in s:
        return None
    n = 0
    for i, c in enumerate(s):
        suiv = s[i + 1:i + 3]
        if c in VOY_IPA:
            if NON_SYLL not in suiv[:1] and not (suiv[:1] == "̃" and suiv[1:2] == NON_SYLL):
                n += 1
        elif suiv[:1] in SYLL:
            n += 1
    return n


def main():
    import wortschatz
    wortschatz.telecharger_motifs()
    muster()
    E = wortschatz.entrees_wiktionary()
    voc = wortschatz.vocabulaire(E)
    liste = open(os.path.join(RACINE, "mots", "listes", "de.txt"), encoding="utf-8").read().split()
    rang = {}
    for i, w in enumerate(liste):
        rang.setdefault(w.lower(), i + 1)
    par_min = collections.defaultdict(list)
    for w, es in E.items():
        par_min[w.lower()].extend(es)
    n = 0
    with open(os.path.join(Q, "referenz_de.tsv"), "w", encoding="utf-8") as out:
        for w, occ, dans in voc:
            es = par_min[w.lower()]
            H, I, P = [], [], set()
            for nom in (False, True):                       # les noms propres ne servent que faute d'autre entrée
                for c in es:
                    if (c[1] == "name") != nom:
                        continue
                    for h in c[4].split(" | "):
                        parts = h.split("·")
                        if h and "".join(parts).lower() == w.lower():     # les parties redonnent exactement le mot
                            f = "-".join(parts)
                            f = "".join(x if x == "-" else y for x, y in zip(f, "-".join(_decoupe(w, parts))))
                            if f not in H:
                                H.append(f)
                if H:
                    break
            for c in es:
                if c[1] == "name" and any(e[1] != "name" for e in es):
                    continue
                P.add(c[1])
                for i in c[3].split(" | "):
                    if i:
                        k = silben_ipa(i)
                        if k is not None and k not in I:
                            I.append(k)
            if H:
                out.write("\t".join([w, str(rang.get(w.lower(), 0)), "|".join(H), ",".join(map(str, I)), ",".join(sorted(P)), str(occ)]) + "\n")
                n += 1
    print("motifs : 36709 ; mots du vocabulaire :", len(voc), "; avec une césure du Wiktionary :", n,
          "; dont mots de mots/listes/de.txt :", sum(1 for l in open(os.path.join(Q, "referenz_de.tsv"), encoding="utf-8") if l.split("\t")[1] != "0"))


def _decoupe(w, parts):
    """Les parties d'une césure, avec la casse de la forme w (Wiktionary « Leben » pour la forme « leben »)."""
    out, i = [], 0
    for p in parts:
        out.append(w[i:i + len(p)]); i += len(p)
    return out


if __name__ == "__main__":
    main()
