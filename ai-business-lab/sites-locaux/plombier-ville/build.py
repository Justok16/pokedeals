#!/usr/bin/env python3
"""Assemble le site d'une ville dans site/<ville>/ :

    python3 build.py <ville> <adresse du site>
    python3 build.py la-rochelle https://la-rochelle-plombier.com

Villes disponibles : voir gabarit/villes.json. Aucune dépendance : bibliothèque standard de Python.
Le dossier site/ est ignoré par git (voir .gitignore) : il se reconstruit à tout moment.
"""
import sys, os, json, shutil, datetime, re, unicodedata
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlparse, quote

ICI = os.path.dirname(os.path.abspath(__file__))
GABARIT = os.path.join(ICI, "gabarit")
MAJ = "1er décembre 2026"  # date affichée sur la page des mentions légales
INSECABLE = "\u00a0"  # espace insécable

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
# Sites retirés de Google sans être supprimés : noindex sur toutes les pages (balise meta et en-tête X-Robots-Tag).
# robots.txt continue d'autoriser l'exploration, sinon Google ne verrait jamais le noindex. Voir README.
SITES_NOINDEX = set()  # réindexation de tous les sites décidée le 04-12-2026
NOINDEX = CLE in SITES_NOINDEX
# Liste optionnelle de plombiers : la page /liste-plombiers-<ville> n'est créée que si ce fichier existe (format : README).
# (variable d'environnement FICHIER_PROS : autre fichier, pour tester sans créer de données dans gabarit/pros/)
FICHIER_PROS = os.environ.get("FICHIER_PROS") or os.path.join(GABARIT, "pros", CLE + ".json")
CHEMIN_LISTE = "/liste-plombiers-" + CLE



