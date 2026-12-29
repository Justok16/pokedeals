#!/usr/bin/env python3
"""Plaquette de présentation DIG16 : 4 pages A4 plein bord (29/12/2026), à remettre ou à envoyer après un premier contact.

Usage : python3 outils/plaquette.py
Écrit supports/plaquette-dig16.html et supports/Dig-Presentation-DIG16.pdf (version publique, sans téléphone ni nom).
Version à remettre : DIG16_IDENTITE=<json privé> DIG16_SORTIE=<dossier privé> python3 outils/plaquette.py
Tous les textes, prix et garanties viennent de dig16.fr (validés par l'utilisateur) : la fonction prix_du_site() relit
site-dig/index.html et arrête tout si un prix ou une phrase de la plaquette ne s'y trouve plus.
"""

import html
import os
import re
import sys

import pymupdf
import segno
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
sys.path.insert(0, os.path.join(ICI, "marque"))
import identite  # noqa: E402
from charte_documents import FEUILLE, attendre_polices  # noqa: E402

SUP = os.path.join(RACINE, "supports")
CHROME = "/opt/pw-browsers/chromium"
IMG = "../site-dig/img/"

# Ce qui doit se lire mot pour mot sur le site (contrôle « toujours à jour »).
PREUVES = [
    "49 €", "79 €", "690 €", "1 990 € une fois, ou 199 €/mois sans frais de création (12 mois minimum)", "6 mois minimum, soit 294 €",
    "6 mois minimum, soit 474 €", "15 €/mois", "1 modification par mois", "3 modifications par mois", "Fiche Google suivie chaque mois",
    "Demandes d’avis clients", "joignable, réponse sous 24 h", "Vous voyez votre page d’accueil avant de décider, gratuitement.",
    "Pas de location financière ni d’organisme de crédit", "Modifications sous 3 jours ouvrés", "environ 10 € par an",
    "annoncée au moins 2 mois avant", "14 jours pour vous rétracter", "aucun paiement n’est demandé avant 8 jours",
    "Des exemples réalisés pour des entreprises fictives", "Il crée, il suit le client, remet à jour les pages du site",
    "Essentiel 539 €, Visibilité 869 €", "20 minutes ensemble",
]


def prix_du_site():
    s = open(os.path.join(RACINE, "site-dig", "index.html"), encoding="utf-8").read()
    t = html.unescape(re.sub(r"<[^>]+>", " ", s))
    t = re.sub(r"[\s\u00a0\u202f]+", " ", t)
    manque = [p for p in PREUVES if p not in t]
    if manque:
        raise SystemExit("ALERTE plaquette : absent de dig16.fr, à remettre à jour : " + " | ".join(manque))


