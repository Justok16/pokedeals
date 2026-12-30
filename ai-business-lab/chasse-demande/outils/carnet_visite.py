#!/usr/bin/env python3
"""Carnet de visite au format téléphone (29/12/2026) : une page PDF = un écran, à ouvrir sur place d'une main.

Sert l'objectif « 1er client payant » : le document de préparation (Google Docs) se lit mal debout devant un commerce.
Les données (noms, téléphones) sont privées : JSON et PDF hors du dépôt. Modèle fictif : --exemple.

Usage : python3 outils/carnet_visite.py --donnees <prive/visites.json> --sortie <prive/carnet.pdf>
        python3 outils/carnet_visite.py --exemple          (écrit le JSON fictif à copier, sur la sortie standard)
"""
import argparse
import html
import json
import os
import re
import sys
import urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "marque"))
from charte_documents import attendre_polices, feuille_en_ligne  # noqa: E402

DEPOT = os.path.normpath(os.path.join(ICI, "..", "..", ".."))
LARGEUR, HAUTEUR = 78, 164  # millimètres : proportion d'un écran de téléphone, texte lisible sans zoomer

EXEMPLE = {
    "titre": "Trois visites", "quand": "Jeudi 7 janvier, à partir de 14 h", "duree": "Environ 2 heures",
    "secours": "Jeudi 14 janvier, mêmes heures.", "verifie": "Horaires revérifiés le …",
    "plaquette": "https://exemple.fr/plaquette",
    "demos": [["Le geste du pouce", "L’atelier du menuisier", "https://dig16.fr/demos/menuisier-visite/"]],
    "visites": [{"heure": "14 h 15", "nom": "Garage Fictif", "metier": "garage", "demander": "Madame Fictive (gérante)",
                 "adresse": "1 rue de l’Essai, 16700 Ruffec", "telephone": "05 00 00 00 00",
                 "horaires": "Jeudi : 9 h à 12 h et 14 h à 18 h", "situation": "Ce qu’on a trouvé.", "creuser": "Ce qu’il faut lui demander."}],
    "remplacants": [{"nom": "Boulangerie Fictive", "adresse": "2 rue de l’Essai, 16700 Ruffec", "telephone": "05 00 00 00 00", "note": "Pourquoi elle."}],
}

QUESTIONS = [
    "D’où viennent vos derniers nouveaux clients ?",
    "Avez-vous besoin de plus de demandes, ou êtes-vous déjà complet ?",
    "Quel problème concret avez-vous eu sur internet ? La dernière fois, c’était quand ?",
    "Que payez-vous déjà pour être visible sur internet, à qui, et jusqu’à quand ?",
    "Que faudrait-il qu’un site vous apporte pour valoir une cinquantaine d’euros par mois ?",
]
PRECISIONS = {3: "Site, fiche Google, annuaire.", 5: "Ajoutez : « C’est un ordre de grandeur pour ma réflexion, pas une proposition. »"}

