"""Fabrique https://dig16.fr/metiers/ : la maison construite au pouce, et les sept exemples publics (30/12/2026).

Pourquoi : les mails promettent « vous faites défiler avec le pouce : la page s'anime » ; cette page le montre, métier par métier.
Usage : python3 page_metiers.py            -> site-dig/metiers/index.html + site-dig/metiers/<metier>/ (7 exemples)
        python3 page_metiers.py controler  -> contrôle complet des sept exemples (après une fabrication)
        python3 page_metiers.py page       -> la page seule (dessin, textes)
Les sept exemples viennent de outils/maquettes/exemples/*.json (entreprises inventées) ; en-tête et pied de page : ceux de /le-projet/.
Images d'aperçu : node outils/captures_metiers.js (à relancer si un exemple change).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ICI, "..", "site-dig")
from PIL import Image  # noqa: E402
sys.path[:0] = [ICI, os.path.join(ICI, "maquettes")]
import maison_metiers  # noqa: E402

# identifiant, exemple de l'atelier, titre dans la scène, phrase, libellé court, geste montré par l'exemple, vue de la caméra (centre x, y, grossissement)
METIERS = [
    ("macon", "maconnerie", "Le maçon", "Il monte les murs, rang après rang. Tout le reste s’appuie dessus.", "Maçon", "Le mur monte, pierre après pierre.", (220, 262, 1.1)),
    ("couvreur", "toiture", "Le couvreur", "Le bois, la tuile, le zinc&nbsp;: la maison est à l’abri.", "Couvreur", "La charpente se lève, les tuiles se posent.", (220, 176, 1.12)),
    ("menuisier", "menuiserie", "Le menuisier", "Une porte, des fenêtres, un escalier&nbsp;: chacun à sa mesure.", "Menuisier", "Les lames s’emboîtent une à une.", (196, 286, 1.2)),
    ("electricien", "electricite", "L’électricien", "Le courant part du tableau. La lumière arrive, pièce par pièce.", "Électricien", "La nuit tombe, les fenêtres s’allument.", (232, 282, 1.3)),
    ("plombier", "chauffage", "Le plombier", "De la pompe à chaleur aux radiateurs, l’eau circule&nbsp;: la maison se réchauffe.", "Plombier, chauffagiste", "De 12 à 19 degrés, radiateur par radiateur.", (278, 296, 1.32)),
    ("plaquiste", "platrerie", "Le plaquiste", "L’isolant, la plaque, l’enduit&nbsp;: les murs deviennent lisses.", "Plaquiste", "L’ossature, l’isolant, la plaque, l’enduit.", (220, 262, 1.16)),
    ("peintre", "peinture", "Le peintre", "Et soudain, chaque pièce a son caractère.", "Peintre", "Le rouleau passe, la pièce change.", (220, 278, 1.24)),
]
CAMERA = [(220, 230, 1)] + [m[6] for m in METIERS] + [(220, 230, 1)]


def morceau(t, debut, fin, inclus=False):
    i = t.index(debut)
    j = t.index(fin, i)
    return t[i:j + (len(fin) if inclus else 0)]


def public(d, titre):
    """L'exemple de l'atelier devient une page publique : bandeau « démonstration fictive », retour, aucun envoi vers une vraie adresse."""
    h = open(f"{d}/index.html", encoding="utf-8").read()
    h, n1 = re.subn(r'<div class="mention">.*?</div>', '<div class="mention" role="note"><strong>Démonstration fictive</strong><span>exemple réalisé par DIG16</span><a href="/metiers/#exemples">Tous les métiers</a></div>', h, count=1)
    h, n2 = re.subn(r"<details>.*?</details>", '<p>Entreprise inventée par DIG16 pour montrer ce qu’un site peut faire. Photos d’illustration libres de droits. Sur votre site&nbsp;: votre nom, vos mots, vos chantiers, vos mentions légales.</p><p><a class="bt" href="/#contact">Recevoir ma démo gratuite</a></p>', h, count=1, flags=re.S)
    h, n3 = re.subn(r"<title>.*?</title>", f"<title>{titre} : démonstration fictive | DIG16</title>", h, count=1)
    h = h.replace('<meta name="robots" content="noindex,nofollow">', '<meta name="robots" content="noindex">').replace('<meta name="referrer" content="no-referrer">', "")
    h, n4 = re.subn(r'href="(tel|mailto):[^"]*"', r'href="#contact" data-essai="\1"', h)
    h = h.replace("illustration, à remplacer par vos chantiers.", "illustration.")
    h = re.sub(r"<(span|small|em)[^>]*>\s*à confirmer ensemble\s*</\1>", "", h, flags=re.I)
    h = h.replace("</body>", '<p class="dit" role="status" hidden></p><script src="/mesure.js" defer></script></body>')
    if min(n1, n2, n3, n4) < 1 or "aquette" in h or "onfirmer" in h:
        sys.exit(f"{d} : un texte de maquette privée est resté ({n1},{n2},{n3},{n4})")
    open(f"{d}/index.html", "w", encoding="utf-8").write(h)
    with open(f"{d}/style.css", "a", encoding="utf-8") as f:
        f.write(".mention{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:0 .7em;padding-block:2px}.mention a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;text-underline-offset:3px}"
                "@media(max-width:560px){.mention{justify-content:space-between}.mention span{display:none}}"
                ".pied .bt{background:#fff;color:#101214;margin-top:10px}"
                ".dit{position:fixed;left:50%;bottom:calc(92px + env(safe-area-inset-bottom));z-index:60;width:min(420px,100% - 32px);transform:translateX(-50%);background:#fff;color:#101214;padding:14px 18px;border-radius:12px;box-shadow:0 14px 40px rgba(0,0,0,.4);font-weight:500;line-height:1.45}")
    with open(f"{d}/site.js", "a", encoding="utf-8") as f:
        f.write("\n/* exemple public : aucun appel ni message ne part, on explique ce que ferait le bouton */\n"
                "document.addEventListener('click',function(e){var a=e.target.closest('[data-essai]');if(!a)return;e.preventDefault();e.stopImmediatePropagation();var d=document.querySelector('.dit');"
                "d.textContent=a.dataset.essai==='tel'?'Sur votre site, ce bouton appelle votre entreprise. Ici, c’est un exemple : aucun appel ne part.':'Sur votre site, ce bouton vous envoie un message. Ici, c’est un exemple : rien ne part.';"
                "d.hidden=false;clearTimeout(d._t);d._t=setTimeout(function(){d.hidden=true},5200)},true);\n")


def un(m):
    import atelier
    d = os.path.join(SITE, "metiers", m[1])
    shutil.rmtree(d, ignore_errors=True)
    atelier.faire(os.path.join(ICI, "maquettes", "exemples", m[1] + ".json"), d)
    for f in ("EFFETS.md", "QUALITE.md"):
        shutil.copy(os.path.join(d, f), os.path.join(tempfile.gettempdir(), f"metiers-{m[1]}-{f}"))
    public(d, f"Exemple de site, {m[4].lower()}")
    alleger(d)
    ranger(m)


def alleger(d):
    """Photos très détaillées (pierre, tuiles) : recompressées jusqu'à 260 Ko au plus, pour s'ouvrir vite en 4G à la campagne."""
    for f in sorted(os.listdir(d)):
        c = os.path.join(d, f)
        if f.endswith("-1600.webp") and os.path.getsize(c) > 260_000:
            i = Image.open(c).convert("RGB")
            for q in (66, 56, 46, 38, 30):
                i.save(c, quality=q, method=6)
                if os.path.getsize(c) <= 260_000:
                    break
        elif f.endswith("-800.webp") and os.path.getsize(c) > 110_000:
            Image.open(c).convert("RGB").save(c, quality=56, method=6)


def ranger(m):
    """Les fiches internes de l'atelier ne sont pas publiées."""
    for f in ("EFFETS.md", "QUALITE.md", "CONTROLE-SITE.json"):
        if os.path.exists(os.path.join(SITE, "metiers", m[1], f)):
            os.remove(os.path.join(SITE, "metiers", m[1], f))


