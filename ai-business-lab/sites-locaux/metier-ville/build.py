#!/usr/bin/env python3
"""Assemble un site « métier + ville » dans site/<site>/ :

    python3 build.py <site> <adresse du site>
    python3 build.py recherche-fuite-la-rochelle https://recherche-fuite-la-rochelle.com

Sites disponibles : voir gabarit/sites.json (une famille de textes + une ville + un domaine prévu).
Familles : gabarit/familles/<famille>/ (textes propres au métier) ; gabarit/commun/ (gabarit, style, script, mentions).
Aucune dépendance : bibliothèque standard de Python. Le dossier site/ est ignoré par git : il se reconstruit à tout moment.
"""
import sys, os, json, shutil, datetime, re, unicodedata
from html import escape
from html.parser import HTMLParser
from urllib.parse import urlparse, quote

ICI = os.path.dirname(os.path.abspath(__file__))
GABARIT = os.path.join(ICI, "gabarit")
MAJ = "1er décembre 2026"  # date affichée sur la page des mentions légales
INSECABLE = "\u00a0"  # espace insécable

SITES = json.load(open(os.path.join(GABARIT, "sites.json"), encoding="utf-8"))
VILLES = json.load(open(os.path.join(GABARIT, "villes.json"), encoding="utf-8"))
if len(sys.argv) != 3 or sys.argv[1] not in SITES:
    sys.exit("Usage : python3 build.py <site> <adresse du site>\nSites : %s\nExemple : python3 build.py recherche-fuite-la-rochelle https://recherche-fuite-la-rochelle.com" % ", ".join(SITES))
CLE = sys.argv[1]
S = SITES[CLE]
V = VILLES[S["ville"]]
FAMILLE = S["famille"]
DOSSIER_FAMILLE = os.path.join(GABARIT, "familles", FAMILLE)
F = json.load(open(os.path.join(DOSSIER_FAMILLE, "famille.json"), encoding="utf-8"))
BASE = sys.argv[2].rstrip("/")
if not re.match(r"^https?://[^/\s]+$", BASE):
    sys.exit("L'adresse du site doit être de la forme https://domaine (sans chemin).")
HOTE = urlparse(BASE).hostname
if HOTE not in (S["domaine"], "www." + S["domaine"]) and not HOTE.endswith(".pages.dev") and HOTE != "localhost" and not HOTE.replace(".", "").isdigit():
    print("Attention : %s n'est pas le domaine prévu (%s)." % (BASE, S["domaine"]), file=sys.stderr)
SORTIE = os.path.join(ICI, "site", CLE)
# Sites retirés de Google sans être supprimés : noindex sur toutes les pages (balise meta et en-tête X-Robots-Tag).
# robots.txt continue d'autoriser l'exploration, sinon Google ne verrait jamais le noindex. Voir README.
SITES_NOINDEX = set()  # réindexation de tous les sites décidée le 04-12-2026
NOINDEX = CLE in SITES_NOINDEX
PROBLEMES, TITRES = [], []
# Liste optionnelle de professionnels : la page /<slug_liste><ville> n'est créée que si ce fichier existe (format : README).
# (variable d'environnement FICHIER_PROS : autre fichier, pour tester sans créer de données dans gabarit/pros/)
FICHIER_PROS = os.environ.get("FICHIER_PROS") or os.path.join(GABARIT, "pros", CLE + ".json")
CHEMIN_LISTE = "/" + F["jetons"]["slug_liste"] + S["ville"]



def autres_services(adresse):
    """Liens « Autres services DIG16 » (même ville ou même département), lus dans ../reseau.json."""
    import json as _j, os as _o
    from urllib.parse import urlparse as _u
    chemin = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "..", "reseau.json")
    liens = _j.load(open(chemin, encoding="utf-8")).get(_u(adresse).netloc.replace("www.", ""), [])
    return "".join(f'          <li><a href="{u}">{t}</a></li>\n' for u, t in liens)

