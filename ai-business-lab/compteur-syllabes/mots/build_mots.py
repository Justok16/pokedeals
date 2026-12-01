#!/usr/bin/env python3
"""Outils de mots en six langues : anagrammes, mots avec des lettres, mots à trous (Wordle, Motus).

Appelé par build.py : construire(BASE, css, favicon) écrit, dans site/ :
  - 3 pages d'outil par langue (EN : anagram solver, word unscrambler, Wordle solver) ;
  - 100 pages « anagrammes de … » par langue, faites des mêmes listes que l'outil ;
  - site/mots/<langue>.js (la liste de mots, chargée après l'affichage) et site/mots/licence.txt.
Les listes sont fabriquées par make_listes.py.
"""
import hashlib, itertools, json, os, sys, unicodedata
from html import escape
from urllib.parse import quote

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
sys.path.insert(0, ICI)
import langues
import textes

NB_PAGES = 100          # pages « anagrammes de … » par langue
MAX_RANG = 25000        # on ne fait de page que pour des mots assez courants
MAX_PAR_LONGUEUR = 40   # mots plus courts montrés par longueur sur une page « anagrammes de … »

CSS = """
input[type=text]{display:block;width:100%;border:1.5px solid var(--trait);border-radius:12px;padding:13px 14px;background:var(--fond);color:var(--encre);font:22px/1.3 Georgia,"Times New Roman",serif;letter-spacing:.04em}
input[type=text]:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
.aide{font-size:14px;color:var(--doux);margin:8px 0 0}
.etat{margin:16px 0 4px;font-weight:600;min-height:1.6em}
.champs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.champs .large{grid-column:1/-1}
.groupe{margin-top:14px;padding-top:12px;border-top:1px solid var(--trait)}
.groupe h3{font:700 13px system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--doux);margin:0 0 8px}
.mots-liste{display:flex;flex-wrap:wrap;gap:6px;margin:0}
.mots-liste .mot,.mot{display:inline-block;background:var(--puce);border-radius:8px;padding:3px 9px;font:18px/1.4 Georgia,"Times New Roman",serif;color:var(--encre);text-decoration:none}
a.mot:hover{background:var(--accent2);color:var(--fond)}
.mot.cible{background:var(--accent2);color:var(--fond)}
.aucun{color:var(--doux);margin:14px 0 0}
.bouton{display:inline-block;font-weight:700;border:1.5px solid var(--accent2);border-radius:999px;padding:9px 16px;text-decoration:none;color:var(--accent2)}
.bouton:hover{background:var(--accent2);color:var(--fond)}
@media (max-width:520px){.champs{grid-template-columns:1fr}}
"""

LIENS_TITRE = {"fr": "Anagrammes de mots courants", "es": "Anagramas de palabras comunes", "it": "Anagrammi di parole comuni", "en": "Anagrams of common words"}
LIENS_INTRO = {"fr": "Une page par mot : toutes ses anagrammes, et les mots plus courts avec les mêmes lettres.",
               "es": "Una página por palabra: todos sus anagramas y las palabras más cortas con las mismas letras.",
               "it": "Una pagina per parola: tutti i suoi anagrammi e le parole più corte con le stesse lettere.",
               "en": "One page per word: all its anagrams, and the shorter words made from the same letters."}
HOME = {"fr": "Compteur de syllabes", "es": "Separar en sílabas", "it": "Divisione in sillabe", "en": "Syllable Counter"}
BORNE = {"fr": "Les mots sont classés du plus courant au plus rare.", "es": "Las palabras van de la más común a la más rara.",
         "it": "Le parole vanno dalla più comune alla più rara.", "en": "Words are ranked from the most common to the rarest."}


for _c, _L in langues.PLUS.items():
    LIENS_TITRE[_c], LIENS_INTRO[_c], HOME[_c], BORNE[_c] = _L["liens_titre"], _L["liens_intro"], _L["home_nom"], _L["borne"]
