"""Menuiserie bois, PVC, alu, agencement. Signature : chaque prestation est une lame de bois qui vient se poser."""
import numpy as np
from PIL import Image

from socle import CSS, E, im, legende, page, photo, police, services, villes

SIGNATURE = "Chaque prestation est une lame de bois qui vient s’emboîter au défilement, jusqu’à former un parquet."
MANQUE = "Photos d’atelier et de pose réelles."


def lames(d):
    rg=np.random.default_rng(85)
    def lisse(a,n,ax):
        k=np.ones(n)/n;return np.apply_along_axis(lambda v:np.convolve(np.pad(v,n,mode='wrap'),k,'same')[n:-n],ax,a)
    for i in range(4):
        H,W=190,1500
        y=np.arange(H)[:,None]/H;x=np.arange(W)[None]/W
        ph=rg.uniform(0,6,4)
        on=.55*np.sin(2*np.pi*x*.7+ph[0])+.22*np.sin(2*np.pi*x*1.9+ph[1])+.07*np.sin(2*np.pi*x*5.3+ph[2])
        cx,cy=rg.uniform(.55,.9),rg.uniform(.3,.7);nd=np.exp(-(((x-cx)*11)**2+((y-cy)*2.6)**2))*.42
        u=y*(1+.25*on)+.35*on+nd*np.sign(y-cy)*np.minimum(1,np.abs(y-cy)*9)
        v=sum(w*np.abs(np.sin(u*q+ph[3]+k))**6 for k,(q,w) in enumerate(((17,.55),(31,.3),(58,.22))))
        fi=lisse(rg.normal(size=(H,W)),70,1);fi/=fi.std();fi2=lisse(rg.normal(size=(H,W)),16,1);fi2/=fi2.std()
        t=.83-.17*v+.028*fi+.016*fi2-.3*np.exp(-(((x-cx)*75)**2+((y-cy)*11)**2))
        c=np.array([[238,203,152],[228,190,138],[242,212,166],[220,184,134]][i])
        a=np.clip(t[...,None]*c*1.14,0,255)
        Image.fromarray(a.astype('uint8')).save(f'{d}/lame{i}.webp',quality=70)


