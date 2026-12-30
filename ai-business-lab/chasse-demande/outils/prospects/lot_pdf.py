#!/usr/bin/env python3
"""Le lot de mails à valider, en PDF à la charte DIG16 (29/12/2026) : court à lire sur un téléphone.

Usage : python3 outils/prospects/lot_pdf.py <dossier envoiN> --lot N --depart "jeudi 4 février 2027 à 9 h 12" --sortie <fichier.pdf>
        (une liste privée facultative : --noms <json [[lettre, entreprise, ville], …]>)
Page 1 : le lot en un tableau. Page 2 : un mail entier, tel qu'il partira. Puis, pour chaque mail, seulement ce qui change
(destinataire, objet, premier paragraphe, phrase sur l'origine de l'adresse).
Garde-fous : refuse de fabriquer le PDF si le texte commun n'est pas identique dans tous les mails, si deux mails ont la
même adresse, ou si un mail n'a pas la phrase STOP. Données de prospects : PDF et JSON restent hors du dépôt.
"""

import argparse
import glob
import html
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "marque"))
from charte_documents import FEUILLE, attendre_polices, autonome, bandeau  # noqa: E402

DEPOT = os.path.normpath(os.path.join(ICI, "..", "..", "..", ".."))
ORIGINE = re.compile(r"Votre adresse a été trouvée .+?\.(?= Elle sert)")
STYLE = """<style>
.mail{white-space:pre-wrap;overflow-wrap:anywhere;font-size:10.6pt;line-height:1.52}
.entetemail{border-top:.35mm solid var(--texte);border-bottom:.2mm solid var(--trait);padding:2.6mm 0;margin:0 0 4mm;font-size:9.6pt}
.un{display:grid;grid-template-columns:13mm 1fr;border-top:.2mm solid var(--trait);padding:3.1mm 0 2.7mm;break-inside:avoid}
.un .num{font:400 24pt/.86 "Instrument Serif",Georgia,serif;color:var(--bronze)}
.un h3{margin:0 0 .6mm;font-size:14pt}.un p{font-size:10.4pt;line-height:1.45;margin:1mm 0 0;overflow-wrap:anywhere}
.joints{display:flex;gap:8mm;align-items:flex-end;border-top:.2mm solid var(--trait);padding-top:3mm;margin-top:3.5mm;break-inside:avoid}.joints figure{margin:0;font-size:8.6pt;color:var(--texte2)}.joints img{display:block;width:auto;height:auto;max-height:36mm;max-width:80mm;margin-bottom:1mm}
.un .petit{margin-top:.8mm}.lot td{font-size:9.6pt}.lot td:first-child{color:var(--bronze);width:7mm}
</style>"""


def lire_lot(dossier):
    mails = []
    for f in sorted(glob.glob(os.path.join(dossier, "*.json"))):
        d = json.load(open(f, encoding="utf-8"))
        texte = d["texte"]
        parties = texte.split("\n\n")
        origine = ORIGINE.search(texte)
        if not origine or "répondez STOP" not in texte:
            raise SystemExit(f"ALERTE {os.path.basename(f)} : phrase sur l'origine de l'adresse ou STOP absente")
        commun = "\n\n".join([parties[0]] + parties[2:]).replace(origine.group(0), "<origine>")
        mails.append({"lettre": os.path.splitext(os.path.basename(f))[0], "a": d["a"], "sujet": d["sujet"], "texte": texte,
                      "constat": parties[1], "pieces": d.get("pieces", []), "origine": origine.group(0), "commun": commun})
    if not mails:
        raise SystemExit("ALERTE aucun mail dans ce dossier")
    if len({tuple(p["nom"] for p in m["pieces"]) for m in mails}) != 1:
        raise SystemExit("ALERTE les pièces jointes n'ont pas les mêmes noms dans tous les mails")
    if len({m["commun"] for m in mails}) != 1:
        raise SystemExit("ALERTE le texte commun n'est pas le même dans tous les mails : à relire un par un")
    adresses = [x.lower() for m in mails for x in m["a"]]
    if len(set(adresses)) != len(adresses):
        raise SystemExit("ALERTE deux mails ont la même adresse")
    return mails


def page(mails, lot, depart, noms):
    e = html.escape
    tete = bandeau(f"Pour information, {len(mails)} mails", f"Lot {lot}",
                   f"Départ prévu : {e(depart)}. Les contrôles sont refaits le matin même, puis les mails partent seuls (votre accord du 29/12/2026). Pour tout arrêter : « stop prospection ».", basse=True)
    lignes = "".join(f"<tr><td>{i}</td><td><b>{e(noms.get(m['lettre'], (m['a'][0], ''))[0])}</b><br><span class=petit>"
                     f"{e(noms.get(m['lettre'], ('', ''))[1])}</span></td><td>{e(m['sujet'].split(' : ', 1)[-1])}</td></tr>"
                     for i, m in enumerate(mails, 1))
    un = mails[0]
    # 29/12/2026 : ce que le destinataire verra joint au mail (signature, article du journal…)
    joints = "".join(f"<figure><img src=\"data:{p.get('type', 'image/png')};base64,{p['base64']}\" alt=\"\">{e(p['nom'])}</figure>"
                     for p in un["pieces"] if p.get("type", "image/png").startswith("image/"))
    fiches = "".join(
        f"<div class=un><span class=num>{i}</span><div><h3>{e(noms.get(m['lettre'], (m['a'][0], ''))[0])}</h3>"
        f"<div class=petit>À : {e(', '.join(m['a']))}</div><p><b>{e(m['sujet'])}</b></p><p>{e(m['constat'])}</p>"
        f"<div class=petit>{e(m['origine'])}</div></div></div>" for i, m in enumerate(mails, 1))
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Lot {lot}</title>{FEUILLE}{STYLE}</head><body>{tete}'
            f"<table class=lot><tr><th></th><th>Entreprise</th><th>Ce que dit l’objet</th></tr>{lignes}</table>"
            f"<h2 class=page>Un mail entier, tel qu’il partira</h2><p class=petit>Le mail n° 1. Dans les autres, seuls changent l’objet, le premier "
            f"paragraphe et la phrase qui dit où l’adresse a été trouvée (contrôlé automatiquement).</p>"
            f"<div class=entetemail><b>À :</b> {e(', '.join(un['a']))}<br><b>Objet :</b> {e(un['sujet'])}</div><div class=mail>{e(un['texte'])}</div>"
            f"<div class=joints>{joints}</div>"
            f"<h2 class=page>Ce qui change dans chaque mail</h2>{fiches}</body></html>")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("dossier")
    a.add_argument("--lot", required=True)
    a.add_argument("--depart", required=True)
    a.add_argument("--noms")
    a.add_argument("--sortie", required=True)
    o = a.parse_args()
    sortie = os.path.abspath(o.sortie)
    if sortie.startswith(DEPOT + os.sep):
        raise SystemExit("ALERTE sortie dans le dépôt public : données de prospects, choisir un dossier privé")
    mails = lire_lot(o.dossier)
    noms = {n[0]: (n[1], n[2]) for n in json.load(open(o.noms, encoding="utf-8"))} if o.noms else {}
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = nav.new_page()
        pg.set_content(autonome(page(mails, o.lot, o.depart, noms)))
        pg.emulate_media(media="print")
        attendre_polices(pg)
        pg.pdf(path=sortie, format="A4", print_background=True, prefer_css_page_size=True)
        nav.close()
    print(f"OK {len(mails)} mails, texte commun identique, adresses toutes différentes : {sortie}")


if __name__ == "__main__":
    main()
