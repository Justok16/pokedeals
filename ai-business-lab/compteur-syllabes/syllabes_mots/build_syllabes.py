#!/usr/bin/env python3
"""Pages « syllabes d'un mot » : une page par mot courant, en italien, espagnol, français, anglais et allemand.

    /it/divisione-in-sillabe/<parola>   /es/separar-en-silabas/<palabra>   /syllabes/<mot>
    /en/syllables-in/<word>             /de/silbentrennung/<wort>

Appelé par build.py :
    build_syllabes.preparer()                     # avant les autres builders : choisit les mots (moteurs.js, via Node)
    urls += build_syllabes.construire(BASE, favicon)

Tout ce qui est affiché (découpage, nombre de syllabes, syllabe accentuée, type de mot) vient des moteurs existants, exécutés
par syllabes_mots/moteurs.js ; regles.py écrit la phrase d'explication à partir de ce découpage. Aucun découpage n'est écrit
à la main. Les pages sont statiques (pas de script) et prennent leur style dans /commun.css.
"""
import json, os, subprocess, sys
from html import escape
from urllib.parse import quote

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.dirname(ICI)
sys.path.insert(0, RACINE)
sys.path.insert(0, ICI)
sys.path.insert(0, os.path.join(RACINE, "mots"))
import langues
import regles
import textes

# Nombre de pages par langue (réparti selon le potentiel vu dans la Search Console ; plafonds de taille : voir build.py).
NB = {"it": 1000, "es": 900, "en": 850, "fr": 781, "de": 600}  # fr 600 → 781 le 08/12 : 181 mots d'école ajoutés, aucune page retirée
MAX_PHRASES = {"fr": 3}

CSS = """
.sy-fil{font-size:14px;color:var(--doux);margin:0 0 12px}
.sy-fil a{color:var(--doux)}
.sy-div{font:700 clamp(30px,9vw,52px)/1.15 Georgia,"Times New Roman",serif;margin:0 0 4px;overflow-wrap:anywhere;letter-spacing:.01em}
.sy-div i{font-style:normal;font-weight:400;color:var(--accent);margin:0 .06em}
.sy-div b{color:var(--accent);text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:7px}
.sy-div small{font:600 15px system-ui,sans-serif;color:var(--doux);letter-spacing:0;margin-left:.5em;white-space:nowrap}
.sy-leg{font-size:14px;color:var(--doux);margin:0 0 12px}
.sy-faits{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;padding:0;list-style:none}
.sy-faits li{background:var(--puce);border-radius:8px;padding:3px 10px;font-size:15px}
.sy-liens{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}
.sy-liens a{display:inline-block;font-weight:700;font-size:15px;border:1.5px solid var(--accent2);border-radius:999px;padding:7px 14px;text-decoration:none;color:var(--accent2)}
.sy-liens a:hover,.sy-liens a.plein{background:var(--accent2);color:var(--fond)}
.sy-mots{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px;padding:0;list-style:none}
.sy-mots a{display:block;background:var(--puce);border-radius:8px;padding:3px 10px;font:17px/1.45 Georgia,"Times New Roman",serif;color:var(--encre);text-decoration:none}
.sy-mots a:hover{background:var(--accent2);color:var(--fond)}
.sy-mots small{font:13px system-ui,sans-serif;color:var(--doux);margin-left:5px}
.sy-mots a:hover small{color:var(--fond)}
.sy-sous{font:700 13px system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--doux);margin:14px 0 8px}
.sy-ancres{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px;padding:0;list-style:none}
.sy-ancres a{display:block;min-width:36px;text-align:center;border:1.5px solid var(--trait);border-radius:8px;padding:3px 8px;font-weight:700;text-decoration:none;color:var(--encre)}
.sy-ancres a:hover{border-color:var(--accent)}
"""

# ---------------------------------------------------------------- textes par langue
def _pl(n, s, p):
    return "%d %s" % (n, s if n == 1 else p)


NOM_IT = {1: "monosillabo", 2: "bisillabo", 3: "trisillabo", 4: "quadrisillabo"}
NOM_ES = {1: "monosílaba", 2: "bisílaba", 3: "trisílaba", 4: "tetrasílaba"}
NOM_FR = {1: "monosyllabe", 2: "dissyllabe", 3: "trisyllabe"}
NOM_DE = {2: "zweisilbig", 3: "dreisilbig", 4: "viersilbig", 5: "fünfsilbig", 6: "sechssilbig"}
ORD_IT = {"tronca": "sull'ultima sillaba", "piana": "sulla penultima sillaba", "sdrucciola": "sulla terzultima sillaba",
          "bisdrucciola": "sulla quartultima sillaba"}