def controler(m):
    """Contrôle complet d'un exemple (5 largeurs, avec et sans animations réduites, scènes fixes)."""
    d = os.path.join(SITE, "metiers", m[1])
    for f in ("EFFETS.md", "QUALITE.md"):
        with open(os.path.join(tempfile.gettempdir(), f"metiers-{m[1]}-{f}"), encoding="utf-8") as x:
            fiche = re.sub(r"\|\s*\|[ ]*$", "| Relu avec la page /metiers/ |", x.read(), flags=re.M)
        with open(os.path.join(d, f), "w", encoding="utf-8") as x:
            x.write(fiche)
    r = subprocess.run(["node", os.path.join(ICI, "controle_site.js"), d], capture_output=True, text=True)
    ranger(m)
    return m[1], (r.stdout + r.stderr).strip()


def exemples():
    with ProcessPoolExecutor(4) as x:
        list(x.map(un, METIERS))


def page():
    p = open(os.path.join(SITE, "le-projet", "index.html"), encoding="utf-8").read()
    base = morceau(p, "*{box-sizing:border-box;margin:0;padding:0}", "/* ouverture : qui écrit */")
    racine = morceau(p, ":root{--encre", "\n*{box-sizing", False)
    clair = morceau(p, ".clair{background", "\n", False)
    haut = morceau(p, '<header class="haut">', "</header>", True).replace(' aria-current="page"', "").replace('<a href="/#demos">Démos</a>', '<a href="/#demos">Démos</a><a href="/metiers/" aria-current="page">Votre métier</a>')
    pied = morceau(p, "<footer>", "</footer>", True)
    presse = morceau(p, '<aside aria-label="Dans la presse">', "</aside>", True)          # le bandeau commun à toutes les pages du site
    stylep = morceau(p, ".vu-presse{", ".vu-presse:focus-visible{outline-offset:-4px}", True)
    N = 9
    reperes = "".join(f'<span class="repere" id="{m[0]}" style="top:calc({i + 1}*72vh + 43vh)"></span>' for i, m in enumerate(METIERS))
    pas = ['  <div class="pas on"><h1>Une maison, sept&nbsp;métiers, un seul geste.</h1><p>Faites défiler&nbsp;: chaque artisan fait sa part. Ou allez droit au vôtre.</p><nav class="choix" aria-label="Votre métier">'
           + "".join(f'<a href="#{m[0]}">{m[4].split(",")[0]}</a>' for m in METIERS) + "</nav></div>"]
    pas += [f'  <div class="pas"><h2>{m[2]}</h2><p>{m[3]}</p><a class="voir" href="/metiers/{m[1]}/">Essayer son site</a></div>' for m in METIERS]
    pas += ['  <div class="pas"><h2>À votre tour</h2><p>Vous venez de construire une maison avec le pouce. Vos clients peuvent découvrir votre métier de la même façon.</p><a class="voir" href="#exemples">Touchez votre métier</a></div>']
    essais = "\n".join(f'  <a class="essai" href="/metiers/{m[1]}/"><span class="ecran"><img src="/img/metiers/{m[1]}-400.webp" srcset="/img/metiers/{m[1]}-400.webp 400w, /img/metiers/{m[1]}-780.webp 780w" sizes="(max-width:1000px) 46vw, 270px" width="780" height="1160" alt="" loading="lazy" decoding="async"></span><b>{m[4]}</b><span class="geste">{m[5]}</span></a>' for m in METIERS)
    jl = {"@context": "https://schema.org", "@type": "CollectionPage", "@id": "https://dig16.fr/metiers/#page", "url": "https://dig16.fr/metiers/", "name": "Sites internet pour artisans : sept métiers à essayer", "inLanguage": "fr-FR",
          "publisher": {"@type": "Organization", "@id": "https://dig16.fr/#organisation", "name": "DIG16", "url": "https://dig16.fr/"}}
    t = open(os.path.join(ICI, "gabarits", "metiers.html"), encoding="utf-8").read()
    for k, v in {"BASE": racine + "\n" + base + clair + "\n" + stylep, "JSONLD": json.dumps(jl, ensure_ascii=False, separators=(",", ":")), "HAUT": presse + "\n" + haut, "PIED": pied, "REPERES": reperes, "SVG": maison_metiers.svg(),
                 "PAS": "\n".join(pas), "ESSAIS": essais, "CAMERA": json.dumps(CAMERA, separators=(",", ":"))}.items():
        t = t.replace(f"@@{k}@@", v)
    assert "@@" not in t and N == len(CAMERA)
    os.makedirs(os.path.join(SITE, "metiers"), exist_ok=True)
    open(os.path.join(SITE, "metiers", "index.html"), "w", encoding="utf-8").write(t)
    print("metiers/index.html :", len(t.encode()) // 1024, "Ko")


def bloc():
    """Dans /le-projet/ (la page que citent les mails) : la même maison, qui se construit pendant qu'elle traverse l'écran."""
    f = os.path.join(SITE, "le-projet", "index.html")
    p, g = open(f, encoding="utf-8").read(), open(os.path.join(ICI, "gabarits", "metiers.html"), encoding="utf-8").read()
    p = re.sub(r"\n?<!--maison:debut-->.*?<!--maison:fin-->", "", p, flags=re.S)
    p = re.sub(r"\n?<!--maison:style-->.*?<!--maison:style-fin-->", "", p, flags=re.S)
    dessin = morceau(g, ".js [data-g]{--s:0}", "\n@media (min-width:821px)")
    css = (".essayez{border-top:1px solid var(--trait);padding:clamp(56px,8vw,110px) 0 0;overflow:hidden}.essayez .cadre{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(26px,5vw,80px);align-items:end}"
           ".essayez .dire{padding-bottom:clamp(40px,8vw,110px)}.essayez .dire p{margin-top:1rem;color:#d8d0c3;max-width:27em}.choix{display:flex;flex-wrap:wrap;gap:0 1.25rem;margin-top:.8rem}.choix .lien{white-space:nowrap}.essayez .btn{margin-top:1.4rem}"
           ".maison-svg{display:block;width:100%;height:auto;overflow:visible}@media (max-width:860px){.essayez .cadre{grid-template-columns:minmax(0,1fr);gap:0}.essayez .dire{padding-bottom:30px}.maison-svg{width:114%;margin-left:-7%}}@media (max-width:520px){.essayez .btn{width:100%}}\n" + dessin)
    liens = "".join(f'<a class="lien" href="/metiers/{m[1]}/">{m[4].split(",")[0]}</a>' for m in METIERS)
    h = f'''
<!--maison:debut-->
<section class="essayez" id="votre-metier"><div class="cadre">
 <div class="dire"><h2>Votre métier, avec le pouce</h2><p>Faites défiler&nbsp;: la maison se construit, un métier après l’autre. Puis ouvrez l’exemple du vôtre sur votre téléphone.</p><div class="choix">{liens}</div><a class="btn second" href="/metiers/">Voir les sept métiers à l’œuvre</a></div>
 <div class="dessin">{maison_metiers.svg()}</div>
</div></section>
<script>document.documentElement.classList.add('js');(function(){{var d=document.querySelector('.dessin'),G=[].slice.call(d.querySelectorAll('[data-g]')),plan=d.querySelector('.plan'),v=false;
function maj(){{v=false;var r=d.getBoundingClientRect(),h=innerHeight,a=h*.66,b=-h*.06,p=Math.min(1,Math.max(0,(a-r.top)/(a-b)))*8.2;
G.forEach(function(g){{var s=Math.min(1,Math.max(0,p-g.getAttribute('data-g')+1));s=Math.round(s*1000)/1000;if(g._s!==s){{g._s=s;g.style.setProperty('--s',s)}}}});plan.style.setProperty('--plan',Math.max(0,1-p*.6).toFixed(2))}}
function va(){{if(!v){{v=true;requestAnimationFrame(maj)}}}}addEventListener('scroll',va,{{passive:true}});addEventListener('resize',va);maj()}})();</script><!--maison:fin-->'''
    assert p.count('<section class="clair">') == 1
    p = p.replace('\n<section class="clair">', h + '\n<section class="clair">')
    p = p.replace("</style>", "</style>\n<!--maison:style--><style>\n/* Bloc fabriqué par outils/page_metiers.py : ne pas modifier à la main */\n" + css + "\n</style><!--maison:style-fin-->", 1)
    open(f, "w", encoding="utf-8").write(p)
    print("le-projet/index.html :", len(p.encode()) // 1024, "Ko")


if __name__ == "__main__":
    if sys.argv[1:] == ["controler"]:
        with ThreadPoolExecutor(3) as x:
            for n, s in x.map(controler, METIERS):
                print(n, ":", s)
        sys.exit()
    if sys.argv[1:] != ["page"]:
        exemples()
    page()
    bloc()