def lire(*nom):
    """Lit un fichier de la famille d'abord, puis du gabarit commun."""
    for dossier in (DOSSIER_FAMILLE, os.path.join(GABARIT, "commun")):
        chemin = os.path.join(dossier, *nom)
        if os.path.exists(chemin):
            with open(chemin, encoding="utf-8") as f:
                return f.read()
    raise FileNotFoundError(os.path.join(*nom))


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
    "coche": svg('<circle cx="12" cy="12" r="9"/><path d="m8 12.3 2.8 2.8L16.2 9.5"/>'),
    "fleche": svg('<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>'),
    # Offre aux professionnels : cadeau (essai), ticket (à l'unité), clé (location), mallette, téléphone, email.
    "pro_essai": svg('<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v8h14v-8"/><path d="M12 8v12"/><path d="M12 8C10.5 4.5 6.5 4.5 6.5 6.8 6.5 8 9 8 12 8zM12 8c1.5-3.5 5.5-3.5 5.5-1.2C17.5 8 15 8 12 8z"/>'),
    "pro_unite": svg('<path d="M3.5 7h17v3a2 2 0 0 0 0 4v3h-17v-3a2 2 0 0 0 0-4z"/><path d="M14.5 7.5v1.5M14.5 11.25v1.5M14.5 15v1.5"/>'),
    "pro_location": svg('<circle cx="8" cy="15.5" r="4.5"/><path d="m11.3 12.2 8.7-8.7"/><path d="m16.5 7 2.5 2.5"/><path d="m14.2 9.3 2 2"/>'),
    "pro": svg('<rect x="3" y="7.5" width="18" height="12" rx="2"/><path d="M9 7.5v-2A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5v2"/><path d="M3 12.5h18"/><path d="M10.5 12.5v1.5h3v-1.5"/>'),
    "telephone": svg('<path d="M5.2 3.5h3.3l1.6 4.1-2.1 1.5a11.5 11.5 0 0 0 6.9 6.9l1.5-2.1 4.1 1.6v3.3a1.7 1.7 0 0 1-1.8 1.7A16.5 16.5 0 0 1 3.5 5.3a1.7 1.7 0 0 1 1.7-1.8z"/>'),
    "email": svg('<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6.2L20.5 7"/>'),
    "autre": svg('<circle cx="12" cy="12" r="8.5"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>'),
}
ICONES_FAMILLE = {
    "fuite": {
        # Loupe posée sur une goutte.
        "logo": svg('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.3 15.3 5.2 5.2"/><path d="M10.5 7.2c1.5 1.8 2.4 2.9 2.4 4a2.4 2.4 0 0 1-4.8 0c0-1.1.9-2.2 2.4-4z"/>'),
        "fuite": svg('<path d="%s"/><path d="M3 19c1.5-1.4 3-1.4 4.5 0s3 1.4 4.5 0 3-1.4 4.5 0 3 1.4 4.5 0"/>' % GOUTTE),
        "compteur": svg('<circle cx="12" cy="12" r="9"/><path d="m12 12 3-3"/><path d="M12 5.5V7"/><path d="M8.5 16.5h7"/>'),
        "plafond": svg('<path d="M3 4.5h18"/><path d="M12 4.5V8"/><path d="M12 10c2 2.4 3.2 4 3.2 5.5a3.2 3.2 0 0 1-6.4 0C8.8 14 10 12.4 12 10z"/>'),
        "degat": svg('<path d="m4 11 8-7 8 7"/><path d="M6 10v9h12v-9"/><path d="M12 12.5c1.2 1.4 1.9 2.3 1.9 3.1a1.9 1.9 0 0 1-3.8 0c0-.8.7-1.7 1.9-3.1z"/>'),
        "facture": svg('<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>'),
    },
    "electricien": {
        # Éclair.
        "logo": svg('<path d="M13 2.5 5 13.5h6l-1 8 8.5-11H12.5z"/>'),
        "panne": svg('<path d="M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z"/><path d="M9.5 19h5M10.5 21.5h3"/>'),
        "disjoncteur": svg('<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M10.5 7.5h3v4.5h-3z"/><path d="M10 16.5h4"/>'),
        "tableau": svg('<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h3M13 8h3M8 12h3M13 12h3M8 16h3M13 16h3"/>'),
        "prise": svg('<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M9 10v2M15 10v2"/><path d="M10 16h4"/>'),
        "securite": svg('<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="m9.5 12 2 2 3.5-4"/>'),
    },
}
ICONES.update(ICONES_FAMILLE[FAMILLE])