ORD_ES = {"aguda": "la última sílaba", "llana": "la penúltima sílaba", "esdrújula": "la antepenúltima sílaba",
          "sobresdrújula": "la sílaba anterior a la antepenúltima"}

L = {
 "it": dict(prefixe="/it/divisione-in-sillabe/", index="/it/divisione-in-sillabe", outil="/it?q=%s", locale="it_IT",
            pages_outil=["/it", "/it/contatore-di-sillabe"],
            accueil="Divisione in sillabe", nom_index="Parole divise in sillabe", sur="Divisione in sillabe",
            h2_regle="Perché «{w}» si divide così", h2_voisins="Altre parole divise in sillabe",
            rime="Stessa rima", meme_n="Stesso numero di sillabe",
            b_outil="Apri «{w}» nel divisore di sillabe", b_rime="Rime con «{w}»", b_ana="Anagrammi di «{w}»", b_index="Tutte le parole divise",
            rime_outil="/it/rimario?q=%s",
            idx_titre="Divisione in sillabe: {n} parole comuni già divise", idx_h1="Parole divise in sillabe",
            idx_desc="Elenco di {n} parole italiane comuni divise in sillabe, dalla A alla Z: per ogni parola il numero di sillabe, l'accento e la regola applicata.",
            idx_chapo="{n} parole italiane tra le più usate, ognuna con la sua pagina: divisione in sillabe, numero di sillabe, accento tonico e regola applicata.",
            idx_intro="Le divisioni sono calcolate dallo stesso motore dello <a href=\"/it\">strumento per dividere in sillabe</a>, che funziona con qualsiasi parola o frase.",
            inj_h2="Parole divise in sillabe", inj_p="Le parole più cercate hanno una pagina propria, con la divisione, l'accento e la regola spiegata:",
            inj_tout="Vedi tutte le {n} parole divise in sillabe",
            pied="Strumenti gratuiti per dividere e contare le sillabe in italiano. Divisione calcolata dal motore di Syllabeo; accenti tonici: Wiktionary, CC BY-SA 4.0 (<a href=\"/it/LICENZA-DATI.txt\">dettagli</a>). Per un testo intero c'è il <a href=\"/it/contatore-di-sillabe\">contatore di sillabe</a>. Sito creato da <a href=\"https://dig16.fr/\">DIG16</a>."),
 "es": dict(prefixe="/es/separar-en-silabas/", index="/es/separar-en-silabas", outil="/es?q=%s", locale="es_ES",
            pages_outil=["/es", "/es/contador-de-silabas"],
            accueil="Separar en sílabas", nom_index="Palabras separadas en sílabas", sur="Separar en sílabas",
            h2_regle="Por qué «{w}» se separa así", h2_voisins="Otras palabras separadas en sílabas",
            rime="Misma rima", meme_n="Mismo número de sílabas",
            b_outil="Abrir «{w}» en el separador de sílabas", b_rime="Rimas con «{w}»", b_ana="Anagramas de «{w}»", b_index="Todas las palabras separadas",
            rime_outil="/es/diccionario-de-rimas?q=%s",
            idx_titre="Separar en sílabas: {n} palabras comunes ya separadas", idx_h1="Palabras separadas en sílabas",
            idx_desc="Lista de {n} palabras comunes del español separadas en sílabas, de la A a la Z: número de sílabas, sílaba tónica, tipo de palabra y regla aplicada.",
            idx_chapo="{n} palabras de las más usadas en español, cada una con su página: separación en sílabas, sílaba tónica, tipo de palabra y regla aplicada.",
            idx_intro="Las separaciones las calcula el mismo motor que el <a href=\"/es\">separador de sílabas</a>, que funciona con cualquier palabra o frase.",
            inj_h2="Palabras separadas en sílabas", inj_p="Las palabras más buscadas tienen su propia página, con la separación, la sílaba tónica y la regla explicada:",
            inj_tout="Ver las {n} palabras separadas en sílabas",
            pied="Herramientas gratuitas para separar y contar sílabas en español. Separación calculada por el motor de Syllabeo. Para un texto entero, usa el <a href=\"/es/contador-de-silabas\">contador de sílabas</a>. Sitio creado por <a href=\"https://dig16.fr/\">DIG16</a>."),
 "fr": dict(prefixe="/syllabes/", index="/syllabes", outil="/?q=%s", locale="fr_FR",
            pages_outil=["/"],
            accueil="Compteur de syllabes", nom_index="Syllabes des mots courants", sur="Nombre de syllabes",
            h2_regle="Comment compter les syllabes de « {w} »", h2_voisins="D'autres mots et leur nombre de syllabes",
            rime="Même rime", meme_n="Même nombre de syllabes",
            b_outil="Ouvrir « {w} » dans le compteur de syllabes", b_rime="Rimes avec « {w} »", b_ana="Anagrammes de « {w} »", b_index="Tous les mots comptés",
            rime_outil="/dictionnaire-de-rimes?mot=%s",
            idx_titre="Nombre de syllabes de {n} mots courants, de A à Z", idx_h1="Syllabes des mots courants",
            idx_desc="Le nombre de syllabes de {n} mots français courants, de A à Z : compte à l'oral, découpage écrit de l'école et compte en poésie, avec la règle appliquée.",
            idx_chapo="{n} mots français parmi les plus courants, chacun avec sa page : nombre de syllabes à l'oral, à l'écrit et en poésie, et la règle qui s'applique.",
            idx_intro="Les comptes sont calculés par le même moteur que le <a href=\"/\">compteur de syllabes</a>, qui accepte n'importe quel mot, vers ou texte.",
            inj_h2="Le nombre de syllabes des mots courants", inj_p="Les mots les plus cherchés ont leur page, avec le compte à l'oral, à l'écrit et en poésie, et la règle expliquée :",
            inj_tout="Voir les {n} mots comptés",
            pied="Outils gratuits pour compter les syllabes en français. Comptes calculés par le moteur de Syllabeo et recoupés avec les prononciations de <a href=\"http://www.lexique.org\" rel=\"nofollow\">Lexique 3.83</a>, CC BY-SA 4.0 (<a href=\"/rimes-licence.txt\">détails</a>). Site créé par <a href=\"https://dig16.fr/\">DIG16</a>."),
 "en": dict(prefixe="/en/syllables-in/", index="/en/syllables-in", outil="/en?q=%s", locale="en_US",
            pages_outil=["/en"],
            accueil="Syllable Counter", nom_index="Syllables in common words", sur="Syllable count",
            h2_regle="Why “{w}” has {n}", h2_voisins="Syllables in other words",
            rime="Same ending", meme_n="Same number of syllables",
            b_outil="Open “{w}” in the syllable counter", b_rime="", b_ana="Anagrams of “{w}”", b_index="All counted words",
            rime_outil="",
            idx_titre="How many syllables? {n} common English words, A to Z", idx_h1="Syllables in common words",
            idx_desc="The number of syllables in {n} common English words, from A to Z, taken from a pronouncing dictionary, with the spelling rule behind each count.",
            idx_chapo="{n} of the most common English words, each with its own page: the number of syllables from the pronouncing dictionary and the reason behind it.",
            idx_intro="The counts come from the same pronouncing dictionary as the <a href=\"/en\">syllable counter</a>, which works on any word, line or text.",
            inj_h2="Syllables in common words", inj_p="The most searched words have their own page, with the syllable count and the reason behind it:",
            inj_tout="See all {n} counted words",
            pied="Free tools to count syllables in English. Counts from the CMU Pronouncing Dictionary, © Carnegie Mellon University (<a href=\"/en/LICENCE-CMUDICT.txt\">licence</a>). Site made by <a href=\"https://dig16.fr/\">DIG16</a>."),
 "de": dict(prefixe="/de/silbentrennung/", index="/de/silbentrennung-woerter", outil="/de/silbentrennung?q=%s", locale="de_DE",
            pages_outil=["/de/silbentrennung"],
            accueil="Wortwerkzeuge", nom_index="Silbentrennung häufiger Wörter", sur="Silbentrennung",
            h2_regle="Warum „{w}“ so getrennt wird", h2_voisins="Silbentrennung anderer Wörter",
            rime="Reimt sich darauf", meme_n="Gleiche Silbenzahl",
            b_outil="„{w}“ im Trennprogramm öffnen", b_rime="Reime auf „{w}“", b_ana="Anagramme von „{w}“", b_index="Alle getrennten Wörter",
            rime_outil="/de/reime?q=%s",
            idx_titre="Silbentrennung: {n} häufige Wörter von A bis Z", idx_h1="Silbentrennung häufiger Wörter",
            idx_desc="{n} häufige deutsche Wörter mit Silbentrennung von A bis Z: Trennstellen am Zeilenende, Sprechsilben und die angewandte Regel.",
            idx_chapo="{n} häufige deutsche Wörter, jedes mit eigener Seite: Trennstellen am Zeilenende, Sprechsilben, Silbenzahl und die angewandte Regel.",
            idx_intro="Die Trennungen berechnet derselbe Rechenkern wie die <a href=\"/de/silbentrennung\">Silbentrennung</a>, die jedes Wort und ganze Texte trennt.",
            inj_h2="Silbentrennung häufiger Wörter", inj_p="Die meistgesuchten Wörter haben eine eigene Seite mit Trennstellen, Sprechsilben und erklärter Regel:",
            inj_tout="Alle {n} getrennten Wörter ansehen",
            pied="Kostenlose Werkzeuge für Silbentrennung und Reime. Trennmuster hyph-de-1996 (MIT) und deutsches Wiktionary, CC BY-SA 4.0 (<a href=\"/de/LIZENZ-DATEN.txt\">Quellen und Lizenzen</a>). Erstellt von <a href=\"https://dig16.fr/\">DIG16</a>."),
}


