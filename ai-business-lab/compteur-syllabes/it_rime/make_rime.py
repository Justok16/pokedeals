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
  4. la forma di base, per i composti con pronome (regalàre → regalarmi) e le forme tronche (amóre → amor);
  5. un suffisso con accento fisso (-zióne, -ménto, -àbile…), solo per i lemmi senza pronuncia e solo se il suffisso,
     misurato sulle parole della fonte 1, è giusto almeno 998 volte su 1000.
Le regole 2-5 sono controllate sulle parole che hanno anche la fonte 1: lo script stampa il tasso di accordo.
Nessuna parola entra nei dati con l'accento «di default» sulla penultima.
"""
import sys, os, re, gzip, json, math, random, subprocess, collections, hashlib

QUI = os.path.dirname(os.path.abspath(__file__))
FONTI = os.path.join(QUI, "fonti")
ACC = {"à": "a", "è": "e", "é": "e", "ì": "i", "í": "i", "ò": "o", "ó": "o", "ù": "u", "ú": "u"}
VOC = set("aeiou") | set(ACC)
LETTERE = re.compile(r"^[a-zàèéìòóù]+$")
POS_OK = {"noun", "verb", "adj", "adv", "pron", "det", "conj", "prep", "num", "intj", "article", "particle", "contraction"}
# Parole che finiscono per consonante e fanno parte dell'italiano corrente (le altre sono escluse, tranne le forme tronche).
CONSONANTE_OK = set("""il un in con per non del al nel sul dal col ad ed od bel don nord sud est ovest bar film sport gas tram
album autobus bus pullman ribes lapis rebus virus bonus caos alcol tunnel hotel motel robot deficit referendum computer test
club camion garage quiz stop stress record tennis basket poker laser monitor radar sponsor slogan relax neon clacson valzer
pancreas iris amen gol tic smog zar elisir idem""".split())
# Parole delle pagine statiche «rime con …» (poesia, canzoni, auguri). Una pagina esiste solo con almeno 15 rime perfette.
PAGINE = """amore cuore vita mare sole luna cielo notte giorno tempo mondo stella stelle fiore vento sogno sogni anima occhi mano mani
casa terra strada viaggio dolore felicità libertà verità città bellezza speranza paura guerra pace morte gioia bacio donna uomo
mamma madre padre figlio amico amici natale estate inverno primavera pioggia neve fuoco acqua luce voce canzone musica poesia
parole silenzio pensiero ricordo sorriso lacrime bambino auguri compleanno scuola lavoro festa niente sempre mai ancora te me
noi così perché più tu lei io bene male bello bella grande vero fine storia destino fortuna follia magia nostalgia allegria
fantasia ragione passione emozione colore calore signore onore tesoro oro sera domani oggi anni vino cammino giardino mattino
rosa cosa sposa sposi matrimonio pensione nonna nonno papà sorella fratello maestra pasqua età amicizia poeta eterno""".split()
# Omografi frequenti: la lettura da proporre per prima, quando la regola generale (lemma, poi accento più vicino alla fine)
# sceglierebbe quella meno comune.
LETTURE_PRINCIPALI = """bàcio pànico tragèdia tragèdie mòbili ìndica ìndicano colònia ètero giùdici vàlida ìntimi ìntima vìgili
malvàgia fìschio spìccioli elèttrici esèrciti pìcchio dècima cesàreo rètina trànsito màrtiri mìcrobi còniugi ìndici monòtono
dècadi manéggio àrbitri tèrmite rèduci abbàglio cònsoli àloe nàufraghi dèvia càpita desìdero contìnuano dèmoni àgita àgiti
ìncubi rìdono sànguina esèrcita vòmita vòmiti esàmini esàmino drùidi dècimi vìoli bàzzica cómpito àmbito nèttare""".replace("ó", "ò")
# Forme tronche che nei sottotitoli sono soprattutto nomi propri o parole straniere: escluse.
TRONCHE_ESCLUSE = set("colin levin rubin lavin ballin mangin duran baran aran terran segan vagan cavan molin riser haver com el".split())
# Parole volgari o ingiuriose escluse con tutte le loro forme (oltre alle voci che il Wiktionary segna come volgari in ogni senso).
RADICI_ESCLUSE = re.compile(
    r"cazz|minchi|merd|stronz|puttan|mignott|coglion|vaffancul|affancul|sborr|pompin|bocchin|ricchion|orecchion[ei]$|"
    r"^s?fott|^(in|s)?cul(o|i|on[ei]|ett[oi]|atton[ei])$|^incul(?!c)|rottincul|leccacul|paracul|bagasc|baldracc|sgualdrin|"
    r"^zoccol[ae]$|^troi[ae]$|^troiai|^negr(o|a|i|e|ett[oaie]|on[ei])$|^(stra)?fi[cg](a|he)$|^froc|^checc(a|he)$|"
    r"^pisci(are|arsi|ata|ate|atoio|o|a)$|^ca[gc](are|arsi|ata|ate|one|ona|oni|arella)$|^cagotto$|^terron|^crucc(o|a|hi|he)$|^polenton|"
    r"^mongoloid|^segaiol|^chiapp[ae]$|^zinn[ae]$|^zizz[ae]$|^tett(a|e|ina|ine|ona|one)$|^suc(a|are|ato)$|^pipp(a|e)$|"
    r"^trombare$|^chiavare$|^ciul|^ingropp|^sgrillett|^barzott|^travon|^pecorina$|^mona$|^putta$|^pott[ae]$|^belin|^cinegr|^baluba|"
    r"^fregn|^maial(a|ata|ate)$|^top(a|e)$|^pisellat|^mangiafagioli$|^scoregg|^scorregg|^arrap|^sputtan|^gnocc(a|he)$")
# Parole straniere o sbagliate sfuggite ai filtri, viste rileggendo i campioni.
ESCLUSE_A_MANO = re.compile(r"^(die|galgo|bato|flambo|xero|xeri|amba|areonautic.*|googl.*|gore|fore|flore|stevie|lugo|vore|zann(o|i|a|ino|ano))$")
RIAMMESSE = set("cazzuola cazzuole cavolo cavoli caspita maiale maiali".split())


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
        if forti:
            return forti[0]
        if len(v) == 2 and m[v[0]] == "u" and m[v[1]] == "i" and m[v[0] - 1:v[0]] not in ("q", "g"):
            return v[0]                                    # lui, cui, fui (ma qui, guì-)
        return v[-1]
    return None


def gruppi_vocalici(s):
    return re.findall(r"[aeiouàèéìíòóùú]+", s)


def leggi():
    voci = collections.defaultdict(list)
    for riga in gzip.open(os.path.join(FONTI, "kaikki_it.tsv.gz"), "rt", encoding="utf-8"):
        c = riga.rstrip("\n").split("\t")
        c += [""] * (9 - len(c))
        voci[c[0]].append(dict(parola=c[0], pos=c[1], ipa=c[2], sill=[y.strip() for x in c[3].split("|") for y in x.split(",") if y.strip()],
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

    # ---- voci con la pronuncia (IPA) ma senza sillabazione: «non», «qui», «cieco». L'accento si ricava dall'IPA
    # solo se il motore delle sillabe trova una sola vocale compatibile (stesso numero di sillabe, stessa sillaba, stessa vocale).
    richieste = []
    for p, vs in voci.items():
        if not LETTERE.match(p):
            continue
        for i, v in enumerate(vs):
            if v["pos"] == "name" or v["sill"] or not v["ipa"]:
                continue
            ipa = v["ipa"].split("|")[0].split("{")[0].strip().strip("/")
            if not ipa or " " in ipa or "(" in ipa:
                continue
            sil = [x for x in ipa.replace("ˌ", ".").replace("‿", "").replace("ˈ", ".ˈ").split(".") if x]
            ton = [j for j, x in enumerate(sil) if x.startswith("ˈ")]
            if len(ton) != 1 and len(sil) != 1:
                continue
            t = ton[0] if ton else 0
            voc = [c for c in sil[t] if c in "aeiouɛɔ"]
            if len(voc) != 1:
                continue
            richieste.append([p, i, len(sil), t, {"ɛ": "e", "ɔ": "o"}.get(voc[0], voc[0])])
    js = """
