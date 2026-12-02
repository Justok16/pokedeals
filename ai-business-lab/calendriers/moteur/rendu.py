"""Gabarit HTML commun et composants (tableaux, calendrier annuel, compte à rebours, FAQ, sources)."""
import calendar, datetime, json, re
from html import escape
from html.parser import HTMLParser
from . import textes as TX
from .sources import S

INSECABLE = " "   # espace fine insécable (typographie française)


class Contexte:
    """Réglages du site (adresse, date de génération), fixés par build.py."""
    base = "https://exemple.com"
    aujourdhui = datetime.date.today()
    css_version = "1"
    plafonds = {}   # entrée de menu -> dernière année publiée (ex. puentes : seulement les années du BOE)


def typo_fr(h):
    """Espaces insécables avant ; : ! ? et dans les guillemets, seulement dans le texte (pas dans les balises)."""
    morceaux = re.split(r"(<[^>]+>)", h)
    for i in range(0, len(morceaux), 2):
        t = morceaux[i]
        t = re.sub(r" ([;:!?»])", INSECABLE + r"\1", t)
        t = t.replace("« ", "«" + INSECABLE)
        morceaux[i] = t
    return "".join(morceaux)


class _Texte(HTMLParser):
    def __init__(self):
        super().__init__()
        self.m = []

    def handle_data(self, d):
        self.m.append(d)


def texte_seul(h):
    p = _Texte()
    p.feed(h)
    p.close()
    return re.sub(r"\s+", " ", "".join(p.m)).strip()


ICONE = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect x="3" y="5" width="26" height="24" rx="5" fill="var(--carte)" '
         'stroke="var(--encre)" stroke-width="2"/><path d="M3 12h26" stroke="var(--encre)" stroke-width="2"/><path d="M10 3v5M22 3v5" '
         'stroke="var(--encre)" stroke-width="2.4" stroke-linecap="round"/><rect x="17" y="17" width="7" height="7" rx="2" fill="var(--ferie)"/></svg>')
ICONE_AGENDA = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false">'
                '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4M12 13v5M9.5 15.5h5"/></svg>')
ICONE_IMPRIMER = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true" focusable="false">'
                  '<path d="M7 9V3h10v6M7 17H5a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4a2 2 0 0 1-2 2h-2"/><path d="M7 14h10v7H7z"/></svg>')

NAVS = {
    "fr": [("/jours-feries-{a}", "Jours fériés"), ("/ponts-{a}", "Ponts"), ("/vacances-scolaires-{a}", "Vacances scolaires"),
           ("/calendrier-{a}", "Calendrier"), ("/numero-de-semaine", "N° de semaine"), ("/paques-{a}", "Pâques")],
    "de": [("/de/feiertage-{a}", "Feiertage"), ("/de/brueckentage-{a}", "Brückentage"), ("/de/ferien-{a}", "Ferien"),
           ("/de/kalender-{a}", "Kalender"), ("/de/kalenderwoche", "Kalenderwoche"), ("/de/ostern-{a}", "Ostern")],
    "es": [("/es/festivos-{a}", "Festivos"), ("/es/puentes-{a}", "Puentes"), ("/es/calendario-{a}", "Calendario"),
           ("/es/numero-de-semana", "Número de semana"), ("/es/semana-santa-{a}", "Semana Santa")],
}
ACCUEILS = {"fr": "/", "de": "/de", "es": "/es"}
NOMS_LANGUES = {"fr": "Français", "de": "Deutsch", "es": "Español"}
LOCALES = {"fr": "fr_FR", "de": "de_DE", "es": "es_ES"}


def url(chemin):
    return Contexte.base + chemin


def annee_nav():
    """Année proposée dans le menu : l'année en cours, ou la suivante à partir de novembre (période de recherche)."""
    a = Contexte.aujourdhui
    return a.year + 1 if a.month >= 11 else a.year


# --------------------------------------------------------------------------------------------- composants

