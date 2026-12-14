#!/usr/bin/env python3
"""Fabrique les données du dictionnaire de rimes allemand : de_reime/reime_dict.js et de_reime/reime_seiten.json.

    python3 de/make_silben.py          # (une fois) prépare de/quellen/kaikki_de.tsv.gz : voir de/extrahiere_kaikki.py
    python3 de_reime/make_reime.py

Méthode
  - Prononciation : IPA du Wiktionary allemand (extraction kaikki.org), première transcription de l'entrée la plus fréquente
    (les entrées « name », noms propres, ne servent que si le mot n'a pas d'autre entrée ; dans ce cas il est écarté).
  - Rime (Reim) : la partie de la transcription qui va de la voyelle de la dernière syllabe accentuée (accent principal « ˈ »
    ou secondaire « ˌ ») jusqu'à la fin : Herz [hɛʁt͡s] → ɛʁts ; Sonnenschein [ˈzɔnənˌʃaɪ̯n] → aɪ̯n ; Liebe [ˈliːbə] → iːbə.
    Deux mots riment purement (reiner Reim) quand ces parties sont identiques, longueur des voyelles comprise.
  - Rime impure (unreiner Reim) : mêmes sons, sauf l'arrondi des voyelles (ü/i, ö/e, eu/ei : Glück – Blick, Höhle – Seele,
    Freude – Seide) ou ä long / e long (Bären – Beeren).
  - Fréquence : rang dans mots/listes/de.txt (FrequencyWords, OpenSubtitles 2018).
  - Filtre : mots grossiers ou injurieux (liste fermée ci-dessous et sens marqués vulgaires ou injurieux dans le Wiktionary),
    noms propres, abréviations, mots d'une lettre.
Contrôle : la rime calculée depuis l'accent principal est comparée au champ « Reime » du Wiktionary (script imprime l'accord).
"""
import os, re, sys, gzip, json, hashlib, collections, unicodedata

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, os.path.join(RACINE, "de"))
from make_silben import silben_ipa  # même compte de syllabes que la référence de la Silbentrennung

VOY = set("aɐeɛəiɪoɔuʊyʏøœæɑɒ")
# Liste fermée de formes grossières, injurieuses ou discriminatoires (expressions régulières sur le mot en minuscules).
GROB = re.compile(
    r"scheiß|scheiss|(?<![mbhkw])arsch|^ärsch|fick|fotze|votze|wichs|wix|^huren?$|hurens|hurer|hurenbock|^nutte|nuttig|"
    r"^schlampe|schwuchtel|^piss|verpiss|gepisst|kacke|^kack|gekackt|drecksau|dreckschwein|dreckskerl|neger|zigeuner|"
    r"^spast|^spasti|kanake|kanacke|^titten?$|tittchen|^möse|^pimmel|schniedel|pussy|bitch|nigger|missgeburt|^mongo$|"
    r"^krüppel|^fresse$|hackfresse|fuck|^shit|^kotz|gekotzt|miststück|flittchen|^tunte|polacke|itaker|schlitzauge|judensau|"
    r"schwanzlutsch|^bums|gebumst|^wichser|^hure|^schwuchtel|^lusche|^nazischwein|kaffer|kack|arschig|schlappschwanz|"
    r"kampflesbe|schwuli|^mongos?$|mongoloid|hottentott|bimbo|fotzig|piss|titten|muschi|kotz|porno|tussi|eskimo|"
    r"schwanzgesteuert|^homos?$|^kanak|negerkuss|zigeunerschnitzel|schlampe|nutte|spacko|schlitzäug|"
    r"^drecks(ack|äck|au|äu|vieh|kaff|loch|köter|schlampe|kerl)|(spaghetti|bohnen|frosch|knoblauch|kümmel)fresser|pottsau")