CSS = """
@page{size:A4;margin:0;@bottom-left{content:none}@bottom-right{content:none}}
body{padding:0;font-size:10pt}
.p{position:relative;width:210mm;height:297mm;overflow:hidden;break-after:page;padding:17mm 18mm}
.p:last-child{break-after:auto}
.nuit{background:var(--nuit);color:var(--ivoire)}.nuit h1,.nuit h2,.nuit h3{color:var(--ivoire)}
.telephone{position:absolute;z-index:1;border-radius:7mm;background:#050504;padding:1.7mm;box-shadow:0 0 0 .3mm #4a4337,0 9mm 22mm rgba(0,0,0,.42)}
.telephone img{display:block;width:100%;height:100%;object-fit:cover;object-position:top;border-radius:5.4mm}

/* 1. Couverture : la main de l'artisan, et son site dans la main du client */
.c1 .fond{position:absolute;left:0;right:0;bottom:0;height:204mm;background:url(IMGaccueil/heros-2000.webp) 62% 50%/cover}
.c1 .fond::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0f0e0c 0,rgba(15,14,12,.35) 26%,rgba(15,14,12,0) 52%,rgba(15,14,12,.78) 100%)}
.c1 h1{position:relative;font-size:62pt;line-height:.93;letter-spacing:-.02em;margin:15mm 0 0;text-wrap:wrap;max-width:none}
.c1 .marque{position:relative;font-size:29pt}
.c1 .bas{position:absolute;left:18mm;bottom:17mm;width:82mm}
.c1 .bas p{margin:0;font-size:12.6pt;line-height:1.38}.c1 .bas .slogan{margin-bottom:4mm}  /* accord de l'utilisateur : 14/12 et 29/12/2026 */
.c1 .bas b{display:block;font:400 16pt/1 Geist,Arial,sans-serif;color:var(--or-clair);margin-top:4mm}
.c1 .telephone{width:64mm;height:138mm;right:19mm;bottom:17mm}

/* 2. Démos et méthode */
.c2 .haut2{position:absolute;inset:0 0 auto 0;height:166mm;background:var(--nuit);color:var(--ivoire);padding:17mm 18mm}
.c2 h2,.c3 h2{font-size:38pt;line-height:.96;letter-spacing:-.014em;margin:0}
.c2 .haut2 h2{color:var(--ivoire);width:58mm}
.c2 .haut2 p{color:var(--doux);width:56mm;margin:5mm 0 0;font-size:10pt;line-height:1.48}
.c2 .telephone{height:118mm;width:55mm;box-shadow:0 0 0 .3mm #4a4337}
.c2 .t1{left:80mm;top:17mm}.c2 .t2{left:140mm;top:31mm}
.c2 .legende{position:absolute;font-size:8.2pt;line-height:1.35;color:var(--doux);width:52mm}.c2 .legende b{color:var(--ivoire);font-weight:500;display:block}
.c2 .bas2{position:absolute;left:18mm;right:18mm;top:180mm}
.c2 .bas2 h2{font-size:34pt}
.c2 .pas{display:grid;grid-template-columns:1fr 1fr;gap:0 11mm;margin-top:6mm}
.c2 .pas div{display:grid;grid-template-columns:12mm 1fr;border-top:.2mm solid #cdc2b0;padding:4.6mm 0 7.5mm}
.c2 .pas i{font:400 34pt/.82 "Instrument Serif",Georgia,serif;color:var(--bronze)}
.c2 .pas b{font:400 19pt/1.05 "Instrument Serif",Georgia,serif;display:block;margin-bottom:1.6mm}
.c2 .pas p{margin:0;font-size:10.3pt;line-height:1.46}

/* 3. Prix et garanties */
.c3{padding-top:19mm}
.c3 .chapo{margin:4mm 0 8mm;font-size:10.6pt;line-height:1.5;max-width:140mm}
.offre{display:grid;grid-template-columns:44mm 48mm 1fr;column-gap:6mm;align-items:start;border-top:.2mm solid #cdc2b0;padding:5.2mm 0 5mm}
.offre:first-of-type{border-top:.35mm solid var(--texte)}
.offre h3{font-size:21pt;line-height:1;margin:0 0 1.2mm}.offre h3+p{margin:0;font-size:8.8pt;line-height:1.4;color:var(--gris)}
.offre .px{font:400 36pt/.86 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;white-space:nowrap}
.offre .px small{font:400 9.4pt Geist,Arial,sans-serif;letter-spacing:0;color:var(--gris);margin-left:2mm}
.offre .px+p{margin:1.8mm 0 0;font-size:8.4pt;color:var(--gris);line-height:1.35}
.offre ul{list-style:none;padding:0;margin:0;font-size:9.4pt;line-height:1.5}.offre li{margin:0}
.offre.sombre{background:var(--nuit);color:var(--ivoire);margin:0 -18mm;padding:7mm 18mm;border:0}
.offre.sombre h3{color:var(--or-clair)}.offre.sombre h3+p,.offre.sombre .px small,.offre.sombre .px+p{color:var(--doux)}
.garanties{margin-top:11mm}.garanties h2{font-size:28pt;margin-bottom:5mm}
.garanties ul{columns:2;column-gap:11mm;list-style:none;padding:0;margin:0}
.garanties li{break-inside:avoid;margin:0;padding:3mm 0 3.2mm;border-top:.2mm solid #cdc2b0;font-size:9.8pt;line-height:1.42}
.c3 .bas3{position:absolute;left:18mm;right:18mm;bottom:10mm;font-size:8.4pt;line-height:1.45;color:var(--gris);margin:0}

/* 4. Dernière page : l'empreinte, la presse, le contact */
.c4{background:var(--nuit) url(charte/empreinte.svg) no-repeat 58mm 62mm/196mm auto}
.c4 blockquote{position:absolute;left:18mm;top:19mm;width:150mm;margin:0}
.c4 blockquote p{font:400 27pt/1.1 "Instrument Serif",Georgia,serif;margin:0;letter-spacing:-.006em}
.c4 blockquote footer{margin-top:5mm;font-size:9.4pt;color:var(--or-clair)}
.c4 .fin{position:absolute;left:0;right:0;bottom:0;background:var(--nuit);padding:11mm 18mm 12mm;display:grid;grid-template-columns:1fr 40mm;column-gap:12mm;align-items:end}
.c4 .fin h2{font-size:42pt;line-height:.95;letter-spacing:-.016em;margin:0 0 6mm}
.c4 .fin p{margin:0;font-size:11pt;line-height:1.5}
.c4 .fin .tel{font:400 17pt/1.35 Geist,Arial,sans-serif;color:var(--or-clair);margin-top:5mm}
.c4 .qr{background:#fff;padding:3.4mm;width:40mm;height:40mm}.c4 .qr svg{display:block;width:100%;height:100%}
.c4 .sousqr{font-size:8.6pt;color:var(--doux);text-align:center;margin-top:2mm!important}
.c4 .legal{grid-column:1/-1;font-size:7.2pt!important;line-height:1.5!important;color:var(--doux);margin-top:9mm!important;padding-top:3mm;border-top:.2mm solid rgba(200,164,110,.4)}
""".replace("IMG", IMG)


