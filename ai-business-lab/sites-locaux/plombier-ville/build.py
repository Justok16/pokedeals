#!/usr/bin/env python3
"""Assemble le site d'une ville dans site/<ville>/ :

    python3 build.py <ville> <adresse du site>
    python3 build.py la-rochelle https://la-rochelle-plombier.com

Villes disponibles : voir gabarit/villes.json. Aucune dépendance : bibliothèque standard de Python.
Le dossier site/ est ignoré par git (voir .gitignore) : il se reconstruit à tout moment.
"""
import sys, os, json, shutil, datetime, re
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlparse

ICI = os.path.dirname(os.path.abspath(__file__))
GABARIT = os.path.join(ICI, "gabarit")
MAJ = "1er décembre 2026"  # date affichée sur la page des mentions légales
INSECABLE = " "

VILLES = json.load(open(os.path.join(GABARIT, "villes.json"), encoding="utf-8"))
if len(sys.argv) != 3 or sys.argv[1] not in VILLES:
    sys.exit("Usage : python3 build.py <ville> <adresse du site>\nVilles : %s\nExemple : python3 build.py la-rochelle https://la-rochelle-plombier.com" % ", ".join(VILLES))
CLE = sys.argv[1]
V = VILLES[CLE]
BASE = sys.argv[2].rstrip("/")
if not re.match(r"^https?://[^/\s]+$", BASE):
    sys.exit("L'adresse du site doit être de la forme https://domaine (sans chemin).")
if urlparse(BASE).hostname not in (V["domaine"], "www." + V["domaine"]) and not urlparse(BASE).hostname.endswith(".pages.dev") and urlparse(BASE).hostname != "localhost" and not urlparse(BASE).hostname.replace(".", "").isdigit():
    print("Attention : %s n'est pas le domaine prévu (%s)." % (BASE, V["domaine"]), file=sys.stderr)
SORTIE = os.path.join(ICI, "site", CLE)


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


GOUTTE = "M12 3c2.7 3.2 4.3 5.3 4.3 7.4a4.3 4.3 0 0 1-8.6 0C7.7 8.3 9.3 6.2 12 3z"
ICONES = {
    "logo": svg('<path d="M8.5 3.5h5"/><path d="M11 3.5V7"/><path d="M3 11V9.5A2.5 2.5 0 0 1 5.5 7H13a4.5 4.5 0 0 1 4.5 4.5V13"/><path d="M15 13h5"/><path d="M17.5 17v.01"/><path d="M17.5 20.5v.01"/>'),
    "fuite": svg('<path d="%s"/><path d="M3 19c1.5-1.4 3-1.4 4.5 0s3 1.4 4.5 0 3-1.4 4.5 0 3 1.4 4.5 0"/>' % GOUTTE),
    "chauffe": svg('<path d="M12 3c1 3.2-4 5.6-4 10.2a4 4 0 0 0 8 0c0-2-1-3.3-2-4.6-.2 1.5-.8 2.2-1.6 2.4.6-2.6.2-5.4-.4-8z"/><path d="M9.5 21h5"/>'),
    "robinet": svg('<path d="M3 7h9a4 4 0 0 1 4 4v1.5"/><path d="M7 7V4.5M5 4.5h4"/><path d="M16 15.2c1.2 1.4 1.8 2.3 1.8 3.1a1.8 1.8 0 0 1-3.6 0c0-.8.6-1.7 1.8-3.1z"/>'),
    "tuyau": svg('<path d="M3 8h11a4 4 0 0 1 4 4v9"/><path d="M3 13h6.5a1.5 1.5 0 0 1 1.5 1.5V21"/>'),
    "cle": svg('<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L3.5 17.5a1.8 1.8 0 0 0 2.6 2.6l5.7-5.7a4 4 0 0 0 5.3-5.3l-2.4 2.4-2.2-.6-.6-2.2z"/>'),
    "autre": svg('<circle cx="12" cy="12" r="8.5"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>'),
    "coche": svg('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8L16.2 9.5"/>'),
    "fleche": svg('<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'),
}


def icones(t):
    for nom, dessin in ICONES.items():
        t = t.replace("[[icone:" + nom + "]]", dessin)
    assert "[[icone:" not in t, "icône inconnue"
    return t


FOND_X = {"la-rochelle": "30%", "poitiers": "50%", "limoges": "50%", "angouleme": "55%"}
CREDITS_PHOTO = {"la-rochelle": "Xavier Foucrier", "poitiers": "Parsa Farjam", "limoges": "snap wander", "angouleme": "Clovis Wood"}