def _coupe70(*candidats):
    for t in candidats:
        if len(t) <= 70:
            return t
    return candidats[-1]


def _coupe160(*candidats):
    for t in candidats:
        if len(t) <= 160:
            return t
    return candidats[-1]


def div(f, sep="-"):
    return sep.join(f["sil"])


# Chaque fonction renvoie : titre, description, h1, chapô (HTML), bloc principal (HTML), faits (liste HTML), libellé court pour les liens.
def fiche_it(f):
    w, n, d = f["mot"], f["n"], div(f)
    sil = _pl(n, "sillaba", "sillabe")
    tipi = f.get("tipi") or [f["tipo"]]
    titre = _coupe70(f"Divisione in sillabe di “{w}”: {d} ({sil})", f"“{w}” in sillabe: {d} ({sil})", f"Sillabe di “{w}”: {sil}")
    if f["tipo"] == "monosillabo":
        acc = "È un monosillabo."
        fait_acc = ""
    elif f["tipo"]:
        acc = f"È una parola {f['tipo']}: l'accento cade {ORD_IT[f['tipo']]} («{f['sil'][f['ton']]}»)."
        fait_acc = f"parola {f['tipo']}"
    else:
        acc = f"L'accento cambia con il significato: la parola può essere {' o '.join(tipi)}."
        fait_acc = " o ".join(tipi)
    desc = _coupe160(f"Come si divide in sillabe «{w}»? {d}: {sil}. {acc} La regola applicata, spiegata in breve, e altre parole simili.",
                     f"Come si divide in sillabe «{w}»? {d}: {sil}. {acc} Con la regola spiegata.",
                     f"Divisione in sillabe di «{w}»: {d} ({sil}). {acc}")
    chapo = f"<strong>{escape(d)}</strong>: {sil}. {escape(acc)}"
    bloc = '<p class="sy-div">' + "<i>-</i>".join(("<b>%s</b>" if j == f["ton"] and n > 1 else "<span>%s</span>") % escape(s) for j, s in enumerate(f["sil"])) + "</p>\n"
    if f["ton"] >= 0 and n > 1:
        bloc += '<p class="sy-leg">La sillaba sottolineata porta l\'accento tonico.</p>\n'
    faits = [sil, NOM_IT.get(n, "polisillabo"), fait_acc, _pl(len(w), "lettera", "lettere")]
    if f.get("rime"):
        faits.append("rima in -" + escape(f["rime"]))
    return titre, desc, f"Divisione in sillabe di «{escape(w)}»", chapo, bloc, faits, d, "" if f["tipo"] == "monosillabo" else acc