def page(ident):
    qr = segno.make("https://dig16.fr/qr", error="q").svg_inline(scale=1, border=0, dark="#14110d", omitsize=True)
    contact = "[téléphone]<br>contact@dig16.fr" if ident else "contact@dig16.fr"
    editeur = ("DIG16, [Prénom Nom] EI, [Adresse]. SIREN [numéro à l’immatriculation]" + ("" if ident else " — RCS Angoulême") + "."
               if ident else "DIG16, entreprise individuelle, RCS Angoulême. Identité complète : dig16.fr/mentions-legales.")
    tel = lambda n, c: f'<div class="telephone {c}"><img src="{IMG}vitrine-{n}-tel.webp" alt=""></div>'
    corps = f"""
<section class="p nuit c1"><div class="fond"></div><span class="marque">DIG<i>16</i></span>
<h1>Vos clients vous cherchent sur leur téléphone.<br>Ils vous trouvent ?</h1>
{tel("visite", "")}
<div class="bas"><p class="slogan">Votre savoir-faire mérite d’être visible. DIG16 s’occupe de votre présence en ligne.</p><p>Création et suivi de sites internet pour les artisans et les commerçants.</p><b>dig16.fr</b></div></section>

<section class="p c2"><div class="haut2"><h2>Jugez sur pièces.</h2>
<p>Avant de décider quoi que ce soit, je refais votre page d’accueil gratuitement. Vous la regardez sur votre téléphone, là où vos clients vous cherchent.</p>
<p>Les trois sites de cette plaquette, celui de la couverture compris, sont des exemples pour des entreprises fictives. Ils se visitent sur dig16.fr.</p></div>
{tel("paysagiste2", "t1")}{tel("prestige", "t2")}
<p class="legende" style="left:81.5mm;top:138.5mm"><b>Atelier Végétal, paysagiste</b>Formule Visibilité</p>
<p class="legende" style="left:141.5mm;top:18mm"><b>Le Clos des Tilleuls</b>Formule Prestige</p>
<div class="bas2"><h2>Quatre étapes, et c’est en ligne.</h2><div class="pas">
<div><i>1</i><span><b>Votre démo offerte</b><p>Je refais gratuitement la page d’accueil de votre entreprise. Si elle ne vous plaît pas, elle est supprimée.</p></span></div>
<div><i>2</i><span><b>20 minutes ensemble</b><p>Chez vous ou au téléphone : vos services, vos photos, votre zone. Je vous conseille la bonne formule.</p></span></div>
<div><i>3</i><span><b>Mise en ligne</b><p>Textes rédigés, mentions légales, tests sur téléphone et ordinateur. Vous validez, on publie.</p></span></div>
<div><i>4</i><span><b>Je reste à vos côtés</b><p>Horaires, photos, promotions : un e-mail suffit. Modifications sous 3 jours ouvrés, rapport chaque mois.</p></span></div>
</div></div></section>

<section class="p c3"><h2>Des prix clairs, sans surprise.</h2>
<p class="chapo">0 € de création sur toutes les formules mensuelles. 6 mois minimum, puis sans engagement : vous restez parce que vous êtes content.</p>
<div class="offre"><div><h3>Essentiel</h3><p>Le site complet de la plupart des artisans.</p></div><div><div class="px">49 €<small>par mois</small></div><p>6 mois minimum, soit 294 €</p></div>
<ul><li>Site 5 pages sur mesure, hébergé et sécurisé</li><li>Galerie de réalisations et demande de devis</li><li>1 modification par mois, rapport mensuel</li></ul></div>
<div class="offre"><div><h3>Visibilité</h3><p>Pour être plus visible sur Google.</p></div><div><div class="px">79 €<small>par mois</small></div><p>6 mois minimum, soit 474 €</p></div>
<ul><li>Tout l’Essentiel</li><li>Fiche Google suivie chaque mois</li><li>Demandes d’avis clients</li><li>3 modifications par mois</li></ul></div>
<div class="offre"><div><h3>Achat</h3><p>Vous préférez payer une seule fois.</p></div><div><div class="px">690 €<small>une fois</small></div></div>
<ul><li>Site 5 pages livré, à vous pour toujours</li><li>Hébergement et suivi en option : 15 €/mois</li></ul></div>
<div class="offre sombre"><div><h3>Prestige</h3><p>Hôtels, restaurants, domaines, artisans d’art.</p></div><div><div class="px">1 990 €<small>une fois</small></div><p>ou 199 €/mois, 12 mois minimum</p></div>
<ul><li>Site entièrement sur mesure, photos plein écran</li><li>Version anglaise et réservation incluses</li></ul></div>
<div class="garanties"><h2>Vos garanties, noir sur blanc</h2><ul>
<li>Vous voyez votre page d’accueil avant de décider, gratuitement.</li>
<li>Nom de domaine à votre nom ; une fois l’engagement réglé, tous les fichiers du site aussi.</li>
<li>Pas de location financière ni d’organisme de crédit : vous payez DIG16, c’est tout.</li>
<li>Prix fixe pendant l’engagement ; ensuite, toute hausse est annoncée au moins 2 mois avant.</li>
<li>14 jours pour changer d’avis après la signature, et rien n’est prélevé avant 8 jours.</li>
<li>Je ne promets pas la première place sur Google. Chaque mois, vous voyez les vrais chiffres.</li></ul></div>
<p class="bas3">TVA non applicable, article 293 B du CGI. Nom de domaine à votre charge, environ 10 € par an. 12 mois payés d’avance : 1 mois offert (Essentiel 539 €, Visibilité 869 €), engagement de 12 mois. Version anglaise : +5 €/mois. Prix affichés sur dig16.fr ; le devis signé fait foi.</p></section>

<section class="p nuit c4"><blockquote><p>« Il crée, il suit le client, remet à jour les pages du site : il est en effet essentiel qu’un site soit toujours renouvelé et entretenu. »</p><footer>Charente Libre, édition du 10 novembre 2026</footer></blockquote>
<div class="fin"><div><h2>Et si on commençait par votre page d’accueil ?</h2><p>Je la refais gratuitement. Vous décidez ensuite.<br>Joignable 7 jours sur 7, réponse sous 24 heures.</p><p class="tel">{contact}</p></div>
<div><div class="qr">{qr}</div><p class="sousqr">Voir les démos sur dig16.fr</p></div>
<p class="legal">{editeur}</p></div></section>"""
    corps = identite.remplir(corps, ident)
    return f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>DIG16, présentation</title>{FEUILLE}<style>{CSS}</style></head><body>{corps}</body></html>'