def icones(t):
    for nom, dessin in ICONES.items():
        t = t.replace("[[icone:" + nom + "]]", dessin)
    assert "[[icone:" not in t, "icône inconnue : " + t[t.index("[[icone:"):t.index("[[icone:") + 30]
    return t


def favicon():
    corps = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='#202d37'/>"
             + (F["favicon"]) + "</svg>")
    return "data:image/svg+xml," + quote(corps, safe=":/=")


def jetons(t, strict=True, **plus):
    """Remplace {{ville}}, {{commune}}, {{ent}}… par les valeurs du site courant (plusieurs passes : un jeton peut en contenir un autre)."""
    val = {"ville": V["nom"], "ville_url": quote(V["nom"]), "dep": V["dep"], "depnum": V["depnum"], "cp": V["cp"],
           "zone": V["zone"], "exemple": V["ordre_exemple"], "credit_photo": V["credit_photo"], "domaine": S["domaine"],
           "objet_pro": quote("Recevoir les demandes – " + F["jetons"]["marque"].replace("{{ville}}", V["nom"])),
           "chemin_liste": CHEMIN_LISTE}
    val.update(F["jetons"])
    val.update(plus)
    for _ in range(4):
        avant = t
        for k, v in val.items():
            t = t.replace("{{" + k + "}}", v)
        if t == avant:
            break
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
      <li>[[icone:coche]]<span>%s</span></li>
      <li>[[icone:coche]]<span>Vos coordonnées ne sont jamais revendues</span></li>
    </ul>
    <div class="motif" aria-hidden="true"></div>
  </div>""" % (p["sur"], p["h1"], p["chapo"], formulaire.replace("%%EXEMPLE_COMMUNE%%", p["exemple"]), F["jetons"]["points_hero"])


def faq_html(items, creux=False):
    h = ('<section class="section%s" aria-labelledby="t-faq">\n<div class="bloc">\n<div class="entete">'
         '<p class="sur">Questions fréquentes</p><h2 id="t-faq">Ce que l\'on nous demande souvent</h2></div>\n<div class="faq">\n') % (" creux" if creux else "")
    for q, r in items:
        h += "<details><summary>%s</summary><p>%s</p></details>\n" % (q, r)
    return h + "</div>\n</div>\n</section>\n"


PREFIXE = F["jetons"]["prefixe"]


def communes_puces(communes, sauf=None):
    return '<ul class="communes">' + "".join(
        '<li><a href="/%s%s">%s</a></li>' % (PREFIXE, c["slug"], c["nom"]) for c in communes if c["slug"] != sauf) + "</ul>"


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
<div><h2>{{appel_titre}}</h2><p>DIG16 reçoit votre demande et cherche une {{ent}} disponible. C'est gratuit et sans engagement. Ce site n'est pas un service d'urgence.</p></div>
<a class="bouton" href="#demande">Remplir le formulaire [[icone:fleche]]</a>
</div>
</div>
</section>
"""


ENCART_PRO = """<section class="section serre" aria-label="Pour les professionnels">
<div class="bloc"><div class="encart-pro"><span class="ico">[[icone:pro]]</span>
<p><strong>{{accroche_pro}}</strong>Ce site peut vous envoyer ses demandes. La première est offerte, puis {{prix_phrase}} par demande. Un seul professionnel par ville, sans abonnement.</p>
<a class="bouton second" href="/{{slug_partenaire}}">Voir l'offre [[icone:fleche]]</a></div></div>
</section>
"""