def fiche_es(f):
    w, n, d = f["mot"], f["n"], div(f)
    sil = _pl(n, "sílaba", "sílabas")
    titre = _coupe70(f"Separar en sílabas “{w}”: {d} ({sil})", f"“{w}” en sílabas: {d} ({sil})", f"Sílabas de “{w}”: {sil}")
    if f["tipo"] == "monosílaba":
        acc = "Es una palabra monosílaba."
    else:
        acc = f"Es una palabra {f['tipo']}: la sílaba tónica es {ORD_ES[f['tipo']]} («{f['sil'][f['ton']]}»)."
    desc = _coupe160(f"¿Cómo se separa «{w}» en sílabas? {d}: {sil}. {acc} La regla aplicada, explicada en breve, y otras palabras parecidas.",
                     f"¿Cómo se separa «{w}» en sílabas? {d}: {sil}. {acc} Con la regla explicada.",
                     f"«{w}» separada en sílabas: {d} ({sil}). {acc}")
    chapo = f"<strong>{escape(d)}</strong>: {sil}. {escape(acc)}"
    bloc = '<p class="sy-div">' + "<i>-</i>".join(("<b>%s</b>" if j == f["ton"] and n > 1 else "<span>%s</span>") % escape(s) for j, s in enumerate(f["sil"])) + "</p>\n"
    if n > 1:
        bloc += '<p class="sy-leg">La sílaba subrayada es la sílaba tónica.</p>\n'
    faits = [sil, "palabra " + NOM_ES.get(n, "polisílaba"), "" if n == 1 else f["tipo"], _pl(len(w), "letra", "letras")]
    if f.get("term"):
        faits.append("rima en -" + escape(f["term"]))
    t = regles.tilde_es(f)
    return titre, desc, f"Separar en sílabas «{escape(w)}»", chapo, bloc, faits, d, (t if f["tipo"] == "monosílaba" else acc + (" " + t if t else ""))


