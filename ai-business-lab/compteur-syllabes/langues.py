"""Pages équivalentes d'une langue à l'autre : sert à écrire les balises hreflang."""
# Chaque groupe réunit les pages qui rendent le même service dans des langues différentes.
GROUPES = [
    {"fr": "/", "es": "/es/contador-de-silabas", "it": "/it/contatore-di-sillabe", "en": "/en"},
    {"es": "/es", "it": "/it"},
    {"fr": "/haiku", "en": "/en/haiku-checker"},
    {"fr": "/dictionnaire-de-rimes", "es": "/es/diccionario-de-rimas", "it": "/it/rimario"},
]
LANGUES_PUBLIEES = ["fr", "es", "it", "en"]


def hreflang(BASE, chemin):
    """Balises <link rel="alternate"> pour la page `chemin` (chaîne vide si elle n'a pas d'équivalent)."""
    for g in GROUPES:
        pages = {l: c for l, c in g.items() if l in LANGUES_PUBLIEES}
        if chemin in pages.values() and len(pages) > 1:
            return "\n".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, c) for l, c in sorted(pages.items()))
    return ""
