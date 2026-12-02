"""Gabarit commun des pages allemandes de syllabes et de rimes (/de/silbentrennung, /de/reime, /de/reime-auf/…).

Même structure que les autres pages allemandes (mots/build_plus.py) : barre de langue, en-tête, menu « Alle Werkzeuge »,
pied de page avec les liens de tous les outils allemands, plus une ligne de sources sous le pied.
"""
import json
from html import escape
from html.parser import HTMLParser
import langues

SUR = "Kostenloses Tool · ohne Anmeldung"
PIED = ("Kostenlose Werkzeuge für deutsche Wörter: Silbentrennung, Reime, Anagramme und Zähler. Die Berechnung läuft auf Ihrem Gerät. "
        "Website von <a href=\"https://dig16.fr/\">DIG16</a>.")
QUELLEN = ("Trennung und Aussprache: <a href=\"https://de.wiktionary.org/\" rel=\"nofollow\">Wiktionary</a> (über kaikki.org, CC BY-SA 4.0), "
           "Trennmuster der Deutschsprachigen Trennmustermannschaft (MIT), Häufigkeiten von "
           "<a href=\"https://github.com/hermitdave/FrequencyWords\" rel=\"nofollow\">FrequencyWords</a> (CC BY-SA 4.0). "
           "<a href=\"/de/LIZENZ-DATEN.txt\">Einzelheiten</a>.")


class _Texte(HTMLParser):
    def __init__(self):
        super().__init__(); self.m = []

    def handle_data(self, d):
        self.m.append(d)


def texte(t):
    p = _Texte(); p.feed(t); p.close()
    return "".join(p.m)


def faq_html(items):
    return "<section>\n<h2>Häufige Fragen</h2>\n" + "".join(
        "<details><summary>%s</summary><p>%s</p></details>\n" % (q, r) for q, r in items) + "</section>\n"


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": texte(q),
            "acceptedAnswer": {"@type": "Answer", "text": texte(r)}} for q, r in items]}


def ld(graphe):
    return ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graphe}, ensure_ascii=False)
            .replace("</", "<\\/") + "</script>")


def cartes(liste):
    return ('<section>\n<h2>Weitere Werkzeuge</h2>\n<div class="cartes">' + "".join(
        '<a href="%s"><strong>%s</strong><span>%s</span></a>' % (c, escape(t), escape(d)) for c, t, d in liste) + "</div>\n</section>\n")


def page(BASE, css, favicon, chemin, titre, desc, h1, chapo, corps, scripts="", attributs="", sopra="", index=True, par_mot=None):
    """Page allemande complète. `h1` et `chapo` sont du HTML déjà échappé ; titre et desc du texte brut.
    par_mot : style propre au module pour une page « par mot » (Reime auf …) ; le style du site vient alors de /commun.css
    (en cache) et le menu est le menu léger."""
    style = "<style>%s</style>" % css if par_mot is None else langues.style_mot(par_mot)
    menu = langues.menu("de", chemin) if par_mot is None else langues.menu_leger("de", chemin)
    og_desc = '<meta property="og:description" content="%s">' % escape(desc) if par_mot is None else ""
    assert len(titre) <= 70, (chemin, len(titre), titre)
    assert len(desc) <= 165, (chemin, len(desc), desc)
    canon = BASE + chemin
    LG = langues.PLUS["de"]
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titre)}</title>
<meta name="description" content="{escape(desc)}">
{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, chemin) if index else ''}
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Syllabeo">
<meta property="og:title" content="{escape(titre)}">
{og_desc}
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
{style}
</head>
<body{attributs}>
<div class="page">
{langues.selecteur("de", chemin)}
<header>
  {sopra}<p class="sur">{SUR}</p>
  <h1>{h1}</h1>
  <p class="chapo">{chapo}</p>
</header>
{menu}
<main>
{corps}
</main>
<footer>
  <p>{PIED}</p>
  <p>{LG["pied_compteurs"]}<a href="{LG["legal"]["chemin"]}">{escape(LG["legal"]["h1"])}</a></p>
  <p>{QUELLEN}</p>
</footer>
</div>
{scripts}
</body>
</html>
"""


def migliaia(n):
    """1234567 → « 1.234.567 » (Tausenderpunkt, wie auf den anderen deutschen Seiten)."""
    return "{:,}".format(n).replace(",", ".")