def fiche_fr(f):
    w, n = f["mot"], f["n"]
    so, se = _pl(f["oral"], "syllabe", "syllabes"), _pl(f["ecrit"], "syllabe", "syllabes")
    if f["ecrit"] != f["oral"]:
        titre = _coupe70(f"Combien de syllabes dans « {w} » ? {f['oral']} à l'oral, {f['ecrit']} à l'écrit", f"Syllabes de « {w} » : {f['oral']} à l'oral, {f['ecrit']} à l'écrit")
        resume = f"{so} à l'oral, {se} dans le découpage écrit"
    else:
        titre = _coupe70(f"Combien de syllabes dans « {w} » ? {so}, à l'oral et à l'écrit", f"Combien de syllabes dans « {w} » ? {so}", f"Syllabes de « {w} » : {so}")
        resume = f"{so}, à l'oral comme à l'écrit"
    poesie = (f"{f['cons']} devant une consonne, {f['voy']} devant une voyelle, {f['fin']} en fin de vers" if not (f["cons"] == f["voy"] == f["fin"])
              else _pl(f["cons"], "syllabe", "syllabes"))
    desc = _coupe160(f"Le mot « {w} » compte {resume}. En poésie classique : {poesie}. Avec la règle appliquée, expliquée simplement.",
                     f"Le mot « {w} » compte {resume}. En poésie classique : {poesie}.",
                     f"« {w} » : {resume}. En poésie classique : {poesie}.")
    chapo = f"<strong>{escape(resume[0].upper() + resume[1:])}.</strong> En poésie classique : {escape(poesie)}."
    bloc = ('<p class="sy-div"><span>%s</span><small>%s</small></p>\n' % (escape(w), escape(so + " à l'oral"))
            + '<table>\n<thead><tr><th>Façon de compter</th><th>Syllabes</th></tr></thead>\n<tbody>\n'
            + f'<tr><td>À l\'oral (langage courant, chanson, rap)</td><td class="n">{f["oral"]}</td></tr>\n'
            + f'<tr><td>À l\'écrit (découpage de l\'école)</td><td class="n">{f["ecrit"]}</td></tr>\n'
            + f'<tr><td>En poésie, devant une consonne</td><td class="n">{f["cons"]}</td></tr>\n'
            + f'<tr><td>En poésie, devant une voyelle ou un h muet</td><td class="n">{f["voy"]}</td></tr>\n'
            + f'<tr><td>En poésie, à la fin du vers</td><td class="n">{f["fin"]}</td></tr>\n'
            + (f'<tr><td>En poésie, avec la diérèse</td><td class="n">{f["die"] + f["cons"] - n}</td></tr>\n' if f["die"] > n else "")
            + "</tbody>\n</table>\n")
    faits = [NOM_FR.get(n, "mot de %d syllabes" % n) + " à l'oral", _pl(len(w), "lettre", "lettres"),
             "rime féminine (e muet final)" if f["fem"] else "rime masculine"]
    return titre, desc, f"Combien de syllabes dans « {escape(w)} » ?", chapo, bloc, faits, "%s (%d)" % (w, n), ""


