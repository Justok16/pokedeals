#!/usr/bin/env python3
"""Fabrique la liste de mots allemande (mots/listes/de.txt) des outils de mots.

    python3 mots/make_liste_de.py

Sources (versions figées) :
  - Fréquences : FrequencyWords de Hermit Dave, content/2018/de/de_full.txt (OpenSubtitles 2018), licence CC BY-SA 4.0,
    dépôt https://github.com/hermitdave/FrequencyWords, commit 525f9b560de45753a5ea01069454e72e9aa541c6.
  - Filtre orthographique : dictionnaire Hunspell de_DE_frami (igerman98 20161207 + extension frami 20170109,
    Björn Jacke et Franz Michael Baumann), licence GPL v2 ou v3, tel que livré dans
    https://github.com/LibreOffice/dictionaries (dossier de/), commit 79195b017e6d70151337856c59e7d13d311d6630.
    Le dictionnaire ne sert qu'à décider quelles formes gardent leur place : les racines sont déployées avec les règles
    d'affixes (pluriels, déclinaisons, conjugaisons, féminins en -in) ; les mots composés ne sont PAS formés par règles :
    un composé n'est gardé que s'il figure tel quel dans le dictionnaire.
Le classement est celui de la fréquence ; un mot du dictionnaire qui n'apparaît jamais dans les sous-titres est écarté.
Forme affichée : celle du dictionnaire (noms avec majuscule, le reste en minuscules). Un seul mot par graphie en minuscules
(si « essen » et « Essen » existent, la forme en minuscules l'emporte).
"""
import hashlib, os, re, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "sources")
os.makedirs(os.path.join(SRC, "de_freq"), exist_ok=True)
os.makedirs(os.path.join(SRC, "de_dict"), exist_ok=True)
FQ_COMMIT = "525f9b560de45753a5ea01069454e72e9aa541c6"
LO_COMMIT = "79195b017e6d70151337856c59e7d13d311d6630"
RAW = "https://raw.githubusercontent.com/"
FICHIERS = [
    (RAW + "hermitdave/FrequencyWords/%s/content/2018/de/de_full.txt" % FQ_COMMIT, "de_freq/de_full.txt"),
    (RAW + "LibreOffice/dictionaries/%s/de/de_DE_frami.dic" % LO_COMMIT, "de_dict/de_DE_frami.dic"),
    (RAW + "LibreOffice/dictionaries/%s/de/de_DE_frami.aff" % LO_COMMIT, "de_dict/de_DE_frami.aff"),
]
MIN, MAX = 2, 15
MAX_MOTS = 135000  # taille visée : fichier de moins de 700 Ko en gzip -9
MOT = re.compile(r"[a-zäöüßA-ZÄÖÜ]+")

# Mots grossiers, injurieux ou discriminatoires écartés (liste fermée, formes exactes en minuscules). Les mots ordinaires qui leur
# ressemblent (Scheitel, Schein, Schlamm, Hurra, Kakadu, Fickel…) sont gardés.
BLOQUES = set("""scheiße scheiß scheisse scheißen scheißt scheißer scheißegal scheißdreck scheißkerl scheißkerle scheißding scheißdinger
scheißtyp scheißtypen scheißladen scheißhaufen scheißhaus scheißhäuser scheisser
arsch arschloch arschlöcher arschlöchern arschgeige arschgeigen arschkriecher arschficker
fotze fotzen fotzig votze votzen ficken fick fickt fickte fickten gefickt ficker fickerei ficks fickfehler
wichser wichsen wichst wichste wichsvorlage hurensohn hurensöhne hure huren hurerei hurenbock hurenböcke
schlampe schlampen schwuchtel schwuchteln schwuchtelig pisser pissen pisse pisst pisste gepisst pisspott
kacke kackt kackte gekackt kacker kackbratze kackbratzen kackwurst
nutte nutten nuttig drecksau drecksäue dreckschwein dreckschweine dreckskerl dreckskerle
neger negerin negern negerkuss negerküsse zigeuner zigeunerin zigeunern zigeunerschnitzel
spast spasti spasten spastis wixer wixen wixxer schwanzlutscher fotzenlecker""".split())
# Garde-fou : ne jamais retirer ces mots ordinaires par erreur.
ORDINAIRES = set()


def telecharger():
    for url, nom in FICHIERS:
        p = os.path.join(SRC, nom)
        if not os.path.exists(p):
            req = urllib.request.Request(url, headers={"User-Agent": "listes-de-mots"})
            open(p, "wb").write(urllib.request.urlopen(req, timeout=300).read())
    return [os.path.join(SRC, n) for _, n in FICHIERS]