def jetons(t, strict=True, **plus):
    """Remplace {{ville}}, {{commune}}… par les valeurs de la ville courante."""
    val = {"ville": V["nom"], "dep": V["dep"], "depnum": V["depnum"], "cp": V["cp"], "zone": V["zone"],
           "exemple": V["ordre_exemple"], "credit_photo": CREDITS_PHOTO[CLE]}
    val.update(plus)
    for k, v in val.items():
        t = t.replace("{{" + k + "}}", v)
    assert not strict or "{{" not in t, "jeton non remplacé : " + t[t.index("{{"):t.index("{{") + 40]
    return t


class _Texte(HTMLParser):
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


def nav(items, courant):
    h = ""
    for s in items:
        actif = ' aria-current="page"' if s["chemin"] == courant else ""
        h += '<li><a href="%s"%s>%s</a></li>' % (s["chemin"], actif, s["nom"])
    return h


def hero(p, formulaire):
    return """<div class="bloc accroche">
    <div class="titre">
      <p class="sur">%s</p>
      <h1>%s</h1>
      <p class="chapo">%s</p>
    </div>
    %s
    <ul class="points">
      <li>[[icone:coche]]<span>Gratuit pour vous, sans engagement</span></li>
      <li>[[icone:coche]]<span>Votre demande va à une seule entreprise de plomberie</span></li>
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


def communes_puces(communes, sauf=None):
    return '<ul class="communes">' + "".join(
        '<li><a href="/plombier-%s">%s</a></li>' % (c["slug"], c["nom"]) for c in communes if c["slug"] != sauf) + "</ul>"


def autres_pages(cartes, courant, communes, sauf, creux=True):
    h = ('<section class="section%s" aria-labelledby="t-secteurs">\n<div class="bloc">\n<div class="entete">'
         '<p class="sur">Autres pages</p><h2 id="t-secteurs">Pour aller plus loin</h2></div>\n<div class="grille g3">\n') % (" creux" if creux else "")
    for s in cartes:
        if s["chemin"] != courant:
            h += '<a class="carte" href="%s"><h3>%s</h3><p>%s</p><span class="suite">Voir la page</span></a>\n' % (
                s["chemin"], s["carte"], s["resume"])
    h += "</div>\n"
    h += '<h3 class="apres">Autres communes du secteur</h3>\n' + communes_puces(communes, sauf)
    return h + "\n</div>\n</section>\n"


APPEL = """<section class="section" aria-label="Faire une demande">
<div class="bloc">
<div class="appel">
<div><h2>Un besoin de plomberie ? Décrivez-le.</h2><p>DIG16 transmet votre demande à une seule entreprise de plomberie. C'est gratuit et sans engagement. Ce site n'est pas un service d'urgence.</p></div>
<a class="bouton" href="#demande">Remplir le formulaire [[icone:fleche]]</a>
</div>
</div>
</section>
"""


def donnees_structurees(p, faq, fil=None):
    """Données prudentes : site, éditeur, page, fil d'Ariane, questions. Ni note, ni entreprise locale fictive."""
    editeur = {"@type": "Organization", "@id": BASE + "/#editeur", "name": "DIG16", "email": "contact@dig16.fr",
               "address": {"@type": "PostalAddress", "streetAddress": "13 rue Boitant", "postalCode": "16700",
                           "addressLocality": "Ruffec", "addressCountry": "FR"}}
    graphe = [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Plombier " + V["nom"], "inLanguage": "fr-FR",
         "description": "Service gratuit de mise en relation entre des particuliers et une entreprise de plomberie, édité par DIG16.",
         "publisher": {"@id": BASE + "/#editeur"}},
        editeur,
        {"@type": "WebPage", "@id": url(p["chemin"]) + "#page", "url": url(p["chemin"]), "name": texte_seul(p["titre"]),
         "description": texte_seul(p["desc"]), "inLanguage": "fr-FR", "isPartOf": {"@id": BASE + "/#site"}},
    ]
    if fil:
        graphe.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Plombier " + V["nom"], "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": fil, "item": url(p["chemin"])}]})
    if faq:
        graphe.append({"@type": "FAQPage", "@id": url(p["chemin"]) + "#faq", "mainEntity": [
            {"@type": "Question", "name": texte_seul(q), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(r)}}
            for q, r in faq]})
    brut = json.dumps({"@context": "https://schema.org", "@graph": graphe}, ensure_ascii=False)
    return '<script type="application/ld+json">' + brut.replace("</", "<\\/") + "</script>\n"