FAQ_H = {"fr": "Questions fréquentes", "es": "Preguntas frecuentes", "it": "Domande frequenti", "en": "Frequently asked questions"}
AUTRES_H = {"fr": "Les autres outils", "es": "Otras herramientas", "it": "Gli altri strumenti", "en": "Other tools"}
for _c, _L in langues.PLUS.items():
    FAQ_H[_c], AUTRES_H[_c] = _L["faq_titre"], _L["autres_titre"]
ENTETE_JS = {"fr": "Liste de mots du solveur d'anagrammes. Source : Lexique 3.83 (New, Pallier, Brysbaert, Ferrand), http://www.lexique.org, CC BY-SA 4.0. Fichier dérivé diffusé sous CC BY-SA 4.0 : voir /mots/licence.txt.",
             "es": "Lista de palabras del buscador de anagramas. FrequencyWords (Hermit Dave) y Hunspell es_ES, CC BY-SA 4.0. Archivo derivado bajo CC BY-SA 4.0: ver /mots/licence.txt.",
             "it": "Lista di parole del risolutore di anagrammi. Wiktionary e FrequencyWords (Hermit Dave), CC BY-SA 4.0. File derivato con la stessa licenza: vedi /mots/licence.txt.",
             "en": "Word list of the anagram solver. ENABLE (public domain) ranked with FrequencyWords (Hermit Dave), CC BY-SA 4.0: see /mots/licence.txt.",
             "de": "Wortliste des Anagramm-Lösers. FrequencyWords (Hermit Dave) und Hunspell de_DE_frami als Filter, CC BY-SA 4.0. Abgeleitete Datei unter CC BY-SA 4.0: siehe /mots/licence.txt.",
             "pt": "Lista de palavras do buscador de anagramas. FrequencyWords (Hermit Dave), Hunspell pt_BR como filtro e Wiktionary, CC BY-SA 4.0. Arquivo derivado sob CC BY-SA 4.0: veja /mots/licence.txt."}


def norm(s, lang=None):
    if lang == "de":      # ä ö ü ß sont des lettres à part ; tout autre accent disparaît
        s = s.lower()
        return "".join(c if c in "äöüß" else "".join(d for d in unicodedata.normalize("NFD", c) if unicodedata.category(d) != "Mn") for c in s)
    s = s.lower().replace("œ", "oe").replace("æ", "ae").replace("ß", "ss")
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def majuscule(c):
    return "ẞ" if c == "ß" else c.upper()


def lire_liste(lang):
    return open(os.path.join(ICI, "listes", lang + ".txt"), encoding="utf-8").read().split()


def choisir(mots, lang=None):
    """Groupes d'anagrammes les plus courants : (rang du meilleur mot, signature, indices). Triés par rang."""
    cles = [norm(w, lang) for w in mots]
    par_sig = {}
    for i, k in enumerate(cles):
        par_sig.setdefault("".join(sorted(k)), []).append(i)
    groupes = []
    for sig, idx in par_sig.items():
        if not 4 <= len(sig) <= 9 or idx[0] >= MAX_RANG:
            continue
        if len({cles[i] for i in idx}) < 3:
            continue
        groupes.append((idx[0], sig, idx))
    groupes.sort()
    pris, vus = [], set()
    for rang, sig, idx in groupes:
        slug = cles[idx[0]].replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
        if slug in vus:
            continue
        vus.add(slug)
        pris.append((rang, sig, idx, slug))
        if len(pris) == NB_PAGES:
            break
    return cles, par_sig, pris


def plus_courts(sig, par_sig, taille_min=3):
    """Mots formés avec une partie des lettres de la signature : { longueur: [indices triés] }."""
    out = {}
    n = len(sig)
    for k in range(n - 1, taille_min - 1, -1):
        trouves = set()
        for c in set(itertools.combinations(sig, k)):
            trouves.update(par_sig.get("".join(c), ()))
        if trouves:
            out[k] = sorted(trouves)
    return out


