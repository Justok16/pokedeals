"""Socle commun des maquettes : page, photos, polices, textes légaux. Repris des 5 maquettes validées le 28/12/2026 (« oui maquettes lot 23 »)."""
import html
import math
import os
import re
import shutil

from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.normpath(os.path.join(ICI, "..", "..", "site-dig", "img", "d"))
CSS = open(os.path.join(ICI, "socle.css"), encoding="utf-8").read()
JS = open(os.path.join(ICI, "socle.js"), encoding="utf-8").read()
# Indication « Continuez à faire défiler » : la même que sur dig16.fr (un seul fichier à tenir à jour).
JS += open(os.path.join(ICI, "..", "..", "site-dig", "moteur", "suite.js"), encoding="utf-8").read()
E = html.escape


def police(d, famille, fichier, poids):
    shutil.copy(os.path.join(ICI, "polices", fichier + ".woff2"), d)
    return f"@font-face{{font-family:'{famille}';src:url({fichier}.woff2) format('woff2');font-weight:{poids};font-display:swap}}"


def photo(d, source, nom, F=None):
    """Copie une photo en deux tailles. F['photos'][nom] = chemin d'une vraie photo du client, prioritaire."""
    vraie = (F or {}).get("photos", {}).get(nom)
    a = Image.open(vraie or os.path.join(PHOTOS, source + ".jpg")).convert("RGB")
    for t in (1600, 800):
        c = a.copy()
        c.thumbnail((t, t * 2))
        c.save(f"{d}/{nom}-{t}.webp", quality=78, method=6)


def im(d, nom, alt, sizes="100vw", tot=False):
    w, h = Image.open(f"{d}/{nom}-1600.webp").size
    w8 = Image.open(f"{d}/{nom}-800.webp").size[0]
    c = ' fetchpriority="high"' if tot else ' loading="lazy"'
    return f'<img src="{nom}-1600.webp" srcset="{nom}-800.webp {w8}w, {nom}-1600.webp {w}w" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}"{c}>'


def trait(p, couleur, largeur, a, extra=""):
    n = sum(math.hypot(p[i + 1][0] - p[i][0], p[i + 1][1] - p[i][1]) for i in range(len(p) - 1))
    pts = " ".join(f"{x:g},{y:g}" for x, y in p)
    return f'<polyline points="{pts}" fill="none" stroke="{couleur}" stroke-width="{largeur}" stroke-linejoin="round" stroke-linecap="round" class="tr" style="--n:{n:.0f}" data-a="{a:.3f}"{extra}/>'


def pose(x, a, classe="mo"):
    return f'<g class="{classe}" data-a="{a:.3f}">{x}</g>'


def scene(ident, titre, etapes, dessin, hauteur=440):
    e = "".join(f'<div class="etape"><h2>{t}</h2><p>{p}</p></div>' for t, p in etapes)
    return f'<section class="scene" data-suite style="height:{hauteur}vh" id="{ident}" aria-label="{E(titre)}"><div class="colle"><div class="large" style="position:relative;height:100%"><div class="etapes">{e}</div></div>{dessin}</div></section>'


def services(F):
    """[(titre, phrase, à confirmer ?)]. Une prestation non prouvée porte la mention « à confirmer ensemble »."""
    return [(E(s["titre"]), E(s.get("texte", "")), bool(s.get("a_confirmer"))) for s in F["services"]]


def confirmer(oui):
    return '<span class="conf">À confirmer ensemble</span>' if oui else ""


def villes(F):
    return [f'<span class="nb">{E(v)}</span>' if len(v) <= 16 else E(v) for v in ([F["ville"]] + [z for z in F.get("zone", []) if z != F["ville"]])]


LEG = '<p class="leg">Photo d’illustration, à remplacer par vos chantiers.</p>'
LEG_HAUT = '<p class="leg">La photo du haut de page est une illustration, à remplacer par vos chantiers.</p>'


