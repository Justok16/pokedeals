"""Pages équivalentes d'une langue à l'autre : sert à écrire les balises hreflang."""
# Chaque groupe réunit les pages qui rendent le même service dans des langues différentes.
GROUPES = [
    {"fr": "/", "es": "/es/contador-de-silabas", "it": "/it/contatore-di-sillabe", "en": "/en", "de": "/de/silbentrennung"},
    {"es": "/es", "it": "/it"},
    {"fr": "/haiku", "en": "/en/haiku-checker"},
    {"fr": "/dictionnaire-de-rimes", "es": "/es/diccionario-de-rimas", "it": "/it/rimario", "de": "/de/reime"},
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
            defaut = pages.get("en") or pages.get("fr") or sorted(pages.items())[0][1]   # page proposée aux autres langues
            return ("\n".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, c) for l, c in sorted(pages.items()))
                    + '\n<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, defaut))
    return ""


# ---------------------------------------------------------------------------
# Menu des outils, par langue (le même sur toutes les pages d'une langue).
NAVS = {
    "fr": [("/", "Compteur de syllabes"), ("/haiku", "Haïku"), ("/alexandrin", "Alexandrin"), ("/compteur-de-pieds", "Pieds"),
           ("/dictionnaire-de-rimes", "Rimes"), ("/anagramme", "Anagramme"), ("/mot-de-5-lettres", "5 lettres"),
           ("/compteur-de-mots", "Mots"), ("/compteur-de-caracteres", "Caractères")],
    "es": [("/es", "Separar"), ("/es/contador-de-silabas", "Contador de sílabas"), ("/es/silabas-metricas", "Métrica"),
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
PARENTS = [("/syllabes/", "/"), ("/es/separar-en-silabas/", "/es"), ("/it/divisione-in-sillabe/", "/it"), ("/en/syllables-in/", "/en"),
           ("/de/silbentrennung/", "/de/silbentrennung"), ("/de/silbentrennung-woerter", "/de/silbentrennung"),
           ("/rime-avec/", "/dictionnaire-de-rimes"), ("/es/rimas-con/", "/es/diccionario-de-rimas"), ("/it/rime-con/", "/it/rimario"),
           ("/de/reime-auf/", "/de/reime"),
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
        if chemin.startswith(prefixe) or chemin == prefixe.rstrip("/"):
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


# ---------------------------------------------------------------------------
# Menu « Tous les outils » (toutes les pages) et vitrine des accueils.
# Les adresses viennent de NAVS, GROUPES et OUTILS : aucune page n'est ajoutée ici, seulement des libellés de familles.
MENU_TXT = {
    "fr": dict(aria="Outils", bouton="Tous les outils", vitrine="Tous nos outils gratuits", sous="{n} outils gratuits et sans inscription, rangés en {k} familles.",
               mots=("Anagramme", "Mots avec ces lettres", "Mot de 5 lettres"),
               fam=dict(poesie=("Poésie", "Syllabes, vers et rimes pour vos poèmes et chansons."),
                        mots=("Jeux de mots", "Anagrammes, mots avec vos lettres, mots de 5 lettres."),
                        compteurs=("Compteurs", "Les mots et les caractères d'un texte, en direct."),
                        calculs=("Calculs", "Pourcentage, TVA, IMC, âge, dates et heures."),
                        hasard=("Hasard", "Nombre au hasard, dés, roue et mot de passe."))),
    "es": dict(aria="Herramientas", bouton="Todas las herramientas", vitrine="Todas nuestras herramientas gratuitas", sous="{n} herramientas gratuitas y sin registro, en {k} familias.",
               mots=("Anagramas", "Palabras con estas letras", "Palabras de 5 letras"),
               fam=dict(poesie=("Sílabas y poesía", "Separar y contar sílabas, métrica y rimas."),
                        mots=("Juegos de palabras", "Anagramas, palabras con tus letras, palabras de 5 letras."),
                        compteurs=("Contadores", "Las palabras y los caracteres de un texto, al instante."),
                        calculs=("Cálculos", "Porcentaje, IVA, IMC, edad, fechas y horas."),
                        hasard=("Azar", "Número aleatorio, dados, ruleta y contraseña."))),
    "it": dict(aria="Strumenti", bouton="Tutti gli strumenti", vitrine="Tutti i nostri strumenti gratuiti", sous="{n} strumenti gratuiti e senza registrazione, in {k} famiglie.",
               mots=("Anagramma", "Parole con queste lettere", "Parole di 5 lettere"),
               fam=dict(poesie=("Sillabe e rime", "Dividere e contare le sillabe, trovare le rime."),
                        mots=("Giochi di parole", "Anagrammi, parole con le tue lettere, parole di 5 lettere."),
                        compteurs=("Contatori", "Le parole e i caratteri di un testo, in tempo reale."),
                        calculs=("Calcoli", "Percentuale, IVA, IMC, età, date e ore."),
                        hasard=("Sorteggi", "Numero casuale, dadi, ruota e password."))),
    "en": dict(aria="Tools", bouton="All tools", vitrine="All our free tools", sous="{n} free tools, no sign-up, in {k} groups.",
               mots=("Anagram Solver", "Word Unscrambler", "Wordle Solver"),
               fam=dict(poesie=("Syllables & poetry", "Count syllables and check your haiku."),
                        mots=("Word games", "Anagrams, words from your letters, Wordle help."),
                        compteurs=("Counters", "The words and characters in a text, live."),
                        calculs=("Calculators", "Percentage, VAT, BMI, age, dates and hours."),
                        hasard=("Random", "Random number, dice, spinning wheel and password."))),
    "de": dict(aria="Werkzeuge", bouton="Alle Werkzeuge", vitrine="Alle unsere kostenlosen Werkzeuge", sous="{n} kostenlose Werkzeuge ohne Anmeldung, in {k} Gruppen.",
               mots=("Anagramm", "Wörter aus Buchstaben", "5-Buchstaben-Wörter"),
               fam=dict(poesie=("Silben und Reime", "Silbentrennung, Silben zählen und Reime für Gedichte und Lieder."),
                        mots=("Wortspiele", "Anagramme, Wörter aus Ihren Buchstaben, Wordle-Hilfe."),
                        compteurs=("Zähler", "Wörter und Zeichen eines Textes, sofort gezählt."),
                        calculs=("Rechner", "Prozent, Mehrwertsteuer, BMI, Alter, Daten und Stunden."),
                        hasard=("Zufall", "Zufallszahl, Würfel, Glücksrad und Passwort."))),
    "pt": dict(aria="Ferramentas", bouton="Todas as ferramentas", vitrine="Todas as nossas ferramentas gratuitas", sous="{n} ferramentas gratuitas e sem cadastro, em {k} famílias.",
               mots=("Anagrama", "Palavras com estas letras", "Palavras de 5 letras"),
               fam=dict(mots=("Jogos de palavras", "Anagramas, palavras com suas letras, palavras de 5 letras."),
                        compteurs=("Contadores", "As palavras e os caracteres de um texto, na hora."),
                        calculs=("Cálculos", "Porcentagem, imposto, IMC, idade, datas e horas."),
                        hasard=("Sorteio", "Número aleatório, dados, roleta e senha."))),
}

# Icônes des familles (traits, couleur du texte).
_ICO = dict(
    poesie='<path d="M19 4C11 4 6 9 6 17v3"/><path d="M6 17c6 0 11-4 13-13"/><path d="M9.5 13.5h5"/>',
    mots='<rect x="2.5" y="8" width="7" height="8" rx="1.8"/><rect x="14.5" y="8" width="7" height="8" rx="1.8"/><path d="M12 5v14"/>',
    compteurs='<path d="M6 5v14M10 5v14M14 5v14M18 5v14M3.5 15.5l17-7"/>',
    calculs='<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M8.5 7.5h7M8.5 12h1M14.5 12h1M8.5 16h1M14.5 16h1"/>',
    hasard='<rect x="4" y="4" width="16" height="16" rx="3.5"/><circle cx="9" cy="9" r="1.2"/><circle cx="15" cy="15" r="1.2"/><circle cx="12" cy="12" r="1.2"/>',
    tous='<rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/>',
)


def icone(nom, taille=18, classe="ico"):
    return '<svg class="%s" aria-hidden="true" width="%d" height="%d" viewBox="0 0 24 24">%s</svg>' % (classe, taille, taille, _ICO[nom])


def _groupe(fr):
    return next(g for g in GROUPES if g.get("fr") == fr)


def familles(langue):
    """[(clé, titre, phrase, [(adresse, libellé)])] : tous les outils de `langue`, par famille (familles vides omises)."""
    T = MENU_TXT[langue]
    gp = lambda fr: _groupe(fr).get(langue)
    mots = [(gp(fr), lib) for fr, lib in zip(("/anagramme", "/mots-avec-ces-lettres", "/mot-de-5-lettres"), T["mots"]) if gp(fr)]
    comp_ch = [gp("/compteur-de-mots"), gp("/compteur-de-caracteres")]
    compteurs = [(c, n) for c, n in NAVS[langue] if c in comp_ch]
    pris = {c for c, _ in mots} | set(comp_ch)
    poesie = [(c, n) for c, n in NAVS[langue] if c not in pris]
    pg = _tg.TX[langue]["pages"]
    outil = lambda cles: [(pg[o]["chemin"], pg[o]["nav"]) for o in cles]
    res = []
    for cle, liste in (("poesie", poesie), ("mots", mots), ("compteurs", compteurs),
                       ("calculs", outil(("pct", "tva", "imc", "age", "jours", "heures"))), ("hasard", outil(("nombre", "des", "roue", "mdp")))):
        if liste:
            res.append((cle,) + T["fam"][cle] + (liste,))
    return res


def nb_outils(langue):
    return sum(len(f[3]) for f in familles(langue))


_JS_MENU = ("<script>(function(){var d=document.currentScript.previousElementSibling.querySelector('details');if(!d)return;var s=d.querySelector('summary');"
            "function m(){s.setAttribute('aria-expanded',d.open?'true':'false')}m();d.addEventListener('toggle',m);"
            "document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.open){d.open=false;s.focus()}});"
            "document.addEventListener('click',function(e){if(d.open&&!d.contains(e.target))d.open=false})})();</script>")


def menu(langue, chemin):
    """Menu du haut : bouton « Tous les outils (N) » qui déplie toutes les familles, puis les outils de la famille de la page."""
    from html import escape
    T = MENU_TXT[langue]
    fams = familles(langue)
    tous = [c for f in fams for c, _ in f[3]]
    cible = chemin
    if chemin not in tous:
        for prefixe, parent in PARENTS:
            if chemin.startswith(prefixe):
                cible = parent
    courante = next((f for f in fams if any(c == cible for c, _ in f[3])), fams[0])

    def lien(c, n):
        cur = ' aria-current="page"' if c == chemin else (' aria-current="true"' if c == cible else "")
        return '<a href="%s"%s>%s</a>' % (c, cur, escape(n))
    panneau = "".join('<div class="menu-fam"><p class="menu-titre">%s%s</p><ul>%s</ul></div>'
                      % (icone(cle, 16), escape(titre), "".join("<li>%s</li>" % lien(c, n) for c, n in liste)) for cle, titre, _, liste in fams)
    phares = "".join(lien(c, n) for c, n in courante[3])
    chevron = '<svg class="ico chev" aria-hidden="true" width="14" height="14" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg>'
    return ('<nav class="menu" aria-label="%s">\n<details class="menu-tous"><summary>%s<span>%s</span><span class="menu-nb">%d</span>%s</summary>'
            '<div class="menu-panneau">%s</div></details>\n<p class="menu-phares"><span class="menu-ici">%s</span>%s</p>\n</nav>\n%s'
            % (escape(T["aria"]), icone("tous", 18), escape(T["bouton"]), len(tous), chevron, panneau, escape(courante[1]), phares, _JS_MENU))



def menu_leger(langue, chemin):
    """Menu des pages « par mot » (syllabes, rimes, anagrammes d'un mot) : même bouton et mêmes liens de famille que menu(),
    mais le bouton « Tous les outils » mène à la vitrine de l'accueil au lieu de déplier un panneau. Ces pages sont des
    milliers : le panneau complet (3,7 Ko) y pèserait plus lourd que leur contenu. Tous les outils restent liés dans le pied de page."""
    from html import escape
    T = MENU_TXT[langue]
    fams = familles(langue)
    tous = [c for f in fams for c, _ in f[3]]
    cible = chemin
    if chemin not in tous:
        for prefixe, parent in PARENTS:
            if chemin.startswith(prefixe) or chemin == prefixe.rstrip("/"):
                cible = parent
    courante = next((f for f in fams if any(c == cible for c, _ in f[3])), fams[0])
    phares = "".join('<a href="%s"%s>%s</a>' % (c, ' aria-current="true"' if c == cible else "", escape(n)) for c, n in courante[3])
    accueil = ACCUEILS[langue]
    return ('<nav class="menu" aria-label="%s">\n<a class="menu-lien" href="%s#outils">%s<span>%s</span><span class="menu-nb">%d</span></a>\n'
            '<p class="menu-phares"><span class="menu-ici">%s</span>%s</p>\n</nav>'
            % (escape(T["aria"]), accueil, icone("tous", 18), escape(T["bouton"]), len(tous), escape(courante[1]), phares))


# ---------------------------------------------------------------------------
# Pages « par mot » : la feuille de style du site est servie une fois (/commun.css, en cache) au lieu d'être recopiée dans
# chacune des milliers de pages. build.py écrit le fichier avec ecrire_css_commun().
_CSS_COMMUN = {"v": "0"}


def ecrire_css_commun(css, dossier="site"):
    import hashlib, os
    _CSS_COMMUN["v"] = hashlib.sha256(css.encode("utf-8")).hexdigest()[:10]
    with open(os.path.join(dossier, "commun.css"), "w", encoding="utf-8") as f:
        f.write(css)


def style_mot(extra=""):
    """Balises de style d'une page « par mot » : /commun.css (adresse versionnée) puis le style propre au module."""
    return '<link rel="stylesheet" href="/commun.css?v=%s">' % _CSS_COMMUN["v"] + ("\n<style>%s</style>" % extra if extra else "")


# Pages « syllabes d'un mot » déjà choisies (remplies par syllabes_mots/build_syllabes.preparer) : {langue: {mot: (adresse, libellé)}}.
SYLLABES = {}
# Pages d'anagrammes et de rimes d'un mot (remplies par leurs builders) : {langue: {mot: adresse}}.
ANAGRAMMES, RIMES = {}, {}


def lien_syllabes(langue, mot, modele='<p class="voir-syl"><a href="%s">%s</a></p>\n'):
    """Lien vers la page « syllabes » du même mot, si elle existe (chaîne vide sinon)."""
    from html import escape
    v = SYLLABES.get(langue, {}).get(mot)
    return modele % (v[0], escape(v[1])) if v else ""


def injecter_section(chemin, html, dossier="site"):
    """Glisse une section à la fin du <main> d'une page déjà écrite (liens vers les index des pages par mot)."""
    import os
    fichier = os.path.join(dossier, "index.html" if chemin == "/" else chemin.lstrip("/") + ".html")
    if not os.path.isfile(fichier):
        fichier = os.path.join(dossier, chemin.lstrip("/"), "index.html")
    s = open(fichier, encoding="utf-8").read()
    assert s.count("</main>") == 1, fichier
    open(fichier, "w", encoding="utf-8").write(s.replace("</main>", html + "</main>"))


def vitrine(langue):
    """Section « Tous nos outils gratuits » des accueils : une carte par famille, avec ses outils."""
    from html import escape
    T = MENU_TXT[langue]
    fams = familles(langue)
    n = sum(len(f[3]) for f in fams)
    nb = '<strong class="vitrine-nb">%d</strong>' % n
    sous = escape(T["sous"]).replace("{n}", nb).replace("{k}", str(len(fams)))
    cartes = "".join('<div class="vitrine-carte"><h3><span class="vitrine-ico">%s</span>%s</h3><p>%s</p><ul>%s</ul></div>'
                     % (icone(cle, 22), escape(titre), escape(phrase), "".join('<li><a href="%s">%s</a></li>' % (c, escape(l)) for c, l in liste))
                     for cle, titre, phrase, liste in fams)
    return ('<section class="vitrine" id="outils" data-outils="%d">\n<h2>%s</h2>\n<p class="vitrine-sous">%s</p>\n<div class="vitrine-grille">%s</div>\n</section>\n'
            % (n, escape(T["vitrine"]), sous, cartes))


def injecter_vitrines(dossier="site"):
    """Glisse la vitrine dans l'accueil de chaque langue : juste sous l'outil principal, ou en tête de page s'il n'y en a pas."""
    import os
    for langue in LANGUES_PUBLIEES:
        chemin = ACCUEILS[langue]
        fichier = os.path.join(dossier, "index.html" if chemin == "/" else chemin.lstrip("/") + ".html")
        if not os.path.isfile(fichier):
            fichier = os.path.join(dossier, chemin.lstrip("/"), "index.html")
        s = open(fichier, encoding="utf-8").read()
        assert s.count("<main>") == 1 and 'class="vitrine"' not in s, fichier
        debut = s.index("<main>") + len("<main>")
        if s[debut:].lstrip().startswith('<section class="outil"'):
            fin = s.index("</section>", debut) + len("</section>")
            assert "<section" not in s[s.index("<section", debut) + 1:fin], fichier
            s = s[:fin] + "\n" + vitrine(langue) + s[fin:].lstrip("\n")
        else:
            s = s[:debut] + "\n" + vitrine(langue) + s[debut:].lstrip("\n")
        open(fichier, "w", encoding="utf-8").write(s)


def _decor():
    """Motif de lettres et de chiffres (SVG en masque CSS : il prend la couleur du thème, clair ou sombre)."""
    from urllib.parse import quote
    glyphes = [(10, 34, 30, "A"), (62, 22, 18, "7"), (100, 52, 26, "Ω"), (160, 30, 20, "ä"), (204, 58, 28, "3"),
               (24, 92, 22, "%"), (74, 120, 30, "ñ"), (128, 104, 20, "="), (176, 132, 26, "B"), (214, 106, 18, "ß"),
               (40, 146, 18, "9"), (140, 152, 16, "é")]
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='240' height='160' font-family='Georgia,serif' font-weight='700'>"
           + "".join("<text x='%d' y='%d' font-size='%d'>%s</text>" % g for g in glyphes) + "</svg>")
    return 'url("data:image/svg+xml,%s")' % quote(svg, safe="/:=' ,")


CSS_MENU = """
.ico{flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ico circle{fill:currentColor}
.chev{stroke-width:2.6}
.menu{position:relative;display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin:0 0 22px}
.menu details{border:0;padding:0;margin:0}
.menu-lien{display:flex;align-items:center;gap:9px;min-height:44px;padding:8px 16px 8px 14px;border-radius:999px;background:var(--accent2);color:var(--fond);font-size:15.5px;font-weight:700;text-decoration:none}
.menu-lien:hover{background:var(--accent)}
.menu-lien:hover .menu-nb{color:var(--accent)}
.voir-syl{margin:14px 0 0}
.menu-tous>summary{list-style:none;display:flex;align-items:center;gap:9px;min-height:44px;padding:8px 16px 8px 14px;border-radius:999px;background:var(--accent2);color:var(--fond);font-size:15.5px;font-weight:700;cursor:pointer;-webkit-user-select:none;user-select:none}
.menu-tous>summary::-webkit-details-marker{display:none}
.menu-tous>summary:hover{background:var(--accent)}
.menu-tous>summary:focus-visible{outline:3px solid color-mix(in srgb,var(--accent) 50%,transparent);outline-offset:2px}
.menu-nb{min-width:24px;padding:0 7px;border-radius:999px;background:var(--fond);color:var(--accent2);font-size:13px;line-height:22px;text-align:center;font-variant-numeric:tabular-nums}
.menu-tous>summary:hover .menu-nb{color:var(--accent)}
.menu .chev{margin-left:auto;transition:transform .2s}
.menu-tous[open] .chev{transform:rotate(180deg)}
.menu-panneau{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:16px 22px;margin-top:10px;padding:18px 20px;background:var(--carte);border:1px solid var(--trait);border-radius:16px;box-shadow:0 22px 44px -26px rgba(10,15,30,.6)}
.menu .menu-titre{display:flex;align-items:center;gap:7px;margin:0 0 6px;padding-bottom:6px;border-bottom:1px solid var(--trait);color:var(--accent);font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.menu-fam ul{list-style:none;margin:0;padding:0}
.menu-fam a{display:block;margin:0 -8px;padding:6px 8px;border-radius:8px;color:var(--encre);font-size:15.5px;line-height:1.3;text-decoration:none}
.menu-fam a:hover{background:var(--puce);color:var(--accent)}
.menu-phares{display:flex;flex-wrap:wrap;align-items:center;gap:6px;flex:1 1 320px;margin:0}
.menu-ici{margin-right:4px;color:var(--doux);font-size:12.5px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.menu-phares a{padding:5px 12px;border:1.5px solid var(--trait);border-radius:999px;color:var(--encre);font-size:14.5px;font-weight:600;text-decoration:none}
.menu-phares a:hover{border-color:var(--accent)}
.menu a[aria-current],.menu a[aria-current]:hover{background:var(--accent2);border-color:var(--accent2);color:var(--fond);font-weight:700}
@media (min-width:700px){.menu-panneau{position:absolute;z-index:30;top:calc(100% + 8px);left:0;right:0;grid-template-columns:repeat(auto-fit,minmax(118px,1fr))}}
@media (max-width:699px){.menu-tous,.menu-lien{flex:1 1 100%}.menu-panneau{display:block;columns:2;column-gap:18px;padding:16px}.menu-fam{break-inside:avoid;padding-bottom:14px}.menu-phares{gap:5px}.menu-phares a{padding:4px 10px;font-size:14px}}
@media (prefers-reduced-motion:reduce){.menu .chev{transition:none}}
.vitrine{position:relative;isolation:isolate;overflow:hidden;margin:30px 0 0;padding:24px 18px 18px;border:1px solid var(--trait);border-radius:20px;background:linear-gradient(150deg,color-mix(in srgb,var(--accent) 10%,var(--carte)),var(--carte) 50%,color-mix(in srgb,var(--accent2) 10%,var(--carte)))}
.vitrine::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--accent2);opacity:.09;-webkit-mask:DECOR 0 0/240px 160px repeat;mask:DECOR 0 0/240px 160px repeat}
.vitrine h2{margin:0 0 4px}
.vitrine-sous{margin:0 0 16px;color:var(--doux)}
.vitrine-nb{color:var(--accent);font:700 22px Georgia,"Times New Roman",serif}
.vitrine-grille{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:12px}
.vitrine-carte{padding:14px;background:var(--carte);border:1px solid var(--trait);border-radius:14px}
.vitrine-carte h3{display:flex;align-items:center;gap:10px;margin:0 0 6px;font:700 19px/1.2 Georgia,"Times New Roman",serif}
.vitrine-ico{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:11px;background:var(--puce);color:var(--accent)}
.vitrine-carte p{margin:0 0 10px;color:var(--doux);font-size:15px;line-height:1.45}
.vitrine-carte ul{display:flex;flex-wrap:wrap;gap:6px;margin:0;padding:0;list-style:none}
.vitrine-carte a{display:block;padding:4px 9px;border-radius:8px;background:var(--puce);color:var(--accent2);font-size:14.5px;font-weight:600;text-decoration:none}
.vitrine-carte a:hover{background:var(--accent2);color:var(--fond)}
""".replace("DECOR", _decor())