def faire(d, F):
    f = police(d, "Bri", "bricolage", "200 800")
    lames(d)
    for s, n in (("hbois_0", "atelier"), ("hbois_12", "cadre"), ("hbois_13", "pose"), ("hbois_h1", "outils"), ("hbois_6", "artisan")):
        photo(d, s, n, F)
    S_ = services(F)
    li = "".join(f'<li class="lame {"g" if i % 2 else ""}" data-a="{.0 if i == 0 else .08 + (i - 1) * .87 / max(1, len(S_) - 1):.2f}" style="background-image:url(lame{i % 4}.webp)"><span>{t}{"<small>à confirmer ensemble</small>" if c else ""}</span></li>' for i, (t, _, c) in enumerate(S_))
    css = f + CSS + f":root{{--l:{len(S_)}}}" + '''
:root{--fond:#eef4f7;--encre:#10303f;--acc:#0b5c86;--acctxt:#fff;--trait:#c8d8e0;--titre:Bri,Arial,sans-serif;--corps:Bri,Arial,sans-serif;--gt:750;--ls:-.04em;--ray:10px;--foyer:#0b5c86;--cf:#10303f}
.hero{padding:0;position:relative;height:min(900px,calc(100svh - 108px));min-height:560px;overflow:hidden;color:#fff}.hero .ph{position:absolute;inset:0}.hero .ph img{object-position:50% 50%}.hero .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(9,38,54,.9),rgba(9,38,54,.62) 40%,rgba(9,38,54,.05) 72%)}
.hero .large{position:relative;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding-block:clamp(34px,6vw,76px) clamp(34px,5vw,60px)}.hero h1{font-size:clamp(3.3rem,9.4vw,9.4rem);line-height:.9;letter-spacing:-.055em;max-width:8ch}  .hero .bt{background:#fff;color:#10303f}.hero .chapo{max-width:38ch;margin-bottom:24px}
.scene{background:#10303f}.colle{padding-top:var(--ht,70px);display:flex;flex-direction:column;color:#fff}
.colle header{padding-block:clamp(16px,3vh,34px)}.colle h2{margin:0;font-size:clamp(1.9rem,4vw,3.4rem)}
.pont{list-style:none;padding:0;flex:1;display:grid;grid-template-rows:repeat(var(--l),1fr);gap:5px}.lame{background-size:100% 100%;color:#2b1a0a;display:flex;align-items:center;transform:translateX(-102%);transition:transform .7s cubic-bezier(.2,.85,.25,1)}.lame.g{transform:translateX(102%)}.lame.pose,.lame.g.pose{transform:none}
.lame span{width:min(1240px,100% - 40px);margin-inline:auto;font:750 clamp(1.35rem,min(4.6vw,7.4svh),4.2rem)/1 var(--titre);letter-spacing:-.04em}
.hom{display:grid;grid-template-columns:6fr 5fr;gap:clamp(28px,6vw,96px);align-items:center}.hom .ph{aspect-ratio:4/3;border-radius:10px}
.ban{display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;padding-inline:max(20px,calc((100vw - 1240px)/2));scrollbar-width:thin}.ban figure{margin:0;flex:0 0 min(78vw,640px);scroll-snap-align:center}.ban .ph{aspect-ratio:3/2;border-radius:10px}
.cote{background:#0b5c86;color:#fff}.cote p.v{font:750 clamp(2.3rem,7.4vw,6.6rem)/1 var(--titre);letter-spacing:-.05em}.cote .v span{display:block}
@media(max-width:800px){.hom{grid-template-columns:1fr}.colle{padding-bottom:70px}.hero{display:grid;height:auto;min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .large{height:auto;gap:28px}.hero .ph:after{background:linear-gradient(180deg,rgba(9,38,54,.72),rgba(9,38,54,.25) 45%,rgba(9,38,54,.88) 75%)}}
.lame small{display:block;font:500 .9375rem/1.3 var(--corps);letter-spacing:0;margin-top:4px}@media(min-width:801px){.lame small{display:inline;margin-left:18px}}
'''
    corps = f'''
<section class="hero"><div class="ph">{im(d, "atelier", "Atelier de menuiserie baigné de lumière, établi et outils", tot=True)}</div><div class="large"><h1>{F.get("titre") or "Le bois, dedans et dehors."}</h1><div><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div></div></section>
<section class="scene" data-suite=".62" style="height:400vh" id="savoir-faire"><div class="colle"><header class="large"><h2>Lame après lame, tout ce que nous faisons.</h2></header><ul class="pont">{li}</ul></div></section>
<section id="atelier"><div class="large hom"><div><h2 data-r>{F.get("titre_atelier") or "Mesuré, fabriqué, posé."}</h2><p class="chapo" data-r>{F.get("texte_atelier") or "Une fenêtre ou un escalier ne se choisit pas sur catalogue : on prend les cotes chez vous, puis on ajuste."}</p></div><div class="ph" data-r>{im(d, "cadre", "Cadre en bois assemblé sur un établi", "(max-width:800px) 100vw, 50vw")}</div></div></section>
<section style="padding-top:0" aria-label="Photos d’atelier"><div class="ban" tabindex="0" data-deborde-ok><figure><div class="ph">{im(d, "pose", "Assemblage d’un cadre au cloueur", "640px")}</div></figure><figure><div class="ph">{im(d, "outils", "Outils rangés au mur de l’atelier", "640px")}</div></figure><figure><div class="ph">{im(d, "artisan", "Menuisier au travail dans son atelier", "640px")}</div></figure></div><div class="large">{legende(F, "cadre", "pose", "outils", "artisan")}</div></section>
<section class="cote" id="secteur"><div class="large"><p class="v" data-r>{"".join(f"<span>{x}</span>" for x in villes(F))}</p><p class="chapo" data-r style="margin-top:28px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("savoir-faire", "Savoir-faire"), ("atelier", "L’atelier"), ("secteur", "Secteur")], corps, "Un projet en bois&nbsp;?", "Un croquis, une photo ou quelques mots suffisent pour commencer.")