SUFFIXE = re.compile("^(lɪç|haɪ̯t|kaɪ̯t|ʃaft|haft|nɪs|zaːm|baːɐ̯|tuːm|ʊŋ|ɪç|ɪk|ɪʃ|çən|laɪ̯n)(ə|ən|əs|əm|ɐ|ɐn|ɐs|ɐm|st|stə|stən|stəs|stəm|stɐ|n|s|t)?$")
MIN_OCC, MIN_OCC_LISTE = 8, 8  # occurrences minimales dans les sous-titres (mot hors liste / mot de mots/listes/de.txt)
# Mots très fréquents sans transcription dans l'extrait du Wiktionary : transcription ajoutée ici (non tirée du Wiktionary).
ERGAENZUNGEN = {"den": "[deːn]", "bin": "[bɪn]", "im": "[ɪm]", "zum": "[t͡sʊm]", "am": "[am]", "zur": "[t͡suːɐ̯]", "ins": "[ɪns]",
                "vom": "[fɔm]", "beim": "[baɪ̯m]", "aufs": "[aʊ̯fs]", "ans": "[ans]", "euren": "[ˈɔʏ̯ʁən]", "eurer": "[ˈɔʏ̯ʁɐ]",
                "eurem": "[ˈɔʏ̯ʁəm]", "lächerlich": "[ˈlɛçɐlɪç]", "reinkommen": "[ˈʁaɪ̯nˌkɔmən]", "ums": "[ʊms]",
                "zurecht": "[t͡suˈʁɛçt]", "durchs": "[dʊʁçs]", "übers": "[ˈyːbɐs]", "reingehen": "[ˈʁaɪ̯nˌɡeːən]"}
POS_OK = {"noun", "verb", "adj", "adv", "pron", "det", "conj", "prep", "num", "intj", "particle", "postp", "article", "contraction", "phrase"}


def ascii_slug(w):
    """Adresse ASCII : ä→ae, ö→oe, ü→ue, ß→ss."""
    w = w.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    w = unicodedata.normalize("NFKD", w)
    return "".join(c for c in w if c.isascii() and c.isalnum())


def nettoie(ipa):
    s = ipa.split("{")[0].strip().strip("[]/ ")
    s = unicodedata.normalize("NFC", s)
    for a, b in (("͡", ""), ("͜", ""), (".", ""), ("‿", ""), ("ʔ", ""), ("ʰ", ""), ("g", "ɡ"), ("ʀ", "ʁ"), ("r", "ʁ"),
                 ("ɾ", "ʁ"), ("ɔɪ̯", "ɔʏ̯"), ("n̩", "ən"), ("l̩", "əl"), ("m̩", "əm"), ("ŋ̍", "əŋ"), ("ŋ̩", "əŋ"), ("ˑ", ""), (" ", ""),
                 ("(", ""), (")", ""), ("ɐ̯", "ɐ̯"), ("ɚ", "ɐ"), ("ɑ", "a"), ("̆", "")):
        s = s.replace(a, b)
    # r après voyelle, en fin de syllabe : vocalisé (Meer [meːɐ̯] = [meːʁ])
    s = re.sub("(?<=[aeɛiɪoɔuʊyʏøœː])ʁ(?=$|[^aɐeɛəiɪoɔuʊyʏøœ̯ː])", "ɐ̯", s)
    return s


def rime(ipa, depuis="dernier"):
    """Partie rimante d'une transcription, depuis la voyelle de la dernière syllabe accentuée (ou de l'accent principal)."""
    s = nettoie(ipa)
    if not s or "…" in s:
        return None
    if depuis == "dernier":
        k = max(s.rfind("ˈ"), s.rfind("ˌ"))
        # un accent secondaire sur un suffixe (-lich, -heit, -keit, -schaft, -sam, -bar…) ne porte pas la rime :
        # le Wiktionary le note pour peinlich [ˈpaɪ̯nˌlɪç], pas pour herrlich ; on prend alors l'accent précédent
        if k >= 0 and s[k] == "ˌ" and SUFFIXE.match(s[k + 1:]):
            k = max(s.rfind("ˈ", 0, k), s.rfind("ˌ", 0, k))
    else:
        k = s.rfind("ˈ")
    t = s[k + 1:] if k >= 0 else s
    t = t.replace("ˈ", "").replace("ˌ", "")
    for i, c in enumerate(t):
        if c in VOY and t[i + 1:i + 2] != "\u032f":      # i̯, u̯ devant la voyelle accentuée : pas encore la rime (Nati̯on)
            return t[i:]
    return None


