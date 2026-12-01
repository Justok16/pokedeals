#!/usr/bin/env python3
"""Fabrique les listes de mots du solveur d'anagrammes et des outils de mots, dans quatre langues.

    python3 mots/make_listes.py            # écrit mots/listes/<langue>.txt (le site les publie sous /mots/<langue>.js)

Chaque liste est classée du mot le plus courant au plus rare (la position dans la liste est le rang).
Sources (toutes déjà utilisées ailleurs sur le site, sauf ENABLE) :
  fr : fr_rimes/rimes_dict.js, dérivé de Lexique 3.83 (CC BY-SA 4.0), tranche de fréquence de Lexique.
  es : es_rimas/rimas_dict.js, FrequencyWords (CC BY-SA 4.0) filtré par Hunspell es_ES, classé par fréquence.
  it : it_rime/rime_dict.js, Wiktionary (CC BY-SA 4.0) et FrequencyWords, classé par fréquence.
  en : ENABLE (liste de Scrabble de domaine public, 172 823 mots) classée avec FrequencyWords (CC BY-SA 4.0).
Seuls les mots d'une seule pièce (lettres seules, de 2 à 15 lettres) sont gardés : pas de trait d'union, d'apostrophe ni de chiffre.
"""
import hashlib, json, os, re, sys, urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
SRC = os.path.join(ICI, "sources")
os.makedirs(SRC, exist_ok=True)
os.makedirs(os.path.join(ICI, "listes"), exist_ok=True)

B36 = "0123456789abcdefghijklmnopqrstuvwxyz"
MIN, MAX = 2, 15
ENABLE_URL = "https://raw.githubusercontent.com/dolph/dictionary/master/enable1.txt"
FREQ_EN_URL = "https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/en/en_full.txt"
MOTIFS = {
    "fr": re.compile(r"[a-zàâäçéèêëîïôöùûüÿœæ]+"),
    "es": re.compile(r"[a-záéíóúüñ]+"),
    "it": re.compile(r"[a-zàèéìòóù]+"),
    "en": re.compile(r"[a-z]+"),
}


def objet_js(chemin):
    t = open(os.path.join(RACINE, chemin), encoding="utf-8").read()
    i = t.index("var d=") + 6
    return json.JSONDecoder().raw_decode(t[i:])[0]


def telecharger(url, nom):
    p = os.path.join(SRC, nom)
    if not os.path.exists(p):
        req = urllib.request.Request(url, headers={"User-Agent": "listes-de-mots"})
        open(p, "wb").write(urllib.request.urlopen(req, timeout=180).read())
    return p


def ligature(m):
    """« coeur » s'écrit « cœur » (mêmes règles que fr_rimes/rimes.js)."""
    m = re.sub(r"oe(?=u|il)", "œ", m)
    m = re.sub(r"^oe(?=[sdcnt])", "œ", m)
    return m.replace("foet", "fœt")


def fr():
    d = objet_js("fr_rimes/rimes_dict.js")
    o, f = d["o"].split(";"), d["f"]
    meilleur, prec = {}, ""
    for i, e in enumerate(o):
        m = prec[:B36.index(e[0])] + e[1:]
        prec = m
        t = B36.index(f[i])
        if m not in meilleur or t < meilleur[m]:
            meilleur[m] = t
    return [ligature(w) for w in sorted(meilleur, key=lambda w: (meilleur[w], w))]


def es():
    return objet_js("es_rimas/rimas_dict.js")["p"].split()


def it():
    d = objet_js("it_rime/rime_dict.js")
    re_lect = re.compile(r"([a-zàèéìòóù]*)([A-Z])(\d?)")
    meilleur = {}
    for ligne in d["rime"].split("\n"):
        t = ligne.find(":")
        if t < 0:
            continue
        coda = ligne[:t]
        for m in re_lect.finditer(ligne[t + 1:]):
            p = m.group(1) + coda
            c = ord(m.group(2)) - 65
            if c > meilleur.get(p, -1):
                meilleur[p] = c
    return sorted(meilleur, key=lambda w: (-meilleur[w], w))