const R=require(%s);const out=[];
for(const [p,i,n,t,v] of JSON.parse(require('fs').readFileSync(0,'utf8'))){
  const ok=[];
  for(let k=0;k<p.length;k++){
    const c={"à":"a","è":"e","é":"e","ì":"i","ò":"o","ó":"o","ù":"u"}[p[k]]||p[k];
    if(c!==v) continue;
    const d=R.dividi(p,k);
    if(d.n===n&&d.tonica===t&&R.principale(R.accenta(d.sillabe[d.tonica],k-d.sillabe.slice(0,d.tonica).join("").length))===k-d.sillabe.slice(0,d.tonica).join("").length) ok.push(k);
  }
  if(ok.length===1) out.push([p,i,ok[0]]);
}
process.stdout.write(JSON.stringify(out));
""" % json.dumps(os.path.join(QUI, "rimario.js"))
    trovati = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(richieste), capture_output=True, text=True, check=True).stdout)
    for p, i, k in trovati:
        voci[p][i]["ipa_k"] = k
    print("voci senza sillabazione con accento ricavato dall'IPA:", len(trovati), "su", len(richieste))
    # preposizioni articolate: l'accento è sulla prima vocale (délla, nélla, sùlla)
    ARTICOLATE = ("del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella nei "
                  "negli nelle sul sullo sulla sui sugli sulle col coi pel pei").split()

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
        if v["parola"][-1] in ACC:                         # accento scritto alla fine: la tonica è l'ultima vocale
            return {len(v["parola"]) - 1}
        if not ks and "ipa_k" in v:
            ks.add(v["ipa_k"])
        if not ks and v["parola"] in ARTICOLATE and v["pos"] in ("contraction", "prep", "article"):
            ks.add(min(i for i, c in enumerate(v["parola"]) if c in VOC))
        return ks

    def accenti_lemma(lemma, pos):
        ks = set()
        for v in voci.get(lemma, ()):
            if v["pos"] in pos:
                ks |= accenti_voce(v)
        if not ks:                                         # lemma che è a sua volta una forma (rimasto, seduto)
            ks = set(letture.get(lemma, ()))
        return ks

    FLESSE = ("noun", "adj", "pron", "det", "num")
    PRONOMI = ("mi", "ti", "si", "ci", "vi", "lo", "la", "li", "le", "ne", "gli", "melo", "mela", "meli", "mele", "mene", "telo",
               "tela", "teli", "tele", "tene", "selo", "sela", "seli", "sele", "sene", "celo", "cela", "celi", "cele", "cene",
               "velo", "vela", "veli", "vele", "vene", "glielo", "gliela", "glieli", "gliele", "gliene")
    tutte_le_tavole = collections.defaultdict(set)         # forma → {k} in tutte le tavole
    for t in tavole.values():
        for f, ks in t.items():
            tutte_le_tavole[f] |= ks

    def verbo_di_base(lemma):
        """calmarsi → calmare, sedersi → sedere, porsi → porre"""
        if lemma.endswith("si"):
            for b in (lemma[:-2] + "e", lemma[:-2] + "re"):
                if b in tavole:
                    return b
        return None

    # ---- suffissi con accento fisso (per i lemmi senza pronuncia: «traduzione», «armadietto»).
    # Ogni suffisso è misurato sulle parole che hanno l'accento nella propria voce: resta solo se è giusto almeno 998 volte su 1000.
    CANDIDATI = {"zione": 3, "zioni": 3, "sione": 3, "sioni": 3, "mento": 4, "menti": 4, "tore": 3, "tori": 3, "trice": 3, "trici": 3,
                 "ezza": 4, "ezze": 4, "etto": 4, "etta": 4, "etti": 4, "ette": 4, "ismo": 4, "ista": 4, "isti": 4, "iste": 4,
                 "abile": 5, "abili": 5, "ibile": 5, "ibili": 5, "issimo": 6, "issima": 6, "issimi": 6, "issime": 6, "aggio": 5,
                 "anza": 4, "enza": 4, "oso": 3, "osa": 3, "osi": 3, "ose": 3, "ale": 3, "ali": 3, "ina": 3, "ura": 3, "ata": 3,
                 "eria": 2, "ello": 4, "ella": 4, "one": 3, "oni": 3, "ivo": 3, "iva": 3, "ante": 4, "ente": 4}
    conta = {s: [0, 0] for s in CANDIDATI}
    for p, vs in voci.items():
        if not LETTERE.match(p):
            continue
        ks = set()
        for v in vs:
            if v["pos"] in ("noun", "adj"):
                for s in v["sill"]:
                    k = marcata(s, p)
                    if k is not None:
                        ks.add(k)
        if not ks:
            continue
        for s, dist in CANDIDATI.items():
            if p.endswith(s) and len(p) > len(s) + 1:
                conta[s][0] += 1
                conta[s][1] += all(k == len(p) - dist for k in ks)
    SUFFISSI_SICURI = {}
    print("suffissi con accento fisso (giuste / misurate):")
    for s in sorted(CANDIDATI, key=lambda x: (-len(x), x)):
        n, ok = conta[s]
        tieni = n >= 100 and ok / n >= 0.998
        if tieni:
            SUFFISSI_SICURI[s] = CANDIDATI[s]
        print("   -%-7s %5d / %5d  %.2f%%  %s" % (s, ok, n, 100.0 * ok / max(n, 1), "usato" if tieni else "scartato"))

    letture = collections.defaultdict(set)                # parola → {k}
    origine = {}                                          # (parola, k) → regola
    sillabe_w = {}                                        # (parola, k) → numero di sillabe secondo il Wiktionary
    proprie = set()                                       # parole con almeno una voce che porta l'accento
    di_lemma = set()                                      # (parola, k) dati dalla voce di un lemma, non di una forma flessa
    controllo = collections.Counter()
    diversi = []

    def derivati(p, v):
        """Accenti della voce v dedotti dalle regole 2-4: {k: regola}."""
        out = {}
        if v["pos"] == "verb":
            for lemma in v["formadi"] + ([p] if v["coniug"] else []):
                for k in tavole.get(lemma, {}).get(p, ()):
                    out.setdefault(k, "coniugazione")
            for lemma in v["formadi"]:                         # forme dei verbi riflessivi: sièditi, calmàndosi
                b = verbo_di_base(lemma)
                if not b:
                    continue
                for pr in PRONOMI:
                    if p.endswith(pr) and len(p) > len(pr) + 1:
                        tema = p[:-len(pr)]
                        for cand in (tema, tema + "e", tema[:-1] if tema[-1:] == pr[:1] else tema):   # siedi+ti, calmar(e)+si, dam+mi
                            ks = tavole[b].get(cand, ())
                            if len(ks) == 1:
                                k = next(iter(ks))
                                if k < len(tema):
                                    out.setdefault(k, "composto con pronome")
            if not v["formadi"] and not v["coniug"] and not v["composto"] and len(tutte_le_tavole.get(p, ())) == 1:
                out.setdefault(next(iter(tutte_le_tavole[p])), "coniugazione")   # voce senza lemma: forma presente in una tavola
        flessa = v["pos"] in FLESSE or (v["pos"] == "verb" and not out)
        if flessa and "~form-of" in v["tag"]:
            for lemma0 in v["formadi"]:
                for lemma in lemma0.split(" and "):
                    if v["pos"] == "verb" and lemma in tavole:   # mai dall'infinito: prèndere non dice nulla su prendéte
                        continue
                    ks = accenti_lemma(lemma, FLESSE + ("verb",) if v["pos"] == "verb" else FLESSE)
                    if len(ks) == 1:
                        k = next(iter(ks))
                        if trasferisci(lemma, p, k):
                            out.setdefault(k, "plurale/femminile")
        if v["pos"] == "verb" and p.endswith("si") and not v["sill"]:      # muoversi, preoccuparsi
            b = verbo_di_base(p)
            ks = accenti_lemma(b, ("verb",)) if b else set()
            if len(ks) == 1:
                k = next(iter(ks))
                if k < len(p) - 2 and p[:k + 1] == b[:k + 1]:
                    out.setdefault(k, "composto con pronome")
        if v["pos"] == "adv" and p.endswith("mente") and len(p) > 7:           # avverbi in -mente: -ménte
            out.setdefault(len(p) - 4, "suffisso")
        elif v["pos"] in ("noun", "adj") and not v["formadi"]:
            for suff, dist in SUFFISSI_SICURI.items():
                if p.endswith(suff) and len(p) > len(suff) + 1:
                    out.setdefault(len(p) - dist, "suffisso")
                    break
        for b in v["composto"]:
            inf = b.startswith("inf:")
            b = b[4:] if inf else b
            if b in ("da'", "di'", "fa'", "sta'", "va'"):  # dammi, dimmi, fammi, stammi, vacci
                k = len(b) - 2
                if p[:k + 1] == b[:k + 1]:
                    out.setdefault(k, "composto con pronome")
                continue
            if not LETTERE.match(b):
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
        if p[-1] in ACC:
            out = {k: r for k, r in out.items() if k == len(p) - 1}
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
                        for k in sue:
                            letture[p].add(k)
                            origine[(p, k)] = "voce"
                            if not v["formadi"]:
                                di_lemma.add((p, k))
                        for s in v["sill"]:
                            k = marcata(s, p)
                            if k is not None:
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
    # femminili e plurali elencati nella voce del lemma (maèstro → maestra) quando la loro voce non dice nulla
    for p, vs in voci.items():
        for v in vs:
            if v["pos"] in FLESSE and v["forme"]:
                ks = accenti_voce(v)
                if len(ks) == 1:
                    k = next(iter(ks))
                    for f in v["forme"]:
                        if LETTERE.match(f) and f[-1] not in ACC and f in voci and not letture.get(f) and trasferisci(p, f, k):
                            letture[f].add(k)
                            origine[(f, k)] = "plurale/femminile"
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
        buone = [v for v in vs if v["pos"] in POS_OK]
        segnata = buone and all("!volgare" in v["tag"] for v in buone) and any(v["tag"] & {"~vulgar", "~slur"} for v in buone)
        if (segnata or RADICI_ESCLUSE.search(p)) and p not in RIAMMESSE:
            volgari.add(p)
    for p, vs in voci.items():                                # le forme di un lemma volgare
        buone = [v for v in vs if v["pos"] in POS_OK]
        if buone and p not in RIAMMESSE and all(any(l in volgari for l in v["formadi"]) for v in buone):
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
        if ESCLUSE_A_MANO.match(p):
            return "esclusa a mano"
        tronca = any("apocopic" in v["tag"] or "~apocopic" in v["tag"] for v in vs)
        f = freq.get(p, 0)
        if p[-1] not in VOC and p not in CONSONANTE_OK:
            if not tronca or p[-1] not in "lnrm" or p[-2] not in VOC or p in TRONCHE_ESCLUSE:
                return "finale in consonante"
            if f < 20:
                return "forma tronca rara"
        elif all("!prestito" in v["tag"] for v in vs) and p not in CONSONANTE_OK:
            return "prestito"
        if re.search(r"[jkwy]|sh|th|ph|ck|[^c]h[^aeiouàèéìòóù]|^h[^aoi]|q[^uq]|[^aeiou]{5}", p):
            return "grafia straniera"
        if all(v["tag"] & {"initialism", "acronym"} for v in vs):
            return "sigla"
        if all(v["tag"] & {"misspelling", "~misspelling", "nonstandard", "dialectal"} for v in vs):
            return "errore o dialetto"
        vecchia = all((v["tag"] & {"obsolete", "archaic", "dated"}) or ("rare" in v["tag"] and f < 5) for v in vs)
        if vecchia and f < 20 and not any(v["tag"] & {"poetic", "literary"} for v in vs):
            return "antica o rara"
        if f < 8:
            # parola rara nei sottotitoli: resta solo un lemma (non una forma flessa) con l'accento nella voce stessa
            lemma = any(not v["formadi"] and v["sill"] for v in vs)
            if not lemma or f < 2 or vecchia:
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
    js = ("const R=require(%s);const c=JSON.parse(require('fs').readFileSync(0,'utf8'));"
          "process.stdout.write(JSON.stringify(c.filter(x=>R.dividi(x[0],x[1],x[2]).incerta).map(x=>x[0])))" % json.dumps(os.path.join(QUI, "rimario.js")))
    incerte = json.loads(subprocess.run(["node", "-e", js], input=json.dumps([[p, k, n] for (p, k), n in correzioni.items()]),
                                        capture_output=True, text=True, check=True).stdout)
    # Dove il motore non sa riprodurre la divisione del Wiktionary (à-tri-o, a-bì-tu-a: iati dopo un gruppo di consonanti,
    # che la grammatica scolastica non divide: a-trio) si tiene il conteggio del motore, come negli altri strumenti del sito.
    print("   di cui lasciate al motore (iati del tipo à-tri-o, che la divisione scolastica non fa):", len(incerte), incerte[:12])
    via = set(incerte)
    correzioni = {pk: n for pk, n in correzioni.items() if pk[0] not in via}

    # ---- scrittura
    def fascia(p):
        return min(25, int(round(math.log2(freq.get(p, 0) + 1))))

    # Parole con più letture (àncora / ancóra): la lettura principale tiene la classe di frequenza della parola, le altre
    # scendono di una classe, così lo strumento propone per prima la più probabile. Principale = data dalla voce di un
    # lemma (sùbito avverbio, non subìto participio); a parità, quella con l'accento più vicino alla fine (piana).
    secondarie = set()
    pari = []
    PRINCIPALI = {senza(w): next(i for i, c in enumerate(w) if c in ACC) for w in LETTURE_PRINCIPALI.split()}
    for p, ks in scelte.items():
        if len(ks) > 1:
            ordinati = sorted(ks, key=lambda k: ((p, k) not in di_lemma, -k))
            prima = ordinati[0]
            if p in PRINCIPALI and PRINCIPALI[p] in ks:
                prima = PRINCIPALI[p]
            elif len(ordinati) > 1 and ((p, ordinati[0]) in di_lemma) == ((p, ordinati[1]) in di_lemma):
                pari.append((freq.get(p, 0), p, ordinati))
            secondarie |= {(p, k) for k in ks if k != prima}
    if "--pari" in sys.argv:
        pari.sort(reverse=True)
        print("omografi senza lettura principale certa:", len(pari))
        print(" ".join("%s:%s" % (p, "/".join(p[:k] + p[k].upper() + p[k + 1:] for k in ks)) for f, p, ks in pari[:int(sys.argv[sys.argv.index("--pari") + 1])]))
    gruppi = collections.defaultdict(list)
    for p, k in coppie:
        f = fascia(p)
        gruppi[p[k:]].append((p[:k], max(0, f - 1) if (p, k) in secondarie else f, correzioni.get((p, k), "")))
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
                   "controllo": dict(controllo), "scarti": dict(scarti), "sillabe_corrette": len(correzioni), "sillabe_lasciate_al_motore": len(incerte)}, f, ensure_ascii=False, indent=1)

    # ---- rime già pronte per le pagine statiche (calcolate dal motore vero, rimario.js)
    js = """
