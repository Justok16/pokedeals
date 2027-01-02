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
MAJ = "2 janvier 2027"  # date affichée sur la page des mentions légales

INSECABLE = " "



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


def motif(nom):
    """Vue du toit de la page (image 3D de DIG16), décorative."""
    return ('<div class="motif"><picture><source type="image/avif" media="(max-width:959.9px)" srcset="/toit-%s-m.avif"><source type="image/avif" srcset="/toit-%s.avif">'
            '<source media="(max-width:959.9px)" srcset="/toit-%s-m.webp"><img src="/toit-%s.webp" alt="" width="1280" height="960" decoding="async"></picture></div>') % ((nom,) * 4)


def hero(p, formulaire):
    if p.get("besoin"):
        formulaire = formulaire.replace('value="%s" required' % p["besoin"], 'value="%s" checked required' % p["besoin"])
    return """<div class="bloc accroche">
    <div class="titre">
      <h1>%s</h1>
      <p class="chapo">%s</p>
    </div>
    %s
    <ul class="points">
      <li>[[icone:coche]]<span>Gratuit pour vous, sans engagement</span></li>
      <li>[[icone:coche]]<span>Votre demande n'est ni vendue ni envoyée à une liste d'entreprises</span></li>
      <li>[[icone:coche]]<span>Vos coordonnées ne sont jamais revendues</span></li>
    </ul>
    %s
  </div>""" % (p["h1"], p["chapo"], formulaire.replace("%%EXEMPLE_COMMUNE%%", p["exemple"]), motif(p["image"]))


def faq_html(items, creux=False):
    h = ('<section class="section%s" aria-labelledby="t-faq">\n<div class="bloc">\n<div class="entete">'
         '<h2 id="t-faq">Ce que l\'on nous demande souvent</h2></div>\n<div class="faq">\n') % (" creux" if creux else "")
    for q, r in items:
        h += "<details><summary>%s</summary><p>%s</p></details>\n" % (q, r)
    return h + "</div>\n</div>\n</section>\n"


def autres_secteurs(secteurs, courant, creux=True):
    h = ('<section class="section%s" aria-labelledby="t-secteurs">\n<div class="bloc">\n<div class="entete">'
         '<h2 id="t-secteurs">Les autres pages du site</h2>'
         '<p>Chaque page traite un sujet différent, utile quel que soit l\'endroit où vous habitez en Charente.</p></div>\n'
         '<ul class="pages">\n') % (" creux" if creux else "")
    for s in secteurs:
        if s["chemin"] != courant:
            h += '<li><a href="%s"><b>%s</b><span>%s</span></a></li>\n' % (s["chemin"], s["carte"], s["resume"])
    return h + "</ul>\n</div>\n</section>\n"


APPEL = """<section class="section" aria-label="Faire une demande">
<div class="bloc">
<div class="appel">
<div><h2>Un besoin de toiture ? Décrivez-le.</h2><p>DIG16 reçoit votre demande et cherche un couvreur disponible. C'est gratuit et sans engagement.</p></div>
<a class="bouton" href="#demande">Remplir le formulaire [[icone:fleche]]</a>
</div>
</div>
</section>
"""


ENCART_PRO = """<section class="section serre" aria-label="Pour les professionnels">
<div class="bloc"><div class="encart-pro"><span class="ico">[[icone:pro]]</span>
<p><strong>Vous êtes couvreur en Charente ?</strong>Ce site peut vous envoyer ses demandes. La première est offerte, puis 50 € par demande. Un seul couvreur par ville, sans abonnement.</p>
<a class="bouton second" href="/couvreur-partenaire">Voir l'offre [[icone:fleche]]</a></div></div>
</section>
"""