def fiche_en(f):
    w, n, opts = f["mot"], f["n"], f.get("opts")
    s = _pl(n, "syllable", "syllables")
    if opts and len(opts) > 1:
        nb = " or ".join(str(o) for o in opts)
        titre = _coupe70(f"How many syllables in “{w}”? {nb} syllables", f"Syllables in “{w}”: {nb}")
        resume = f"{nb} syllables, depending on the pronunciation"
    else:
        nb = str(n)
        titre = _coupe70(f"How many syllables in “{w}”? {s}", f"Syllables in “{w}”: {s}")
        resume = s
    nom = {1: "a one-syllable word (monosyllable)", 2: "a two-syllable word (disyllable)", 3: "a three-syllable word (trisyllable)"}.get(n, "a word of %d syllables (polysyllable)" % n)
    desc = _coupe160(f"How many syllables in “{w}”? {resume[0].upper() + resume[1:]}, according to the CMU Pronouncing Dictionary. With the spelling rule behind the count, in plain words.",
                     f"How many syllables in “{w}”? {resume[0].upper() + resume[1:]}, according to the CMU Pronouncing Dictionary.",
                     f"“{w}” has {resume} (CMU Pronouncing Dictionary).")
    chapo = f"<strong>{escape(resume[0].upper() + resume[1:])}.</strong> “{escape(w)}” is {nom}, according to the pronouncing dictionary."
    bloc = '<p class="sy-div"><span>%s</span><small>%s</small></p>\n' % (escape(w), escape(nb + (" syllable" if nb == "1" else " syllables")))
    G = regles.groupes_en(w)
    faits = [s if not (opts and len(opts) > 1) else nb + " syllables", _pl(len(w), "letter", "letters"), _pl(len(G), "group of vowel letters", "groups of vowel letters")]
    return titre, desc, f"How many syllables in “{escape(w)}”?", chapo, bloc, faits, "%s (%s)" % (w, nb), ""


def fiche_de(f):
    w, n, tr = f["mot"], f["n"], f["trenn"]
    sprech = "·".join(f["sil"])
    k = len(f["pos"])
    if k:
        titre = _coupe70(f"Silbentrennung von „{w}“: {tr} ({n} Silben)", f"„{w}“ trennen: {tr} ({n} Silben)", f"Silbentrennung „{w}“: {n} Silben")
        resume = f"{tr}: {_pl(k, 'Trennstelle', 'Trennstellen')}, {n} Sprechsilben"
    else:
        titre = _coupe70(f"Silbentrennung von „{w}“: nicht trennbar, {n} Silben ({sprech})", f"„{w}“ trennen: nicht trennbar ({n} Silben)")
        resume = f"Am Zeilenende nicht trennbar; gesprochen {n} Silben ({sprech})"
    desc = _coupe160(f"Wie trennt man „{w}“? {resume}. Mit der Regel der amtlichen Rechtschreibung, kurz erklärt, und ähnlichen Wörtern.",
                     f"Wie trennt man „{w}“? {resume}. Mit der Regel, kurz erklärt.",
                     f"Silbentrennung von „{w}“: {resume}.")
    chapo = f"<strong>{escape(resume)}.</strong>"
    bloc = ('<p class="sy-div">' + "<i>-</i>".join("<span>%s</span>" % escape(s) for s in tr.split("-")) + "<small>Trennung am Zeilenende</small></p>\n"
            + '<p class="sy-leg">Sprechsilben: <strong class="sy-sprech">%s</strong> (%d Silben)</p>\n' % (escape(sprech), n))
    if f.get("deux"):
        bloc += '<p class="sy-leg">Groß- oder kleingeschrieben („%s“, „%s“): Die Trennung ist dieselbe.</p>\n' % (escape(w), escape(w.lower()))
    faits = [f"{n} Silben", NOM_DE.get(n, "%d-silbig" % n), _pl(k, "Trennstelle", "Trennstellen") if k else "keine Trennstelle", _pl(len(w), "Buchstabe", "Buchstaben")]
    return titre, desc, f"Silbentrennung von „{escape(w)}“", chapo, bloc, faits, tr if k else sprech, ""


FICHE = {"it": fiche_it, "es": fiche_es, "fr": fiche_fr, "en": fiche_en, "de": fiche_de}
FICHES = {}       # {langue: [fiche…]} dans l'ordre de fréquence


def libelle(l, f):
    """Texte du lien vers la page d'un mot, depuis une page de rimes ou d'anagrammes."""
    w = f["mot"]
    if l == "it":
        return f"Divisione in sillabe di «{w}»: {div(f)}"
    if l == "es":
        return f"Separar en sílabas «{w}»: {div(f)}"
    if l == "fr":
        return f"Combien de syllabes dans « {w} » ?"
    if l == "en":
        return f"How many syllables in “{w}”?"
    return f"Silbentrennung von „{w}“: " + (f["trenn"] if f["pos"] else "·".join(f["sil"]))