HERO_PRO = """<div class="bloc accroche">
    <div class="titre">
      <p class="sur">Pour les {{pros}} de {{ville}}</p>
      <h1>{{h1_pro}}</h1>
      <p class="chapo">Des particuliers de {{ville}} et des environs décrivent ici leur besoin de {{sujet}}. Ces demandes peuvent être pour vous. Essayez gratuitement, puis payez seulement les demandes reçues.</p>
      <div class="actions-pro">
        <a class="bouton" href="tel:+33687910214">[[icone:telephone]]Appeler le 06 87 91 02 14</a>
        <a class="bouton contour" href="mailto:contact@dig16.fr?subject={{objet_pro}}">[[icone:email]]Écrire à DIG16</a>
      </div>
    </div>
    <div class="resume-pro">
      <h2>En bref</h2>
      <ul>
        <li><span class="ico">[[icone:pro_essai]]</span><div><b>1re demande offerte</b><span>Pour essayer, sans engagement.</span></div></li>
        <li><span class="ico">[[icone:pro_unite]]</span><div><b>Puis {{prix_demande}} par demande</b><span>Seulement les demandes qualifiées.</span></div></li>
        <li><span class="ico">[[icone:pro_location]]</span><div><b>Un seul professionnel par ville</b><span>Ou par secteur. Sans supplément.</span></div></li>
      </ul>
      <p class="libre">{{un_seul_pro}} Aujourd'hui, la place est libre.</p>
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
    marque = jetons("{{marque}}")
    graphe = [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": marque, "inLanguage": "fr-FR",
         "description": jetons("Service gratuit de mise en relation, édité par DIG16. {{intro_desc}}"),
         "publisher": {"@id": BASE + "/#editeur"}},
        editeur,
        {"@type": "WebPage", "@id": url(p["chemin"]) + "#page", "url": url(p["chemin"]), "name": texte_seul(p["titre"]),
         "description": texte_seul(p["desc"]), "inLanguage": "fr-FR", "isPartOf": {"@id": BASE + "/#site"}},
    ]
    if fil:
        graphe.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": marque, "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": fil, "item": url(p["chemin"])}]})
    if faq:
        graphe.append({"@type": "FAQPage", "@id": url(p["chemin"]) + "#faq", "mainEntity": [
            {"@type": "Question", "name": texte_seul(q), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(r)}}
            for q, r in faq]})
    brut = json.dumps({"@context": "https://schema.org", "@graph": graphe}, ensure_ascii=False)
    return '<script type="application/ld+json">' + brut.replace("</", "<\\/") + "</script>\n"


def page(gabarit, css, p, hero_html, corps, ld, js, navs, index=True, classe=""):
    canon = url(p["chemin"])
    if len(texte_seul(p["titre"])) > 70:
        PROBLEMES.append("titre trop long (%d) : %s" % (len(texte_seul(p["titre"])), p["titre"]))
    if len(texte_seul(p["desc"])) > 160:
        PROBLEMES.append("description trop longue (%d) : %s" % (len(texte_seul(p["desc"])), p["desc"]))
    if "mise en relation" not in texte_seul(p["titre"]).lower() and "pas une entreprise" not in texte_seul(p["titre"]):
        PROBLEMES.append("titre sans « mise en relation » : " + p["titre"])
    if "mise en relation" not in texte_seul(p["desc"]):
        PROBLEMES.append("description sans « mise en relation » : " + p["desc"])
    TITRES.append(p["titre"])
    h = gabarit
    for cle, val in (("%%HERO%%", hero_html), ("%%CORPS%%", corps), ("%%NAV%%", nav(navs["haut"], p["chemin"])),
                     ("%%AUTRES%%", autres_services(BASE)), ("%%NAV_PIED%%", navs["pied"]), ("%%TITRE%%", escape(p["titre"])),
                     ("%%DESC%%", escape(p["desc"])), ("%%CLASSE%%", classe)):
        h = h.replace(cle, val)
    h = typo(icones(h))
    # Après la typographie : adresses, style, données structurées et script ne doivent pas être modifiés.
    for cle, val in (("%%CANON%%", canon), ("%%BASE%%", BASE), ("%%FAVICON%%", favicon()), ("%%CSS%%", css), ("%%LD%%", ld), ("%%JS%%", js),
                     ("%%ROBOTS%%", '<meta name="robots" content="noindex, follow">\n' if NOINDEX else ("" if index else '<meta name="robots" content="noindex,follow">\n'))):
        h = h.replace(cle, val)
    assert "%%" not in h.replace(css, "").replace(js, ""), "jeton non remplacé dans " + p["chemin"]
    assert h.count("<h1") == 1, "un seul h1 attendu dans " + p["chemin"]
    return h


def ecrire(nom, contenu):
    with open(os.path.join(SORTIE, nom), "w", encoding="utf-8") as f:
        f.write(contenu)


def accueil_propre():
    """Accueil propre à un site : gabarit/accueils/<site>.json (titre, desc, h1, chapo, faq, sources), .html et .js. None s'il n'existe pas."""
    base = os.path.join(GABARIT, "accueils", CLE)
    if not os.path.exists(base + ".json"):
        return None
    txt = {e: open(base + e, encoding="utf-8").read() for e in (".json", ".html", ".js")}
    d = json.loads(txt[".json"])
    liens = "".join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (escape(u), t) for t, u in d["sources"])
    page_ = {k: ([[typo(q), typo(r)] for q, r in d[k]] if k == "faq" else typo(d[k])) for k in ("titre", "desc", "h1", "chapo", "faq")}
    return {"page": page_, "html": txt[".html"], "js": txt[".js"], "css": open(os.path.join(GABARIT, "accueils", "outils.css"), encoding="utf-8").read(),
            "sources": '<section class="sources"><div class="bloc"><h2>Sources officielles</h2><ul>%s</ul></div></section>' % liens}


def partenaire_propre():
    """Page « recevoir les demandes » propre à une famille : gabarit/partenaires/<famille>.json (exemples par ville), .hero.html, .html, .css et .js. None sinon."""
    base = os.path.join(GABARIT, "partenaires", FAMILLE)
    if not os.path.exists(base + ".json"):
        return None
    lire_ = lambda nom: open(nom, encoding="utf-8").read()
    ex = {"p_" + k: v for k, v in json.loads(lire_(base + ".json"))[S["ville"]].items()}
    ex["p_communes"] = "".join("<span>%s</span>" % c["nom"] for c in V["communes"])
    return {"hero": jetons(lire_(base + ".hero.html"), **ex), "html": jetons(lire_(base + ".html"), **ex), "css": lire_(base + ".css"),
            "js": lire_(base + ".js") + "<script>\n" + lire_(os.path.join(GABARIT, "partenaires", "suite.js")) + "</script>"}


def main():
    donnees = json.loads(typo(jetons(lire("pages.json"), strict=False)))
    communes = V["communes"]
    pros = charger_pros(FICHIER_PROS)
    nom_liste = jetons("{{nom_liste}}")
    lien = '<a href="%s">%s</a>' % (CHEMIN_LISTE, nom_liste)
    css = lire("style.css") + F.get("css", "") + ":root{--fond-x:%s}" % V["fond_x"]
    options = "\n".join("        <option>%s</option>" % escape(b) for b in F["besoins"])
    formulaire = jetons(lire("formulaire.html").replace("%%OPTIONS%%", options))
    gabarit, etapes = jetons(lire("page.html")), jetons(lire("etapes.html"))
    gabarit = gabarit.replace("[[liste_pied]]", '<li><a href="%s">%s</a></li>' % (CHEMIN_LISTE, nom_liste[0].upper() + nom_liste[1:]) if pros else "")
    etapes = etapes.replace("[[lien_liste]]", (" En attendant, vous pouvez consulter la %s." % lien) if pros else "")
    verifier = jetons(lire("verifier.html"))
    js = "<script>\n" + jetons(lire("script.js")) + "</script>"
    assert js.count('var LISTE = "";') == 1
    js = js.replace('var LISTE = "";', "var LISTE = %s;" % (json.dumps([CHEMIN_LISTE, nom_liste], ensure_ascii=False) if pros else '""'))
    encart = jetons(ENCART_PRO)
    faits = "<ul class=\"coche prose\">" + "".join(
        "<li>[[icone:coche]]<div><span>%s</span></div></li>" % f for f in V["faits"]) + "</ul>"
    navs = {"haut": [dict(n, nom=jetons(n["nom"])) for n in donnees["nav"]],
            "pied": "".join('<li><a href="/%s%s">%s</a></li>' % (PREFIXE, c["slug"], c["nom"]) for c in communes)}
    cartes = donnees["cartes"]
    # Guides propres à un site (gabarit/guides/guides.json) : une carte « Pour aller plus loin » sur chaque page.
    chemin_guides = os.path.join(GABARIT, "guides", "guides.json")
    guides = json.load(open(chemin_guides, encoding="utf-8")).get(CLE, []) if os.path.exists(chemin_guides) else []
    cartes = cartes + [{"chemin": "/guide/" + g["slug"], "carte": g["carte"], "resume": g["resume"]} for g in guides]
    appel = jetons(APPEL)

    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    urls = []

    def contenu(nom, **plus):
        t = jetons(lire("contenu", nom), **plus)
        return t.replace("[[faits]]", faits).replace("[[communes]]", communes_puces(communes))

    # Pages principales
    for p in donnees["pages"]:
        accueil = p["chemin"] == "/"
        propre = accueil_propre() if accueil else None  # accueil propre à un site (gabarit/accueils/), sinon celui de la famille
        if propre:
            p = dict(p, **propre["page"])
        p = {k: (jetons(v) if isinstance(v, str) else v) for k, v in p.items()}
        corps = ("" if p.get("sans_etapes") else etapes) + contenu(p["contenu"])
        if not p.get("sans_verifier"):
            corps += verifier.replace('class="section creux"', 'class="section"') if accueil else verifier
        faq = [(jetons(q), jetons(r)) for q, r in p["faq"]]
        if propre:
            t = jetons(propre["html"])
            assert t.count("[[etapes]]") == 1
            corps = t.replace("[[etapes]]", etapes)
        if accueil:
            corps += encart
        corps += faq_html(faq, not accueil) + autres_pages(cartes, p["chemin"], communes, None, accueil) + appel
        if propre:
            corps += propre["sources"]
        ld = donnees_structurees(p, faq, None if accueil else p["fil"])
        ecrire(p["fichier"], page(gabarit, css + (propre["css"] if propre else ""), p, hero(p, formulaire), corps, ld, js + (propre["js"] if propre else ""), navs))
        urls.append(url(p["chemin"]))

    # Guides : page éditoriale avec formulaire, questions, sources (aucun prix, aucun faux chiffre).
    if guides:
        os.makedirs(os.path.join(SORTIE, "guide"), exist_ok=True)
    for g in guides:
        p = {"fichier": "guide/%s.html" % g["slug"], "chemin": "/guide/" + g["slug"], "exemple": jetons(V["ordre_exemple"]),
             "titre": typo(g["titre"]), "desc": typo(g["desc"]), "sur": typo(g["sur"]), "h1": typo(g["h1"]), "chapo": typo(g["chapo"]), "fil": "Guide"}
        faq = [(typo(q), typo(r)) for q, r in g["faq"]]
        corps = g["contenu"] + faq_html(faq, True) + autres_pages(cartes, p["chemin"], communes, None, False) + appel
        ld = donnees_structurees(p, faq, p["fil"])
        ecrire(p["fichier"], page(gabarit, css + g.get("css", ""), p, hero(p, formulaire), corps, ld, js + g.get("js", ""), navs))
        urls.append(url(p["chemin"]))

    # Pages de secteur : une par commune voisine, avec un angle et une introduction qui changent d'une commune à l'autre.
    intros = ["secteur-intro-a.html", "secteur-intro-b.html", "secteur-intro-c.html"]
    for i, c in enumerate(communes):
        a = donnees["angles"][i % len(donnees["angles"])]
        plus = {"commune": c["nom"], "loc": c["loc"]}
        p = {"fichier": "%s%s.html" % (PREFIXE, c["slug"]), "chemin": "/" + PREFIXE + c["slug"], "exemple": jetons(V["ordre_exemple"]),
             "titre": jetons(a["titre"], **plus), "desc": jetons(a["desc"], **plus), "sur": jetons("{{commune}} · {{zone}}", **plus),
             "h1": jetons(a["h1"], **plus), "chapo": jetons(a["chapo"], **plus), "fil": c["nom"]}
        faq = [(jetons(q, **plus), jetons(r, **plus)) for q, r in a["faq"]]
        corps = etapes + contenu(intros[(i // 2 + i) % 3], **plus) + contenu(a["contenu"], **plus) + verifier
        corps += faq_html(faq, False) + autres_pages(cartes, None, communes, c["slug"], True) + appel
        p = dict(p, titre=typo(p["titre"]), desc=typo(p["desc"]), sur=typo(p["sur"]), h1=typo(p["h1"]), chapo=typo(p["chapo"]))
        faq = [(typo(q), typo(r)) for q, r in faq]
        ld = donnees_structurees(p, faq, p["fil"])
        ecrire(p["fichier"], page(gabarit, css, p, hero(p, formulaire), corps, ld, js, navs))
        urls.append(url(p["chemin"]))

    # Page « Louer ce site / Recevoir les demandes » (adresse historique /<famille>-partenaire conservée)
    part = {k: typo(jetons(v)) for k, v in donnees["partenaire"].items()}
    ppro = partenaire_propre()
    if ppro:
        shutil.copy(os.path.join(GABARIT, "partenaires", "titre.woff2"), os.path.join(SORTIE, "titre.woff2"))
        ecrire(part["fichier"], page(gabarit, css + ppro["css"], part, typo(ppro["hero"]), ppro["html"], donnees_structurees(part, None), ppro["js"], navs, classe="legal pro"))
    else:
        ecrire(part["fichier"], page(gabarit, css, part, typo(jetons(HERO_PRO)), contenu("partenaire.html"),
                                     donnees_structurees(part, None), "", navs, classe="legal pro"))
    urls.append(url(part["chemin"]))

    # Liste optionnelle de professionnels (seulement si gabarit/pros/<site>.json existe)
    if pros:
        lst = {"fichier": CHEMIN_LISTE[1:] + ".html", "chemin": CHEMIN_LISTE, "titre": typo(jetons("{{titre_liste}}")),
               "desc": typo(jetons("Liste non exhaustive d'{{pros}} à {{ville}}, par ordre alphabétique, par DIG16, service de mise en relation. Personne ne paie pour y figurer."))}
        hero_l = typo(jetons('<div class="bloc accroche"><div class="titre"><p class="sur">En attendant un rappel</p>'
                             '<h1>{{h1_liste}}</h1><p class="chapo">Des {{ent_pluriel}} de {{ville}} et des environs, que vous pouvez appeler vous-même.</p></div></div>'))
        ecrire(lst["fichier"], page(gabarit, css, lst, hero_l, corps_liste(pros, jetons("{{marque}}"), "/{{slug_verifier}}".replace("{{slug_verifier}}", F["jetons"]["slug_verifier"])),
                                    donnees_structurees(lst, None), "", navs, classe="legal"))
        urls.append(url(lst["chemin"]))

    # Mentions légales
    legal = {"chemin": "/mentions-legales", "titre": typo(jetons(donnees["legal"]["titre"])), "desc": typo(jetons(donnees["legal"]["desc"]))}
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
           "  X-Frame-Options: SAMEORIGIN\n" + ("  X-Robots-Tag: noindex\n" if NOINDEX else "") + "\nhttps://%s.pages.dev/*\n  X-Robots-Tag: noindex\n\n/fond*\n  Cache-Control: public, max-age=31536000, immutable\n" % CLE)
    ecrire("404.html", typo('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page introuvable</title>\n<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f7f2ea;color:#1b2126;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-family:Georgia,serif;font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#17598a;font-weight:700}@media (prefers-color-scheme:dark){body{background:#12171b;color:#ece6dc}a{color:#86c8ec}}</style>\n</head>\n<body>\n<main>\n<h1>Page introuvable</h1>\n<p>Cette page n\'existe pas ou a changé d\'adresse.</p>\n<p><a href="/">Retour à l\'accueil : %s</a></p>\n</main>\n</body>\n</html>\n' % jetons("{{marque}}")))
    # Seules les adresses /api/ passent par la fonction ; le reste est servi en fichiers statiques.
    for nom in ("fond", "fond-m"):
        shutil.copy(os.path.join(GABARIT, "fonds", "%s-%s.webp" % (nom, S["ville"])), os.path.join(SORTIE, nom + ".webp"))
    # 13/12 : image d'aperçu de partage (og:image), une par site, 1200 × 630
    shutil.copy(os.path.join(GABARIT, "apercus", CLE + ".png"), os.path.join(SORTIE, "apercu.png"))
    ecrire("_routes.json", '{"version": 1, "include": ["/api/*"], "exclude": []}\n')
    for titre in set(TITRES):
        if TITRES.count(titre) > 1:
            PROBLEMES.append("titre en double : " + titre)
    if PROBLEMES:
        sys.exit("\n".join(["Problèmes :"] + PROBLEMES))
    print("Site %s assemblé pour %s -> %s (%d pages%s)" % (CLE, BASE, SORTIE, len(urls), ", NOINDEX sur toutes les pages" if NOINDEX else " indexables"))


if __name__ == "__main__":
    main()