STYLE = """
@page{size:78mm 164mm;margin:0}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:400 10.4pt/1.42 Geist,Arial,sans-serif;color:var(--texte);background:#fbf8f2}
section{position:relative;width:78mm;height:164mm;padding:9mm 7mm 20mm;overflow:hidden;break-after:page;background:#fbf8f2}
section:last-child{break-after:auto}
h1,h2,.dit,.grand{font-family:"Instrument Serif",Georgia,serif;font-weight:400;text-wrap:balance}
h2{font-size:23pt;line-height:1;letter-spacing:-.01em;margin:0 0 4mm}
p{margin:0 0 2.6mm;text-wrap:pretty}a{color:inherit;text-decoration:none}
.nuit{background:var(--nuit) url(__EMPREINTE__) no-repeat right -31mm top -14mm/92mm auto;color:var(--ivoire);display:flex;flex-direction:column}
.marque{font:400 19pt/1 "Instrument Serif",serif}.marque i{color:var(--or)}
.nuit h1{font-size:43pt;line-height:.92;letter-spacing:-.015em;margin:auto 0 4mm}
.nuit p{color:var(--doux)}.nuit .quand{color:var(--ivoire);font-size:12.5pt;line-height:1.3;font-weight:500}
.arret{display:grid;grid-template-columns:17mm 1fr;padding:3.4mm 0;border-top:.25mm solid var(--trait)}
.arret:last-of-type{border-bottom:.25mm solid var(--trait)}
.arret .h{font:400 14pt/1.1 "Instrument Serif",serif;color:var(--bronze)}
.arret b{display:block;font-weight:600}.arret span{color:var(--gris);font-size:9.2pt;line-height:1.35;display:block}
.fiche .h{font:400 15pt/1 "Instrument Serif",serif;color:var(--bronze);margin-bottom:2mm}
.fiche h2{font-size:27pt;margin-bottom:2mm}.fiche .demander{font-size:11.4pt;line-height:1.35;margin-bottom:4mm}
.actions{display:grid;gap:2mm;margin:0 0 4.4mm}
.actions a{display:block;padding:3mm 3.6mm;border-radius:2.2mm;background:var(--nuit);color:var(--ivoire);line-height:1.3}
.actions a small{display:block;color:var(--or-clair);font-size:8.6pt}.actions a+a{background:#efe8da;color:var(--texte)}.actions a+a small{color:var(--bronze)}
.l{border-top:.25mm solid var(--trait);padding:2.6mm 0 0;margin-top:2.6mm}.l b{font-weight:600}.l p{margin-bottom:0}
.doux{color:var(--gris);font-size:9.2pt;line-height:1.4}
.dit{font-size:18pt;line-height:1.17;margin:0 0 5mm}
.q{display:grid;grid-template-columns:8mm 1fr;padding:2.7mm 0;border-top:.25mm solid var(--trait)}
.q .n{font:400 21pt/.9 "Instrument Serif",serif;color:var(--bronze)}.q .t{font:400 13.6pt/1.1 "Instrument Serif",serif}
.q small{display:block;font:400 9pt/1.38 Geist,sans-serif;color:var(--gris);margin-top:1mm}
ul{list-style:none;padding:0;margin:0}ul li{padding:2.7mm 0;border-top:.25mm solid var(--trait)}
nav{position:absolute;left:0;right:0;bottom:0;height:13.5mm;display:grid;grid-template-columns:repeat(4,1fr);border-top:.25mm solid var(--trait);background:#fbf8f2}
nav a{display:flex;align-items:center;justify-content:center;font-size:8.8pt;color:var(--gris)}nav a{border-top:.7mm solid transparent}nav a.ici{color:var(--texte);font-weight:600;border-top-color:var(--or)}
.nuit nav{background:transparent;border-color:rgba(200,164,110,.35)}.nuit nav a{color:var(--doux)}
"""


def e(t):
    """Texte échappé, sans coupure entre code postal et ville ni dans « avez-vous »."""
    t = re.sub(r"(\b\d{5}) (?=[A-ZÀ-Ü])", "\\1\u00a0", str(t))
    t = re.sub(r"-(?=(t-)?(il|elle|vous|je)\b)|(?<=-t)-(?=(il|elle)\b)", "-\u2060", t)
    return html.escape(t, quote=True)


