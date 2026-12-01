#!/usr/bin/env python3
"""Estrae dal Wiktionary inglese (estratto di kaikki.org, sezione «Italian») solo ciò che serve al rimario.

    python3 it_rime/estrai_kaikki.py            # scarica (circa 780 MB, letti al volo, niente su disco)
    python3 it_rime/estrai_kaikki.py file.jsonl # oppure legge un file già scaricato

Scrive it_rime/fonti/kaikki_it.tsv.gz, una riga per voce:
    parola <TAB> categoria <TAB> IPA separati da « | » <TAB> sillabazione <TAB> etichette <TAB> forma-di <TAB> forme flesse
           <TAB> sensi grammaticali («third-person plural imperfect indicative>parlare», separati da « / »)
           <TAB> base dei composti con pronome («regalarmi» → «inf:regalare», «raccontami» → «racconta»)
Il file prodotto è conservato nel progetto: rifare l'estrazione serve solo per aggiornare i dati.
Fonte: https://kaikki.org/dictionary/Italian/ (Wiktionary, CC BY-SA 4.0 e GFDL; estrazione con wiktextract).
"""
import sys, os, json, gzip, urllib.request

QUI = os.path.dirname(os.path.abspath(__file__))
URL = "https://kaikki.org/dictionary/Italian/kaikki.org-dictionary-Italian.jsonl"
ESCI = os.path.join(QUI, "fonti", "kaikki_it.tsv.gz")
# etichette dei sensi che servono alla pulizia
UTILI = {"form-of", "alt-of", "vulgar", "offensive", "derogatory", "slur", "pejorative", "obsolete", "archaic", "dated",
         "rare", "abbreviation", "initialism", "acronym", "misspelling", "dialectal", "regional", "literary", "poetic",
         "uncommon", "nonstandard", "apocopic", "clipping", "slang", "ethnic", "sometimes", "usually", "invariable"}


def righe(arg):
    if arg:
        with open(arg, "rb") as f:
            yield from f
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "rimario-build/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            yield from r


def pulito(s):
    return (s or "").replace("\t", " ").replace("\n", " ").strip()


def main():
    os.makedirs(os.path.dirname(ESCI), exist_ok=True)
    n = 0
    with gzip.open(ESCI + ".tmp", "wt", encoding="utf-8", compresslevel=9) as out:
        for riga in righe(sys.argv[1] if len(sys.argv) > 1 else None):
            try:
                v = json.loads(riga)
            except ValueError:
                continue
            if v.get("lang_code") != "it":
                continue
            ipa = []
            for s in v.get("sounds", []):
                if "ipa" in s and s["ipa"].startswith("/"):
                    t = s.get("tags") or []
                    nota = ("{" + ",".join(t) + "}") if t else ""
                    ipa.append(s["ipa"] + nota)
            sill = v.get("hyphenation") or []
            if sill and not isinstance(sill[0], str):
                sill = []
            sensi = v.get("senses", [])
            # un'etichetta vale per la voce solo se è su TUTTI i sensi; «form-of» se è su almeno uno
            comuni = None
            formadi = []
            for s in sensi:
                t = set(s.get("tags", [])) & UTILI
                comuni = t if comuni is None else (comuni & (t | {"form-of"}))
                if "form-of" in s.get("tags", []) or "alt-of" in s.get("tags", []):
                    for f in s.get("form_of", []) + s.get("alt_of", []):
                        if f.get("word") and f["word"] not in formadi:
                            formadi.append(f["word"])
            tutte = set()
            for s in sensi:
                tutte |= set(s.get("tags", [])) & {"form-of", "alt-of", "vulgar", "offensive", "derogatory", "slur"}
            etichette = sorted((comuni or set()) | {"~" + t for t in tutte})
            forme = []
            if v.get("pos") in ("noun", "adj"):
                for f in v.get("forms", []):
                    ft = f.get("tags", [])
                    if f.get("form") and ("plural" in ft or "feminine" in ft or "masculine" in ft) and "table-tags" not in ft:
                        forme.append(f["form"])
            GRAMM = ("first-person", "second-person", "third-person", "singular", "plural", "present", "imperfect", "future",
                     "conditional", "historic", "past", "subjunctive", "indicative", "imperative", "participle", "gerund",
                     "infinitive", "masculine", "feminine", "negative")
            gramm = []
            composto = []
            for s in sensi:
                t = s.get("tags", [])
                if "form-of" in t and s.get("form_of"):
                    g = " ".join(x for x in GRAMM if x in t) + ">" + pulito(s["form_of"][0].get("word"))
                    if g not in gramm:
                        gramm.append(g)
                if "compound-of" in t:
                    for gl in s.get("glosses", []):
                        gl = pulito(gl)
                        if gl.startswith("compound of the infinitive "):
                            b = "inf:" + gl[len("compound of the infinitive "):].split(" ")[0]
                        elif gl.startswith("compound of "):
                            b = gl[len("compound of "):].split(" ")[0].rstrip(",")
                        else:
                            continue
                        if b not in composto:
                            composto.append(b)
            out.write("\t".join([pulito(v.get("word")), pulito(v.get("pos")), " | ".join(pulito(x) for x in ipa),
                                 " | ".join(pulito(x) for x in sill), ",".join(etichette), "|".join(pulito(x) for x in formadi),
                                 "|".join(pulito(x) for x in forme), " / ".join(gramm), "|".join(composto)]) + "\n")
            n += 1
    os.replace(ESCI + ".tmp", ESCI)
    print(n, "voci scritte in", ESCI)


if __name__ == "__main__":
    main()
