#!/usr/bin/env python3
"""Assemble le site dans site/ : python3 build.py https://adresse-du-site

Sans argument, l'adresse par défaut est https://couvreurs-charente.com.
Aucune dépendance : bibliothèque standard de Python uniquement.
"""
import sys, os, json, shutil, datetime
from html import escape
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
GABARIT = os.path.join(ICI, "gabarit")
SORTIE = os.path.join(ICI, "site")
BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://couvreurs-charente.com").rstrip("/")
MAJ = "30 novembre 2026"  # date affichée sur la page des mentions légales

INSECABLE = " "


def lire(*nom):
    with open(os.path.join(GABARIT, *nom), encoding="utf-8") as f:
        return f.read()


def typo(t):
    """Typographie française : espaces insécables et apostrophes courbes."""
    for a, b in ((" ?", INSECABLE + "?"), (" !", INSECABLE + "!"), (" ;", INSECABLE + ";"),
                 (" :", INSECABLE + ":"), ("« ", "«" + INSECABLE), (" »", INSECABLE + "»"), ("'", "’")):
        t = t.replace(a, b)
    return t


def svg(corps):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + corps + "</svg>")


ICONES = {
    "logo": svg('<path d="M3 12 12 4.5 21 12"/><path d="M5 18c1.75-2.4 3.5-2.4 4.67 0 1.16 2.4 3.5 2.4 4.66 0 1.17-2.4 2.92-2.4 4.67 0"/>'),
    "fuite": svg('<path d="M3 10.5 12 3.5l9 7"/><path d="M12 12.5c1.9 2.3 2.9 3.8 2.9 5.2a2.9 2.9 0 0 1-5.8 0c0-1.4 1-2.9 2.9-5.2z"/>'),
    "reparation": svg('<path d="M3 11.5 12 4.5l9 7"/><path d="M6 10v9.5h12V10"/><path d="M10 13h4v3.5h-4z"/>'),
    "renovation": svg('<path d="M2.5 11.5 12 4l9.5 7.5"/><path d="M6 13 12 8.3 18 13"/><path d="M6.5 13v7h11v-7"/>'),
    "demoussage": svg('<path d="M3 8c1.5-2.2 3-2.2 4.5 0s3 2.2 4.5 0 3-2.2 4.5 0 3 2.2 4.5 0"/><path d="M3 13c1.5-2.2 3-2.2 4.5 0s3 2.2 4.5 0 3-2.2 4.5 0 3 2.2 4.5 0"/><path d="M3 18c1.5-2.2 3-2.2 4.5 0s3 2.2 4.5 0 3-2.2 4.5 0 3 2.2 4.5 0"/>'),
    "zinguerie": svg('<path d="M3 5.5h15a3.5 3.5 0 0 1-3.5 3.5h-8A3.5 3.5 0 0 1 3 5.5z"/><path d="M14 9v3.5a2 2 0 0 0 2 2h.5a2 2 0 0 1 2 2V20"/>'),
    "autre": svg('<circle cx="12" cy="12" r="8.5"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>'),
    "coche": svg('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8L16.2 9.5"/>'),
    "fleche": svg('<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'),
}


def icones(t):
    for nom, dessin in ICONES.items():
        t = t.replace("[[icone:" + nom + "]]", dessin)
    assert "[[icone:" not in t, "icône inconnue"
    return t


class _Texte(HTMLParser):
    """Extrait le texte d'un fragment HTML (pour les données structurées)."""
    def __init__(self):
        super().__init__()
        self.morceaux = []

    def handle_data(self, d):
        self.morceaux.append(d)


def texte_seul(t):
    p = _Texte()
    p.feed(t)
    p.close()
    return "".join(p.morceaux)


def url(chemin):
    return BASE + chemin


def nav(secteurs, courant, puces=True):
    h = ""
    for s in secteurs:
        actif = ' aria-current="page"' if s["chemin"] == courant else ""
        h += '<li><a href="%s"%s>%s</a></li>' % (s["chemin"], actif, s["nom"])
    return h


def hero(p, formulaire):
    if p.get("besoin"):
        formulaire = formulaire.replace("<option>%s</option>" % p["besoin"], "<option selected>%s</option>" % p["besoin"])
    return """<div class="bloc accroche">
    <div class="titre">
      <p class="sur">%s</p>
      <h1>%s</h1>
      <p class="chapo">%s</p>
    </div>
    %s
    <ul class="points">
      <li>[[icone:coche]]<span>Gratuit pour vous, sans engagement</span></li>
      <li>[[icone:coche]]<span>Votre demande va à un couvreur local, pas à une liste d'entreprises</span></li>
      <li>[[icone:coche]]<span>Vos coordonnées ne sont jamais revendues</span></li>
    </ul>
    <div class="motif" aria-hidden="true"></div>
  </div>""" % (p["sur"], p["h1"], p["chapo"], formulaire.replace("%%EXEMPLE_COMMUNE%%", p["exemple"]))