def lire_affixes(chemin):
    """Retourne {drapeau: (est_prefixe, croise, [(retire, ajoute, condition, drapeaux_suite)])}."""
    regles = {}
    for ligne in open(chemin, encoding="latin-1"):
        ligne = ligne.split("#")[0].rstrip()
        p = ligne.split()
        if len(p) >= 4 and p[0] in ("PFX", "SFX"):
            kind, flag = p[0], p[1]
            if len(p) == 4 and p[2] in "YN" and p[3].isdigit():
                regles[(kind, flag)] = (kind == "PFX", p[2] == "Y", [])
                continue
            if len(p) >= 5:
                retire = "" if p[2] == "0" else p[2]
                ajoute, _, suite = p[3].partition("/")
                ajoute = "" if ajoute == "0" else ajoute
                cond = p[4]
                motif = re.compile(("^" if kind == "PFX" else "") + cond + ("" if kind == "PFX" else "$"))
                regles[(kind, flag)][2].append((retire, ajoute, motif, suite))
    return regles


def deployer(dic, aff):
    """Toutes les formes des racines du dictionnaire (un niveau d'affixes, comme Hunspell sans composés)."""
    regles = lire_affixes(aff)
    formes, interdits = set(), set()
    lignes = open(dic, encoding="latin-1").read().split("\n")[1:]
    for ligne in lignes:
        if not ligne or ligne[0] in "#\t ":
            continue
        mot, _, drap = ligne.partition("/")
        drap = drap.split("\t")[0].split(" ")[0]
        if "d" in drap:
            interdits.add(mot)
            continue
        if "o" in drap:
            continue
        if mot[:1].isupper() and not (set(drap) - set("Sm")):
            continue  # nom propre probable : un vrai nom commun a au moins un pluriel ou une autre déclinaison
        if "h" not in drap:
            formes.add(mot)
        pref, suff = [], []
        for f in drap:
            for kind, dest in (("PFX", pref), ("SFX", suff)):
                r = regles.get((kind, f))
                if not r:
                    continue
                for retire, ajoute, motif, suite in r[2]:
                    if "o" in suite or "f" in suite or "-" in ajoute:
                        continue
                    if not motif.search(mot):
                        continue
                    if kind == "SFX":
                        if retire and not mot.endswith(retire):
                            continue
                        nv = (mot[:len(mot) - len(retire)] if retire else mot) + ajoute
                    else:
                        if retire and not mot.startswith(retire):
                            continue
                        nv = ajoute + (mot[len(retire):] if retire else mot)
                    dest.append((nv, r[1]))
        for nv, _ in pref + suff:
            formes.add(nv)
    return formes - interdits


def deployer_croise(dic, aff, formes):
    """Ajoute les formes « préfixe + forme fléchie » (un-, ver-) pour les racines qui portent les deux drapeaux."""
    regles = lire_affixes(aff)
    pref_simple = {f: r for (k, f), r in regles.items() if k == "PFX" and f in ("U", "V")}
    sfx = {f: r for (k, f), r in regles.items() if k == "SFX"}
    plus = set()
    for ligne in open(dic, encoding="latin-1").read().split("\n")[1:]:
        if not ligne or ligne[0] in "#\t ":
            continue
        mot, _, drap = ligne.partition("/")
        drap = drap.split("\t")[0].split(" ")[0]
        if "d" in drap or "o" in drap or (mot[:1].isupper() and not (set(drap) - set("Sm"))):
            continue
        for pf in drap:
            if pf not in pref_simple:
                continue
            ajoute = pref_simple[pf][2][0][1]
            for f in drap:
                r = sfx.get(f)
                if not r or not r[1]:
                    continue
                for retire, aj, motif, suite in r[2]:
                    if "o" in suite or "f" in suite or "-" in aj or not motif.search(mot):
                        continue
                    if retire and not mot.endswith(retire):
                        continue
                    plus.add(ajoute + (mot[:len(mot) - len(retire)] if retire else mot) + aj)
    return plus


def main():
    f_freq, f_dic, f_aff = telecharger()
    formes = deployer(f_dic, f_aff)
    formes |= deployer_croise(f_dic, f_aff, formes)
    bas, haut = set(), set()
    for w in formes:
        if MIN <= len(w) <= MAX and MOT.fullmatch(w):
            (haut if w[0].isupper() else bas).add(w)
    print("formes déployées (2-15 lettres) :", len(bas) + len(haut), "(minuscules %d, majuscule %d)" % (len(bas), len(haut)))
    liste, vus, retires = [], set(), []
    for ligne in open(f_freq, encoding="utf-8"):
        w = ligne.split(" ")[0]
        if w in vus or not (MIN <= len(w) <= MAX):
            continue
        if w in bas:
            affiche = w
        elif w.capitalize() in haut and w.capitalize().lower() == w:
            affiche = w.capitalize()
        else:
            continue
        vus.add(w)
        if w in BLOQUES and w not in ORDINAIRES:
            retires.append(affiche)
            continue
        liste.append(affiche)
    liste = liste[:MAX_MOTS]
    texte = " ".join(liste)
    open(os.path.join(ICI, "listes", "de.txt"), "w", encoding="utf-8").write(texte + "\n")
    print("de :", len(liste), "mots, empreinte", hashlib.sha256(texte.encode("utf-8")).hexdigest()[:12])
    print("20 premiers :", " ".join(liste[:20]))
    print("20 derniers :", " ".join(liste[-20:]))
    print("retirés (%d) :" % len(retires), " ".join(retires))


if __name__ == "__main__":
    main()