def etiquettes(f, lang):
    e = ""
    if f.get("partiel"):
        e += ' <span class="etiq">%s</span>' % TX.UI[lang]["partiel"]
    if f.get("confirmer"):
        e += ' <span class="etiq conf">%s</span>' % TX.UI[lang]["a_confirmer"]
    if f["date"].weekday() >= 5:
        e += ' <span class="etiq">%s</span>' % TX.UI[lang]["weekend"]
    return e


def tableau_feries(feries, lang, colonne_note=False, lien=None):
    u = TX.UI[lang]
    h = '<div class="defile"><table>\n<thead><tr><th scope="col">%s</th><th scope="col">%s</th><th scope="col">%s</th></tr></thead>\n<tbody>\n' % (
        u["nom"], u["date"], u["jour"])
    for f in feries:
        d = f["date"]
        nom = escape(f["nom"])
        if lien:
            nom = lien(f, nom)
        note = ('<br><span class="petit">%s</span>' % escape(f["note"])) if (colonne_note and f.get("note")) else ""
        h += '<tr data-date="%s" data-src="%s"><td>%s%s%s</td><td class="d">%s</td><td class="%s">%s</td></tr>\n' % (
            d.isoformat(), f["src"], nom, etiquettes(f, lang), note, TX.jour_mois(d, lang) + (" %d" % d.year if lang != "es" else " de %d" % d.year),
            "we" if d.weekday() >= 5 else "", TX.jour_semaine(d, lang))
    return h + "</tbody></table></div>\n"


def calendrier_annuel(annee, lang, marques, id_=""):
    """marques : {date: (classe, titre)} ; classe f = férié, p = pont / partiel, c = à confirmer."""
    jc = TX.JOURS_COURTS[lang]
    h = '<div class="mois-grille"%s>\n' % (' id="%s"' % id_ if id_ else "")
    for m in range(1, 13):
        h += '<section class="mois" aria-label="%s %d"><h3>%s %d</h3><table><thead><tr><th class="kw" scope="col"><abbr title="%s">%s</abbr></th>' % (
            TX.MOIS[lang][m - 1], annee, TX.MOIS[lang][m - 1], annee, {"fr": "Semaine", "de": "Kalenderwoche", "es": "Semana"}[lang],
            TX.SEM_COURT[lang].rstrip("."))
        h += "".join('<th scope="col">%s</th>' % x for x in jc) + "</tr></thead><tbody>"
        for semaine in calendar.Calendar(0).monthdatescalendar(annee, m):
            h += '<tr><td class="kw">%d</td>' % semaine[0].isocalendar()[1]
            for d in semaine:
                if d.month != m:
                    h += "<td></td>"
                    continue
                cl = ["s%d" % (d.weekday() + 1)] if d.weekday() >= 5 else []
                titre = ""
                if d in marques:
                    cl.append(marques[d][0])
                    titre = ' title="%s"' % escape(marques[d][1], quote=True)
                h += '<td data-d="%s"%s%s>%d</td>' % (d.isoformat(), (' class="%s"' % " ".join(cl)) if cl else "", titre, d.day)
            h += "</tr>"
        h += "</tbody></table></section>\n"
    return h + "</div>\n"


def bloc_compte(liste, lang, titre=None):
    """liste : [(date, nom)] triée. Le texte initial est calculé à la date de génération ; le script le met à jour."""
    u = TX.UI[lang]
    auj = Contexte.aujourdhui
    futurs = [(d, n) for d, n in liste if d >= auj]
    data = escape(json.dumps([[d.isoformat(), n] for d, n in liste], ensure_ascii=False), quote=True)
    if futurs:
        d, n = futurs[0]
        jours = (d - auj).days
        n_jours = ("%d Tagen" % jours) if lang == "de" else TX.nombre_jours(jours, lang)   # « in 4 Tagen » (datif)
        tete = u["aujourdhui"] if jours == 0 else u["demain"] if jours == 1 else "%s %s" % (u["dans"].capitalize(), n_jours)
        corps = '<span class="n">%d</span><span class="t"><strong>%s</strong><span>%s · %s</span></span>' % (jours, escape(n), tete, TX.date_longue(d, lang))
    else:
        corps = '<span class="n">–</span><span class="t"></span>'
    return '<div class="compte" data-compte="%s" role="status" aria-label="%s">%s</div>\n' % (data, escape(titre or u["prochain"]), corps)


