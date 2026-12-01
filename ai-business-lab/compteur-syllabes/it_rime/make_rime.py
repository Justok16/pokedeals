#!/usr/bin/env python3
"""Genera it_rime/rime_dict.js (dati del rimario) e it_rime/rime_pagine.json (rime già pronte per le pagine statiche).

    python3 it_rime/make_rime.py            # usa i file di it_rime/fonti/
    python3 it_rime/make_rime.py --campione 300 --seme 7   # scrive anche un campione casuale da rileggere

Fonti (vedi LICENZA-DATI.txt):
  fonti/kaikki_it.tsv.gz     estratto del Wiktionary inglese (kaikki.org), prodotto da estrai_kaikki.py
  fonti/frequenze_it.tsv.gz  frequenze di FrequencyWords (OpenSubtitles 2018), ridotte alle parole del Wiktionary

Da dove viene la posizione dell'accento di ogni parola (in ordine di fiducia):
  1. la sillabazione con accento della voce stessa del Wiktionary («tà‧vo‧lo»);
  2. la tavola di coniugazione del verbo di cui la parola è una forma («àbito, abitàvano…»);
  3. il lemma, per plurali e femminili che cambiano solo la vocale finale (amìco → amici);
  4. la forma di base, per i composti con pronome (regalàre → regalarmi) e le forme tronche (amóre → amor).
Le regole 2-4 sono controllate sulle parole che hanno anche la fonte 1: lo script stampa il tasso di accordo.
Nessuna parola entra nei dati con un accento indovinato.
"""
import sys, os, re, gzip, json, math, random, subprocess, collections, hashlib

QUI = os.path.dirname(os.path.abspath(__file__))
FONTI = os.path.join(QUI, "fonti")
ACC = {"à": "a", "è": "e", "é": "e", "ì": "i", "í": "i", "ò": "o", "ó": "o", "ù": "u", "ú": "u"}
VOC = set("aeiou") | set(ACC)
LETTERE = re.compile(r"^[a-zàèéìòóù]+$")
STRANIERE = re.compile(r"[jkwxy]|sh|th|ph|ck|oo|ou$|[^aeiouàèéìòóùnlrsdtm]$|ght|[bcdfgpqtvz]$")
POS_OK = {"noun", "verb", "adj", "adv", "pron", "det", "conj", "prep", "num", "intj", "article", "particle", "contraction"}
# Parole che finiscono per consonante e fanno parte dell'italiano corrente (le altre sono escluse, tranne le forme tronche).
CONSONANTE_OK = set("""il un in con per non del al nel sul dal col ad ed od nord sud est ovest bar film sport gas tram
album autobus bus pullman ribes lapis rebus virus bonus campus corpus humus cactus caos pathos eros
alcol tunnel hotel motel bidet robot deficit ultimatum referendum memorandum lager""".split())
# Lemmi volgari o ingiuriosi esclusi con tutte le loro forme (oltre alle voci che il Wiktionary segna come volgari in ogni senso).
RADICI_ESCLUSE = re.compile(r"^(s|in|ri|stra)?(cazz|minchi|merd|stronz|puttan|mignott|coglion|fott|vaffancul|sborr|pompin|bocchin|"
                            r"froci|ricchion|incul|bagasc|baldracc|sgualdrin|zoccola$|zoccole$|troia$|troie$|troiai|negr[oaie]$|"
                            r"fi[cg]a$|fi[cg]he$|culatton|rottincul|leccacul|paracul|cacasott|pisci(a|o|are|ato|ata|ava|ò|no|amo|ate)$|"
                            r"ca[gc](are|ata|ate|ato|ati|a|o|hi|ano|ava|ò|one|ona|oni)$|terron|crucc[oh]|froc|finocch$|mongoloid|"
                            r"handicappat|storpi|sciancat|ritardat[oaie]$|bastard|scopat[ae]$|trombat[ae]$|seg(a|he)iol|chiavat[ae]$|"
                            r"sega$|seghe$|tett[ae]$|tettin|tetton|culo$|culi$|culon|culett|chiapp|zinn|pisell[oi]$|pisellin|"
                            r"vacca$|vacche$|suca|succhiacazz|porcodd|diopor|madonn)")
# «sega», «vacca», «pisello», «madonna», «bastardo» hanno anche sensi neutri: restano, vedi sotto.
RIAMMESSE = set("""sega seghe vacca vacche pisello piselli pisellino madonna madonne madonnina bastardo bastarda bastardi bastarde
storpio storpia storpi storpie storpiare storpiato ritardato ritardata ritardati ritardate handicappato handicappata handicappati
handicappate sciancato tetto negozio""".split())


