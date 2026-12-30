"""Maçonnerie, pierre, gros œuvre. Signature : un mur de pierre monté rang par rang ; année (ou mot) taillée dans la pierre."""
import random

from socle import CSS, E, confirmer, im, legende, page, photo, police, scene, services, villes

SIGNATURE = "Un mur se monte pierre par pierre au défilement ; l’année de création, ou un mot du métier, est découpée dans la pierre."
MANQUE = "Photos de chantier : murs et dalles sont des illustrations."


def dessin():
    random.seed(1865)
    W,H=1200,600;rh=H/6;svg=''
    tons=['#8d9294','#a3a8a9','#777d80','#b4b8b8','#989d9e','#6b7174']
    for r in range(6):
        y=H-(r+1)*rh;x=-30-(random.random()*60);j=0
        while x<W+20:
            w=random.uniform(105,215);g=5
            def z(a=7):return random.uniform(-a,a)
            if random.random()<.22: parts=[(y,rh*.5),(y+rh*.5,rh*.5)]
            else: parts=[(y,rh)]
            for (py,ph) in parts:
                pts=[(x+g+z(),py+g+z(4)),(x+w*.5+z(12),py+g+z(3)),(x+w-g+z(),py+g+z(4)),(x+w-g+z(4),py+ph*.5+z(4)),(x+w-g+z(),py+ph-g+z(3)),(x+w*.5+z(12),py+ph-g+z(3)),(x+g+z(),py+ph-g+z(3)),(x+g+z(4),py+ph*.5+z(4))]
                n=len(pts);q=''
                for k in range(n):
                    p0=pts[k];p1=pts[(k+1)%n];m=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
                    q+=(f'M{m[0]:.0f} {m[1]:.0f}' if k==0 else '')+f'Q{p1[0]:.0f} {p1[1]:.0f} {(p1[0]+pts[(k+2)%n][0])/2:.0f} {(p1[1]+pts[(k+2)%n][1])/2:.0f}'
                a=max(0,(r-1+max(0,min(.92,(x+60)/W*.92)))/5*.9)
                c='url(#p%d)'%random.randrange(6)
                if (r,j) in((0,3),(4,5),(5,2)): c='#f1701e'
                svg+=f'<path d="{q}Z" fill="{c}" data-a="{a:.3f}"/>'
                j+=1
            x+=w
    pats=''.join(f'<pattern id="p{i}" patternUnits="userSpaceOnUse" x="-150" y="-20" width="1500" height="660"><image href="mur-1600.webp" x="{-i*60}" width="1900" height="735" preserveAspectRatio="none"/><rect width="1500" height="660" fill="{c}" opacity="{o}"/></pattern>' for i,(c,o) in enumerate([('#5d6366',.45),('#c9cecf',.42),('#8d9294',.4),('#3f4548',.45),('#b2b0a6',.45),('#7a8084',.5)]))
    # le mortier remplit les joints, rang par rang, à l'étape qui porte son nom
    joints=''.join(f'<rect class="fo" data-a="{max(.5+r*.035,min(.93,(r-1+.95)/5*.9+.02)):.3f}" x="-20" y="{H-(r+1)*rh-3:.0f}" width="{W+40}" height="{rh+4:.0f}" fill="#b7a98d"/>' for r in range(6))
    svg=joints+svg
    mur=f'<svg class="mur" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>{pats}</defs>{svg}</svg>'
    return mur


