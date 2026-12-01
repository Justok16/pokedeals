"""Pages équivalentes d'une langue à l'autre : sert à écrire les balises hreflang."""
# Chaque groupe réunit les pages qui rendent le même service dans des langues différentes.
GROUPES = [
    {"fr": "/", "es": "/es/contador-de-silabas", "it": "/it/contatore-di-sillabe", "en": "/en"},
    {"es": "/es", "it": "/it"},
    {"fr": "/haiku", "en": "/en/haiku-checker"},
    {"fr": "/dictionnaire-de-rimes", "es": "/es/diccionario-de-rimas", "it": "/it/rimario"},
    {"fr": "/compteur-de-mots", "es": "/es/contador-de-palabras", "it": "/it/conta-parole", "en": "/en/word-counter"},
    {"fr": "/compteur-de-caracteres", "es": "/es/contador-de-caracteres", "it": "/it/conta-caratteri", "en": "/en/character-counter"},
    {"fr": "/anagramme", "es": "/es/anagramas", "it": "/it/anagramma", "en": "/en/anagram-solver"},
    {"fr": "/mots-avec-ces-lettres", "es": "/es/palabras-con-estas-letras", "it": "/it/parole-con-queste-lettere", "en": "/en/word-unscrambler"},
    {"fr": "/mot-de-5-lettres", "es": "/es/palabras-de-5-letras", "it": "/it/parole-di-5-lettere", "en": "/en/wordle-solver"},
]
LANGUES_PUBLIEES = ["fr", "es", "it", "en", "de", "pt"]


def hreflang(BASE, chemin):
    """Balises <link rel="alternate"> pour la page `chemin` (chaîne vide si elle n'a pas d'équivalent)."""
    for g in GROUPES:
        pages = {l: c for l, c in g.items() if l in LANGUES_PUBLIEES}
        if chemin in pages.values() and len(pages) > 1:
            return "\n".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, c) for l, c in sorted(pages.items()))
    return ""


# ---------------------------------------------------------------------------
# Menu des outils, par langue (le même sur toutes les pages d'une langue).
NAVS = {
    "fr": [("/", "Syllabes"), ("/haiku", "Haïku"), ("/alexandrin", "Alexandrin"), ("/compteur-de-pieds", "Pieds"),
           ("/dictionnaire-de-rimes", "Rimes"), ("/anagramme", "Anagramme"), ("/mot-de-5-lettres", "5 lettres"),
           ("/compteur-de-mots", "Mots"), ("/compteur-de-caracteres", "Caractères")],
    "es": [("/es", "Separar"), ("/es/contador-de-silabas", "Contar"), ("/es/silabas-metricas", "Métrica"),
           ("/es/diccionario-de-rimas", "Rimas"), ("/es/anagramas", "Anagramas"), ("/es/palabras-de-5-letras", "5 letras"),
           ("/es/contador-de-palabras", "Palabras"), ("/es/contador-de-caracteres", "Caracteres")],
    "it": [("/it", "Dividere"), ("/it/contatore-di-sillabe", "Contare"), ("/it/rimario", "Rimare"),
           ("/it/anagramma", "Anagramma"), ("/it/parole-di-5-lettere", "5 lettere"),
           ("/it/conta-parole", "Parole"), ("/it/conta-caratteri", "Caratteri")],
    "en": [("/en", "Syllable counter"), ("/en/haiku-checker", "Haiku checker"),
           ("/en/anagram-solver", "Anagram solver"), ("/en/word-unscrambler", "Unscrambler"), ("/en/wordle-solver", "Wordle"),
           ("/en/word-counter", "Word counter"), ("/en/character-counter", "Character counter")],
}