def senza(s):
    return "".join(ACC.get(c, c) for c in s)


def marcata(m, parola):
    """Da una forma con accento segnato («tà‧vo‧lo», «àbito») e dalla grafia vera: indice della vocale tonica, o None."""
    m = m.replace("‧", "").replace("-", "").replace(".", "").lower()
    if len(m) != len(parola) or senza(m) != senza(parola):
        return None
    k = [i for i, c in enumerate(m) if c in ACC]
    if k:
        return k[-1]
    v = [i for i, c in enumerate(m) if c in "aeiou"]
    if len(gruppi_vocalici(m)) == 1 and v:                # monosillabo senza accento segnato
        forti = [i for i in v if m[i] in "aeo"]
        return forti[0] if forti else v[-1]
    return None


def gruppi_vocalici(s):
    return re.findall(r"[aeiouàèéìíòóùú]+", s)


def leggi():
    voci = collections.defaultdict(list)
    for riga in gzip.open(os.path.join(FONTI, "kaikki_it.tsv.gz"), "rt", encoding="utf-8"):
        c = riga.rstrip("\n").split("\t")
        c += [""] * (9 - len(c))
        voci[c[0]].append(dict(parola=c[0], pos=c[1], ipa=c[2], sill=[x.strip() for x in c[3].split("|") if x.strip()],
                               tag=set(c[4].split(",")) - {""}, formadi=[x for x in c[5].split("|") if x],
                               forme=[x for x in c[6].split("|") if x], coniug=[x for x in c[7].split("|") if x],
                               composto=[x for x in c[8].split("|") if x]))
    freq = {}
    for riga in gzip.open(os.path.join(FONTI, "frequenze_it.tsv.gz"), "rt", encoding="utf-8"):
        w, n = riga.split("\t")
        freq[w] = int(n)
    return voci, freq