def faq_html(items, creux=False):
    h = ('<section class="section%s" aria-labelledby="t-faq">\n<div class="bloc">\n<div class="entete">'
         '<p class="sur">Questions fréquentes</p><h2 id="t-faq">Ce que l\'on nous demande souvent</h2></div>\n<div class="faq">\n') % (" creux" if creux else "")
    for q, r in items:
        h += "<details><summary>%s</summary><p>%s</p></details>\n" % (q, r)
    return h + "</div>\n</div>\n</section>\n"


def autres_secteurs(secteurs, courant, creux=True):
    h = ('<section class="section%s" aria-labelledby="t-secteurs">\n<div class="bloc">\n<div class="entete">'
         '<p class="sur">Secteurs</p><h2 id="t-secteurs">Les autres pages du site</h2>'
         '<p>Chaque page traite un sujet différent, utile quel que soit l\'endroit où vous habitez en Charente.</p></div>\n'
         '<div class="grille g3">\n') % (" creux" if creux else "")
    for s in secteurs:
        if s["chemin"] != courant:
            h += '<a class="carte" href="%s"><h3>%s</h3><p>%s</p><span class="suite">Voir la page</span></a>\n' % (
                s["chemin"], s["carte"], s["resume"])
    return h + "</div>\n</div>\n</section>\n"


APPEL = """<section class="section" aria-label="Faire une demande">
<div class="bloc">
<div class="appel">
<div><h2>Un besoin de toiture ? Décrivez-le.</h2><p>DIG16 transmet votre demande à un couvreur local. C'est gratuit et sans engagement.</p></div>
<a class="bouton" href="#demande">Remplir le formulaire [[icone:fleche]]</a>
</div>
</div>
</section>
"""


def donnees_structurees(p, site, faq, fil=None):
    editeur = {"@type": "Organization", "@id": BASE + "/#editeur", "name": "DIG16",
               "email": "contact@dig16.fr",
               "address": {"@type": "PostalAddress", "streetAddress": "13 rue Boitant", "postalCode": "16700",
                           "addressLocality": "Ruffec", "addressCountry": "FR"}}
    graphe = [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Couvreur Charente", "inLanguage": "fr-FR",
         "description": site, "publisher": {"@id": BASE + "/#editeur"}},
        editeur,
        {"@type": "WebPage", "@id": url(p["chemin"]) + "#page", "url": url(p["chemin"]), "name": texte_seul(p["titre"]),
         "description": texte_seul(p["desc"]), "inLanguage": "fr-FR", "isPartOf": {"@id": BASE + "/#site"}},
    ]
    if fil:
        graphe.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Couvreur en Charente", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": fil, "item": url(p["chemin"])}]})
    if faq:
        graphe.append({"@type": "FAQPage", "@id": url(p["chemin"]) + "#faq", "mainEntity": [
            {"@type": "Question", "name": texte_seul(q), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(r)}}
            for q, r in faq]})
    brut = json.dumps({"@context": "https://schema.org", "@graph": graphe}, ensure_ascii=False)
    # « </ » ne doit pas apparaître dans un bloc <script>.
    return '<script type="application/ld+json">' + brut.replace("</", "<\\/") + "</script>\n"


def page(gabarit, css, p, hero_html, corps, ld, js, secteurs, index=True, classe=""):
    canon = url(p["chemin"])
    h = gabarit
    for cle, val in (("%%HERO%%", hero_html), ("%%CORPS%%", corps), ("%%NAV%%", nav(secteurs, p["chemin"])),
                     ("%%NAV_PIED%%", nav(secteurs, None)), ("%%TITRE%%", escape(p["titre"])),
                     ("%%DESC%%", escape(p["desc"])), ("%%CLASSE%%", classe)):
        h = h.replace(cle, val)
    h = typo(icones(h))
    # Après la typographie : adresses, style, données structurées et script ne doivent pas être modifiés.
    for cle, val in (("%%CANON%%", canon), ("%%BASE%%", BASE), ("%%CSS%%", css), ("%%LD%%", ld), ("%%JS%%", js),
                     ("%%ROBOTS%%", "" if index else '<meta name="robots" content="noindex,follow">\n')):
        h = h.replace(cle, val)
    assert "%%" not in h.replace(css, "").replace(js, ""), "jeton non remplacé dans " + p["chemin"]
    return h


