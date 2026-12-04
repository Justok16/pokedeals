#!/usr/bin/env python3
"""Extrait du Wiktionary allemand (extraction kaikki.org de dewiktionary, section « Deutsch ») ce dont ont besoin
la Silbentrennung et le dictionnaire de rimes.

    python3 de/extrahiere_kaikki.py            # télécharge (environ 3,4 Go, lus au vol, rien sur disque)
    python3 de/extrahiere_kaikki.py fichier.jsonl

Écrit de/quellen/kaikki_de.tsv.gz, une ligne par entrée, colonnes séparées par des tabulations :
    0 mot   1 catégorie (pos)   2 titre de catégorie (pos_title, ex. « Deklinierte Form »)
    3 IPA, séparées par « | »   4 césures (Worttrennung, parties jointes par « · »), séparées par « | »
    5 rimes (« Reime »), séparées par « | »   6 étiquettes des sens (vulgar, derogatory…), « ~x » si x est sur au moins un sens,
      « !grob » si tous les sens sont vulgaires/injurieux
    7 lemme dont l'entrée est une forme fléchie (form_of), séparés par « | »
Source : https://kaikki.org/dewiktionary/Deutsch/ (Wiktionary allemand, CC BY-SA 4.0 ; extraction wiktextract).
"""
import sys, os, json, gzip, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
URL = "https://kaikki.org/dewiktionary/Deutsch/kaikki.org-dictionary-Deutsch.jsonl"
SORTIE = os.path.join(ICI, "quellen", "kaikki_de.tsv.gz")
GROB = {"vulgar", "offensive", "derogatory", "slur", "pejorative"}
UTILES = GROB | {"obsolete", "archaic", "dated", "rare", "colloquial", "regional", "dialectal", "Austrian German", "Swiss German",
                 "jargon", "slang", "poetic", "abbreviation"}


def lignes(arg):
    if arg:
        with open(arg, "rb") as f:
            yield from f
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "syllabeo-build/1.0"})
        with urllib.request.urlopen(req, timeout=300) as r:
            yield from r


def net(s):
    return (s or "").replace("\t", " ").replace("\n", " ").replace("|", " ").strip()


def main():
    os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
    n = 0
    with gzip.open(SORTIE + ".tmp", "wt", encoding="utf-8", compresslevel=9) as out:
        for l in lignes(sys.argv[1] if len(sys.argv) > 1 else None):
            try:
                v = json.loads(l)
            except ValueError:
                continue
            if v.get("lang_code") != "de":
                continue
            mot = net(v.get("word"))
            if not mot or " " in mot:
                continue
            ipa, rimes = [], []
            for s in v.get("sounds", []):
                if s.get("ipa") and s["ipa"] not in ("[…]", "…"):
                    t = s.get("tags") or []
                    ipa.append(s["ipa"] + (("{" + ",".join(t) + "}") if t else ""))
                if s.get("rhymes"):
                    rimes.append(s["rhymes"])
            cesures = ["·".join(net(p) for p in h.get("parts", [])) for h in v.get("hyphenations", []) if h.get("parts")]
            sens = v.get("senses", [])
            communs, un, tous_grob, lemmes = None, set(), bool(sens), []
            for s in sens:
                t = set(s.get("tags", []))
                communs = (t & UTILES) if communs is None else (communs & t)
                un |= t & UTILES
                if not (t & GROB):
                    tous_grob = False
                for f in s.get("form_of", []) or []:
                    w = f.get("word") if isinstance(f, dict) else f
                    if w and w not in lemmes:
                        lemmes.append(w)
            et = sorted(communs or set()) + sorted("~" + t for t in un)
            if tous_grob:
                et.append("!grob")
            out.write("\t".join([mot, net(v.get("pos")), net(v.get("pos_title")), " | ".join(net(x) for x in ipa),
                                 " | ".join(cesures), " | ".join(net(x) for x in rimes), ",".join(net(x) for x in et),
                                 "|".join(net(x) for x in lemmes)]) + "\n")
            n += 1
    os.replace(SORTIE + ".tmp", SORTIE)
    print(n, "entrées écrites dans", SORTIE)


if __name__ == "__main__":
    main()