def main():
    voci, freq = leggi()
    print("voci del Wiktionary:", sum(len(v) for v in voci.values()), "parole:", len(voci))

    # ---- tavole di coniugazione: lemma → {forma senza accento: {k}}
    tavole = collections.defaultdict(dict)
    for p, vs in voci.items():
        for v in vs:
            if v["pos"] != "verb" or not v["coniug"]:
                continue
            t = tavole[p]
            for f in v["coniug"]:
                f = f.lower()
                if not LETTERE.match(f) or not any(c in ACC for c in f):
                    continue
                nudo = senza(f)
                candidati = {nudo}
                if f[-1] in ACC:                               # «sarò» si scrive così; «fà» della tavola si scrive «fa»
                    una = sum(1 for c in f if c in VOC) == 1
                    candidati = {nudo[:-1] + f[-1], nudo} if una else {nudo[:-1] + f[-1]}
                for c in candidati:
                    k = marcata(f, c)
                    if k is not None:
                        t.setdefault(c, set()).add(k)

    def trasferisci(lemma, forma, k):
        """L'accento resta sulla stessa vocale se la forma cambia solo dopo la sillaba tonica, a parità di sillabe."""
        if k >= len(forma) or k >= len(lemma) or forma[:k + 1] != lemma[:k + 1]:
            return False
        rl, rf = lemma[k + 1:], forma[k + 1:]
        if not rl:
            return forma == lemma
        if len(rl) == 1 and len(rf) == 1 and rl in "aeio" and rf in "aeio":   # farmacìa → farmacìe, idèa → idèe
            return True
        if not rf or rl[0] != rf[0] or rl[0] in VOC:
            return False
        return len(gruppi_vocalici(rl)) == len(gruppi_vocalici(rf))

    def accenti_voce(v):
        ks = set()
        for s in v["sill"]:
            k = marcata(s, v["parola"])
            if k is not None:
                ks.add(k)
        return ks

    def accenti_lemma(lemma, pos):
        ks = set()
        for v in voci.get(lemma, ()):
            if v["pos"] in pos:
                ks |= accenti_voce(v)
        return ks

    letture = collections.defaultdict(set)                # parola → {k}
    origine = {}                                          # (parola, k) → regola
    sillabe_w = {}                                        # (parola, k) → numero di sillabe secondo il Wiktionary
    proprie = set()                                       # parole con almeno una voce che porta l'accento
    controllo = collections.Counter()
    diversi = []

    def derivati(p, v):
        """Accenti della voce v dedotti dalle regole 2-4: {k: regola}."""
        out = {}
        if v["pos"] == "verb":
            for lemma in v["formadi"] + ([p] if v["coniug"] else []):
                for k in tavole.get(lemma, {}).get(p, ()):
                    out.setdefault(k, "coniugazione")
        if v["pos"] in ("noun", "adj") and "~form-of" in v["tag"]:
            for lemma in v["formadi"]:
                ks = accenti_lemma(lemma, ("noun", "adj"))
                if len(ks) == 1:
                    k = next(iter(ks))
                    if trasferisci(lemma, p, k):
                        out.setdefault(k, "plurale/femminile")
        for b in v["composto"]:
            inf = b.startswith("inf:")
            b = b[4:] if inf else b
            if not LETTERE.match(b):                       # «di'», «da'»: le voci hanno già il loro accento
                continue
            ks = accenti_lemma(b, ("verb",)) if inf else letture.get(b, set())
            if len(ks) == 1:
                k = next(iter(ks))
                if k < len(p) and p[:k + 1] == senza(b[:k + 1]) and len(p) >= len(b):
                    out.setdefault(k, "composto con pronome")
        if "~apocopic" in v["tag"] or "apocopic" in v["tag"]:
            for b in v["formadi"]:
                ks = letture.get(b, set())
                if len(ks) == 1:
                    k = next(iter(ks))
                    if k < len(p) and b.startswith(p) and len(b) - len(p) <= 2:
                        out.setdefault(k, "forma tronca")
        return out

    for giro in range(3):                                  # tre giri: «portarmeli» dipende da «portarmi»
        for p, vs in voci.items():
            if not LETTERE.match(p):
                continue
            for v in vs:
                if v["pos"] == "name":
                    continue
                sue = accenti_voce(v)
                der = derivati(p, v)
                if sue:
                    proprie.add(p)
                    if giro == 2:
                        for k, regola in der.items():
                            ok = k in sue
                            controllo[regola + (" ok" if ok else " DIVERSO")] += 1
                            if not ok:
                                diversi.append("%s\t%s\t%s\tderivato %d\tvoce %s" % (regola, p, v["pos"], k, sorted(sue)))
                    # Voce di una forma verbale in disaccordo con la tavola del suo verbo, che dà un solo accento:
                    # vale la tavola (registràte, avevàte: le voci sbagliano più spesso delle tavole).
                    tav = [k for k, r in der.items() if r == "coniugazione"]
                    if len(tav) == 1 and tav[0] not in sue and v["formadi"]:
                        letture[p].add(tav[0])
                        origine.setdefault((p, tav[0]), "coniugazione")
                    else:
                        for s in v["sill"]:
                            k = marcata(s, p)
                            if k is not None:
                                letture[p].add(k)
                                origine[(p, k)] = "voce"
                                sillabe_w[(p, k)] = s.count("\u2027") + 1
                    for k, regola in der.items():          # fèrmati accanto a fermàti
                        if regola == "composto con pronome" and k not in letture[p]:
                            letture[p].add(k)
                            origine[(p, k)] = regola
                else:
                    for k, regola in der.items():
                        if k not in letture[p]:
                            letture[p].add(k)
                            origine[(p, k)] = regola
    letture = {p: ks for p, ks in letture.items() if ks}
    print("parole con accento nella voce stessa:", len(proprie), " parole con almeno un accento:", len(letture))
    print("controllo delle regole sulle voci che portano anche il proprio accento:")
    for r, n in sorted(controllo.items()):
        print("   %-32s %d" % (r, n))
    with open(os.path.join(QUI, "controllo_regole.tsv"), "w", encoding="utf-8") as f:
        f.write("\n".join(diversi) + "\n")

    # ---- pulizia
    scarti = collections.Counter()
    volgari = set()
    for p, vs in voci.items():
        if any("!volgare" in v["tag"] for v in vs) or (RADICI_ESCLUSE.match(p) and p not in RIAMMESSE):
            volgari.add(p)
    for p, vs in voci.items():                                # le forme di un lemma volgare
        if p not in RIAMMESSE and any(l in volgari and l not in RIAMMESSE for v in vs for l in v["formadi"]) and all(
                v["formadi"] for v in vs):
            volgari.add(p)

    def ammessa(p):
        vs = [v for v in voci[p] if v["pos"] != "name"]
        if not LETTERE.match(p):
            return "caratteri"
        if any(c in ACC for c in p[:-1]):
            return "accento interno"
        if not any(c in VOC for c in p):
            return "senza vocale"
        if len(p) == 1 and p not in "aeioè":
            return "lettera"
        if not vs or not any(v["pos"] in POS_OK for v in vs):
            return "categoria"
        vs = [v for v in vs if v["pos"] in POS_OK]
        if p in volgari:
            return "volgare"
        if all("!prestito" in v["tag"] for v in vs):
            return "prestito"
        tronca = any("apocopic" in v["tag"] or "~apocopic" in v["tag"] for v in vs)
        if p[-1] not in VOC and p not in CONSONANTE_OK and not tronca:
            return "finale in consonante"
        if re.search(r"[jkwxy]|sh|th|ph|ck|oo|ee$|[^c]h[^aeiouàèéìòóù]|^h[^aoi]|q[^u]|[^aeiou]{5}", p) and p not in ("idee", "ree", "dee", "nee", "moschee", "trincee", "orchidee", "assemblee", "maree", "contee", "linee", "aree", "epopee", "cornee", "odissee", "diarree", "livree", "europee", "ebree", "plebee", "pigmee", "atee"):
            if not re.search(r"ee$", p) or p not in freq:
                return "grafia straniera"
        if all(v["tag"] & {"abbreviation", "initialism", "acronym"} and not (v["tag"] & {"apocopic", "~apocopic"}) for v in vs):
            return "sigla"
        if all(v["tag"] & {"misspelling", "~misspelling", "nonstandard", "dialectal"} for v in vs):
            return "errore o dialetto"
        f = freq.get(p, 0)
        vecchia = all(v["tag"] & {"obsolete", "archaic", "dated", "rare", "regional", "uncommon"} for v in vs)
        if vecchia and f < 20 and not any(v["tag"] & {"poetic", "literary"} for v in vs):
            return "antica o rara"
        if tronca and f < 5:
            return "forma tronca rara"
        if f < 5:
            # parola rara nei sottotitoli: resta solo un lemma (non una forma flessa) con l'accento nella voce stessa
            lemma = any(not v["formadi"] and v["sill"] for v in vs)
            if not lemma or f < 1:
                return "troppo rara"
        return ""

    if "--soglie" in sys.argv:
        cl = collections.Counter()
        for p in letture:
            f = freq.get(p, 0)
            vs = [v for v in voci[p] if v["pos"] in POS_OK]
            lemma = any(not v["formadi"] and v["sill"] for v in vs)
            b = "0" if f == 0 else "1" if f == 1 else "2" if f == 2 else "3-4" if f < 5 else "5-9" if f < 10 else "10-19" if f < 20 else "20+"
            cl[("lemma" if lemma else "forma", b)] += 1
        for c in sorted(cl):
            print("   ", c, cl[c])
    scelte = {}
    elenco_scarti = {}
    for p in letture:
        perche = ammessa(p)
        if perche:
            scarti[perche] += 1
            elenco_scarti.setdefault(perche, []).append(p)
            continue
        scelte[p] = sorted(letture[p])
    print("scartate:", dict(scarti.most_common()))
    if "--elenchi" in sys.argv:
        with open(os.path.join(QUI, "elenchi_controllo.txt"), "w", encoding="utf-8") as f:
            for perche, ps in elenco_scarti.items():
                if perche == "troppo rara":
                    continue
                ps.sort(key=lambda p: -freq.get(p, 0))
                f.write("## SCARTATE: %s (%d)\n%s\n\n" % (perche, len(ps), " ".join(ps[:700])))
            cons = sorted((p for p in scelte if p[-1] not in VOC), key=lambda p: -freq.get(p, 0))
            f.write("## AMMESSE che finiscono per consonante (%d)\n%s\n\n" % (len(cons), " ".join(cons)))
            dub = sorted((p for p in scelte if any(v["tag"] & {"~vulgar", "~offensive", "~derogatory", "~slur", "~pejorative"} for v in voci[p])),
                         key=lambda p: -freq.get(p, 0))
            f.write("## AMMESSE con almeno un senso volgare o spregiativo (%d)\n%s\n\n" % (len(dub), " ".join(dub)))
    print("parole scelte:", len(scelte), " letture:", sum(len(k) for k in scelte.values()),
          " con più di un accento:", sum(1 for k in scelte.values() if len(k) > 1))
    fonte = collections.Counter()
    for p, ks in scelte.items():
        fonte[origine.get((p, ks[0]), "?")] += 1
    print("fonte dell'accento:", dict(fonte))

    # ---- sillabe: confronto tra il motore (sillabe.js con l'accento) e il Wiktionary
    coppie = [(p, k) for p in sorted(scelte) for k in scelte[p]]
    js = ("const R=require(%s);const c=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "process.stdout.write(JSON.stringify(c.map(x=>R.dividi(x[0],x[1]).n)))" % json.dumps(os.path.join(QUI, "rimario.js")))
    conti = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(coppie), capture_output=True, text=True, check=True).stdout)
    correzioni = {}
    for (p, k), n in zip(coppie, conti):
        w = sillabe_w.get((p, k))
        if w and w != n and w < 10:
            correzioni[(p, k)] = w
    print("conteggio delle sillabe diverso dal Wiktionary (corretto nei dati):", len(correzioni), "su", len(coppie))

    # ---- scrittura
    def fascia(p):
        return min(25, int(round(math.log2(freq.get(p, 0) + 1))))

    gruppi = collections.defaultdict(list)
    for p, k in coppie:
        gruppi[p[k:]].append((p[:k], fascia(p), correzioni.get((p, k), "")))
    righe = []
    for coda in sorted(gruppi):
        voci_g = sorted(gruppi[coda], key=lambda x: (-x[1], x[0]))
        righe.append(coda + ":" + "".join("%s%s%s" % (pre, chr(65 + f), n) for pre, f, n in voci_g))
    rime = "\n".join(righe)
    impronta = hashlib.sha256(rime.encode("utf-8")).hexdigest()
    dati = {"versione": 1, "parole": len(scelte), "letture": len(coppie), "impronta": impronta[:16], "rime": rime}
    testa = ("/* Rimario italiano: parole, posizione dell'accento tonico e frequenza.\n"
             "   Accenti e sillabazioni: Wiktionary (en.wiktionary.org), estratto da kaikki.org con wiktextract. CC BY-SA 4.0.\n"
             "   Frequenze: FrequencyWords di Hermit Dave (OpenSubtitles 2018). CC BY-SA 4.0.\n"
             "   Questo file è un'opera derivata, distribuita con la stessa licenza CC BY-SA 4.0: vedi LICENZA-DATI.txt.\n"
             "   Generato da make_rime.py: non modificare a mano. */\n")
    corpo = testa + "(function(r){var d=" + json.dumps(dati, ensure_ascii=False, separators=(",", ":")) + \
        ";if(r.Rimario&&r.Rimario.carica)r.Rimario.carica(d);else r.RIME_DATI=d;})(typeof window!==\"undefined\"?window:this);\n"
    with open(os.path.join(QUI, "rime_dict.js"), "w", encoding="utf-8") as f:
        f.write(corpo)
    grezzo = len(corpo.encode("utf-8"))
    gz = len(gzip.compress(corpo.encode("utf-8"), 9))
    print("rime_dict.js: %d byte, gzip -9: %d byte, gruppi di rima: %d" % (grezzo, gz, len(gruppi)))
    with open(os.path.join(QUI, "rime_stat.json"), "w", encoding="utf-8") as f:
        json.dump({"parole": len(scelte), "letture": len(coppie), "omografi": sum(1 for k in scelte.values() if len(k) > 1),
                   "byte": grezzo, "gzip": gz, "impronta": impronta[:16], "fonte": dict(fonte),
                   "controllo": dict(controllo), "scarti": dict(scarti), "sillabe_corrette": len(correzioni)}, f, ensure_ascii=False, indent=1)

    if "--campione" in sys.argv:
        n = int(sys.argv[sys.argv.index("--campione") + 1])
        seme = int(sys.argv[sys.argv.index("--seme") + 1]) if "--seme" in sys.argv else 1
        rnd = random.Random(seme)
        camp = rnd.sample(coppie, n)
        with open(os.path.join(QUI, "campione_%d_seme%d.tsv" % (n, seme)), "w", encoding="utf-8") as f:
            for p, k in camp:
                segnata = p[:k] + {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù"}.get(p[k], p[k]).upper() + p[k + 1:]
                f.write("%s\t%s\t%d\t%s\n" % (p, segnata, freq.get(p, 0), origine.get((p, k), "?")))
        print("campione scritto:", n, "parole, seme", seme)


if __name__ == "__main__":
    main()