def entete(t, titre, desc, canon, BASE, chemin, favicon, css, hreflang=True):
    alt = langues.hreflang(BASE, chemin) if hreflang else ""
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canon}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['og']}">
<meta property="og:title" content="{escape(titre)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}{CSS}</style>
</head>
"""


def pied(t, lang):
    return f"""<footer>
  <p>{t['pied']}</p>
  <p>{t['liens'].format(compteurs=langues.PIED_COMPTEURS[lang], mots='')}</p>
  <p>{t['attrib']}</p>
</footer>
"""


def formulaire(t, mode):
    c = t["champs"]
    if mode == "motif":
        champs = f"""<div class="champs">
    <div class="large"><label class="champ" for="modele">{escape(c['modele'])}</label><input type="text" id="modele" maxlength="30" placeholder="{escape(c['modele_ph'])}" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
    <div class="large"><label class="champ" for="mal">{escape(c['mal'])}</label><input type="text" id="mal" maxlength="30" placeholder="{escape(c['mal_ph'])}" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
    <div><label class="champ" for="contient">{escape(c['contient'])}</label><input type="text" id="contient" maxlength="26" placeholder="{escape(c['contient_ph'])}" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
    <div><label class="champ" for="exclut">{escape(c['exclut'])}</label><input type="text" id="exclut" maxlength="26" placeholder="{escape(c['exclut_ph'])}" autocomplete="off" autocapitalize="characters" spellcheck="false"></div>
    <div><label class="champ" for="debut">{escape(c['debut'])}</label><input type="text" id="debut" maxlength="15" autocomplete="off" autocapitalize="none" spellcheck="false"></div>
    <div><label class="champ" for="fin">{escape(c['fin'])}</label><input type="text" id="fin" maxlength="15" autocomplete="off" autocapitalize="none" spellcheck="false"></div>
  </div>"""
    else:
        champs = f"""<label class="champ" for="lettres">{escape(c['lettres'])}</label>
  <input type="text" id="lettres" maxlength="30" placeholder="{escape(c['lettres_ph'])}" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" enterkeyhint="search">
  <p class="aide">{escape(textes.AIDE_JOKER[t['lang']])}</p>"""
    return champs


def construire(BASE, css, favicon, dossier="site"):
    moteur = open(os.path.join(ICI, "mots.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_mots.js"), encoding="utf-8").read()
    os.makedirs(os.path.join(dossier, "mots"), exist_ok=True)
    open(os.path.join(dossier, "mots", "licence.txt"), "w", encoding="utf-8").write(textes.LICENCE)
    urls = []
    for lang in langues.LANGUES_PUBLIEES:
        t = textes.L[lang]
        mots = lire_liste(lang)
        texte_liste = " ".join(mots)
        empreinte = hashlib.sha256(texte_liste.encode("utf-8")).hexdigest()[:12]
        entete_js = ENTETE_JS[lang]
        js = ("/* %s */\n(function(r){var d=%s;r.MOTS_DONNEES=d;if(r.Mots&&r.Mots.charger)r.Mots.charger(d);})(typeof window!==\"undefined\"?window:this);\n"
              % (entete_js, json.dumps({"v": 1, "langue": lang, "n": len(mots), "empreinte": empreinte, "mots": texte_liste}, ensure_ascii=False)))
        open(os.path.join(dossier, "mots", lang + ".js"), "w", encoding="utf-8").write(js)

        cles, par_sig, pris = choisir(mots, lang)
        prog = t["prog"]
        # --- liens vers les pages « anagrammes de … », glissés dans la page d'outil
        liens = (f'<section>\n<h2>{LIENS_TITRE[lang]}</h2>\n<p>{LIENS_INTRO[lang]}</p>\n<p class="mots-liste">'
                 + " ".join(f'<a class="mot" lang="{lang}" href="{prog["prefixe"]}{slug}">{escape(mots[idx[0]])}</a>' for _, _, idx, slug in pris)
                 + "</p>\n</section>\n")

        # --- pages d'outil
        for cle_page, p in t["pages"].items():
            chemin, mode = p["chemin"], p["mode"]
            canon = BASE + chemin
            courant = chemin if chemin in [c for c, _ in langues.NAVS[lang]] else t["pages"]["anagramme"]["chemin"]
            nav = f'<nav class="outils" aria-label="{t["aria_nav"]}">' + "".join(
                f'<a href="{c}"' + (' aria-current="page"' if c == courant else "") + f">{n}</a>" for c, n in langues.NAVS[lang]) + "</nav>"
            autres_cles = [k for k in t["pages"] if k != cle_page]
            cartes = []
            for k in autres_cles:
                q = t["pages"][k]
                cartes.append((q["chemin"], q["h1"], q["chapo"].split(". ")[0].rstrip(".") + "."))
            for carte in (langues.CARTE_COMPTEUR[lang], ):
                cartes.append(carte)
            cartes.append((langues.ACCUEILS[lang], HOME[lang], t["pied"].split(". ")[0] + "."))
            cartes = cartes[:4]
            autres = f'<section>\n<h2>{AUTRES_H[lang]}</h2>\n<div class="cartes">' + "".join(
                f'<a href="{c}"><strong>{escape(ti)}</strong><span>{escape(d)}</span></a>' for c, ti, d in cartes) + "</div>\n</section>\n"
            faq_h = FAQ_H[lang]
            faq = f"<section>\n<h2>{faq_h}</h2>\n" + "".join(f"<details><summary>{escape(q)}</summary><p>{escape(r)}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
            graph = [{"@type": "WebApplication", "name": p["h1"], "url": canon, "inLanguage": lang, "applicationCategory": "GameApplication",
                      "operatingSystem": t["os"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
                     {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}]
            ex = t["exemples"]["motif"] if mode == "motif" else t["exemples"]["lettres" if mode == "lettres" else "anagramme"]
            conf = dict(mode=mode, lang=lang, locale=t["locale"], liste="/mots/%s.js?v=%s" % (lang, empreinte), mot=t["mot"], exemple=ex, **t["ui"])
            html = entete(t, p["titre"], p["desc"], canon, BASE, chemin, favicon, css) + f"""<body>
