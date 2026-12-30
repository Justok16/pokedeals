"""Plâtrerie, cloisons, isolation. Signature : le mur se construit couche par couche ; identité : le code couleur des plaques."""
import os

from PIL import Image

from socle import CSS, E, confirmer, im, legende, page, photo, police, pose, scene, services, trait, villes

SIGNATURE = "Une cloison se monte sous les yeux : ossature, isolant, plaques de couleur, puis enduit lisse sous une lumière rasante."
MANQUE = "Photos de chantier : la photo de séjour est une illustration."


def enduit(d):
    """Texture d'enduit calculée ici (aucune photo) : grands nuages doux et grain fin."""
    grand = Image.effect_noise((12, 8), 40).resize((1600, 1000), Image.BICUBIC)
    moyen = Image.effect_noise((160, 60), 40).resize((1600, 1000), Image.BICUBIC)
    fin = Image.effect_noise((1600, 1000), 26)
    m = Image.blend(Image.blend(grand, moyen, .35), fin, .12)
    m.point([int(226 + (v - 128) * .11) for v in range(256)]).convert("RGB").save(os.path.join(d, "enduit.webp"), quality=60)


def dessin():
    """Mur dessiné plus large que l'écran (de -300 à 1500) : il va toujours d'un bord à l'autre."""
    G, D = -300, 1500
    s = f'<rect x="{G}" y="90" width="{D - G}" height="480" fill="#c9cdc8"/><rect x="{G}" y="570" width="{D - G}" height="70" fill="#a7aca6"/>'
    s += trait([(G, 96), (D, 96)], "#7f8a8d", 13, 0) + trait([(G, 564), (D, 564)], "#7f8a8d", 13, 0)
    for i in range(-4, 17):
        s += trait([(66 + i * 89, 564), (66 + i * 89, 96)], "#8d989b", 10, .015 + (i + 4) * .008)
    for i in range(-4, 16):
        x = 72 + i * 89
        s += pose(f'<rect x="{x}" y="104" width="78" height="454" fill="#e6c25f"/>' + "".join(f'<path d="M{x} {122 + j * 38}q20 -13 39 0t39 0" stroke="#c99f38" stroke-width="3" fill="none"/>' for j in range(12)), .24 + (i + 4) * .0095)
    vert, bleu, rose = "#a4c9aa", "#a5c1da", "#edb9b3"
    for i, c in zip(range(-2, 8), [bleu, rose, rose, vert, vert, bleu, bleu, rose, rose, vert]):
        x = 60 + i * 180
        vis = "".join(f'<circle cx="{x + a}" cy="{b}" r="3.4" fill="#5b6462" opacity=".55"/>' for a in (12, 90, 168) for b in range(112, 560, 64))
        s += pose(f'<rect x="{x}" y="90" width="181" height="480" fill="{c}" stroke="#fff" stroke-width="2"/>{vis}', .48 + (i + 2) * .016)
    for i in range(-1, 8):
        s += trait([(60 + i * 180, 106), (60 + i * 180, 556)], "#fbfbf8", 26, .70 + (i + 1) * .005)
    for i in range(15):
        s += pose(f'<path d="M{G - 2 + i * 120} 90h122v480h-122z" fill="#f6f6f2"/>', .765 + i * .007, "fo")
    lames = "".join(f"M{G + 40 + i * 190} 570v23M{G + 130 + i * 190} 593v23M{G + 80 + i * 190} 616v24" for i in range(10))
    s += pose(f'<path d="M{G} 90H{D}V570H{G}z" fill="url(#ras)"/><rect x="{G}" y="552" width="{D - G}" height="18" fill="#fff"/><rect x="{G}" y="570" width="{D - G}" height="70" fill="#c49a69"/><path d="M{G} 593H{D}M{G} 616H{D}{lames}" stroke="#a57d4f" stroke-width="2"/>', .90, "fo")
    s += pose('<path d="M744 570V330" stroke="#2b3438" stroke-width="6"/><path d="M701 570h86" stroke="#2b3438" stroke-width="7" stroke-linecap="round"/><path d="M707 330l16-70h42l16 70z" fill="#2b3438"/><path d="M400 570v-86q0-20 20-20h240q20 0 20 20v86z" fill="#7d97ad"/><path d="M380 570v-66q0-16 18-16t18 16v26h248v-26q0-16 18-16t18 16v66z" fill="#6a859c"/>', .92)
    return f'<svg class="piece" viewBox="60 90 1080 550" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs><linearGradient id="ras" x1="0" y1="0" x2="1" y2=".25"><stop offset="0" stop-color="#8d9893" stop-opacity=".42"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#ffe9c2" stop-opacity=".75"/></linearGradient></defs>{s}</svg>'


