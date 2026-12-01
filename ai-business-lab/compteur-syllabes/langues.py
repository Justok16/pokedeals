"""Pages équivalentes d'une langue à l'autre : sert à écrire les balises hreflang."""
# Chaque groupe réunit les pages qui rendent le même service dans des langues différentes.
GROUPES = [
    {"fr": "/", "es": "/es/contador-de-silabas", "it": "/it/contatore-di-sillabe", "en": "/en"},
    {"es": "/es", "it": "/it"},
    {"fr": "/haiku", "en": "/en/haiku-checker"},
    {"fr": "/dictionnaire-de-rimes", "es": "/es/diccionario-de-rimas", "it": "/it/rimario"},
    {"fr": "/compteur-de-mots", "es": "/es/contador-de-palabras", "it": "/it/conta-parole", "en": "/en/word-counter"},
    {"fr": "/compteur-de-caracteres", "es": "/es/contador-de-caracteres", "it": "/it/conta-caratteri", "en": "/en/character-counter"},
]
LANGUES_PUBLIEES = ["fr", "es", "it", "en"]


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
           ("/dictionnaire-de-rimes", "Rimes"), ("/compteur-de-mots", "Mots"), ("/compteur-de-caracteres", "Caractères")],
    "es": [("/es", "Separar"), ("/es/contador-de-silabas", "Contar"), ("/es/silabas-metricas", "Métrica"),
           ("/es/diccionario-de-rimas", "Rimas"), ("/es/contador-de-palabras", "Palabras"), ("/es/contador-de-caracteres", "Caracteres")],
    "it": [("/it", "Dividere"), ("/it/contatore-di-sillabe", "Contare"), ("/it/rimario", "Rimare"),
           ("/it/conta-parole", "Parole"), ("/it/conta-caratteri", "Caratteri")],
    "en": [("/en", "Syllable counter"), ("/en/haiku-checker", "Haiku checker"),
           ("/en/word-counter", "Word counter"), ("/en/character-counter", "Character counter")],
}

# Liens vers les compteurs de mots et de caractères, à glisser dans le pied de page de chaque langue.
PIED_COMPTEURS = {
    "fr": '<a href="/compteur-de-mots">Compteur de mots</a> · <a href="/compteur-de-caracteres">Compteur de caractères</a> · ',
    "es": '<a href="/es/contador-de-palabras">Contador de palabras</a> · <a href="/es/contador-de-caracteres">Contador de caracteres</a> · ',
    "it": '<a href="/it/conta-parole">Conta parole</a> · <a href="/it/conta-caratteri">Conta caratteri</a> · ',
    "en": '<a href="/en/word-counter">Word Counter</a> · <a href="/en/character-counter">Character Counter</a> · ',
}

# Carte « voir aussi » des compteurs, par langue : (adresse, titre, phrase).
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
PARENTS = [("/rime-avec/", "/dictionnaire-de-rimes"), ("/es/rimas-con/", "/es/diccionario-de-rimas"), ("/it/rime-con/", "/it/rimario")]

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