def preparer():
    """Choisit les mots (une exécution de Node par langue) et publie leurs adresses dans langues.SYLLABES."""
    for l, n in NB.items():
        r = subprocess.run(["node", os.path.join(ICI, "moteurs.js"), l, str(n)], capture_output=True, text=True, check=True)
        FICHES[l] = json.loads(r.stdout)
        assert len({f["slug"] for f in FICHES[l]}) == len(FICHES[l])
        langues.SYLLABES[l] = {f["mot"].lower() if l == "de" else f["mot"]: (L[l]["prefixe"] + f["slug"], libelle(l, f)) for f in FICHES[l]}
    return FICHES


def voisins(l, fiches):
    """Pour chaque fiche : (mots de même rime ou terminaison, mots de même nombre de syllabes), 6 à 12 liens en tout."""
    cle = (lambda f: f["mot"][-3:]) if l == "en" else (lambda f: f.get("rime") or "")
    par_cle, par_n = {}, {}
    for i, f in enumerate(fiches):
        if cle(f):
            par_cle.setdefault(cle(f), []).append(i)
        par_n.setdefault(f["n"], []).append(i)
    out = []
    for i, f in enumerate(fiches):
        a = sorted((j for j in par_cle.get(cle(f), []) if j != i), key=lambda j: abs(j - i))[:6]
        pris = set(a) | {i}
        b = [j for j in sorted(par_n[f["n"]], key=lambda j: abs(j - i)) if j not in pris][:12 - len(a)]
        if len(a) + len(b) < 6:                       # mots très longs : on complète avec les plus proches en fréquence
            pris |= set(b)
            b += [j for j in sorted(range(len(fiches)), key=lambda j: abs(j - i)) if j not in pris][:6 - len(a) - len(b)]
        out.append((a, b))
    return out


def gabarit(l, chemin, titre, desc, h1, sur, chapo, corps, ld, favicon, BASE):
    t = textes.L[l]
    canon = BASE + chemin
    liens = t["liens"].format(compteurs=langues.PIED_COMPTEURS[l], mots="")
    return f"""<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{L[l]['locale']}">
<meta property="og:site_name" content="Syllabeo">
<meta property="og:title" content="{escape(titre)}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
{langues.style_mot()}
</head>
<body>
<div class="page">
{langues.selecteur(l, chemin)}
<header>
  <p class="sur">{sur}</p>
  <h1>{h1}</h1>
  <p class="chapo">{chapo}</p>
</header>
{langues.menu_leger(l, chemin)}
<main>
{corps}</main>
<footer>
  <p>{L[l]['pied']}</p>
  <p>{liens}</p>
</footer>
</div>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False).replace("</", "<\\/")}</script>
</body>
</html>
"""