<div class="page">
{langues.selecteur(lang, chemin)}
<header>
  <p class="sur">{t["sur"]}</p>
  <h1>{escape(p["h1"])}</h1>
  <p class="chapo">{escape(p["chapo"])}</p>
</header>
{nav}
<main>
<section class="outil" aria-label="{escape(p['h1'])}">
  {formulaire(t, mode)}
  <div class="boutons">
    <button type="button" id="exemple">{escape(t['champs']['exemple'])}</button>
    <button type="button" id="effacer">{escape(t['champs']['effacer'])}</button>
  </div>
  <p class="etat" id="etat" role="status" aria-live="polite"></p>
  <div id="sortie"></div>
</section>
{p["contenu"].replace("{liens_prog}", liens if mode == "anagramme" else "")}{faq}{autres}</main>
{pied(t, lang)}</div>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
<script>
{moteur}
</script>
<script>window.MOTS_TXT = {json.dumps(conf, ensure_ascii=False).replace("</", "<\\/")};</script>
<script>
{interface}
</script>
</body>
</html>
"""
            fichier = os.path.join(dossier, chemin.lstrip("/") + ".html")
            os.makedirs(os.path.dirname(fichier), exist_ok=True)
            open(fichier, "w", encoding="utf-8").write(html)
            urls.append(canon)

        # --- pages « anagrammes de … »
        par_longueur = {}
        for rang, sig, idx, slug in pris:
            par_longueur.setdefault(len(sig), []).append(slug)
        for pos, (rang, sig, idx, slug) in enumerate(pris):
            chemin = prog["prefixe"] + slug
            canon = BASE + chemin
            groupe = []
            for i in idx:
                if mots[i] not in groupe:
                    groupe.append(mots[i])
            principal = mots[idx[0]]
            autres_mots = [w for w in groupe if w != principal]
            lettres = ", ".join(majuscule(c) for c in sig)
            maj = "".join(majuscule(c) for c in principal)
            courts = plus_courts(sig, par_sig)
            sont_groupe = set(idx)
            liste_txt = ", ".join(autres_mots[:6]) + ("…" if len(autres_mots) > 6 else "")
            n_autres = len(autres_mots)
            f = dict(mot=principal, MOT=maj, k=len(sig), LETTRES=lettres, n=n_autres, liste=liste_txt)
            n_txt = f"{n_autres} {t['anagramme'][1 if n_autres > 1 else 0]}"
            intro = (prog["intro"] if n_autres > 1 else prog["intro_un"]).format(n_autres=n_txt, **{k: v for k, v in f.items() if k != "n"})
            titre = prog["titre"].format(**f)
            desc = prog["desc"].format(**dict(f, liste=", ".join(autres_mots[:4])))
            nav = f'<nav class="outils" aria-label="{t["aria_nav"]}">' + "".join(
                f'<a href="{c}">{n}</a>' for c, n in langues.NAVS[lang]) + "</nav>"
            blocs = ""
            for k in sorted(courts, reverse=True):
                lst = [i for i in courts[k] if i not in sont_groupe]
                if not lst:
                    continue
                montre = lst[:MAX_PAR_LONGUEUR]
                blocs += (f'<section class="groupe"><h3>{prog["de_lettres"].format(k=k, n=len(lst))}</h3><p class="mots-liste">'
                          + " ".join(f'<span class="mot" lang="{lang}">{escape(mots[i])}</span>' for i in montre)
                          + ("…" if len(lst) > len(montre) else "") + "</p></section>\n")
            voisins = [s for s in par_longueur.get(len(sig), []) if s != slug]
            if len(voisins) > 12:
                p0 = par_longueur[len(sig)].index(slug)
                voisins = (voisins[p0:] + voisins[:p0])[:12]
            idx_slug = {s: mots[ix[0]] for _, _, ix, s in pris}
            autres_liens = (f'<section>\n<h2>{prog["autres"]}</h2>\n<p>{prog["autres_intro"]}</p>\n<p class="mots-liste">'
                            + " ".join(f'<a class="mot" lang="{lang}" href="{prog["prefixe"]}{s}">{escape(idx_slug[s])}</a>' for s in voisins) + "</p>\n</section>\n") if voisins else ""
            tool_p = t["pages"]["anagramme"]["chemin"]
            graph = [{"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": HOME[lang], "item": BASE + langues.ACCUEILS[lang]},
                {"@type": "ListItem", "position": 2, "name": prog["tool_nom"], "item": BASE + tool_p},
                {"@type": "ListItem", "position": 3, "name": prog["h1"].format(**f), "item": canon}]}]
            html = entete(t, titre, desc, canon, BASE, chemin, favicon, css, hreflang=False) + f"""<body>