def en():
    mots = set(open(telecharger(ENABLE_URL, "enable1.txt"), encoding="utf-8").read().split())
    rang = {}
    for i, ligne in enumerate(open(telecharger(FREQ_EN_URL, "en_full.txt"), encoding="utf-8")):
        w = ligne.split(" ")[0]
        if w in mots and w not in rang:
            rang[w] = i
    return sorted(mots, key=lambda w: (rang.get(w, 10 ** 9), w))


EN_TETE = {  # repris par build_mots.py pour l'en-tête des fichiers publiés

    "fr": "Liste de mots du solveur d'anagrammes. Source : Lexique 3.83 (Boris New, Christophe Pallier, Marc Brysbaert, Ludovic Ferrand), http://www.lexique.org, CC BY-SA 4.0. Modifications : voir fr_rimes/LICENCE-DONNEES.txt (nettoyage, un mot par entrée, classement par fréquence). Ce fichier est diffusé sous CC BY-SA 4.0.",
    "es": "Lista de palabras del buscador de anagramas. Frecuencias: FrequencyWords de Hermit Dave (OpenSubtitles 2018), CC BY-SA 4.0; filtro ortográfico: Hunspell es_ES (RLA-ES). Este archivo se distribuye bajo CC BY-SA 4.0.",
    "it": "Lista di parole del risolutore di anagrammi. Parole: Wiktionary (en.wiktionary.org, via kaikki.org), frequenze: FrequencyWords di Hermit Dave (OpenSubtitles 2018). CC BY-SA 4.0. Questo file è distribuito con la stessa licenza.",
    "en": "Word list of the anagram solver. Words: ENABLE word list (public domain). Ranking: FrequencyWords by Hermit Dave (OpenSubtitles 2018), CC BY-SA 4.0. This file is distributed under CC BY-SA 4.0.",
}

# Mots grossiers ou injurieux écartés (liste fermée, formes exactes). Les mots ordinaires qui leur ressemblent
# (arsenic, prickly, tittle, niggling…) sont gardés.
BLOQUES = {
    "fr": set(),
    "es": {"zorra", "zorras"},
    "it": {"scopare"},
    "en": set("""shit shits shitty shittier shittiest shitting shitted shithead shitheads fuck fucks fucked fucker fuckers fucking
fuckup fuckups motherfucker motherfuckers motherfucking cunt cunts bitch bitches bitched bitching bitchy bitchier bitchiest bitchily
bitchiness bitchinesses bitchery bitcheries whore whores whored whorehouse whorehouses whoreson whoresons whoremonger whoremongers
whoremaster whoremasters whoredom whoredoms slut sluts slutty sluttier sluttiest sluttish sluttishly sluttishness sluttishnesses
nigger niggers faggot faggots faggy faggoty faggoted faggoting faggotings faggotry faggotries fag fags fagged fagging twat twats
twattle twattled twattles twattling pussy pussies dildo dildos dildoe dildoes retard retards retarded retarder retarders spic spics
kike kikes chink chinks gook gooks wop wops dyke dykes coon coons cocksucker cocksuckers asshole assholes arse arses piss pissed
pisses pissing pisser pissers pissant pissants bollocks cock cocks dick dicks tits titty titties tittie negro negroes negros""".split()),
}

total = {}
for lang, fabrique in (("fr", fr), ("es", es), ("it", it), ("en", en)):
    vus, liste = set(), []
    for w in fabrique():
        w = w.strip()
        if MIN <= len(w) <= MAX and MOTIFS[lang].fullmatch(w) and w not in vus and w not in BLOQUES[lang]:
            vus.add(w)
            liste.append(w)
    texte = " ".join(liste)
    open(os.path.join(ICI, "listes", lang + ".txt"), "w", encoding="utf-8").write(texte + "\n")
    empreinte = hashlib.sha256(texte.encode("utf-8")).hexdigest()[:12]
    total[lang] = (len(liste), empreinte)
    print(lang, len(liste), "mots, empreinte", empreinte, "| 10 premiers :", " ".join(liste[:10]), "| 5 derniers :", " ".join(liste[-5:]))