HERO_PRO = """<div class="bloc accroche">
    <div class="titre">
      <h1>Couvreur en Charente ? Ce site peut travailler pour vous</h1>
      <p class="chapo">Des particuliers de Charente décrivent ici leurs travaux de toiture. Ces demandes peuvent être pour vous. Essayez gratuitement, puis payez seulement les demandes reçues.</p>
      <div class="actions-pro">
        <a class="bouton" href="tel:+33687910214">[[icone:telephone]]Appeler le 06 87 91 02 14</a>
        <a class="bouton contour" href="mailto:contact@dig16.fr?subject=Recevoir%20les%20demandes%20%E2%80%93%20Couvreur%20Charente">[[icone:email]]Écrire à DIG16</a>
      </div>
    </div>
    <div class="resume-pro">
      <h2>En bref</h2>
      <ul>
        <li><span class="ico">[[icone:pro_essai]]</span><div><b>1re demande offerte</b><span>Pour essayer, sans engagement.</span></div></li>
        <li><span class="ico">[[icone:pro_unite]]</span><div><b>Puis 50 € par demande</b><span>Seulement les demandes qualifiées.</span></div></li>
        <li><span class="ico">[[icone:pro_location]]</span><div><b>Un seul couvreur par ville</b><span>Sans supplément.</span></div></li>
      </ul>
      <p class="libre">Un seul couvreur par ville reçoit les demandes, dans les 10 plus grandes villes de Charente : Angoulême, Cognac, Soyaux, La Couronne, Saint-Yrieix-sur-Charente, Ruelle-sur-Touvre, Gond-Pontouvre, L'Isle-d'Espagnac, Champniers et Barbezieux-Saint-Hilaire. Aujourd'hui, aucune place n'est encore attribuée. Ailleurs, un seul couvreur par secteur : appelez-nous.</p>
    </div>
    <ul class="points">
      <li>[[icone:coche]]<span>Aucune commission sur vos travaux</span></li>
      <li>[[icone:coche]]<span>Aucune demande revendue à d'autres</span></li>
      <li>[[icone:coche]]<span>Sans abonnement, sans engagement</span></li>
    </ul>
  </div>"""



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
    # Limites : titre <= 70 signes, description <= 160 ; le résultat Google doit annoncer une mise en relation.
    titre, desc = texte_seul(p["titre"]), texte_seul(p["desc"])
    assert len(titre) <= 70, "titre trop long (%d) : %s" % (len(titre), titre)
    assert len(desc) <= 160, "description trop longue (%d) : %s" % (len(desc), desc)
    assert "mise en relation" in titre.lower() or "pas une entreprise" in titre, "titre sans « mise en relation » : " + titre
    assert "mise en relation" in desc, "description sans « mise en relation » : " + desc
    h = gabarit
    for cle, val in (("%%HERO%%", hero_html), ("%%CORPS%%", corps), ("%%NAV%%", nav(secteurs, p["chemin"])),
                     ("%%AUTRES%%", autres_services(BASE)), ("%%NAV_PIED%%", nav(secteurs, None)), ("%%TITRE%%", escape(p["titre"])),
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
    # On fabrique à côté, puis on remplace : un contrôle raté laisse le site précédent intact.
    global SORTIE
    final, SORTIE = SORTIE, SORTIE + "-en-cours"
    donnees = json.loads(typo(lire("pages.json")))
    secteurs = donnees["secteurs"]
    gabarit, css = lire("page.html"), lire("style.css")
    formulaire, etapes, verifier = lire("formulaire.html"), lire("etapes.html"), lire("verifier.html")
    menu = "<script>\n" + lire("menu.js") + "</script>"
    js = menu + "<script>\n" + lire("script.js") + "</script>"
    site_desc = typo("Service gratuit de mise en relation avec un couvreur en Charente, édité par DIG16. Pas une entreprise de couverture.")

    shutil.rmtree(SORTIE, ignore_errors=True)
    os.makedirs(SORTIE)
    urls = []
    for p in donnees["pages"]:
        accueil = p["chemin"] == "/"
        p["image"] = donnees["images"].get(p["chemin"], "")
        corps = lire("contenu", p["contenu"])
        if accueil:
            for cle, val in (("%%H1%%", p["h1"]), ("%%CHAPO%%", p["chapo"]), ("%%FORMULAIRE%%", formulaire.replace("%%EXEMPLE_COMMUNE%%", p["exemple"]))):
                corps = corps.replace(cle, val)
        else:
            corps = etapes + corps
        if not accueil:
            corps += verifier.replace('class="section creux"', 'class="section"')
        if accueil:
            corps += ENCART_PRO
        corps += faq_html(p["faq"], not accueil) + autres_secteurs(secteurs, p["chemin"], accueil) + ("" if accueil else APPEL)
        ld = donnees_structurees(p, site_desc, p["faq"], None if accueil else p["fil"])
        html = page(gabarit, css, p, "" if accueil else hero(p, formulaire), corps, ld,
                    js + ("<script>\n" + lire("scene.js") + "</script>\n<script src=\"/suite.js\" defer></script>" if accueil else ""), secteurs, classe="accueil" if accueil else "")
        with open(os.path.join(SORTIE, p["fichier"]), "w", encoding="utf-8") as f:
            f.write(html)
        urls.append(url(p["chemin"]))

    # Page « Louer ce site / Recevoir les demandes » (adresse historique /couvreur-partenaire conservée)
    part = {"chemin": "/couvreur-partenaire", "titre": typo("Couvreurs de Charente : recevoir nos demandes de mise en relation"),
            "desc": typo("Service de mise en relation DIG16 : 1re demande offerte, puis 50 € par demande qualifiée. Un seul couvreur par ville. Sans abonnement, sans engagement.")}
    html = page(gabarit, css, part, HERO_PRO, lire("contenu", "partenaire.html"), donnees_structurees(part, site_desc, None), menu, secteurs, classe="legal pro")
    with open(os.path.join(SORTIE, "couvreur-partenaire.html"), "w", encoding="utf-8") as f:
        f.write(html)
    urls.append(url(part["chemin"]))


    # Liste non exhaustive de couvreurs (sociétés uniquement), tant qu'aucun partenaire n'existe.
    # Numéros fixes seulement : aucun mobile (06, 07) n'est publié. Une société sans fixe garde sa carte, sans numéro.
    liste = [
        ("ARLC Mousnier", "Puymoyen", [("05 45 23 19 79", "+33545231979")], "https://www.gouttieres-16.fr"),
        ("Bouche Couverture", "Angoulême", [], "https://www.couvreur-angouleme.fr"),
        ("Bourdin et Point", "Châteaubernard", [("05 45 82 71 35", "+33545827135")], None),
        ("Charente Toiture", "La Couronne", [], "https://www.charente-toiture.fr"),
        ("Couverture Legrand", "Mazerolles", [], "https://www.couverturela.com"),
        ("DSV Couverture Zinguerie", "Bassac", [("05 45 80 99 08", "+33545809908")], "https://www.dsvcouverture.fr"),
        ("F-Monteiro", "Champniers", [("05 45 68 35 21", "+33545683521")], "https://f-monteiro.fr"),
        ("Home Couverture", "Angoulême", [], "https://home-couverture.fr"),
        ("Lascoux", "Massignac", [("05 45 23 96 54", "+33545239654")], "https://lascouxcouverture.com"),
        ("LPC Toiture", "Guizengeard", [], "https://lpctoiture.fr"),
        ("Toiture Clean", "Soyaux", [], "https://toiture-clean.com"),
        ("Toitures Barbraud", "Segonzac", [], "https://toitures-barbraud-segonzac.fr"),
        ("Toitures Paurion", "Réparsac", [("05 45 80 93 12", "+33545809312")], "https://www.toitures-paurion-cognac.fr"),
    ]
    cartes = ""
    for nom, ville, tels, site in sorted(liste, key=lambda x: x[0].lower()):
        assert all(not n.startswith(("+336", "+337")) and not a.startswith(("06", "07")) for a, n in tels), "numéro mobile dans la liste : " + nom
        t = ("<p>%s</p>" % " · ".join('<a href="tel:%s">%s</a>' % (n, a) for a, n in tels)) if tels else ""
        w = ('<p><a href="%s" rel="noopener nofollow" target="_blank">Site de l\'entreprise</a></p>' % site) if site else ""
        cartes += '<div class="carte"><h3>%s</h3><p>%s</p>%s%s</div>\n' % (escape(nom), escape(ville), t, w)
    corps_liste = (
        '<section class="section"><div class="bloc"><div class="prose">'
        '<p><strong>Cette liste n\'est pas exhaustive.</strong> DIG16 l\'a établie en décembre 2026 à partir des sites des entreprises et d\'annuaires publics. '
        'Les entreprises sont classées par ordre alphabétique : ce n\'est ni un classement, ni une recommandation.</p>'
        '<p><strong>Ordre alphabétique. Personne ne paie pour figurer sur cette liste. Si un professionnel devient partenaire, il sera signalé à part.</strong></p>'
        '<p>DIG16 n\'a aucun lien commercial avec ces entreprises, ne touche aucune commission et n\'a pas vérifié leurs assurances ni la qualité de leurs travaux. '
        'Avant de signer, demandez un devis écrit et l\'attestation d\'assurance décennale : voir <a href="/#verifier">nos points de vérification</a>.</p>'
        '<p>Une entreprise de cette liste ne veut pas y figurer, ou un renseignement est faux ? Écrivez à <a href="mailto:contact@dig16.fr?subject=Liste%20couvreurs">contact@dig16.fr</a> : le changement est fait sous 48 heures.</p>'
        '</div><h2 id="t-liste" style="margin-top:24px">Entreprises de couverture, par ordre alphabétique</h2>'
        '<div class="grille g3" style="margin-top:16px">' + cartes + '</div></div></section>')
    lst = {"chemin": "/liste-couvreurs-charente", "titre": "Liste de couvreurs en Charente – DIG16, service de mise en relation",
           "desc": typo("Liste non exhaustive de couvreurs en Charente, par ordre alphabétique, publiée par DIG16, service de mise en relation. Personne ne paie pour y figurer.")}
    hero_l = ('<div class="bloc accroche"><div class="titre">'
              '<h1>Couvreurs en Charente : liste non exhaustive</h1>'
              '<p class="chapo">Entreprises de couverture de Charente, que vous pouvez appeler vous-même.</p></div>' + motif("large") + '</div>')
    html = page(gabarit, css, lst, hero_l, corps_liste, donnees_structurees(lst, site_desc, None), menu, secteurs, classe="legal")
    with open(os.path.join(SORTIE, "liste-couvreurs-charente.html"), "w", encoding="utf-8") as f:
        f.write(html)
    urls.append(url(lst["chemin"]))

    # Guide « démarchage à domicile » : calcul des dates dans la page, rien n'est envoyé.
    g = {"chemin": "/demarchage-toiture-vos-droits", "titre": typo("Démarchage toiture en Charente : vos droits – mise en relation"),
         "desc": typo("Un couvreur sonne à votre porte ? 14 jours pour annuler, rien à payer pendant 7 jours. Service de mise en relation DIG16, pas une entreprise de couverture.")}
    faq_g = [
        ("Un couvreur sonne à ma porte : dois-je signer ?", "Non, rien ne vous y oblige. Demandez un devis écrit, gardez-le et comparez avec d'autres avant de décider."),
        ("Peut-il me demander un acompte tout de suite ?", "Non. Après une signature chez vous, le professionnel ne peut recevoir aucun paiement pendant 7 jours : ni acompte, ni chèque, ni autorisation de prélèvement. Exception : une réparation urgente que vous avez vous-même demandée."),
        ("J'ai signé : puis-je encore annuler ?", "Oui, pendant 14 jours à partir du lendemain de la signature, sans donner de raison. Envoyez le formulaire de rétractation ou une lettre claire, en recommandé avec accusé de réception."),
        ("Et si j'ai signé dans les bureaux de l'entreprise ?", "Dans ce cas, vous ne pouvez pas vous rétracter. Lisez bien le devis avant de le signer."),
        ("Un devis est-il obligatoire pour ma toiture ?", "Oui, pour les travaux de dépannage, de réparation et d'entretien de couverture, démoussage compris. Il détaille chaque prestation, les quantités et les prix."),
    ]
    hero_g = ('<div class="bloc accroche"><div class="titre">'
              '<h1>Un couvreur sonne à ma porte : <span class="lie">dois-je</span> signer ?</h1>'
              '<p class="chapo"><strong>Non. Ne signez rien et ne payez rien le jour même.</strong> Si vous avez déjà signé chez vous, vous avez en général 14 jours pour annuler.</p>'
              '<p class="actions-guide"><a class="bouton" href="#t-dates">J\'ai déjà signé : voir mes dates</a></p></div>' + motif("large") + '</div>')
    appel_g = APPEL.replace('href="#demande"', 'href="/#demande"').replace("Un besoin de toiture ? Décrivez-le.", "Vous cherchez <span class=\"lie\">vous-même</span> un couvreur ?")
    corps_g = lire("contenu", "guide-demarchage.html") + faq_html(faq_g, True).replace("Ce que l'on nous demande souvent", "Vos questions, en clair").replace("Questions fréquentes", "En résumé") + lire("contenu", "guide-sources.html") + appel_g
    html = page(gabarit, css + lire("guide.css"), g, hero_g, corps_g, donnees_structurees(g, site_desc, faq_g, "Démarchage : vos droits"),
                menu + "<script>\n" + lire("guide.js") + "</script>", secteurs, classe="guide")
    with open(os.path.join(SORTIE, "demarchage-toiture-vos-droits.html"), "w", encoding="utf-8") as f:
        f.write(html)
    urls.append(url(g["chemin"]))

    legal = {"chemin": "/mentions-legales", "titre": "Mentions légales – Couvreur Charente, service de mise en relation",
             "desc": "Éditeur, hébergeur, nature du service de mise en relation et protection des données personnelles du site Couvreur Charente."}
    hero_legal = ('<div class="bloc accroche"><div class="titre">'
                  '<h1>Mentions légales et données personnelles</h1>'
                  '<p class="chapo">Dernière mise à jour : %s.</p></div></div>' % MAJ)
    ld = donnees_structurees(legal, site_desc, None)
    html = page(gabarit, css, legal, hero_legal, lire("contenu", "mentions-legales.html"), ld, menu, secteurs,
                index=False, classe="legal")
    with open(os.path.join(SORTIE, "mentions-legales.html"), "w", encoding="utf-8") as f:
        f.write(html)

    jour = datetime.date.today().isoformat()
    with open(os.path.join(SORTIE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + "".join("  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n" % (escape(u), jour) for u in urls)
                + "</urlset>\n")
    with open(os.path.join(SORTIE, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: %s/sitemap.xml\n" % BASE)
    # Cloudflare Pages : en-têtes de sécurité. La fonction du formulaire est dans functions/api/demande.js.
    with open(os.path.join(SORTIE, "_headers"), "w", encoding="utf-8") as f:
        f.write("/*\n  X-Content-Type-Options: nosniff\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()\n  Referrer-Policy: strict-origin-when-cross-origin\n"
                "  X-Frame-Options: SAMEORIGIN\n\nhttps://couvreurs-charente.pages.dev/*\n  X-Robots-Tag: noindex\n\n/*.webp\n  Cache-Control: public, max-age=2592000\n\n/*.avif\n  Cache-Control: public, max-age=2592000\n\n/archivo.woff2\n  Cache-Control: public, max-age=2592000\n")
    shutil.copy(os.path.join(GABARIT, "404.html"), os.path.join(SORTIE, "404.html"))
    # Seules les adresses /api/ passent par la fonction ; le reste est servi en fichiers statiques.
    with open(os.path.join(SORTIE, "_routes.json"), "w", encoding="utf-8") as f:
        f.write('{"version": 1, "include": ["/api/*"], "exclude": []}\n')
    apercu = os.path.join(GABARIT, "apercu.png")
    if os.path.exists(apercu):
        shutil.copy(apercu, os.path.join(SORTIE, "apercu.png"))
    with open(os.path.join(SORTIE, "e66ac9e347734c08a1eab2b01aa04e8f.txt"), "w") as f:  # clé IndexNow
        f.write("e66ac9e347734c08a1eab2b01aa04e8f")
    for nom in os.listdir(os.path.join(GABARIT, "images")):
        shutil.copy(os.path.join(GABARIT, "images", nom), os.path.join(SORTIE, nom))
    shutil.rmtree(final, ignore_errors=True)
    os.rename(SORTIE, final)
    print("Site assemblé pour", BASE, "->", sorted(os.listdir(final)))


if __name__ == "__main__":
    main()