def bloc_boutons(lang, ics=None, imprimer=False):
    u = TX.UI[lang]
    h = '<div class="boutons">'
    if ics:
        h += '<a class="bouton" href="%s" download>%s%s</a>' % (ics, ICONE_AGENDA, u["agenda"])
    if imprimer:
        h += '<button class="bouton" type="button" data-imprimer hidden>%s%s</button>' % (ICONE_IMPRIMER, u["imprimer"])
    h += "</div>\n"
    if ics:
        h += '<p class="aide">%s</p>\n' % u["ics_aide"]
    return h


def bloc_sources(cles, lang, extra=""):
    u = TX.UI[lang]
    h = '<section class="sources" aria-labelledby="t-sources"><h2 id="t-sources">%s</h2><ul>\n' % u["sources"]
    vus = []
    for c in cles:
        if c in vus:
            continue
        vus.append(c)
        s = S[c]
        h += '<li><a href="%s" rel="noopener">%s</a>, %s %s.</li>\n' % (escape(s["url"], quote=True), escape(s["titre"]), u["consulte"], TX.date_longue(s["consulte"], lang, jour=False))
    return h + "</ul>" + extra + "</section>\n"


def faq_html(items, lang):
    h = '<section aria-labelledby="t-faq"><h2 id="t-faq">%s</h2>\n' % TX.UI[lang]["faq"]
    for q, r in items:
        h += "<details><summary>%s</summary><p>%s</p></details>\n" % (q, r)
    return h + "</section>\n"


def puces(liens, courant=None):
    return '<ul class="puces">' + "".join('<li><a href="%s"%s>%s</a></li>' % (c, ' aria-current="page"' if c == courant else "", escape(n)) for c, n in liens) + "</ul>\n"


def cartes(liens):
    return '<div class="cartes">' + "".join('<a href="%s"><strong>%s</strong><span>%s</span></a>' % (c, escape(t), escape(d)) for c, t, d in liens) + "</div>\n"


# --------------------------------------------------------------------------------------------- page

def donnees_structurees(lang, chemin, titre, desc, fil, faq, dataset=None):
    g = [{"@type": "WebPage", "@id": url(chemin) + "#page", "url": url(chemin), "name": titre, "description": desc,
          "inLanguage": lang, "isPartOf": {"@id": Contexte.base + "/#site"}, "dateModified": Contexte.aujourdhui.isoformat(),
          "publisher": {"@id": Contexte.base + "/#editeur"}}]
    if chemin in ACCUEILS.values():
        g += [{"@type": "WebSite", "@id": Contexte.base + "/#site", "url": Contexte.base + "/", "name": TX.UI[lang]["site"],
               "inLanguage": ["fr", "de", "es"], "publisher": {"@id": Contexte.base + "/#editeur"}},
              {"@type": "Organization", "@id": Contexte.base + "/#editeur", "name": "DIG16", "email": "contact@dig16.fr",
               "url": "https://dig16.fr/", "address": {"@type": "PostalAddress", "streetAddress": "13 rue Boitant", "postalCode": "16700",
                                                       "addressLocality": "Ruffec", "addressCountry": "FR"}}]
    if fil:
        g.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": url(c)} for i, (n, c) in enumerate(fil)]})
    if faq:
        g.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": texte_seul(q), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(r)}} for q, r in faq]})
    if dataset:
        g.append(dict({"@type": "Dataset", "inLanguage": lang, "creator": {"@id": Contexte.base + "/#editeur"},
                       "license": "https://creativecommons.org/licenses/by/4.0/", "isAccessibleForFree": True}, **dataset))
    brut = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)
    return '<script type="application/ld+json">' + brut.replace("</", "<\\/") + "</script>"