# Liens vers les compteurs de mots et de caractères, à glisser dans le pied de page de chaque langue.
PIED_COMPTEURS = {
    "fr": '<a href="/compteur-de-mots">Compteur de mots</a> · <a href="/compteur-de-caracteres">Compteur de caractères</a> · <a href="/anagramme">Anagramme</a> · <a href="/mots-avec-ces-lettres">Mots avec ces lettres</a> · <a href="/mot-de-5-lettres">Mot de 5 lettres</a> · ',
    "es": '<a href="/es/contador-de-palabras">Contador de palabras</a> · <a href="/es/contador-de-caracteres">Contador de caracteres</a> · <a href="/es/anagramas">Anagramas</a> · <a href="/es/palabras-con-estas-letras">Palabras con estas letras</a> · <a href="/es/palabras-de-5-letras">Palabras de 5 letras</a> · ',
    "it": '<a href="/it/conta-parole">Conta parole</a> · <a href="/it/conta-caratteri">Conta caratteri</a> · <a href="/it/anagramma">Anagramma</a> · <a href="/it/parole-con-queste-lettere">Parole con queste lettere</a> · <a href="/it/parole-di-5-lettere">Parole di 5 lettere</a> · ',
    "en": '<a href="/en/word-counter">Word Counter</a> · <a href="/en/character-counter">Character Counter</a> · <a href="/en/anagram-solver">Anagram Solver</a> · <a href="/en/word-unscrambler">Word Unscrambler</a> · <a href="/en/wordle-solver">Wordle Solver</a> · ',
}

# Carte « voir aussi » des compteurs, par langue : (adresse, titre, phrase).
CARTE_ANAGRAMME = {
    "fr": ("/anagramme", "Anagramme", "Tous les anagrammes d'un mot et les mots avec vos lettres."),
    "es": ("/es/anagramas", "Anagramas", "Todos los anagramas de una palabra y las palabras con tus letras."),
    "it": ("/it/anagramma", "Anagramma", "Tutti gli anagrammi di una parola e le parole con le tue lettere."),
    "en": ("/en/anagram-solver", "Anagram Solver", "Every anagram of a word, and the words you can make from your letters."),
}

CARTE_COMPTEUR = {
    "fr": ("/compteur-de-mots", "Compteur de mots", "Mots, caractères, phrases et temps de lecture."),
    "es": ("/es/contador-de-palabras", "Contador de palabras", "Palabras, caracteres, frases y tiempo de lectura."),
    "it": ("/it/conta-parole", "Conta parole", "Parole, caratteri, frasi e tempo di lettura."),
    "en": ("/en/word-counter", "Word Counter", "Words, characters, sentences and reading time."),
}

ACCUEILS = {"fr": "/", "es": "/es", "it": "/it", "en": "/en"}
NOMS = {"fr": "Français", "es": "Español", "it": "Italiano", "en": "English"}
ETIQUETTES = {"fr": "Langue", "es": "Idioma", "it": "Lingua", "en": "Language"}
# Pages de détail : dans une autre langue, on renvoie vers l'outil dont elles dépendent.
# Équivalences utiles au choix de la langue seulement (pages non indexées : pas de hreflang).
AUTRES = [{"fr": "/mentions-legales", "es": "/es/aviso-legal", "it": "/it/note-legali", "en": "/en/legal"}]
PARENTS = [("/rime-avec/", "/dictionnaire-de-rimes"), ("/es/rimas-con/", "/es/diccionario-de-rimas"), ("/it/rime-con/", "/it/rimario"),
           ("/anagramme-de/", "/anagramme"), ("/es/anagramas-de/", "/es/anagramas"), ("/it/anagrammi-di/", "/it/anagramma"), ("/en/anagrams-of/", "/en/anagram-solver")]

CSS_BARRE = """
.barre{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 0 0}
.barre+header{padding-top:22px}
.marque{font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:20px;letter-spacing:-.01em;color:var(--accent2);text-decoration:none}
.marque:hover{color:var(--accent)}
nav.langues{display:flex;gap:4px;font-size:14px;font-weight:700;letter-spacing:.04em}
nav.langues a,nav.langues span{display:block;min-width:38px;text-align:center;padding:7px 8px;border-radius:999px;text-decoration:none;color:var(--doux)}
nav.langues a:hover{color:var(--accent);background:var(--puce)}
nav.langues span{background:var(--accent2);color:var(--fond)}
"""


def equivalent(chemin, langue):
    """Adresse de la page qui rend le même service que `chemin` dans `langue` (son accueil à défaut)."""
    for prefixe, parent in PARENTS:
        if chemin.startswith(prefixe):
            chemin = parent
    for g in GROUPES + AUTRES:
        if chemin in g.values() and langue in g and langue in LANGUES_PUBLIEES:
            return g[langue]
    return ACCUEILS[langue]