def faire(d, F):
    f = police(d, "Fam", "familjen-grotesk", "400 700")
    enduit(d)
    photo(d, "hchauf_3", "piece", F)
    css = f + CSS + '''
:root{--fond:#f3f4f0;--encre:#263238;--acc:#263238;--acctxt:#fff;--trait:#d5d9d3;--titre:Fam,Arial,sans-serif;--corps:Fam,Arial,sans-serif;--gt:600;--ls:-.045em;--ray:3px;--foyer:#3c6b8f;--cf:#263238;--cb:#edb9b3;--cbt:#263238}
.hero{padding:0;position:relative;background:#e4e5e0 url(enduit.webp) center/cover;min-height:min(860px,calc(100svh - 108px));display:grid;overflow:hidden}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(92,104,102,.34),rgba(255,255,255,0) 46%,rgba(255,244,222,.55))}
.corniche{position:absolute;top:0;left:0;right:0;height:clamp(46px,7vw,92px);background:linear-gradient(#fbfbf8 0 14%,#cfd2cc 14% 17%,#f1f2ee 17% 34%,#b9beb8 37%,#e2e4df 48%,#fdfdfb 62% 74%,#c4c8c2 74% 78%,#eceee9 78% 90%,#a9afa9);box-shadow:0 12px 22px rgba(60,70,68,.24)}
.hero .large{position:relative;display:grid;grid-template-columns:7fr 5fr;gap:clamp(28px,6vw,96px);align-items:end;padding-top:clamp(84px,12vw,170px)}
.hero h1{font-size:clamp(3.2rem,8.4vw,8.2rem);line-height:.9;letter-spacing:-.06em}.hero .tx{padding-bottom:clamp(36px,6vw,84px)}.hero .chapo{margin:26px 0;max-width:36ch}
.porte{align-self:end;height:min(64vh,590px);padding:20px 20px 0;background:linear-gradient(90deg,#bcc1bb,#f7f7f3 12% 88%,#d6d9d3);box-shadow:-16px 0 34px rgba(60,70,68,.2)}.porte .ph{height:100%;box-shadow:inset 0 10px 24px rgba(0,0,0,.3)}.porte .ph img{object-position:46% 50%}
.scene{background:#dfe2dd}.piece{position:absolute;left:50%;transform:translateX(-50%);bottom:0;height:calc(100svh - clamp(200px,30svh,330px));width:auto;aspect-ratio:1080/550;max-width:none;overflow:visible}
.plaques{padding-bottom:0}.pl{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:clamp(28px,4vw,56px)}.pl article{padding:clamp(26px,3.4vw,52px) clamp(20px,3vw,44px) clamp(40px,7vw,110px);position:relative;background-image:radial-gradient(circle at 18px 18px,rgba(38,50,56,.42) 3px,transparent 3.6px),radial-gradient(circle at calc(100% - 18px) 18px,rgba(38,50,56,.42) 3px,transparent 3.6px)}
.pl article:nth-child(1){background-color:#a4c9aa}.pl article:nth-child(2){background-color:#a5c1da;margin-top:clamp(0px,4vw,56px)}.pl article:nth-child(3){background-color:#edb9b3;margin-top:clamp(0px,8vw,112px)}.pl h3{font-size:clamp(2.3rem,5vw,4.6rem);letter-spacing:-.05em;margin-bottom:.35em}.pl p{max-width:30ch;font-size:1.125rem}
.liste{list-style:none;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(28px,6vw,96px)}.liste li{padding:24px 0;border-top:2px solid var(--encre)}.liste h3{font-size:clamp(1.6rem,2.6vw,2.3rem);letter-spacing:-.03em}.liste p{margin-top:6px;max-width:44ch}
.sect{background:#263238;color:#fff;border-bottom:1px solid #46535a}.sect .v{font:600 clamp(2.1rem,6.4vw,5.6rem)/1.04 var(--titre);letter-spacing:-.05em}.sect .v>span{color:#a5c1da}.sect .v>span:first-child{color:#fff}
@media(max-width:800px){.hero .large{grid-template-columns:1fr;padding-top:78px;gap:0}.hero .tx{padding-bottom:26px}.porte{height:300px}.pl,.liste{grid-template-columns:1fr}.pl article,.pl article:nth-child(n){margin-top:0;padding-bottom:40px}.piece{bottom:calc(67px + env(safe-area-inset-bottom));width:100%;height:calc(100svh - 330px);aspect-ratio:auto}}
'''
    li = "".join(f'<li data-r><h3>{t}</h3><p>{p}</p>{confirmer(c)}</li>' for t, p, c in services(F))
    et = F.get("etapes") or [("L’ossature", "Des rails et des montants, posés d’aplomb. Tout le reste en dépend."), ("L’isolant", "Entre les montants, sans laisser de vide, pour garder la chaleur et couper le bruit."), ("La plaque", "Verte, bleue ou rose : chaque pièce reçoit celle qui lui convient."), ("L’enduit", "Les joints disparaissent. Sous une lumière rasante, le mur reste lisse.")]
    v = "".join(f"<span>{x}{',' if i < len(villes(F)) - 1 else '.'}</span> " for i, x in enumerate(villes(F)))
    corps = f'''
<section class="hero"><div class="corniche" aria-hidden="true"></div><div class="large"><div class="tx"><h1>{F.get("titre") or "Des murs droits, des plafonds nets."}</h1><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div><div class="porte"><div class="ph">{im(d, "piece", "Séjour clair aux murs blancs et lisses, vu par une ouverture", "(max-width:800px) 100vw, 40vw", True)}</div></div></div></section>
{scene("chantier", "Une cloison, étape par étape", et, dessin())}
<section class="plaques" id="plaques"><div class="large"><h2 data-r>Chaque pièce a sa plaque.</h2><p class="chapo" data-r>La couleur du carton indique à quoi sert la plaque. Une fois le mur peint, vous ne la voyez plus.</p></div><div class="pl"><article data-r><h3>Vert</h3><p>Pour la salle de bains et les pièces humides.</p></article><article data-r><h3>Bleu</h3><p>Contre le bruit, entre deux chambres ou côté rue.</p></article><article data-r><h3>Rose</h3><p>Pour mieux tenir face au feu, près d’un garage ou d’une chaufferie.</p></article></div></section>
<section id="travaux"><div class="large"><h2 data-r>Ce que nous réalisons.</h2><ul class="liste">{li}</ul>{legende(F, "piece", haut=True)}</div></section>
<section class="sect" id="secteur"><div class="large"><p class="v" data-r>{v}</p><p class="chapo" data-r style="margin-top:26px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("chantier", "Le chantier"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Une pièce à créer, un plafond à refaire&nbsp;?", "Donnez la surface et quelques photos : c’est assez pour un premier avis.")
