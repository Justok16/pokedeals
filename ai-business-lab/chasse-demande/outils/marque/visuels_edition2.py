#!/usr/bin/env python3
"""Visuels de publication DIG16, édition 2 (29/12/2026) : même charte que les documents, 1080 × 1350 px.

Un visuel = une idée, lisible en deux secondes sur un téléphone. Trois formes : « cent » (100 points, dont une part
évidée : un vrai pourcentage dessiné), « liste » (2 à 4 gestes), « fin » (où lire la suite). Les chiffres viennent
de la page citée dans « source » et sont relus avant de dessiner : le script s'arrête s'ils n'y figurent plus.

Usage : python3 outils/marque/visuels_edition2.py supports/visuels-reseaux/2027-01/etude-rge.json
"""
import html
import json
import os
import re
import sys

from charte_documents import SUPPORTS, feuille_en_ligne
from playwright.sync_api import sync_playwright

RACINE = os.path.normpath(os.path.join(SUPPORTS, ".."))
STYLE = """
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;overflow:hidden;font:400 38px/1.36 Geist,Arial,sans-serif;font-feature-settings:"ss01"}
.v{position:relative;width:1080px;height:1350px;padding:78px 80px 74px;display:flex;flex-direction:column}
.nuit{background:var(--nuit);color:var(--ivoire)}.jour{background:#fbf8f2;color:var(--texte)}
.fin{background:var(--nuit) url(__E__) no-repeat right -300px top -290px/1060px auto}
.m{font:400 62px/1 "Instrument Serif",serif}.m i{color:var(--or)}
h1{font:400 118px/.96 "Instrument Serif",serif;letter-spacing:-.015em;text-wrap:balance}
.nuit p{color:#cfc6b8}.jour p{color:var(--gris)}.bas{margin-top:auto;font-size:29px;line-height:1.4}
.cent{display:grid;grid-template-columns:repeat(20,1fr);gap:26px 14px;margin:72px 0 60px}
.cent i{aspect-ratio:1;border-radius:50%;border:3px solid var(--or)}.cent i.plein{background:var(--or)}
.cle{display:flex;gap:44px;font-size:32px;color:var(--ivoire)}.cle span{display:flex;align-items:center;gap:14px}.cle i{width:26px;height:26px;border-radius:50%;border:3px solid var(--or)}.cle i.plein{background:var(--or)}
ol{list-style:none;padding:0;margin:52px 0 0}li{display:grid;grid-template-columns:104px 1fr;padding:42px 0 44px;border-top:2px solid var(--trait)}
li b{display:block;font:400 64px/1.04 "Instrument Serif",serif;color:var(--texte)}li span{display:block;margin-top:10px;color:var(--gris);font-size:35px;line-height:1.36}
li .n{font:400 82px/.8 "Instrument Serif",serif;color:var(--bronze);margin:0;padding-top:6px}
.adresse{font-size:44px;line-height:1.3;color:var(--ivoire);font-weight:500;margin-top:30px}
"""


def e(t):
    return re.sub(r" ([:;?!»%€])", "\u00a0\\1", html.escape(t.replace("'", "’"))).replace("« ", "«\u00a0")


def dessine(v):
    marque = '<div class="m">DIG<i>16</i></div>'
    bas = f'<p class="bas">{e(v["bas"])}</p>' if v.get("bas") else ""
    if v["forme"] == "cent":
        points = "".join(f'<i{"" if i < v["part"] else " class=plein"}></i>' for i in range(100))
        cle = f'<div class="cle"><span><i></i>{e(v["vide"])}</span><span><i class="plein"></i>{e(v["plein"])}</span></div>'
        return f'<div class="v nuit">{marque}<h1 style="margin-top:96px">{e(v["titre"])}</h1><div class="cent">{points}</div>{cle}{bas}</div>'
    if v["forme"] == "liste":
        li = "".join(f'<li><div class="n">{i}</div><div><b>{e(a)}</b><span>{e(b)}</span></div></li>' for i, (a, b) in enumerate(v["points"], 1))
        return f'<div class="v jour">{marque}<h1 style="margin-top:84px;font-size:112px">{e(v["titre"])}</h1><ol>{li}</ol>{bas}</div>'
    return (f'<div class="v nuit fin">{marque}<h1 style="margin-top:auto">{e(v["titre"])}</h1><p style="margin-top:34px">{e(v["texte"])}</p>'
            f'<div class="adresse">{e(v["adresse"])}</div>{bas.replace("bas", "bas suite")}</div>'.replace('class="bas suite"', 'style="margin-top:56px;font-size:29px"'))


def main():
    chemin = os.path.abspath(sys.argv[1])
    with open(chemin, encoding="utf-8") as f:
        d = json.load(f)
    with open(os.path.join(RACINE, d["source"]), encoding="utf-8") as f:
        page = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", f.read())).split())
    absents = [c for c in d["chiffres_lus"] if c not in page]
    if absents:
        sys.exit(f"ALERTE : chiffres absents de la page source : {absents}")
    css = feuille_en_ligne()
    base = "".join(re.findall(r"@font-face\{[^}]+\}", css)) + re.search(r":root\{[^}]+\}", css).group(0)
    style = base + STYLE.replace("__E__", re.search(r"url\((data:image/svg[^)]+)\)", css).group(1))
    alertes = 0
    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = nav.new_page(viewport={"width": 1080, "height": 1350})
        for i, v in enumerate(d["visuels"], 1):
            pg.set_content(f"<!doctype html><meta charset=utf-8><style>{style}</style>{dessine(v)}")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            trop = pg.evaluate("""() => {const v=document.querySelector('.v');const k=[...v.children];
              return v.scrollHeight>1350||v.scrollWidth>1080||k.some((x,i)=>i&&x.getBoundingClientRect().top<k[i-1].getBoundingClientRect().bottom-2)}""")
            nom = f"{os.path.splitext(chemin)[0]}-{i}.png"
            pg.screenshot(path=nom)
            alertes += bool(trop)
            print(("ALERTE débordement : " if trop else "écrit : ") + os.path.basename(nom))
        nav.close()
    return 1 if alertes else 0


if __name__ == "__main__":
    sys.exit(main())
