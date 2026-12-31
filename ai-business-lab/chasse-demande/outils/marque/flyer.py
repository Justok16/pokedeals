#!/usr/bin/env python3
"""Flyer A5 de DIG16, édition 3 (31/12/2026) : même charte que les documents A4 (supports/charte/dig16.css).

Demandes de l'utilisateur gardées : une seule face (26/09, « verso peu lu »), clair (08/10, « trop sombre dans son
ensemble »), aucun texte sous 10 pt hors mentions (08/10, « c'est écrit tout petit »), phrases et prix déjà validés.

Usage : python3 outils/marque/flyer.py                (version publique, champs entre crochets, dans supports/)
        DIG16_IDENTITE=… DIG16_SORTIE=… python3 outils/marque/flyer.py   (version remplie, dossier privé)
Écrit :
  Dig-Flyer-A5.png            A5, 300 ppp (1 748 x 2 480 px) : à regarder, à envoyer
  Dig-Flyer-A5.pdf            A5 exact : aperçu et envoi
  Dig-Flyer-A5-imprimeur.pdf  154 x 216 mm, 3 mm de fond perdu, format fini déclaré (TrimBox)
  Dig-Flyer-A5-maison.pdf     A4 couché, deux flyers côte à côte : une coupe au milieu suffit
Les PDF sont faits à partir d'une image à 600 ppp : rendu identique dans toutes les visionneuses (leçon du 28/09).
"""

import io
import os
import sys

import cv2
import numpy as np
import pymupdf
import segno
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import identite  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
SUP = os.path.join(RACINE, "supports")
CHROME = "/opt/pw-browsers/chromium"
LIEN = "https://dig16.fr/qr"  # lien court mesuré (redirige vers dig16.fr/?de=qr) : la destination change sans réimprimer
MM = 72 / 25.4  # points par millimètre
PPP = 600
BORD = 3  # fond perdu, en mm


def qr_svg():
    return segno.make(LIEN, error="q").svg_inline(scale=1, border=0, dark="#14110d", omitsize=True)


HTML = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Flyer DIG16 A5</title>
<link rel="stylesheet" href="charte/dig16.css">
<style>
/* Édition 3 (31/12/2026). Une seule face, claire, rien sous 10 pt hors mentions (trois demandes de l'utilisateur,
   26/09 et 08/10). Une seule chose spectaculaire : un téléphone à sa vraie taille, et le pouce qui le fait défiler. */