def construire(BASE, favicon, dossier="site"):
    assert FICHES, "appeler preparer() d'abord"
    urls = []
    for l, fiches in FICHES.items():
        T = L[l]
        ana, rim = langues.ANAGRAMMES.get(l, {}), langues.RIMES.get(l, {})
        outil_ana = textes.L[l]["pages"]["anagramme"]["chemin"]
        vs = voisins(l, fiches)
        rendus = [FICHE[l](f) for f in fiches]
        os.makedirs(os.path.join(dossier, T["prefixe"].strip("/")), exist_ok=True)

        def lien(j):
            g = fiches[j]
            return '<li><a href="%s%s">%s</a></li>' % (T["prefixe"], g["slug"], escape(rendus[j][6]))
        for i, f in enumerate(fiches):
            w = f["mot"]
            titre, desc, h1, chapo, bloc, faits, court, accent = rendus[i]
            chemin = T["prefixe"] + f["slug"]
            cle = w.lower() if l == "de" else w
            boutons = '<a class="plein" href="%s">%s</a>' % (T["outil"] % quote(w), T["b_outil"].format(w=escape(w)))
            if cle in rim:
                boutons += '<a href="%s">%s</a>' % (rim[cle], T["b_rime"].format(w=escape(w)))
            elif T["rime_outil"] and (f.get("rime") or l == "fr"):
                boutons += '<a href="%s">%s</a>' % (T["rime_outil"] % quote(w), T["b_rime"].format(w=escape(w)))
            boutons += '<a href="%s">%s</a>' % (ana.get(cle) or (outil_ana + "?q=" + quote(w.lower())), T["b_ana"].format(w=escape(w)))
            phrases = regles.REGLES[l](f)[:MAX_PHRASES.get(l, 2)]
            if accent:
                phrases.append(escape(accent))
            a, b = vs[i]
            fil = '<p class="sy-fil"><a href="%s">%s</a> › <a href="%s">%s</a> › %s</p>\n' % (
                langues.ACCUEILS[l], T["accueil"], T["index"], T["nom_index"], escape(w))
            corps = (fil + f'<section class="outil sy" data-mot="{escape(w)}" data-n="{f["n"]}">\n' + bloc
                     + '<ul class="sy-faits">' + "".join("<li>%s</li>" % x for x in dict.fromkeys(faits) if x) + "</ul>\n"
                     + f'<p class="sy-liens">{boutons}</p>\n</section>\n'
                     + "<section>\n<h2>%s</h2>\n" % T["h2_regle"].format(w=escape(w), n=(" or ".join(str(o) for o in f["opts"]) + " syllables") if f.get("opts") else _pl(f["n"], "syllable", "syllables"))
                     + "".join("<p>%s</p>\n" % p for p in phrases) + "</section>\n"
                     + "<section>\n<h2>%s</h2>\n" % T["h2_voisins"]
                     + ('<p class="sy-sous">%s</p>\n<ul class="sy-mots">%s</ul>\n' % (T["rime"], "".join(lien(j) for j in a)) if a else "")
                     + ('<p class="sy-sous">%s</p>\n<ul class="sy-mots">%s</ul>\n' % (T["meme_n"], "".join(lien(j) for j in b)) if b else "")
                     + '<p><a href="%s">%s</a></p>\n</section>\n' % (T["index"], T["b_index"]))
            ld = [{"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": T["accueil"], "item": BASE + langues.ACCUEILS[l]},
                {"@type": "ListItem", "position": 2, "name": T["nom_index"], "item": BASE + T["index"]},
                {"@type": "ListItem", "position": 3, "name": w, "item": BASE + chemin}]}]
            html = gabarit(l, chemin, titre, desc, h1, T["sur"], chapo, corps, ld, favicon, BASE)
            with open(os.path.join(dossier, chemin.lstrip("/") + ".html"), "w", encoding="utf-8") as fh:
                fh.write(html)
            urls.append(BASE + chemin)

        # ---- index alphabétique (une page par langue)
        n = len(fiches)
        par_lettre = {}
        for i in sorted(range(n), key=lambda i: fiches[i]["slug"]):
            par_lettre.setdefault(fiches[i]["slug"][0].upper(), []).append(i)
        ancres = '<ul class="sy-ancres">' + "".join('<li><a href="#%s">%s</a></li>' % (c.lower(), c) for c in par_lettre) + "</ul>\n"
        corps = ('<p class="sy-fil"><a href="%s">%s</a> › %s</p>\n' % (langues.ACCUEILS[l], T["accueil"], T["nom_index"])
                 + "<section>\n<p>%s</p>\n%s</section>\n" % (T["idx_intro"], ancres)
                 + "".join('<section>\n<h2 id="%s">%s</h2>\n<ul class="sy-mots">%s</ul>\n</section>\n' % (c.lower(), c, "".join(lien(j) for j in js))
                           for c, js in par_lettre.items()))
        ld = [{"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": T["accueil"], "item": BASE + langues.ACCUEILS[l]},
            {"@type": "ListItem", "position": 2, "name": T["nom_index"], "item": BASE + T["index"]}]},
            {"@type": "CollectionPage", "name": T["idx_h1"], "url": BASE + T["index"], "inLanguage": l}]
        html = gabarit(l, T["index"], T["idx_titre"].format(n=n), T["idx_desc"].format(n=n), T["idx_h1"], T["sur"],
                       T["idx_chapo"].format(n=n), corps, ld, favicon, BASE)
        with open(os.path.join(dossier, T["index"].lstrip("/") + ".html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        urls.append(BASE + T["index"])

        # ---- liens depuis les pages d'outil : les 36 mots les plus courants et l'index
        section = ("<section>\n<h2>%s</h2>\n<p>%s</p>\n<ul class=\"sy-mots\">%s</ul>\n<p><a href=\"%s\">%s</a></p>\n</section>\n"
                   % (T["inj_h2"], T["inj_p"], "".join(lien(j) for j in range(min(36, n))), T["index"], T["inj_tout"].format(n=n)))
        for page in T["pages_outil"]:
            langues.injecter_section(page, section, dossier)
    return urls
