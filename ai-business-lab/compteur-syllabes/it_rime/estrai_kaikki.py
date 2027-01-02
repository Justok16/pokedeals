#!/usr/bin/env python3
"""Estrae dal Wiktionary inglese (estratto di kaikki.org, sezione «Italian») solo ciò che serve al rimario.

    python3 it_rime/estrai_kaikki.py            # scarica (circa 780 MB, letti al volo, niente su disco)
    python3 it_rime/estrai_kaikki.py file.jsonl # oppure legge un file già scaricato

Scrive it_rime/fonti/kaikki_it.tsv.gz, una riga per voce, colonne separate da tabulazione:
    0 parola
    1 categoria (noun, verb, adj…)
    2 IPA, separati da « | »
    3 sillabazione con l'accento segnato («tà‧vo‧lo»), separate da « | »
    4 etichette: comuni a tutti i sensi (obsolete, archaic…), «~x» se x è su almeno un senso,
      «!volgare» se ogni senso è volgare, offensivo o spregiativo, «!prestito» se è un prestito non adattato
    5 lemma di cui la voce è una forma («form of», «alt of»), separati da « | »
    6 forme flesse dei nomi e degli aggettivi (plurale, femminile), senza accento
    7 forme della coniugazione dei verbi con l'accento segnato («àbito|àbiti|…»)
    8 base dei composti con pronome («regalarmi» → «inf:regalare», «raccontami» → «racconta»)
Il file prodotto è conservato nel progetto: rifare l'estrazione serve solo per aggiornare i dati.
Fonte: https://kaikki.org/dictionary/Italian/ (Wiktionary, CC BY-SA 4.0 e GFDL; estrazione con wiktextract).
"""
import sys, os, json, gzip, urllib.request

QUI = os.path.dirname(os.path.abspath(__file__))
URL = "https://kaikki.org/dictionary/Italian/kaikki.org-dictionary-Italian.jsonl"
ESCI = os.path.join(QUI, "fonti", "kaikki_it.tsv.gz")
UTILI = {"obsolete", "archaic", "dated", "rare", "abbreviation", "initialism", "acronym", "misspelling", "dialectal",
         "regional", "literary", "poetic", "uncommon", "nonstandard", "apocopic", "clipping", "slang", "invariable"}
BRUTTE = {"vulgar", "offensive", "derogatory", "slur", "pejorative"}
ALMENO_UNO = BRUTTE | {"form-of", "alt-of", "apocopic", "misspelling"}


def righe(arg):
    if arg:
        with open(arg, "rb") as f:
            yield from f
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "rimario-build/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            yield from r


def pulito(s):
    return (s or "").replace("\t", " ").replace("\n", " ").replace("|", " ").strip()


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
            parola = pulito(v.get("word"))
            if not parola or " " in parola:
                continue
            ipa = []
            for s in v.get("sounds", []):
                if "ipa" in s and s["ipa"].startswith("/"):
                    t = s.get("tags") or []
                    ipa.append(s["ipa"] + (("{" + ",".join(t) + "}") if t else ""))
            sill = [x for x in (v.get("hyphenation") or []) if isinstance(x, str)]
            sensi = v.get("senses", [])
            comuni, almeno, tutti_brutti, formadi = None, set(), bool(sensi), []
            for s in sensi:
                t = set(s.get("tags", []))
                comuni = (t & UTILI) if comuni is None else (comuni & t)
                almeno |= t & ALMENO_UNO
                if not (t & BRUTTE):
                    tutti_brutti = False
                if "form-of" in t or "alt-of" in t:
                    for f in s.get("form_of", []) + s.get("alt_of", []):
                        if f.get("word") and f["word"] not in formadi:
                            formadi.append(f["word"])
            etichette = sorted(comuni or set()) + sorted("~" + t for t in almeno)
            if tutti_brutti:
                etichette.append("!volgare")
            if (v.get("etymology_text") or "").startswith("Unadapted borrowing") or any(
                    t.get("name") == "ubor" for t in v.get("etymology_templates", [])):
                etichette.append("!prestito")
            forme, coniug = [], []
            if v.get("pos") in ("noun", "adj"):
                for f in v.get("forms", []):
                    ft = f.get("tags", [])
                    if f.get("form") and ("plural" in ft or "feminine" in ft or "masculine" in ft) and " " not in f["form"]:
                        if f["form"] not in forme:
                            forme.append(f["form"])
            elif v.get("pos") == "verb" and "form-of" not in almeno:
                for f in v.get("forms", []):
                    ft = f.get("tags", [])
                    x = f.get("form") or ""
                    if not x or " " in x or "table-tags" in ft or "inflection-template" in ft or "auxiliary" in ft:
                        continue
                    if x not in coniug:
                        coniug.append(x)
            composto = []
            for s in sensi:
                if "compound-of" in s.get("tags", []):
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
            out.write("\t".join([parola, pulito(v.get("pos")), " | ".join(pulito(x) for x in ipa),
                                 " | ".join(pulito(x) for x in sill), ",".join(etichette),
                                 "|".join(pulito(x) for x in formadi), "|".join(pulito(x) for x in forme),
                                 "|".join(pulito(x) for x in coniug), "|".join(composto)]) + "\n")
            n += 1
    os.replace(ESCI + ".tmp", ESCI)
    print(n, "voci scritte in", ESCI)


if __name__ == "__main__":
    main()