def cle_proche(r):
    """Rime impure : on oublie l'arrondi (ü/i, ö/e, eu/ei) et la différence ä long / e long."""
    for a, b in (("ɔʏ̯", "aɪ̯"), ("yː", "iː"), ("ʏ", "ɪ"), ("y", "i"), ("øː", "eː"), ("ø", "e"), ("œ", "ɛ"), ("ɛː", "eː")):
        r = r.replace(a, b)
    return r


def main():
    import wortschatz
    E = wortschatz.entrees_wiktionary()
    voc = [(w, occ, dans) for w, occ, dans in wortschatz.vocabulaire(E) if occ >= MIN_OCC or (dans and occ >= MIN_OCC_LISTE)]
    # Rang de fréquence : d'abord les mots de mots/listes/de.txt (vérifiés par Hunspell), puis les autres mots du Wiktionary,
    # dont le compte est moins sûr (« Watts », « Berts » : surtout des noms propres dans les sous-titres).
    present = {w.lower() for w, _, _ in voc}
    F = wortschatz.frequences()
    liste_min = {x.lower(): x for x in open(os.path.join(RACINE, "mots", "listes", "de.txt"), encoding="utf-8").read().split()}
    voc += [(liste_min[m], F.get(m, 0), True) for m in ERGAENZUNGEN if m not in present and m in liste_min]
    voc.sort(key=lambda x: (not x[2], -x[1]))
    rang = {w: i + 1 for i, (w, occ, dans) in enumerate(voc)}
    entrees = collections.defaultdict(list)
    for w0, es in E.items():
        entrees[w0.lower()].extend(es)
    sys.path.insert(0, os.path.join(RACINE, "mots"))
    from make_liste_de import BLOQUES                       # liste fermée des outils de mots

    accord = total_wikt = 0
    mots, ecartes = [], collections.Counter()
    for w, occ, dans in voc:
        es = [e for e in entrees[w.lower()] if e[1] != "name"]
        if not es and w.lower() in ERGAENZUNGEN:
            es = [[w, "unknown", "", ERGAENZUNGEN[w.lower()], "", "", "", ""]]
        es.sort(key=lambda e: (e[0] != w, e[2] != "Substantiv" and "Form" in e[2]))   # la forme affichée et les lemmes d'abord
        sigle = lambda e: e[2] in ("Abkürzung", "Initialwort", "Akronym", "Symbol") or "abbreviation" in e[6].split(",")
        if es and all(sigle(e) for e in es):
            ecartes["abréviation"] += 1
            continue
        es = [e for e in es if not sigle(e)]
        if any(e[1] != "unknown" for e in es):
            es = [e for e in es if e[1] != "unknown"]
        if not es:
            ecartes["nom propre"] += 1
            continue
        if re.search("[A-ZÄÖÜ]", w[1:]):                    # sigles (TuS, KZ)
            ecartes["abréviation"] += 1
            continue
        if not dans:
            # Hors de mots/listes/de.txt (non vérifié par Hunspell) : on écarte les mots d'une syllabe (« Hunt », « light »,
            # « Watts » : surtout des noms ou des mots anglais dans les sous-titres) et les formes fléchies de noms propres.
            lemmes = {x.lower() for e in es for x in e[7].split("|") if x}
            nom = any(e[1] == "name" for x in {w.lower()} | lemmes for e in entrees.get(x, []))
            flechi = all("Form" in e[2] for e in es)
            if len(re.findall("[aeiouyäöü]+", w.lower())) <= 1 or (nom and flechi):
                ecartes["hors liste : nom propre homographe ou forme rare"] += 1
                continue
        if len(w) < 2 or GROB.search(w.lower()) or w.lower() in BLOQUES:
            ecartes["grossier ou trop court"] += 1
            continue
        tags = set()
        for e in es:
            tags |= set(e[6].split(","))
        # Wiktionary : tous les sens vulgaires ou injurieux (« abwertend » seul ne suffit pas : lächerlich, Bürokrat)
        if all({"vulgar", "offensive", "slur"} & set(e[6].split(",")) for e in es):
            ecartes["grossier (Wiktionary)"] += 1
            continue
        lectures = []
        for e in es:
            for ipa in [x for x in e[3].split(" | ") if x]:
                r = rime(ipa)
                n = silben_ipa(ipa)
                if r and n:
                    if all(r != x[0] for x in lectures):
                        lectures.append((r, n))
                    # contrôle : la rime depuis l'accent principal contre le champ « Reime » du Wiktionary
                    if e[5]:
                        total_wikt += 1
                        rp = rime(ipa, "principal")
                        if rp and any(rp == nettoie(x) for x in e[5].split(" | ")):
                            accord += 1
                break                                    # première transcription de chaque entrée
        if not lectures and w.lower() in ERGAENZUNGEN:
            ipa = ERGAENZUNGEN[w.lower()]
            lectures.append((rime(ipa), silben_ipa(ipa)))
        if not lectures:
            ecartes["sans prononciation"] += 1
            continue
        mots.append((w, lectures[:2]))
    print("mots gardés :", len(mots), dict(ecartes))
    # Prononciation (IPA du Wiktionary, telle quelle) des mots qui ont une page « Reime auf … »
    voulus = {w.lower() for f in ("seiten_liste.txt", "seiten_auto.txt") if os.path.isfile(os.path.join(ICI, f))
              for l in open(os.path.join(ICI, f), encoding="utf-8") if not l.startswith("#") for w in l.split()}
    ipa_pages = {}
    for w, lec in mots:
        if w.lower() in voulus:
            es = sorted([e for e in entrees[w.lower()] if e[1] not in ("name", "unknown") and e[3]],
                        key=lambda e: (e[0] != w, e[2] != "Substantiv" and "Form" in e[2]))
            if es:
                ipa_pages[w.lower()] = es[0][3].split(" | ")[0].split("{")[0]
    json.dump(ipa_pages, open(os.path.join(ICI, "seiten_ipa.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("contrôle (accent principal) : rime identique au champ « Reime » du Wiktionary pour %d sur %d (%.2f %%)"
          % (accord, total_wikt, 100 * accord / max(1, total_wikt)))

    # Données de l'outil : une ligne par rime, mots dans l'ordre de fréquence, chacun suivi de son nombre de syllabes.
    # Classe de fréquence (a = les plus fréquents … z) : sert à mêler les groupes de rimes impures dans le bon ordre.
    import math
    classe = lambda rg: "abcdefghijklmnopqrstuvwxyz"[min(25, int(math.log(rg, 1.6)))]
    groupes = collections.OrderedDict()
    for w, lec in mots:
        for j, (r, n) in enumerate(lec):
            groupes.setdefault(r, []).append(w + str(n) + classe(rang[w]) + ("" if j == 0 else "*"))
    lignes = "\n".join(r + "\t" + " ".join(ws) for r, ws in sorted(groupes.items()))
    empreinte = hashlib.sha256(lignes.encode("utf-8")).hexdigest()[:16]
    entete = ("/* Deutsches Reimwörterbuch: Wörter, Reimteil der Aussprache (ab dem letzten betonten Vokal) und Silbenzahl.\n"
              "   Aussprache: deutsches Wiktionary (de.wiktionary.org), Auszug von kaikki.org (wiktextract), CC BY-SA 4.0.\n"
              "   Häufigkeit: FrequencyWords von Hermit Dave (OpenSubtitles 2018), CC BY-SA 4.0.\n"
              "   Diese Datei ist ein abgeleitetes Werk unter derselben Lizenz CC BY-SA 4.0: siehe /de/LIZENZ-DATEN.txt.\n"
              "   Erzeugt von de_reime/make_reime.py: nicht von Hand ändern. */\n")
    daten = {"version": 1, "woerter": len(mots), "reime": len(groupes), "impronta": empreinte, "daten": lignes}
    js = entete + "(function(r){var d=" + json.dumps(daten, ensure_ascii=False) + ";if(typeof module!==\"undefined\"&&module.exports)module.exports=d;else r.ReimDaten=d;})(this);\n"
    open(os.path.join(ICI, "reime_dict.js"), "w", encoding="utf-8").write(js)
    print("reime_dict.js :", len(js.encode("utf-8")) // 1024, "Ko,", len(groupes), "rimes")
    json.dump({"woerter": len(mots), "reime": len(groupes), "impronta": empreinte},
              open(os.path.join(ICI, "reime_stat.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