def main():
    donnees = json.loads(typo(lire("pages.json")))
    secteurs = donnees["secteurs"]
    gabarit, css = lire("page.html"), lire("style.css") + ":root{--fond-x:70%}"
    formulaire, etapes, verifier = lire("formulaire.html"), lire("etapes.html"), lire("verifier.html")
    js = "<script>\n" + lire("script.js") + "</script>"
    site_desc = typo("Service gratuit de mise en relation entre des particuliers et un couvreur local en Charente, édité par DIG16.")

    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    urls = []
    for p in donnees["pages"]:
        accueil = p["chemin"] == "/"
        corps = etapes + lire("contenu", p["contenu"])
        if not accueil:
            corps += verifier.replace('class="section creux"', 'class="section"')
        corps += faq_html(p["faq"], not accueil) + autres_secteurs(secteurs, p["chemin"], accueil) + APPEL
        ld = donnees_structurees(p, site_desc, p["faq"], None if accueil else p["fil"])
        html = page(gabarit, css, p, hero(p, formulaire), corps, ld, js, secteurs)
        with open(os.path.join(SORTIE, p["fichier"]), "w", encoding="utf-8") as f:
            f.write(html)
        urls.append(url(p["chemin"]))

    part = {"chemin": "/couvreur-partenaire", "titre": "Couvreur en Charente : devenir partenaire et recevoir des demandes",
            "desc": "Artisans couvreurs de Charente : recevez les demandes de travaux de toiture de votre secteur. 20 € par demande au lancement, puis abonnement dès 79 € par mois. Aucune commission."}
    hero_part = ('<div class="bloc accroche"><div class="titre"><p class="sur">Artisans couvreurs</p>'
                 '<h1>Devenir le couvreur partenaire de votre secteur</h1>'
                 '<p class="chapo">Ce site reçoit les demandes de particuliers qui cherchent un couvreur en Charente. '
                 'DIG16 les transmet à un artisan local.</p></div></div>')
    html = page(gabarit, css, part, hero_part, lire("contenu", "partenaire.html"), donnees_structurees(part, site_desc, None), "", secteurs, classe="legal")
    with open(os.path.join(SORTIE, "couvreur-partenaire.html"), "w", encoding="utf-8") as f:
        f.write(html)
    urls.append(url(part["chemin"]))

    legal = {"chemin": "/mentions-legales", "titre": "Mentions légales et données personnelles – Couvreur Charente",
             "desc": "Éditeur, hébergeur, nature du service de mise en relation et protection des données personnelles du site Couvreur Charente."}
    hero_legal = ('<div class="bloc accroche"><div class="titre"><p class="sur">Informations légales</p>'
                  '<h1>Mentions légales et données personnelles</h1>'
                  '<p class="chapo">Dernière mise à jour : %s.</p></div></div>' % MAJ)
    ld = donnees_structurees(legal, site_desc, None)
    html = page(gabarit, css, legal, hero_legal, lire("contenu", "mentions-legales.html"), ld, "", secteurs,
                index=False, classe="legal")
    with open(os.path.join(SORTIE, "mentions-legales.html"), "w", encoding="utf-8") as f:
        f.write(html)

    jour = datetime.date.today().isoformat()
    with open(os.path.join(SORTIE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (escape(u), jour) for u in urls)
                + "</urlset>\n")
    with open(os.path.join(SORTIE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    # Cloudflare Pages : en-têtes de sécurité. La fonction du formulaire est dans functions/api/demande.js.
    with open(os.path.join(SORTIE, "_headers"), "w", encoding="utf-8") as f:
        f.write("/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
                "  X-Frame-Options: SAMEORIGIN\n\nhttps://couvreurs-charente.pages.dev/*\n  X-Robots-Tag: noindex\n\n/fond*\n  Cache-Control: public, max-age=31536000, immutable\n")
    with open(os.path.join(SORTIE, "404.html"), "w", encoding="utf-8") as f:
        f.write('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page introuvable</title>\n<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f1e7;color:#1d2b4f;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-family:Georgia,serif;font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#1d2b4f;font-weight:700}</style>\n</head>\n<body>\n<main>\n<h1>Page introuvable</h1>\n<p>Cette page n\'existe pas ou a changé d\'adresse.</p>\n<p><a href="/">Retour à l\'accueil : trouver un couvreur en Charente</a></p>\n</main>\n</body>\n</html>\n')
    # Seules les adresses /api/ passent par la fonction ; le reste est servi en fichiers statiques.
    with open(os.path.join(SORTIE, "_routes.json"), "w", encoding="utf-8") as f:
        f.write('{"version": 1, "include": ["/api/*"], "exclude": []}\n')
    apercu = os.path.join(GABARIT, "apercu.png")
    if os.path.exists(apercu):
        shutil.copy(apercu, os.path.join(SORTIE, "apercu.png"))
    with open(os.path.join(SORTIE, "e66ac9e347734c08a1eab2b01aa04e8f.txt"), "w") as f:  # clé IndexNow
        f.write("e66ac9e347734c08a1eab2b01aa04e8f")
    for nom in ("fond", "fond-m"):
        shutil.copy(os.path.join(GABARIT, "fonds", nom + "-toit.webp"), os.path.join(SORTIE, nom + ".webp"))
    print("Site assemblé pour", BASE, "->", sorted(os.listdir(SORTIE)))


if __name__ == "__main__":
    main()