# Aucun texte coupé par le bord de page, aucun bloc qui en recouvre un autre.
CONTROLE = """() => { const f=[]; for (const p of document.querySelectorAll('.p')) { const P=p.getBoundingClientRect();
 for (const e of p.querySelectorAll('h1,h2,h3,p,li,.px,footer')) { const r=e.getBoundingClientRect(); if (r.right>P.right-20||r.bottom>P.bottom-20||r.left<P.left+20) f.push('hors marge : '+e.textContent.slice(0,40)); }
 const t=[...p.querySelectorAll('h1,h2,h3,p,li,.px')]; for (let i=0;i<t.length;i++) for (let j=i+1;j<t.length;j++) { if (t[i].contains(t[j])||t[j].contains(t[i])) continue; const a=t[i].getBoundingClientRect(), b=t[j].getBoundingClientRect();
  if (a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-3&&b.top<a.bottom-3) f.push('recouvre : '+t[i].textContent.slice(0,28)+' / '+t[j].textContent.slice(0,28)); } } return f; }"""


def main():
    prix_du_site()
    ident = identite.charger()
    fic = os.path.join(SUP, "plaquette-dig16.html" if not ident else ".plaquette-privee.html")
    pdf = os.path.join(identite.sortie(SUP), "Dig-Presentation-DIG16.pdf")
    open(fic, "w", encoding="utf-8").write(page(ident))
    try:
        with sync_playwright() as p:
            nav = p.chromium.launch(executable_path=CHROME)
            pg = nav.new_page(viewport={"width": 794, "height": 1123})
            pg.goto("file://" + fic)
            pg.emulate_media(media="print")
            attendre_polices(pg)
            pg.evaluate("Promise.all([...document.images].map(i => i.decode()))")
            fautes = pg.evaluate(CONTROLE)
            pg.pdf(path=pdf, format="A4", print_background=True, prefer_css_page_size=True)
            nav.close()
    finally:
        if ident:
            os.remove(fic)
    n = len(pymupdf.open(pdf))
    if n != 4:
        fautes.append(f"{n} pages au lieu de 4")
    for f in fautes:
        print("ALERTE", f)
    print("OK" if not fautes else "À CORRIGER", pdf, f"{os.path.getsize(pdf) // 1024} Ko")
    return 1 if fautes else 0


if __name__ == "__main__":
    sys.exit(main())