<div class="page">
{langues.selecteur(lang, chemin)}
<header>
  <p class="sur">{prog["fil"]} · {len(sig)} {t['mot'][1]}</p>
  <h1>{escape(prog["h1"].format(**f))}</h1>
  <p class="chapo">{escape(intro)}</p>
</header>
{nav}
<main>
<section class="outil">
  <h2 style="margin-top:0">{prog["tous"]}</h2>
  <p class="mots-liste">{" ".join(f'<span class="mot{" cible" if w == principal else ""}" lang="{lang}">{escape(w)}</span>' for w in groupe)}</p>
  <p class="aide">{BORNE[lang]}</p>
  <div class="boutons"><a class="bouton" href="{tool_p}?q={quote(cles[idx[0]])}">{prog["essayer"]}</a></div>
</section>
<section>
<h2>{prog["courts"].format(**f)}</h2>
<p>{escape(prog["courts_intro"].format(**f))}</p>
{blocs}</section>
{autres_liens}</main>
{pied(t, lang)}</div>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
</body>
</html>
"""
            fichier = os.path.join(dossier, chemin.lstrip("/") + ".html")
            os.makedirs(os.path.dirname(fichier), exist_ok=True)
            open(fichier, "w", encoding="utf-8").write(html)
            urls.append(canon)
    return urls


if __name__ == "__main__":
    print(len(construire("https://syllabeo.com", "", "", sys.argv[1] if len(sys.argv) > 1 else "site")), "pages")