@page{size:154mm 216mm;margin:0}
body{padding:0;margin:0;background:#fff}
.feuille{position:relative;width:154mm;height:216mm;overflow:hidden;background:#fff;color:var(--texte);--bronze:#6e5025}
.a5{position:absolute;left:3mm;top:3mm;width:148mm;height:210mm}
.a5>*{position:absolute;margin:0}
.empreinte{left:76mm;top:-36mm;width:116mm;height:141.5mm;transform:rotate(9deg)}
.empreinte img{display:block;width:100%;height:100%;opacity:.62}
.marque{left:9mm;top:8mm;font-size:23pt;color:var(--texte)}.marque i{color:var(--bronze)}
.quoi{left:32mm;top:7.9mm;padding-left:4mm;border-left:.3mm solid var(--or);font-size:10pt;line-height:1.28;color:var(--texte)}
h1{left:8.6mm;top:20.5mm;width:134mm;font-size:38.5pt;line-height:.94;letter-spacing:-.018em;text-wrap:wrap}
/* Le téléphone : 56 x 115 mm, la taille d'un vrai petit téléphone */
.tel{right:9mm;top:61.6mm;width:55.6mm;height:115.4mm;border-radius:8.4mm;background:#0b0a08;padding:1.6mm;outline:.35mm solid #57503f;outline-offset:-.1mm}
.ecran{position:relative;width:100%;height:100%;border-radius:6.8mm;overflow:hidden;background:#0d2028}
.ecran img{position:absolute;left:0;top:5mm;display:block;width:100%}
.ecran::before{content:"";position:absolute;left:50%;top:.95mm;width:13mm;height:2.3mm;margin-left:-7mm;border-radius:2mm;background:#050607}
.gauche{left:9mm;top:62.8mm;width:69mm;height:114.2mm;display:flex;flex-direction:column;justify-content:space-between}
.gauche p{margin:0}
.offre{font-size:14pt;line-height:1.24;font-weight:600;letter-spacing:-.008em}
.prix{display:flex;align-items:baseline;gap:1.8mm;font-size:12.4pt;white-space:nowrap}
.prix b{font:400 56pt/.72 "Instrument Serif",Georgia,serif;letter-spacing:-.03em}
.cond{font-size:10.2pt;line-height:1.36;margin-top:3.4mm!important}
.liste{list-style:none;padding:0;margin:0;border-top:.3mm solid var(--texte);font-size:10.2pt;line-height:1.3;font-weight:500}
.liste li{margin:0;padding:1.7mm 0 1.8mm;border-bottom:.3mm solid #b9ad98;white-space:nowrap}
.scan{display:grid;grid-template-columns:28mm 1fr;gap:5mm;align-items:end}
.scan svg{display:block;width:28mm;height:28mm}
.scan p{font-size:11.6pt;line-height:1.24;font-weight:500}
.contact{left:9mm;right:9mm;top:182.4mm;display:flex;justify-content:space-between;align-items:baseline;font-size:14.4pt;line-height:1.1;font-weight:600}
.contact span{font-weight:500;font-size:12pt}.contact small{font-size:11.6pt;font-weight:500}
.legal{left:9mm;right:9mm;top:191mm;font-size:6.6pt;line-height:1.28;color:#2f2a23}
</style></head><body>
<section class="feuille"><div class="a5">
<div class="empreinte"><img src="charte/empreinte.svg" alt=""></div>
<span class="marque">DIG<i>16</i></span><p class="quoi">Sites internet pour artisans<br>et commerçants, à Ruffec</p>
<h1>Vos clients vous cherchent<br>sur leur téléphone.<br>Ils vous trouvent&#8239;?</h1>
<div class="tel"><div class="ecran"><img src="charte/ecran-garage.webp" alt="Site d’exemple de la formule Essentiel sur téléphone"></div></div>
<div class="gauche">
 <p class="offre">Votre page d’accueil<br>en démo gratuite,<br>avant de décider.</p>
 <div><div class="prix">dès <b>49&nbsp;€</b> par mois</div><p class="cond">0 € de création. 6&nbsp;mois minimum (294&nbsp;€),<br>puis sans engagement.</p></div>
 <ul class="liste"><li>Nom de domaine à votre nom</li><li>20 minutes ensemble, je fais le reste</li><li>1 changement par mois, en 3 jours ouvrés</li></ul>
 <div class="scan">{QR}<p>Scannez pour voir des exemples&nbsp;: <b>dig16.fr</b></p></div>
</div>
<p class="contact"><b><small>Appelez-moi, 7&nbsp;j/7&nbsp;:</small> [Téléphone]</b><span>contact@dig16.fr</span></p>
<p class="legal">DIG16, [Prénom Nom], entrepreneur individuel (EI), SIREN [à compléter], [adresse]. TVA non applicable, art. 293 B du CGI. Formule Essentiel : site 5 pages, hébergement compris ; premier mois réglé avant la mise en ligne ; nom de domaine à votre charge (environ 10&nbsp;€ par an). Démo sans obligation d’achat. Écran : exemple de la formule Essentiel, entreprise fictive. Document destiné aux professionnels. Ne pas jeter sur la voie publique.</p>
</div></section></body></html>"""

CONTROLE = """() => {
  const mm = 96 / 25.4, fautes = [], r = s => document.querySelector(s).getBoundingClientRect();
  const P = r('.a5'), marge = 5 * mm;  // 5 mm : zone de sécurité de l'imprimeur
  const blocs = ['.marque', '.quoi', 'h1', '.tel', '.gauche', '.contact', '.legal'];
  for (const s of blocs) {
    const b = r(s);
    if (b.left < P.left + marge || b.right > P.right - marge + .5 || b.top < P.top + marge || b.bottom > P.bottom - marge + .5) fautes.push('hors zone de sécurité : ' + s);
  }
  // Largeur réelle des textes (un bloc peut rester dans sa boîte et son texte déborder)
  const texte = el => { const g = document.createRange(); g.selectNodeContents(el); return g.getBoundingClientRect(); };
  const touche = (A, B) => A.left < B.right && B.left < A.right && A.top < B.bottom && B.top < A.bottom;
  const G = [...document.querySelectorAll('.gauche > *, .gauche li, .gauche p')];
  for (const el of G) if (texte(el).right > r('.tel').left - 3 * mm) fautes.push('texte trop près du téléphone : ' + el.textContent.trim().slice(0, 30));
  if (texte(document.querySelector('h1')).right > P.right - marge) fautes.push('titre trop large');
  const G2 = document.querySelector('.gauche');
  if (G2.scrollHeight > G2.clientHeight + 1) fautes.push('colonne trop haute');
  const K = [...G2.children];
  for (let i = 1; i < K.length; i++) { const e = K[i].getBoundingClientRect().top - K[i - 1].getBoundingClientRect().bottom; if (e < 3 * mm) fautes.push('blocs trop serrés : ' + (e / mm).toFixed(1) + ' mm'); }
  for (const [a, b] of [['.quoi', 'h1'], ['h1', '.tel'], ['h1', '.gauche'], ['.tel', '.contact'], ['.gauche', '.contact'], ['.contact', '.legal']]) if (touche(r(a), r(b))) fautes.push('chevauchement ' + a + ' / ' + b);
  const lum = c => { const v = c.match(/[\\d.]+/g).slice(0, 3).map(x => { x = x / 255; return x <= .03928 ? x / 12.92 : Math.pow((x + .055) / 1.055, 2.4); }); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
  let mini = 99, pire = 99;
  for (const el of document.querySelectorAll('.a5 *')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) continue;
    const cs = getComputedStyle(el), pt = parseFloat(cs.fontSize) * .75, legal = !!el.closest('.legal');
    if (!legal) mini = Math.min(mini, pt);
    if (pt < (legal ? 6.5 : 9.95)) fautes.push('texte trop petit (' + pt.toFixed(1) + ' pt) : ' + el.textContent.trim().slice(0, 30));
    const ratio = 1.05 / (lum(cs.color) + .05);  // tout le texte est posé sur du papier blanc
    pire = Math.min(pire, ratio);
    if (ratio < 4.5) fautes.push('contraste ' + ratio.toFixed(2) + ' : ' + el.textContent.trim().slice(0, 30));
  }
  const q = r('.scan svg'), libre = 4 * q.width / QRMOD, zone = {left: q.left - libre, right: q.right + libre, top: q.top - libre, bottom: q.bottom + libre};
  for (const el of document.querySelectorAll('.scan p, .liste, .contact')) if (touche(zone, el.classList.contains('liste') ? el.getBoundingClientRect() : texte(el))) fautes.push('QR trop serré (4 modules blancs exigés) : ' + el.textContent.trim().slice(0, 30));
  const img = [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src'));
  if (img.length) fautes.push('image absente : ' + img);
  return {fautes, fonts: [...new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')))], mini: mini.toFixed(1), pire: pire.toFixed(1)};
}"""


def jpeg(im):
    b = io.BytesIO()
    im.save(b, "JPEG", quality=93, subsampling=0, dpi=(PPP, PPP))
    return b.getvalue()


def lire_qr(im):
    return cv2.QRCodeDetector().detectAndDecode(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR))[0]


def ecrire_pdf(chemin, largeur, hauteur, images, fini=None):
    """Un PDF d'une page (mm) ; `images` = [(jpeg, x, y, l, h)] en mm ; `fini` = format après coupe."""
    d = pymupdf.open()
    p = d.new_page(width=largeur * MM, height=hauteur * MM)
    for donnees, x, y, la, ha in images:
        p.insert_image(pymupdf.Rect(x * MM, y * MM, (x + la) * MM, (y + ha) * MM), stream=donnees)
    if fini:
        x, y, la, ha = fini
        p.set_bleedbox(p.rect)
        p.set_trimbox(pymupdf.Rect(x * MM, y * MM, (x + la) * MM, (y + ha) * MM))
    d.set_metadata({"title": "DIG16, flyer A5", "author": "DIG16"})
    d.save(chemin, garbage=4, deflate=True)
    d.close()


def main():
    ident = identite.charger()  # version remplie : fichiers dans DIG16_SORTIE, jamais dans supports/
    html_path = os.path.join(SUP, "flyer-dig-a5-prive.html" if ident else "flyer-dig-a5.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(identite.remplir(HTML.replace("{QR}", qr_svg()), ident))
    ou = identite.sortie(SUP)
    try:
        with sync_playwright() as p:
            nav = p.chromium.launch(executable_path=CHROME)
            pg = nav.new_page(viewport={"width": 600, "height": 830}, device_scale_factor=PPP / 96)
            pg.goto("file://" + html_path)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(500)
            res = pg.evaluate(CONTROLE.replace("QRMOD", str(segno.make(LIEN, error="q").symbol_size(border=0)[0])))
            brut = pg.locator(".feuille").screenshot()
            nav.close()
    finally:
        if ident:
            os.remove(html_path)
    px = PPP / 25.4
    plein = Image.open(io.BytesIO(brut)).convert("RGB").resize((round(154 * px), round(216 * px)), Image.LANCZOS)
    b = round(BORD * px)
    a5 = plein.crop((b, b, b + round(148 * px), b + round(210 * px)))
    a5.resize((1748, 2480), Image.LANCZOS).save(os.path.join(ou, "Dig-Flyer-A5.png"), dpi=(300, 300), optimize=True)
    ja, jp = jpeg(a5), jpeg(plein)
    pdf = {n: os.path.join(ou, n) for n in ("Dig-Flyer-A5.pdf", "Dig-Flyer-A5-imprimeur.pdf", "Dig-Flyer-A5-maison.pdf")}
    ecrire_pdf(pdf["Dig-Flyer-A5.pdf"], 148, 210, [(ja, 0, 0, 148, 210)])
    ecrire_pdf(pdf["Dig-Flyer-A5-imprimeur.pdf"], 154, 216, [(jp, 0, 0, 154, 216)], (BORD, BORD, 148, 210))
    # 297 mm = 2 x 148,5 : chaque flyer est centré dans sa moitié, la coupe tombe au milieu de la feuille
    ecrire_pdf(pdf["Dig-Flyer-A5-maison.pdf"], 297, 210, [(ja, .25, 0, 148, 210), (ja, 148.75, 0, 148, 210)])

    fautes = list(res["fautes"])
    manque = {"Instrument Serif", "Geist"} - set(res["fonts"])
    if manque:
        fautes.append(f"polices non chargées : {manque}")
    for nom, chemin in pdf.items():  # le QR est relu dans chaque PDF, net puis très réduit
        for ppp in (300, 110):
            pm = pymupdf.open(chemin)[0].get_pixmap(dpi=ppp, alpha=False)
            im = Image.frombytes("RGB", (pm.width, pm.height), pm.samples)
            moitie = im.crop((0, 0, im.width // 2, im.height)) if "maison" in nom else im
            if lire_qr(moitie) != LIEN:
                fautes.append(f"QR illisible à {ppp} ppp dans {nom}")
        print(nom, round(os.path.getsize(chemin) / 1e6, 2), "Mo")
    print("plus petit texte hors mentions :", res["mini"], "pt ; pire contraste :", res["pire"], ": 1")
    for f in fautes:
        print("ALERTE", f)
    print("ALERTE flyer" if fautes else "Flyer prêt", "dans", ou)
    return 1 if fautes else 0


if __name__ == "__main__":
    sys.exit(main())