def legende(F, *noms, haut=False):
    return "" if all(n in F.get("photos", {}) for n in noms) else LEG_HAUT if haut else LEG


def page(d, F, css, nav, corps, c_titre, c_txt, js=""):
    tl = re.sub(r"\D", "", F["tel"])
    nom, tel, mail = E(F["nom"]), E(F["tel"]), E(F["mail"])
    sous = E(F.get("sous") or (f"{F['ville']}, {F['dept']}" if len(F["ville"] + F["dept"]) <= 32 else F["ville"]))
    coord = [x for x in (F.get("adresse"), f'<a href="mailto:{mail}">{mail}</a>', F.get("horaires")) if x]
    liens = "".join(f'<a href="#{i}">{x}</a>' for i, x in nav + [("contact", "Contact")])
    h = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><title>{nom}, {E(F["ville"])} ({E(F["dept"])})</title><meta name="description" content="{E(F["description"])}"><link rel="icon" href="data:,"><link rel="stylesheet" href="style.css"><script src="site.js" defer></script><noscript><style>.scene{{height:auto!important}}.colle{{position:relative;height:auto;min-height:100vh}}.etapes,.etape{{position:static;opacity:1;visibility:visible}}.tr,.mo,.fo,.lame,.mur path{{opacity:1;stroke-dashoffset:0;transform:none}}.deg,.abri,.roul,.suite{{display:none}}.colle{{padding-top:80px}}.etape{{padding-bottom:18px}}.mur,.coupe,.nuit,.piece,.toit{{position:relative!important;inset:auto!important;transform:none!important;width:100%!important;height:auto!important;margin-top:20px}}</style></noscript></head><body>
<a class="saut" href="#contenu">Aller au contenu</a>
<div class="mention">Maquette proposée par DIG16. Ce n’est pas le site officiel de l’entreprise.</div>
<header class="tete"><div class="large"><a class="nom{' long' if len(F['nom']) > 26 else ''}" href="#contenu">{nom}<small>{sous}</small></a><nav id="menu" aria-label="Menu principal">{liens}</nav><a class="bt" href="tel:{tl}">{tel}</a><button class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i></i><i></i></button></div></header>
<main id="contenu">{corps}
<section class="contact" id="contact"><div class="large"><div class="g"><div><h2 data-r>{c_titre}</h2><p class="chapo" data-r>{c_txt}</p><a class="tel" href="tel:{tl}" data-r>{tel}</a><a class="bt" href="mailto:{mail}" data-r>Écrire un e&#8209;mail</a></div><ul class="coord" data-r>{''.join(f'<li>{c}</li>' for c in coord)}</ul></div></div></section></main>
<footer class="pied"><div class="large"><strong>{nom}</strong><details><summary>À propos de cette maquette</summary><p>Page d’essai préparée par DIG16 (dig16.fr, contact@dig16.fr) à partir {E(F["source"])}. Elle n’est ni référencée dans Google ni mise en vente, et sera supprimée sur simple demande.</p><p>Les photos signalées sont des images d’illustration libres de droits : elles seraient remplacées par celles de vos chantiers, et le nom ci-dessus par votre logo. Les prestations marquées « à confirmer ensemble », les mentions légales, l’assurance décennale et la page de confidentialité seraient complétées avec vous avant toute mise en ligne.</p></details></div></footer>
<div class="barre"><a href="tel:{tl}">Appeler</a><a href="mailto:{mail}">Écrire</a></div></body></html>'''
    h = re.sub(r">[^<]+<", lambda m: re.sub(r" (?=[:;?!»])|(?<=«) ", "\u00a0", m[0]), h)      # pas de deux-points ni de point d'interrogation seul en début de ligne
    for f, t in (("index.html", h), ("style.css", css), ("site.js", js + JS)):
        open(f"{d}/{f}", "w", encoding="utf-8").write(t)