def page(D):
    menu = [("visites", "Visites"), ("entrer", "Bonjour"), ("questions", "Questions"), ("finir", "Finir")]

    def nav(ici=""):
        return "<nav>" + "".join(f'<a href="#{k}"{" class=ici" if k == ici else ""}>{t}</a>' for k, t in menu) + "</nav>"

    def boutons(v):
        carte = "https://www.google.com/maps/dir/?api=1&destination=" + urllib.parse.quote(f"{v['nom']}, {v['adresse']}")
        tel = "+33" + re.sub(r"\D", "", v["telephone"])[1:]
        return (f'<div class="actions"><a href="{html.escape(carte)}"><small>Itinéraire</small>{e(v["adresse"])}</a>'
                f'<a href="tel:{tel}"><small>Appeler</small>{e(v["telephone"])}</a></div>')

    V = D["visites"]
    s = [f'<section class="nuit"><div class="marque">DIG<i>16</i></div><h1>{e(D["titre"])}</h1><p class="quand">{e(D["quand"])}</p>'
         f'<p>{e(D["duree"])}. Vous ne vendez rien : vous posez des questions et vous notez les mots exacts.</p>{nav()}</section>']
    s.append('<section id="visites"><h2>Le parcours</h2>' + "".join(
        f'<a class="arret" href="#v{i}"><div class="h">{e(v["heure"])}</div><div><b>{e(v["nom"])}</b><span>{e(v["adresse"])}</span></div></a>'
        for i, v in enumerate(V)) + '<p style="margin-top:4.6mm">Quelqu’un est occupé ? « Je repasse à quelle heure ? », puis la visite suivante.</p>'
        f'<p class="doux">Date de secours : {e(D["secours"][0].lower() + D["secours"][1:])}</p><p class="doux">{e(D["verifie"])}</p>{nav("visites")}</section>')
    for i, v in enumerate(V):
        s.append(f'<section class="fiche" id="v{i}"><div class="h">{e(v["heure"])}</div><h2>{e(v["nom"])}</h2>'
                 f'<p class="demander">Demander <b>{e(v["demander"])}</b></p>{boutons(v)}<p class="doux">{e(v["horaires"])}</p>'
                 f'<div class="l"><b>Ce qu’on sait</b><p>{e(v["situation"])}</p></div><div class="l"><b>À creuser</b><p>{e(v["creuser"])}</p></div>{nav("visites")}</section>')
    s.append('<section id="entrer"><h2>En entrant</h2><p class="dit">« Bonjour, [votre nom], de DIG16. Je fais des sites internet pour les artisans et '
             'commerçants, en Charente. Je ne vends rien aujourd’hui : je fais le tour des professionnels pour comprendre comment ça se passe '
             'pour vous sur internet. Vous avez 3 minutes ? »</p><div class="l"><b>Si c’est non</b><p>« Pas de souci, bonne journée. » '
             f'Notez-le, on ne revient pas.</p></div>{nav("entrer")}</section>')
    q = [f'<div class="q"><div class="n">{i}</div><div class="t">{e(t)}' + (f"<small>{e(PRECISIONS[i])}</small>" if i in PRECISIONS else "") + "</div></div>"
         for i, t in enumerate(QUESTIONS, 1)]
    s.append(f'<section id="questions"><h2>Les 5 questions</h2>{"".join(q)}{nav("questions")}</section>')
    s.append('<section><h2>Pour aller plus loin</h2><p class="dit">« Pourquoi ? »</p><p>Une ou deux fois, sur la réponse la plus intéressante.</p>'
             '<div class="l" style="margin-top:6mm;padding-top:4mm"><b>S’il reste du temps</b></div><p class="dit" style="margin-top:3mm">« Qui décide d’un changement ? »</p>'
             f'<p class="dit">« Si un jour vous changiez, ce serait quand ? »</p>{nav("questions")}</section>')
    s.append('<section id="finir"><h2>Pour finir</h2><p class="dit">« Est-ce que je peux vous rappeler pour vous montrer ce que ça donnerait, sans engagement ? »</p>'
             '<p>Si c’est oui, notez le jour.</p><p class="dit" style="margin-top:5mm">« Connaissez-vous un autre professionnel à qui poser ces questions ? »</p>'
             f'<div class="l"><b>Si on vous demande un prix</b><p>« Les tarifs sont sur dig16.fr ; je préfère d’abord comprendre votre besoin. »</p></div>{nav("finir")}</section>')
    if D.get("demos"):      # 30/12/2026 : des visiteurs croyaient l'écran bloqué ; c'est leur pouce qui doit essayer
        s.append('<section><h2>On veut voir ?</h2><p class="dit">« Tenez, faites défiler avec le pouce. »</p>'
                 '<p>Mettez votre téléphone dans sa main, puis laissez-lui dix secondes sans parler.</p><div class="actions">'
                 + "".join(f'<a href="{html.escape(u)}"><small>{e(a)}</small>{e(b)}</a>' for a, b, u in D["demos"])
                 + '</div><div class="l"><b>L’écran a l’air figé</b><p>« Continuez, l’image avance avec votre pouce. »</p></div>'
                 f'<p class="doux">Seulement après les 5 questions. Ce sont des entreprises inventées : dites-le.</p>{nav("finir")}</section>')
    s.append('<section><h2>À éviter</h2><ul><li>Faire signer, ou promettre un résultat, une place sur Google ou un délai.</li>'
             '<li>Critiquer leur site, leur réseau ou un concurrent.</li><li>Sortir la plaquette ou le flyer avant les 5 questions : ils affichent les prix, '
             'les réponses ne seraient plus sincères.</li><li>Enregistrer la conversation : prenez des notes.</li></ul>'
             f'<div class="actions" style="margin-top:3mm"><a href="{html.escape(D["plaquette"])}"><small>Seulement après les questions</small>Ouvrir la plaquette</a></div>{nav("finir")}</section>')
    s.append('<section><h2>En sortant, dictez-moi</h2><ul><li>Ai-je vu la personne qui décide ?</li><li>D’où viennent ses clients</li><li>Besoin de demandes, ou complet</li>'
             '<li>Le problème, avec ses mots</li><li>Ce qu’il paie déjà : quoi, combien, à qui</li><li>Sa réaction aux 50 € par mois</li>'
             f'<li>Quand il pourrait changer</li><li>Rappel accepté, et quel jour</li><li>Autre professionnel conseillé</li></ul>{nav("finir")}</section>')
    if D.get("remplacants"):
        s.append('<section><h2>Remplaçants</h2>' + "".join(
            f'<div class="l" style="margin-bottom:4mm"><b>{e(v["nom"])}</b><p class="doux" style="margin:1mm 0 3mm">{e(v["note"])}</p>{boutons(v)}</div>'
            for v in D["remplacants"]) + nav("visites") + "</section>")
    css = feuille_en_ligne()
    base = "".join(re.findall(r"@font-face\{[^}]+\}", css)) + re.search(r":root\{[^}]+\}", css).group(0)
    empreinte = re.search(r"url\((data:image/svg[^)]+)\)", css).group(1)
    return (f'<!doctype html><html lang="fr"><meta charset="utf-8"><title>{e(D["titre"])} (privé)</title><style>{base}'
            f'{STYLE.replace("__EMPREINTE__", empreinte)}</style><body>{"".join(s)}</body></html>')


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--donnees")
    a.add_argument("--sortie")
    a.add_argument("--exemple", action="store_true")
    o = a.parse_args()
    if o.exemple:
        print(json.dumps(EXEMPLE, ensure_ascii=False, indent=1))
        return
    if not (o.donnees and o.sortie):
        sys.exit("--donnees et --sortie sont obligatoires (ou --exemple)")
    sortie = os.path.abspath(o.sortie)
    if sortie.startswith(DEPOT):
        sys.exit("Refusé : le carnet contient des noms et téléphones, il reste hors du dépôt public.")
    with open(o.donnees, encoding="utf-8") as f:
        D = json.load(f)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = nav.new_page(viewport={"width": 295, "height": 620})
        pg.set_content(page(D))
        attendre_polices(pg)
        # le contenu ne doit jamais passer sous la barre du bas
        trop = pg.evaluate("""() => [...document.querySelectorAll('section')].map((s, i) => {
          const barre = s.querySelector('nav').getBoundingClientRect().top;
          const bas = Math.max(...[...s.children].filter(x => x.tagName !== 'NAV').map(x => x.getBoundingClientRect().bottom));
          const large = [...s.querySelectorAll('*')].some(x => x.scrollWidth > x.clientWidth + 1 && getComputedStyle(x).display !== 'inline');
          return bas > barre - 4 || large ? i + 1 : 0 }).filter(Boolean)""")
        n = pg.evaluate("document.querySelectorAll('section').length")
        pg.pdf(path=sortie, prefer_css_page_size=True, print_background=True)
        nav.close()
    print(f"écrit : {sortie} ({n} écrans)" + (f" ; ALERTE texte trop long, écrans {trop}" if trop else ""))
    if trop:
        sys.exit(1)


if __name__ == "__main__":
    main()