def autres_services(adresse):
    """Liens « Autres services DIG16 » (même ville ou même département), lus dans ../reseau.json."""
    import json as _j, os as _o
    from urllib.parse import urlparse as _u
    chemin = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "reseau.json")
    liens = _j.load(open(chemin, encoding="utf-8")).get(_u(adresse).netloc.replace("www.", ""), [])
    return "".join(f'          <li><a href="{u}">{t}</a></li>\n' for u, t in liens)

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
    # Offre aux professionnels : cadeau (essai), ticket (à l'unité), clé (location), mallette, téléphone, email.
    "pro_essai": svg('<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8"/><path d="M12 8v12"/><path d="M12 8C10.5 4.5 6.5 4.5 6.5 6.8 6.5 8 9 8 12 8zM12 8c1.5-3.5 5.5-3.5 5.5-1.2C17.5 8 15 8 12 8z"/>'),
    "pro_unite": svg('<path d="M3.5 7h17v3a2 2 0 0 0 0 4v3h-17v-3a2 2 0 0 0 0-4z"/><path d="M14.5 7.5v1.5M14.5 11.25v1.5M14.5 15v1.5"/>'),
    "pro_location": svg('<circle cx="8" cy="15.5" r="4.5"/><path d="m11.3 12.2 8.7-8.7"/><path d="m16.5 7 2.5 2.5"/><path d="m14.2 9.3 2 2"/>'),
    "pro": svg('<rect x="3" y="7.5" width="18" height="12" rx="2"/><path d="M9 7.5v-2A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5v2"/><path d="M3 12.5h18"/><path d="M10.5 12.5v1.5h3v-1.5"/>'),
    "telephone": svg('<path d="M5.2 3.5h3.3l1.6 4.1-2.1 1.5a11.5 11.5 0 0 0 6.9 6.9l1.5-2.1 4.1 1.6v3.3a1.7 1.7 0 0 1-1.8 1.7A16.5 16.5 0 0 1 3.5 5.3a1.7 1.7 0 0 1 1.7-1.8z"/>'),
    "email": svg('<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6.2L20.5 7"/>'),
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
           "exemple": V["ordre_exemple"], "credit_photo": CREDITS_PHOTO[CLE], "ville_url": quote(V["nom"]),
           "objet_pro": quote("Recevoir les demandes – Plombier " + V["nom"]),
           "intro_desc": "Service de mise en relation édité par DIG16, pas une entreprise de plomberie."}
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
      <li>[[icone:coche]]<span>DIG16 vous rappelle, aucun plombier engagé d'avance</span></li>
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
<div><h2>Un besoin de plomberie ? Décrivez-le.</h2><p>DIG16 reçoit votre demande et cherche un plombier disponible. C'est gratuit et sans engagement. Ce site n'est pas un service d'urgence.</p></div>
<a class="bouton" href="#demande">Remplir le formulaire [[icone:fleche]]</a>
</div>
</div>
</section>
"""


ENCART_PRO = """<section class="section serre" aria-label="Pour les professionnels">
<div class="bloc"><div class="encart-pro"><span class="ico">[[icone:pro]]</span>
<p><strong>Vous êtes plombier à {{ville}} ?</strong>Ce site peut vous envoyer ses demandes. La première est offerte, puis 30 € (40 € en cas d'urgence) par demande. Un seul professionnel par ville, sans abonnement.</p>
<a class="bouton second" href="/plombier-partenaire">Voir l'offre [[icone:fleche]]</a></div></div>
</section>
"""

HERO_PRO = """<div class="bloc accroche">
    <div class="titre">
      <p class="sur">Pour les plombiers de {{ville}}</p>
      <h1>Plombier à {{ville}} ? Ce site peut travailler pour vous</h1>
      <p class="chapo">Des particuliers de {{ville}} et des environs décrivent ici leur besoin de plomberie. Ces demandes peuvent être pour vous. Essayez gratuitement, puis payez seulement les demandes reçues.</p>
      <div class="actions-pro">
        <a class="bouton" href="tel:+33687910214">[[icone:telephone]]Appeler le 06 87 91 02 14</a>
        <a class="bouton contour" href="mailto:contact@dig16.fr?subject={{objet_pro}}">[[icone:email]]Écrire à DIG16</a>
      </div>
    </div>
    <div class="resume-pro">
      <h2>En bref</h2>
      <ul>
        <li><span class="ico">[[icone:pro_essai]]</span><div><b>1re demande offerte</b><span>Pour essayer, sans engagement.</span></div></li>
        <li><span class="ico">[[icone:pro_unite]]</span><div><b>Puis 30 € par demande</b><span>Seulement les demandes qualifiées.</span></div></li>
        <li><span class="ico">[[icone:pro_location]]</span><div><b>Un seul professionnel par ville</b><span>Ou par secteur. Sans supplément.</span></div></li>
      </ul>
      <p class="libre">Un seul plombier par ville (ou par secteur) reçoit les demandes. Aujourd'hui, la place est libre.</p>
    </div>
    <ul class="points">
      <li>[[icone:coche]]<span>Aucune commission sur vos travaux</span></li>
      <li>[[icone:coche]]<span>Aucune demande revendue à d'autres</span></li>
      <li>[[icone:coche]]<span>Sans abonnement, sans engagement</span></li>
    </ul>
  </div>"""


def cle_tri(t):
    return unicodedata.normalize("NFD", t).encode("ascii", "ignore").decode().lower()


def charger_pros(chemin):
    """Liste optionnelle de professionnels (voir README) : None si le fichier n'existe pas."""
    if not os.path.exists(chemin):
        return None
    with open(chemin, encoding="utf-8") as f:
        pros = json.load(f)
    assert isinstance(pros, list) and pros, chemin + " : une liste d'objets non vide est attendue"
    for p in pros:
        # forme, siren, source_tel : notes internes de vérification, jamais affichées.
        assert isinstance(p, dict) and set(p) <= {"nom", "commune", "telephones", "site", "forme", "siren", "source_tel"}, "%s : champ inconnu dans %r" % (chemin, p)
        assert isinstance(p.get("nom"), str) and p["nom"].strip() and isinstance(p.get("commune"), str) and p["commune"].strip(), "%s : nom et commune obligatoires dans %r" % (chemin, p)
        tels = p.get("telephones")
        # Liste vide permise (carte sans numéro). Numéros fixes seulement : aucun mobile (06, 07) n'est publié.
        assert isinstance(tels, list) and all(
            isinstance(t, list) and len(t) == 2 and isinstance(t[0], str) and re.match(r"^\+33[1-589]\d{8}$", t[1] or "")
            and not t[0].startswith(("06", "07")) for t in tels), \
            "%s : telephones doit valoir [] ou [[\"05 46 ..\", \"+33546..\"]] (pas de 06 ni de 07) dans %r" % (chemin, p)
        assert p.get("site") is None or re.match(r"^https?://[^\s\"<>]+$", p["site"]), "%s : site invalide dans %r" % (chemin, p)
    return sorted(pros, key=lambda p: cle_tri(p["nom"]))


def corps_liste(pros, metier, verifier):
    cartes = ""
    for p in pros:
        t = ("<p>%s</p>" % " · ".join('<a href="tel:%s">%s</a>' % (escape(n), escape(a)) for a, n in p["telephones"])) if p["telephones"] else ""
        w = ('<p><a href="%s" rel="noopener nofollow" target="_blank">Site de l\'entreprise</a></p>' % escape(p["site"])) if p.get("site") else ""
        cartes += '<div class="carte"><h3>%s</h3><p>%s</p>%s%s</div>\n' % (escape(p["nom"]), escape(p["commune"]), t, w)
    return ('<section class="section"><div class="bloc"><div class="prose">'
            '<p><strong>Cette liste n\'est pas exhaustive.</strong> DIG16 l\'a établie à partir des sites des entreprises et d\'annuaires publics. '
            'Les entreprises sont classées par ordre alphabétique : ce n\'est ni un classement, ni une recommandation.</p>'
            '<p><strong>Ordre alphabétique. Personne ne paie pour figurer sur cette liste. Si un professionnel devient partenaire, il sera signalé à part.</strong></p>'
            '<p>DIG16 n\'a aucun lien commercial avec ces entreprises, ne touche aucune commission et n\'a vérifié ni leurs assurances ni la qualité de leur travail. '
            'Avant toute intervention, demandez un prix ou un devis écrit : voir <a href="%s">nos points de vérification</a>.</p>'
            '<p>Une entreprise de cette liste ne veut pas y figurer, ou un renseignement est faux ? Écrivez à '
            '<a href="mailto:contact@dig16.fr?subject=%s">contact@dig16.fr</a> : le changement est fait sous 48 heures.</p>'
            '</div><div class="grille g3" style="margin-top:24px">%s</div></div></section>') % (verifier, quote("Liste " + metier), cartes)


def donnees_structurees(p, faq, fil=None):
    """Données prudentes : site, éditeur, page, fil d'Ariane, questions. Ni note, ni entreprise locale fictive."""
    editeur = {"@type": "Organization", "@id": BASE + "/#editeur", "name": "DIG16", "email": "contact@dig16.fr",
               "address": {"@type": "PostalAddress", "streetAddress": "13 rue Boitant", "postalCode": "16700",
                           "addressLocality": "Ruffec", "addressCountry": "FR"}}
    graphe = [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Plombier " + V["nom"], "inLanguage": "fr-FR",
         "description": "Service gratuit de mise en relation avec un plombier, édité par DIG16. Pas une entreprise de plomberie.",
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
    longueurs(p)
    h = gabarit
    for cle, val in (("%%HERO%%", hero_html), ("%%CORPS%%", corps), ("%%NAV%%", nav(navs["haut"], p["chemin"])),
                     ("%%AUTRES%%", autres_services(BASE)), ("%%NAV_PIED%%", navs["pied"]), ("%%TITRE%%", escape(p["titre"])),
                     ("%%DESC%%", escape(p["desc"])), ("%%CLASSE%%", classe)):
        h = h.replace(cle, val)
    h = typo(icones(h))
    # Après la typographie : adresses, style, données structurées et script ne doivent pas être modifiés.
    for cle, val in (("%%CANON%%", canon), ("%%BASE%%", BASE), ("%%CSS%%", css), ("%%LD%%", ld), ("%%JS%%", js),
                     ("%%ROBOTS%%", '<meta name="robots" content="noindex, follow">\n' if NOINDEX else ("" if index else '<meta name="robots" content="noindex,follow">\n'))):
        h = h.replace(cle, val)
    assert "%%" not in h.replace(css, "").replace(js, ""), "jeton non remplacé dans " + p["chemin"]
    return h


def ecrire(nom, contenu):
    with open(os.path.join(SORTIE, nom), "w", encoding="utf-8") as f:
        f.write(contenu)


def longueurs(p):
    """Limites de toutes les pages : titre <= 70 signes, description <= 160, « mise en relation » annoncée."""
    titre, desc = texte_seul(p["titre"]), texte_seul(p["desc"])
    assert len(titre) <= 70, "titre trop long (%d) : %s" % (len(titre), titre)
    assert len(desc) <= 160, "description trop longue (%d) : %s" % (len(desc), desc)
    assert "mise en relation" in titre.lower() or "pas une entreprise" in titre, "titre sans « mise en relation » : " + titre
    assert "mise en relation" in desc, "description sans « mise en relation » : " + desc


def main():
    donnees = json.loads(typo(jetons(lire("pages.json"), strict=False)))
    communes = V["communes"]
    pros = charger_pros(FICHIER_PROS)
    nom_liste = jetons("liste de plombiers à {{ville}}")
    lien = '<a href="%s">%s</a>' % (CHEMIN_LISTE, nom_liste)
    gabarit, css = jetons(lire("page.html")), lire("style.css") + ":root{--fond-x:%s}" % FOND_X[CLE]
    gabarit = gabarit.replace("[[liste_pied]]", '<li><a href="%s">%s</a></li>' % (CHEMIN_LISTE, nom_liste[0].upper() + nom_liste[1:]) if pros else "")
    formulaire, etapes = jetons(lire("formulaire.html")), jetons(lire("etapes.html"))
    etapes = etapes.replace("[[lien_liste]]", (" En attendant, vous pouvez consulter la %s." % lien) if pros else "")
    verifier = jetons(lire("verifier.html"))
    js = "<script>\n" + lire("script.js") + "</script>"
    assert js.count('var LISTE = "";') == 1
    js = js.replace('var LISTE = "";', "var LISTE = %s;" % (json.dumps([CHEMIN_LISTE, nom_liste], ensure_ascii=False) if pros else '""'))
    encart = jetons(ENCART_PRO)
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
        if accueil:
            corps += encart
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

    # Page « Louer ce site / Recevoir les demandes » (adresse historique /plombier-partenaire conservée)
    part = {"fichier": "plombier-partenaire.html", "chemin": "/plombier-partenaire",
            "titre": jetons("Plombier à {{ville}} : recevoir nos demandes de mise en relation"),
            "desc": jetons("Service de mise en relation DIG16 : 1re demande offerte, puis 30 € par demande qualifiée. Un seul plombier par ville. Sans abonnement.")}
    part = {k: typo(v) for k, v in part.items()}
    longueurs(part)
    ecrire(part["fichier"], page(gabarit, css, part, typo(jetons(HERO_PRO)), contenu("partenaire.html"),
                                 donnees_structurees(part, None), "", navs, classe="legal pro"))
    urls.append(url(part["chemin"]))

    # Liste optionnelle de plombiers (seulement si gabarit/pros/<ville>.json existe)
    if pros:
        lst = {"fichier": CHEMIN_LISTE[1:] + ".html", "chemin": CHEMIN_LISTE,
               "titre": typo(jetons("Liste de plombiers à {{ville}} – DIG16, mise en relation")),
               "desc": typo(jetons("Liste non exhaustive de plombiers à {{ville}}, par ordre alphabétique, par DIG16, service de mise en relation. Personne ne paie pour y figurer."))}
        longueurs(lst)
        hero_l = typo(jetons('<div class="bloc accroche"><div class="titre"><p class="sur">En attendant un rappel</p>'
                             '<h1>Plombiers à {{ville}} : liste non exhaustive</h1>'
                             '<p class="chapo">Entreprises de plomberie de {{ville}} et des environs, que vous pouvez appeler vous-même.</p></div></div>'))
        ecrire(lst["fichier"], page(gabarit, css, lst, hero_l, corps_liste(pros, "plombiers " + V["nom"], "/verifier-un-plombier"),
                                    donnees_structurees(lst, None), "", navs, classe="legal"))
        urls.append(url(lst["chemin"]))

    # Mentions légales
    legal = {"chemin": "/mentions-legales",
             "titre": typo(jetons("Mentions légales – Plombier {{ville}}, service de mise en relation")),
             "desc": typo(jetons("Éditeur, hébergeur, nature du service de mise en relation et protection des données personnelles du site Plombier {{ville}}."))}
    hero_legal = ('<div class="bloc accroche"><div class="titre"><p class="sur">Informations légales</p>'
                  '<h1>Mentions légales et données personnelles</h1>'
                  '<p class="chapo">Dernière mise à jour : %s.</p></div></div>' % MAJ)
    mention_liste = jetons(lire("contenu", "mentions-liste.html")) if pros else ""
    ecrire("mentions-legales.html", page(gabarit, css, legal, typo(hero_legal), contenu("mentions-legales.html").replace("[[mention_liste]]", mention_liste),
                                         donnees_structurees(legal, None), "", navs, index=False, classe="legal"))

    jour = datetime.date.today().isoformat()
    ecrire("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (escape(u), jour) for u in urls) + "</urlset>\n")
    ecrire("robots.txt", "User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: %s/sitemap.xml\n" % BASE)
    # Cloudflare Pages : en-têtes de sécurité. La fonction du formulaire est dans functions/api/demande.js.
    ecrire("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()\n  Referrer-Policy: strict-origin-when-cross-origin\n"
           "  X-Frame-Options: SAMEORIGIN\n" + ("  X-Robots-Tag: noindex\n" if NOINDEX else "") + "\nhttps://%s-plombier.pages.dev/*\n  X-Robots-Tag: noindex\n\n/fond*\n  Cache-Control: public, max-age=31536000, immutable\n" % CLE)
    ecrire("404.html", typo('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page introuvable</title>\n<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f7f2ea;color:#1b2126;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-family:Georgia,serif;font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#17598a;font-weight:700}@media (prefers-color-scheme:dark){body{background:#12171b;color:#ece6dc}a{color:#86c8ec}}</style>\n</head>\n<body>\n<main>\n<h1>Page introuvable</h1>\n<p>Cette page n\'existe pas ou a changé d\'adresse.</p>\n<p><a href="/">Retour à l\'accueil : plombier %s</a></p>\n</main>\n</body>\n</html>\n' % V["nom"]))
    # Seules les adresses /api/ passent par la fonction ; le reste est servi en fichiers statiques.
    for nom in ("fond", "fond-m"):
        shutil.copy(os.path.join(GABARIT, "fonds", "%s-%s.webp" % (nom, CLE)), os.path.join(SORTIE, nom + ".webp"))
    # 13/12 : image d'aperçu de partage (og:image), une par site, 1200 × 630
    shutil.copy(os.path.join(GABARIT, "apercus", CLE + ".png"), os.path.join(SORTIE, "apercu.png"))
    ecrire("_routes.json", '{"version": 1, "include": ["/api/*"], "exclude": []}\n')
    print("Site %s assemblé pour %s -> %s (%d pages%s)" % (CLE, BASE, SORTIE, len(urls), ", NOINDEX sur toutes les pages" if NOINDEX else " indexables"))


if __name__ == "__main__":
    main()
