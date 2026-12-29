#!/usr/bin/env python3
"""Signature des emails DIG16 (08/10/2026), à la charte (60-charte-dig16.md) et aux règles du démarchage B2B :
expéditeur identifiable (nom, EI, SIREN et « RCS Angoulême » — code de commerce R123-237, « toutes correspondances », vérifié le 05/12/2026 —, téléphone, adresse du site), désinscription simple (35-demarchage-cadre-legal.md).

Usage : python3 outils/marque/signature_email.py
  écrit supports/signature-email.html (champs entre crochets, version publique) et son aperçu PNG.
  python3 outils/marque/signature_email.py --image <prive/identite.json> <prive/Signature.png>
  écrit l'image jointe aux mails (29/12 : charte édition 2, deux fois plus fine, « RCS Angoulême » ajouté), hors du dépôt.
La version remplie n'est jamais écrite dans le dépôt : Claude la remplit à l'immatriculation et la remet à
l'utilisateur (document privé du Drive « Dig »). Signature riche : Gmail sur ordinateur (Paramètres > Signature,
coller le rendu de la page) ; signature texte : application Gmail du téléphone (TEXTE ci-dessous).
Compatibilité des messageries : tableau et styles en ligne, polices de secours (Georgia, Arial), logo hébergé
sur dig16.fr (vérifié en ligne le 08/10), aucune image indispensable à la lecture.
"""

import json
import os
import re
import sys

from charte_documents import feuille_en_ligne
from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
SUP = os.path.join(RACINE, "supports")
CHROME = "/opt/pw-browsers/chromium"
LOGO = "https://dig16.fr/img/marque/signature-email@2x.png"

SIGNATURE = f"""<table cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;font-family:Arial,Helvetica,sans-serif;color:#1a1814">
<tr><td style="padding:0 18px 0 0;border-right:2px solid #c8a46e;vertical-align:top">
<a href="https://dig16.fr/" style="text-decoration:none"><img src="{LOGO}" width="110" alt="DIG16" style="display:block;border:0;width:110px;height:auto"></a></td>
<td style="padding:0 0 0 18px;vertical-align:top">
<div style="font-family:Georgia,'Times New Roman',serif;font-size:19px;line-height:1.2;color:#1a1814">[Prénom Nom]</div>
<div style="font-size:13px;line-height:1.5;color:#7a5a2c;margin-top:2px">DIG16, sites internet pour artisans et commerçants de Charente</div>
<div style="font-size:13px;line-height:1.6;margin-top:8px"><a href="tel:[TELEPHONE]" style="color:#1a1814;text-decoration:none">[Téléphone]</a>
&nbsp;|&nbsp; <a href="https://dig16.fr/" style="color:#1a1814;text-decoration:none;font-weight:bold">dig16.fr</a></div>
<div style="font-size:12px;line-height:1.5;color:#655e54;margin-top:8px">Guide gratuit avant de choisir un site : <a href="https://dig16.fr/guide" style="color:#8a6a3c">dig16.fr/guide</a></div>
<div style="font-size:11px;line-height:1.5;color:#8a8278;margin-top:8px">[Prénom Nom] EI, SIREN [numéro à l’immatriculation] — RCS Angoulême, [adresse]<br>
Vous ne souhaitez plus recevoir de message de ma part&nbsp;? Répondez simplement « STOP ».</div></td></tr></table>"""

TEXTE = """--
[Prénom Nom]
DIG16, sites internet pour artisans et commerçants de Charente
[Téléphone] | dig16.fr
[Prénom Nom] EI, SIREN [numéro à l’immatriculation] — RCS Angoulême, [adresse]
Répondez « STOP » pour ne plus recevoir de message."""

PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Signature email DIG16</title></head>
<body style="margin:0;padding:32px;background:#fff;font-family:Arial,sans-serif">
<p style="font:13px Arial;color:#655e54;margin:0 0 20px">Gmail sur ordinateur : sélectionner la signature ci-dessous, copier,
puis Paramètres &gt; Voir tous les paramètres &gt; Signature &gt; coller. Application du téléphone : texte en bas.</p>
<div id="sig">""" + SIGNATURE + """</div>
<pre style="margin-top:32px;font:13px/1.5 Arial;color:#1a1814;background:#f3eee5;padding:16px;border-radius:8px">""" + TEXTE + """</pre>
</body></html>"""


CARTE = """<!doctype html><meta charset="utf-8"><style>%(polices)s
*{box-sizing:border-box}body{margin:0;background:#fff}
#carte{width:640px;height:216px;display:grid;grid-template-columns:172px 1fr;background:#fbf8f2;color:#1a1814;font:400 14px/1.5 Geist,Arial,sans-serif}
.g{background:#0f0e0c url(%(empreinte)s) no-repeat -52px 34px/250px auto;padding:20px 22px}
.m{font:400 36px/1 "Instrument Serif",Georgia,serif;color:#efe9df}.m i{color:#c8a46e}
.d{padding:20px 26px 16px 28px;display:flex;flex-direction:column}
.n{font:400 32px/1 "Instrument Serif",Georgia,serif;letter-spacing:-.01em}
.q{color:#7a5a2c;margin-top:5px}.c{display:flex;gap:26px;font-weight:500;font-size:16px;margin-top:13px}
.l{color:#5c554b;font-size:11.6px;line-height:1.5;margin-top:auto}.l b{font-weight:500;color:#1a1814}
</style><div id="carte"><div class="g"><div class="m">DIG<i>16</i></div></div><div class="d"><div class="n">%(nom)s</div>
<div class="q">Sites internet pour artisans et commerçants de Charente</div><div class="c"><span>%(telephone)s</span><span>dig16.fr</span></div>
<div class="l">Guide gratuit avant de choisir un site : <b>dig16.fr/guide</b><br>%(nom)s EI, SIREN %(siren)s, RCS Angoulême, 16700 Ruffec<br>
Vous ne souhaitez plus recevoir de message de ma part ?<br>Répondez simplement « STOP ».</div></div></div>"""


def image(identite, sortie):
    """Image jointe aux mails : mêmes informations que la signature texte, rien de plus."""
    sortie = os.path.abspath(sortie)
    if sortie.startswith(os.path.normpath(os.path.join(RACINE, "..", ".."))):
        sys.exit("Refusé : l'image porte un nom et un téléphone, elle reste hors du dépôt public.")
    with open(identite, encoding="utf-8") as f:
        moi = json.load(f)
    css = feuille_en_ligne()
    champs = {k: str(moi[k]).replace(" ", "\u00a0") for k in ("nom", "telephone", "siren")}
    champs["polices"] = "".join(re.findall(r"@font-face\{[^}]+\}", css))
    champs["empreinte"] = re.search(r"url\((data:image/svg[^)]+)\)", css).group(1)
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CHROME)
        pg = nav.new_page(viewport={"width": 640, "height": 300}, device_scale_factor=2)
        pg.set_content(CARTE % champs)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        pg.locator("#carte").screenshot(path=sortie)
        nav.close()
    from PIL import Image
    im = Image.open(sortie).convert("RGB").quantize(96, dither=Image.Dither.NONE)
    im.save(sortie, optimize=True)
    print(f"écrit : {sortie}, {im.size[0]} × {im.size[1]} px, {os.path.getsize(sortie) // 1024} Ko")


def main():
    if "--image" in sys.argv:
        image(*sys.argv[sys.argv.index("--image") + 1:][:2])
        return 0
    html = os.path.join(SUP, "signature-email.html")
    with open(html, "w", encoding="utf-8") as f:
        f.write(PAGE)
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path=CHROME)
        pg = nav.new_page(viewport={"width": 760, "height": 400}, device_scale_factor=2)
        pg.goto("file://" + html, wait_until="networkidle")
        ok = pg.evaluate("[...document.images].every(i=>i.complete&&i.naturalWidth>0)")
        pg.locator("#sig").screenshot(path=os.path.join(SUP, "signature-email.png"))
        nav.close()
    print("signature-email.html et .png", "" if ok else "| ALERTE logo non chargé depuis dig16.fr")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