def page(gabarit, css, p, hero_html, corps, ld, js, navs, index=True, classe=""):
    canon = url(p["chemin"])
    h = gabarit
    for cle, val in (("%%HERO%%", hero_html), ("%%CORPS%%", corps), ("%%NAV%%", nav(navs["haut"], p["chemin"])),
                     ("%%NAV_PIED%%", navs["pied"]), ("%%TITRE%%", escape(p["titre"])),
                     ("%%DESC%%", escape(p["desc"])), ("%%CLASSE%%", classe)):
        h = h.replace(cle, val)
    h = typo(icones(h))
    # Après la typographie : adresses, style, données structurées et script ne doivent pas être modifiés.
    for cle, val in (("%%CANON%%", canon), ("%%BASE%%", BASE), ("%%CSS%%", css), ("%%LD%%", ld), ("%%JS%%", js),
                     ("%%ROBOTS%%", "" if index else '<meta name="robots" content="noindex,follow">\n')):
        h = h.replace(cle, val)
    assert "%%" not in h.replace(css, "").replace(js, ""), "jeton non remplacé dans " + p["chemin"]
    return h


def ecrire(nom, contenu):
    with open(os.path.join(SORTIE, nom), "w", encoding="utf-8") as f:
        f.write(contenu)


def main():
    donnees = json.loads(typo(jetons(lire("pages.json"), strict=False)))
    communes = V["communes"]
    gabarit, css = jetons(lire("page.html")), lire("style.css") + ":root{--fond-x:%s}" % FOND_X[CLE]
    formulaire, etapes = jetons(lire("formulaire.html")), jetons(lire("etapes.html"))
    verifier = jetons(lire("verifier.html"))
    js = "<script>\n" + lire("script.js") + "</script>"
    faits = "<ul class=\"coche prose\">" + "".join(
        "<li>[[icone:coche]]<div><span>%s</span></div></li>" % f for f in V["faits"]) + "</ul>"
    navs = {"haut": [dict(n, nom=jetons(n["nom"])) for n in donnees["nav"]],
            "pied": "".join('<li><a href="/plombier-%s">%s</a></li>' % (c["slug"], c["nom"]) for c in communes)}
    cartes = donnees["cartes"]

    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    urls = []

    def ecrire_page(p, corps, faq, accueil=False):
        p = {k: (jetons(v) if isinstance(v, str) else v) for k, v in p.items()}
        ld = donnees_structurees(p, faq, None if accueil else p["fil"])
        ecrire(p["fichier"], page(gabarit, css, p, hero(p, formulaire), corps, ld, js, navs))
        urls.append(url(p["chemin"]))

    def contenu(nom, **plus):
        t = jetons(lire("contenu", nom), **plus)
        return t.replace("[[faits]]", faits).replace("[[communes]]", communes_puces(communes))

    # Pages principales
    for p in donnees["pages"]:
        accueil = p["chemin"] == "/"
        corps = ("" if p.get("sans_etapes") else etapes) + contenu(p["contenu"])
        if not p.get("sans_verifier"):
            corps += verifier.replace('class="section creux"', 'class="section"') if accueil else verifier
        faq = [(jetons(q), jetons(r)) for q, r in p["faq"]]
        corps += faq_html(faq, not accueil) + autres_pages(cartes, p["chemin"], communes, None, accueil) + APPEL
        ecrire_page(p, corps, faq, accueil)

    # Pages de secteur : une par commune voisine, avec un angle différent chacune.
    for i, c in enumerate(communes):
        a = donnees["angles"][i % len(donnees["angles"])]
        plus = {"commune": c["nom"], "loc": c["loc"]}
        p = {"fichier": "plombier-%s.html" % c["slug"], "chemin": "/plombier-" + c["slug"], "exemple": jetons(V["ordre_exemple"]),
             "titre": jetons(a["titre"], **plus), "desc": jetons(a["desc"], **plus), "sur": jetons("{{commune}} · {{zone}}", **plus),
             "h1": jetons(a["h1"], **plus), "chapo": jetons(a["chapo"], **plus), "fil": c["nom"]}
        faq = [(jetons(q, **plus), jetons(r, **plus)) for q, r in a["faq"]]
        corps = etapes + contenu("secteur-intro.html", **plus) + contenu(a["contenu"], **plus) + verifier.replace(
            'class="section creux"', 'class="section creux"')
        corps += faq_html(faq, False) + autres_pages(cartes, None, communes, c["slug"], True) + APPEL
        # Typographie sur les textes jetonnés : faite dans page(), aucun traitement ici.
        p = dict(p, titre=typo(p["titre"]), desc=typo(p["desc"]), sur=typo(p["sur"]), h1=typo(p["h1"]), chapo=typo(p["chapo"]))
        faq = [(typo(q), typo(r)) for q, r in faq]
        ld = donnees_structurees(p, faq, p["fil"])
        ecrire(p["fichier"], page(gabarit, css, p, hero(p, formulaire), corps, ld, js, navs))
        urls.append(url(p["chemin"]))

    # Page partenaire
    part = {"fichier": "plombier-partenaire.html", "chemin": "/plombier-partenaire",
            "titre": jetons("Plombier à {{ville}} : devenir partenaire, 20 € par demande"),
            "desc": jetons("Entreprises de plomberie de {{ville}} : recevez les demandes de votre secteur. 20 € par demande transmise, prix net, aucun abonnement, aucune commission.")}
    hero_part = ('<div class="bloc accroche"><div class="titre"><p class="sur">Entreprises de plomberie</p>'
                 '<h1>Devenir le plombier partenaire de %s</h1>'
                 '<p class="chapo">Ce site reçoit les demandes de particuliers qui cherchent une entreprise de plomberie à %s. '
                 'DIG16 les transmet à une seule entreprise.</p></div></div>' % (V["nom"], V["nom"]))
    part = {k: typo(v) for k, v in part.items()}
    ecrire(part["fichier"], page(gabarit, css, part, typo(hero_part), contenu("partenaire.html"),
                                 donnees_structurees(part, None), "", navs, classe="legal"))
    urls.append(url(part["chemin"]))

    # Mentions légales
    legal = {"chemin": "/mentions-legales",
             "titre": typo(jetons("Mentions légales et données personnelles – Plombier {{ville}}")),
             "desc": typo(jetons("Éditeur, hébergeur, nature du service de mise en relation et protection des données personnelles du site Plombier {{ville}}."))}
    hero_legal = ('<div class="bloc accroche"><div class="titre"><p class="sur">Informations légales</p>'
                  '<h1>Mentions légales et données personnelles</h1>'
                  '<p class="chapo">Dernière mise à jour : %s.</p></div></div>' % MAJ)
    ecrire("mentions-legales.html", page(gabarit, css, legal, typo(hero_legal), contenu("mentions-legales.html"),
                                         donnees_structurees(legal, None), "", navs, index=False, classe="legal"))

    jour = datetime.date.today().isoformat()
    ecrire("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (escape(u), jour) for u in urls) + "</urlset>\n")
    ecrire("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    # Cloudflare Pages : en-têtes de sécurité. La fonction du formulaire est dans functions/api/demande.js.
    ecrire("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
           "  X-Frame-Options: SAMEORIGIN\n\nhttps://%s-plombier.pages.dev/*\n  X-Robots-Tag: noindex\n\n/fond*\n  Cache-Control: public, max-age=31536000, immutable\n" % CLE)
    ecrire("404.html", typo('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page introuvable</title>\n<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f7f2ea;color:#1b2126;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-family:Georgia,serif;font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#17598a;font-weight:700}@media (prefers-color-scheme:dark){body{background:#12171b;color:#ece6dc}a{color:#86c8ec}}</style>\n</head>\n<body>\n<main>\n<h1>Page introuvable</h1>\n<p>Cette page n\'existe pas ou a changé d\'adresse.</p>\n<p><a href="/">Retour à l\'accueil : plombier %s</a></p>\n</main>\n</body>\n</html>\n' % V["nom"]))
    # Seules les adresses /api/ passent par la fonction ; le reste est servi en fichiers statiques.
    for nom in ("fond", "fond-m"):
        shutil.copy(os.path.join(GABARIT, "fonds", "%s-%s.webp" % (nom, CLE)), os.path.join(SORTIE, nom + ".webp"))
    ecrire("_routes.json", '{"version": 1, "include": ["/api/*"], "exclude": []}\n')
    print("Site %s assemblé pour %s -> %s (%d pages indexables)" % (CLE, BASE, SORTIE, len(urls)))


if __name__ == "__main__":
    main()