def faire(d, F):
    f = police(d, "Zilla", "zilla-700", 700) + police(d, "Public", "public-sans", "100 900")
    photo(d, "umac_b", "mur")
    photo(d, "umac_4", "dalles", F)
    photo(d, "umac_1", "pierres", F)
    mot = str(F.get("depuis") or F.get("mot") or "Bâtir")
    css = f + CSS + f":root{{--em:{ {4: 43, 5: 34, 6: 29}.get(len(mot), 24) }vw;--emin:{ {4: 8.6, 5: 7.2, 6: 6}.get(len(mot), 4.8) }rem}}" + '''
:root{--fond:#e7e9e9;--encre:#1d2123;--acc:#f1701e;--acctxt:#16181a;--trait:#c6cbcc;--titre:Zilla,Rockwell,sans-serif;--corps:Public,Arial,sans-serif;--foyer:#b34500;--cb:#f1701e;--cbt:#16181a}
.hero{padding:0;background:#1d2123;color:#fff;position:relative;overflow:hidden}
.hero .an{font:700 clamp(var(--emin),min(var(--em),62svh),42rem)/.76 var(--titre);letter-spacing:-.055em;background:url(mur-1600.webp) center/cover;-webkit-background-clip:text;background-clip:text;color:transparent;filter:brightness(1.35) contrast(1.05);display:block;margin-left:-.05em;padding:.02em 0 .2em;white-space:nowrap;text-align:center;font-variant-numeric:lining-nums}
.hero .dep{font:700 clamp(1.5rem,2.6vw,2.4rem)/1 var(--titre);display:block;padding-top:clamp(26px,4vw,48px);color:#d5dadb}.large+.an{padding-top:.1em!important}.hero .bas{display:grid;grid-template-columns:1.6fr 1fr;gap:40px;align-items:end;padding-block:0 48px}.hero h1{font-size:clamp(2.1rem,3.9vw,3.6rem)}.hero .chapo{color:#d5dadb;margin-bottom:22px}
.scene{background:#d4d8d9}
.mur{position:absolute;inset:auto 0 0;width:100%;height:62%}.mur path{opacity:0;transform:translateY(-70px);transition:transform .5s cubic-bezier(.3,1.25,.5,1),opacity .2s}.mur path.pose{opacity:1;transform:none}
.etapes{position:absolute;top:clamp(96px,15vh,150px);left:0;right:0}.etape{position:absolute;inset:0 auto auto 0;opacity:0;visibility:hidden;transition:opacity .35s;width:100%;display:grid;grid-template-columns:auto 1fr;gap:12px 40px;align-items:start}.etape.on{opacity:1;visibility:visible}
.etape b{font:700 clamp(3.4rem,9vw,8rem)/.85 var(--titre);letter-spacing:-.04em}.etape p{max-width:46ch;font-size:clamp(1.05rem,1.6vw,1.3rem);line-height:1.45}
.trav{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,5vw,80px);align-items:start}.trav .ph{aspect-ratio:4/5;position:sticky;top:100px}
.liste{list-style:none;padding:0}.liste li{padding:26px 0;border-top:2px solid var(--encre);display:grid;grid-template-columns:1fr 1.1fr;gap:8px 28px}.liste h3{font-size:clamp(1.5rem,2.5vw,2.1rem)}
.bande{padding:0;height:min(76vh,720px)}.bande .ph{height:100%}
.sect .villes{font:700 clamp(2rem,6.2vw,5.4rem)/1.05 var(--titre);letter-spacing:-.03em;margin-top:.5em}.villes>span{color:#667074}.villes>span:first-child{color:var(--encre)}
@media(max-width:800px){.hero{display:grid;grid-template-columns:minmax(0,1fr);align-content:space-between;min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .bas{grid-template-columns:1fr;gap:20px;padding-block:26px 32px}.hero .an{padding-top:.3em}.hero .dep{padding-top:clamp(26px,7svh,64px)}.etape{grid-template-columns:1fr}.mur{height:min(56%,calc(100svh - 312px));bottom:calc(67px + env(safe-area-inset-bottom));transform-origin:50% 100%}.trav,.liste li{grid-template-columns:1fr}.trav .ph{position:static;aspect-ratio:4/3}}
.scene .etapes{inset:clamp(96px,15vh,150px) 0 auto}.scene .etape{top:0;grid-template-columns:auto 1fr;align-items:start}.scene .etape h2{font-size:clamp(2.6rem,7vw,6.4rem);line-height:.9;letter-spacing:-.04em}.scene .etape p{max-width:42ch;font-size:clamp(1.05rem,1.6vw,1.3rem)}
@media(max-width:800px){.scene .etape{grid-template-columns:1fr}}
'''
    et = F.get("etapes") or [("Le premier rang", "Il donne la ligne. S’il est juste, tout le mur le sera."), ("L’aplomb", "On vérifie à chaque rang : droit, de niveau, bien calé."), ("Le mortier", "Il lie, il remplit, il laisse la pierre respirer."), ("La dernière pierre", "Un mur fait pour durer plus longtemps que nous.")]
    li = "".join(f'<li data-r><h3>{t}</h3><div><p>{p}</p>{confirmer(c)}</div></li>' for t, p, c in services(F))
    v = "".join(f"<span>{x}{',' if i < len(villes(F)) - 1 else '.'}</span> " for i, x in enumerate(villes(F)))
    corps = f'''
<section class="hero"><div class="annee">{'<div class="large"><span class="dep">Depuis</span></div>' if F.get("depuis") else ""}<span class="an"{"" if F.get("depuis") else ' aria-hidden="true"'} data-deborde-ok>{E(mot)}</span></div><div class="large bas"><h1>{F.get("titre") or f"Maçons à {E(F['ville'])}."}</h1><div><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div></div></section>
{scene("mur", "Un mur monté rang par rang", et, dessin(), 420)}
<section id="travaux"><div class="large"><h2 data-r>{F.get("titre_travaux") or "Du muret à la maison neuve."}</h2><div class="trav"><figure data-r style="margin:0"><div class="ph">{im(d, "dalles", "Allée en dalles de pierre", "(max-width:800px) 100vw, 40vw")}</div>{legende(F, "dalles")}</figure><ul class="liste">{li}</ul></div></div></section>
<section class="bande" aria-hidden="true"><div class="ph">{im(d, "pierres", "")}</div></section>
<section class="sect" id="secteur"><div class="large"><p class="villes" data-r>{v}</p><p class="chapo" data-r style="margin-top:26px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("mur", "Le métier"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Un mur à monter, une maison à reprendre&nbsp;?", "Appelez, ou décrivez votre projet par e&#8209;mail avec quelques photos.")