const R=require(%s);R.carica(require(%s).RIME_DATI);
const out=[];
for(const w of JSON.parse(require('fs').readFileSync(0,'utf8'))){
  const l=R.letture(w)[0]; if(!l||!l.noto) continue;
  const g=R.rime(l.chiave,l.parola), a=R.assonanze(l.chiave,l.parola);
  out.push({parola:l.parola,k:l.k,sillabe:l.sillabe,tonica:l.tonica,tipo:l.tipo,chiave:l.chiave,
    totale:g.reduce((s,x)=>s+x.parole.length,0),
    gruppi:g.map(x=>({n:x.n,totale:x.parole.length,parole:x.parole.slice(0,60).map(v=>v.p)})),
    assonanze:a.slice(0,40).map(v=>v.p),totaleAssonanze:a.length});
}
process.stdout.write(JSON.stringify(out));
""" % (json.dumps(os.path.join(QUI, "rimario.js")), json.dumps(os.path.join(QUI, "rime_dict.js")))
    pagine = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(PAGINE), capture_output=True, text=True, check=True).stdout)
    buone = [x for x in pagine if x["totale"] >= 15]
    print("pagine «rime con»: %d parole proposte, %d trovate, %d con almeno 15 rime perfette" % (len(PAGINE), len(pagine), len(buone)))
    print("   escluse:", [x["parola"] + ":" + str(x["totale"]) for x in pagine if x["totale"] < 15],
          [w for w in PAGINE if w not in {x["parola"] for x in pagine}])
    with open(os.path.join(QUI, "rime_pagine.json"), "w", encoding="utf-8") as f:
        json.dump({"impronta": impronta[:16], "parole": len(scelte), "pagine": buone}, f, ensure_ascii=False, separators=(",", ":"))

    if "--campione" in sys.argv:
        n = int(sys.argv[sys.argv.index("--campione") + 1])
        seme = int(sys.argv[sys.argv.index("--seme") + 1]) if "--seme" in sys.argv else 1
        # campione stabile: le n letture con l'impronta più piccola (non cambia se si toglie qualche parola altrove)
        camp = sorted(coppie, key=lambda pk: hashlib.sha1(("%d|%s|%d" % (seme, pk[0], pk[1])).encode("utf-8")).hexdigest())[:n]
        with open(os.path.join(QUI, "campione_%d_seme%d.tsv" % (n, seme)), "w", encoding="utf-8") as f:
            for p, k in camp:
                segnata = p[:k] + {"a": "à", "e": "è", "i": "ì", "o": "ò", "u": "ù"}.get(p[k], p[k]).upper() + p[k + 1:]
                f.write("%s\t%s\t%d\t%s\n" % (p, segnata, freq.get(p, 0), origine.get((p, k), "?")))
        print("campione scritto:", n, "parole, seme", seme)


if __name__ == "__main__":
    main()