def selecteur(langue, chemin):
    """Barre du haut : nom du site à gauche, choix de la langue à droite."""
    liens = []
    for l in LANGUES_PUBLIEES:
        if l == langue:
            liens.append('<span aria-current="true" title="%s">%s</span>' % (NOMS[l], l.upper()))
        else:
            liens.append('<a href="%s" hreflang="%s" lang="%s" title="%s">%s</a>' % (equivalent(chemin, l), l, l, NOMS[l], l.upper()))
    return ('<div class="barre">\n  <a class="marque" href="%s">Syllabeo</a>\n  <nav class="langues" aria-label="%s">%s</nav>\n</div>'
            % (ACCUEILS[langue], ETIQUETTES[langue], "".join(liens)))


# ---------------------------------------------------------------------------
# Allemand et portugais : leurs textes sont dans mots/langue_de.py et mots/langue_pt.py.
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "mots"))
import langue_de as _de, langue_pt as _pt
PLUS = {"de": _de.LANGUE, "pt": _pt.LANGUE}
for _c, _L in PLUS.items():
    NAVS[_c] = list(_L["nav"])
    PIED_COMPTEURS[_c] = _L["pied_compteurs"]
    CARTE_ANAGRAMME[_c] = tuple(_L["carte_anagramme"])
    CARTE_COMPTEUR[_c] = tuple(_L["carte_compteur"])
    ACCUEILS[_c] = _L["accueil"]["chemin"]
    NOMS[_c] = _L["nom"]
    ETIQUETTES[_c] = _L["etiquette"]
    AUTRES[0][_c] = _L["legal"]["chemin"]
    _p = _L["mots"]["pages"]
    for _g in GROUPES:
        if _g.get("fr") == "/anagramme": _g[_c] = _p["anagramme"]["chemin"]
        elif _g.get("fr") == "/mots-avec-ces-lettres": _g[_c] = _p["lettres"]["chemin"]
        elif _g.get("fr") == "/mot-de-5-lettres": _g[_c] = _p["motif"]["chemin"]
        elif _g.get("fr") == "/compteur-de-mots": _g[_c] = _L["compteur"]["mots"]
        elif _g.get("fr") == "/compteur-de-caracteres": _g[_c] = _L["compteur"]["car"]
    PARENTS.append((_L["mots"]["prog"]["prefixe"], _p["anagramme"]["chemin"]))


# ---------------------------------------------------------------------------
# Cinq outils pratiques (pourcentage, nombre au hasard, dés, mot de passe, roue) : textes dans generateurs/textes_*.py,
# pages construites par generateurs/build_gen.py.
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "generateurs"))
import textes_gen as _tg
OUTILS = _tg.OUTILS
for _o in OUTILS:
    GROUPES.append({_l: _tg.TX[_l]["pages"][_o]["chemin"] for _l in LANGUES_PUBLIEES})
# Cartes « Outils pratiques » de l'accueil de chaque langue : titre, introduction, [(adresse, titre, phrase)].
OUTILS_PRATIQUES = {_l: dict(titre=_tg.TX[_l]["outils_titre"], intro=_tg.TX[_l]["outils_intro"],
                             cartes=[(_tg.TX[_l]["pages"][_o]["chemin"], _tg.TX[_l]["pages"][_o]["h1"], _tg.TX[_l]["pages"][_o]["carte"]) for _o in OUTILS])
                    for _l in LANGUES_PUBLIEES}
# Liens des outils pour le pied de page de chaque langue (ajoutés à PIED_COMPTEURS, donc à toutes les pages).
PIED_OUTILS = {_l: "".join('<a href="%s">%s</a> · ' % (_tg.TX[_l]["pages"][_o]["chemin"], _tg.TX[_l]["pages"][_o]["nav"]) for _o in OUTILS)
               for _l in LANGUES_PUBLIEES}
for _l in LANGUES_PUBLIEES:
    PIED_COMPTEURS[_l] += PIED_OUTILS[_l]
    if _l in PLUS:
        PLUS[_l]["pied_compteurs"] = PIED_COMPTEURS[_l]


def section_outils(langue):
    """Section HTML « Outils pratiques » (cartes vers les cinq outils), à glisser dans l'accueil de `langue`."""
    from html import escape
    o = OUTILS_PRATIQUES[langue]
    cartes = "".join('<a href="%s"><strong>%s</strong><span>%s</span></a>' % (c, escape(t), escape(d)) for c, t, d in o["cartes"])
    return '<section>\n<h2>%s</h2>\n<p>%s</p>\n<div class="cartes">%s</div>\n</section>\n' % (escape(o["titre"]), escape(o["intro"]), cartes)