def page(lang, chemin, titre, desc, h1, corps, chapo="", sur="", fil=None, faq=None, alternates=None, dataset=None,
         index=True, nav_actif=None):
    """Assemble une page complète. `fil` : [(nom, chemin)] sans l'accueil (ajouté ici)."""
    assert len(titre) <= 70, "titre trop long (%d) : %s" % (len(titre), titre)
    assert 50 <= len(desc) <= 160, "description de %d signes : %s" % (len(desc), desc)
    u = TX.UI[lang]
    a = annee_nav()
    fil_complet = [(u["accueil"], ACCUEILS[lang])] + (fil or [])
    if chemin == ACCUEILS[lang]:
        fil_complet = []
    menu = "".join('<li><a href="%s"%s>%s</a></li>' % (c.format(a=min(a, Contexte.plafonds.get(c, a))), ' aria-current="page"' if nav_actif == c else "", n)
                   for c, n in NAVS[lang])
    alt = dict(alternates or {})
    langues = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (
        alt.get(l, ACCUEILS[l]), l, l, ' aria-current="true"' if l == lang else "", l.upper()) for l in ("fr", "de", "es"))
    hreflang = ""
    if alt and len(alt) > 1:
        alt[lang] = chemin
        hreflang = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (l, url(c)) for l, c in sorted(alt.items()))
        if "fr" in alt:
            hreflang += '<link rel="alternate" hreflang="x-default" href="%s">\n' % url(alt["fr"])
    fil_html = ""
    if fil_complet:
        fil_html = '<nav class="fil" aria-label="%s"><ol>%s</ol></nav>' % (u["fil_aria"], "".join(
            ('<li><a href="%s">%s</a></li>' % (c, escape(n))) if i < len(fil_complet) - 1 else '<li aria-current="page">%s</li>' % escape(n)
            for i, (n, c) in enumerate(fil_complet)))
    entete = '<header class="titre">%s<h1>%s</h1>%s</header>' % (
        '<p class="sur">%s</p>' % sur if sur else "", h1, '<p class="chapo">%s</p>' % chapo if chapo else "")
    contenu = entete + "\n<main>\n" + corps + (faq_html(faq, lang) if faq else "") + "</main>"
    if lang == "fr":
        contenu = typo_fr(contenu)
    ld = donnees_structurees(lang, chemin, titre, desc, fil_complet, faq, dataset)
    pied_liens = " · ".join('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (ACCUEILS[l], l, l, NOMS_LANGUES[l]) for l in ("fr", "de", "es"))
    pied = '<p>%s</p><p>%s <a href="https://dig16.fr/">DIG16</a> · <a href="%s">%s</a> · %s</p>' % (
        u["pied"], u["edite"], u["legal_url"], u["legal"], pied_liens)
    if lang == "fr":
        pied = typo_fr(pied)
    return """<!doctype html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titre)s</title>
<meta name="description" content="%(desc)s">
%(robots)s<link rel="canonical" href="%(canon)s">
%(hreflang)s<meta property="og:type" content="website">
<meta property="og:locale" content="%(locale)s">
<meta property="og:title" content="%(titre)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:image" content="%(base)s/og/%(lang)s.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6f5f1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111418" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v=%(v)s">
</head>
<body>
<div class="page">
<div class="haut"><a class="marque" href="%(accueil)s">%(icone)s<span>%(site)s</span></a><nav class="langues" aria-label="%(lang_aria)s">%(langues)s</nav></div>
<nav class="menu" aria-label="%(menu_aria)s"><ul>%(menu)s</ul></nav>
%(fil)s
%(contenu)s
<footer>%(pied)s</footer>
</div>
%(ld)s
<script src="/assets/app.js?v=%(v)s" defer></script>
</body>
</html>
""" % dict(lang=lang, titre=escape(titre), desc=escape(desc, quote=True), robots="" if index else '<meta name="robots" content="noindex,follow">\n',
           canon=url(chemin) if chemin != "/" else Contexte.base + "/", hreflang=hreflang, locale=LOCALES[lang], base=Contexte.base,
           v=Contexte.css_version, accueil=ACCUEILS[lang], icone=ICONE, site=u["site"], lang_aria=u["lang_aria"], langues=langues,
           menu_aria=u["menu_aria"], menu=menu, fil=fil_html, contenu=contenu, pied=pied, ld=ld)
