"""Charpente, couverture, zinguerie. Signature : un toit entier construit sous les yeux, du bois au zinc."""
import math
import random

from socle import CSS, E, confirmer, im, legende, page, photo, police, scene, services, villes

SIGNATURE = "Le toit se construit au défilement : fermes, liteaux, tuiles une à une, puis gouttières et faîtage en zinc."
MANQUE = "Photos de chantier : toutes sont des illustrations."


def dessin():
    random.seed(33)
    G=(150,470);B=(470,470);C=(310,290);D=(560,-95)
    def P(p,k): return (p[0]+D[0]*k,p[1]+D[1]*k)
    def L(p,q,w,c,a,extra=''):
        n=math.hypot(q[0]-p[0],q[1]-p[1]);return f'<line x1="{p[0]:.0f}" y1="{p[1]:.0f}" x2="{q[0]:.0f}" y2="{q[1]:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="square" style="--n:{n:.0f}" class="tr" data-a="{a:.3f}"{extra}/>'
    def mix(p,q,t): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t)
    s=''
    # murs
    s+=f'<path d="M{G[0]+14} {G[1]}V700H{B[0]-14}V{B[1]}Z" fill="#3a3f43"/><path d="M{B[0]-14} {B[1]}V700L{P(B,1)[0]-14:.0f} 612V{P(B,1)[1]:.0f}Z" fill="#2c3034"/>'
    bois=['#e3b77c','#d7a766','#edc792']
    N=6
    for k in range(N-1,-1,-1):
        t=k/(N-1);g,b,c=P(G,t),P(B,t),P(C,t);a=k*.04;e=9 if k==0 else 6
        s+=L(g,b,e,bois[1],a)+L(g,c,e,bois[0],a+.012)+L(b,c,e,bois[0],a+.018)+L(mix(g,b,.5),c,e-1,bois[2],a+.024)
        s+=L(mix(g,b,.5),mix(g,c,.5),e-2,bois[1],a+.03)+L(mix(g,b,.5),mix(b,c,.5),e-2,bois[1],a+.03)
    for i,t in enumerate((0,.33,.66,1)): 
        m=mix(B,C,t);s+=L(m,P(m,1),7,bois[2],.24+i*.02)
    # couverture : liteaux puis tuiles
    R=9;K=20
    for r in range(R):
        for k in range(K):
            t0,t1=r/R,(r+1.12)/R;k0,k1=k/K,(k+1)/K
            p=[P(mix(B,C,t0),k0),P(mix(B,C,t0),k1),P(mix(B,C,min(1,t1)),k1),P(mix(B,C,min(1,t1)),k0)]
            c=random.choice(['#c9402f','#b93626','#d44e3a','#a92f22','#c2452f'])
            mid=((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2+7)
            s+=f'<path class="tu" d="M{p[0][0]:.0f} {p[0][1]:.0f}Q{mid[0]:.0f} {mid[1]:.0f} {p[1][0]:.0f} {p[1][1]:.0f}L{p[2][0]:.0f} {p[2][1]:.0f}L{p[3][0]:.0f} {p[3][1]:.0f}Z" fill="{c}" stroke="#8e2419" stroke-width="1" data-a="{.36+(r/R)*.25+(k/K)*.03:.3f}"/>'
    z='#c3ccd2'
    b1=P(B,1)
    s+=L((B[0],B[1]+9),(b1[0]+4,b1[1]+9),15,z,.70)+L((B[0],B[1]+4),(b1[0]+4,b1[1]+4),4,'#eef3f6',.72)
    s+=L((b1[0]-6,b1[1]+14),(b1[0]-6,606),12,z,.76)+L((B[0]+8,B[1]+14),(B[0]+8,694),12,z,.78)
    s+=L(C,P(C,1),12,z,.81)+L(B,C,9,z,.84)+L(G,C,9,z,.86)
    toit=f'<svg class="toit" viewBox="100 170 980 540" aria-hidden="true">{s}</svg>'
    return toit


def faire(d, F):
    f = police(d, "BC", "barlow-cond-700", 700) + police(d, "Bar", "barlow-400", 400) + police(d, "Bar", "barlow-600", 600)
    for s, n in (("htoit_0", "chantier"), ("htoit_4", "toits"), ("htoit_1", "tuiles"), ("htoit_3", "bois")):
        photo(d, s, n, F)
    css = f + CSS + '''
:root{--fond:#f3f4f5;--encre:#202326;--acc:#d22a22;--acctxt:#fff;--trait:#d3d7da;--titre:BC,Impact,sans-serif;--corps:Bar,Arial,sans-serif;--ls:-.01em;--tete:#202326;--tetetxt:#fff;--ray:0;--foyer:#1769d2;--cb:#d22a22;--cbt:#fff}.tete{border-color:#3a3f43}.tete nav a{border-color:#3a3f43}
h1,h2,h3,.nom{text-transform:uppercase}
.hero{padding:0;position:relative;min-height:min(860px,calc(100svh - 110px));display:grid;align-items:end;color:#fff;background:#202326}.hero .ph{position:absolute;inset:0}.hero .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,22,24,.12) 15%,rgba(20,22,24,.72) 68%,rgba(20,22,24,.94))}
.hero .large{position:relative;padding-block:60px 56px}.hero h1{font-size:clamp(3.8rem,12.4vw,11.5rem);line-height:.84;letter-spacing:-.02em}.hero h1 span{display:block}.hero .li{display:flex;flex-wrap:wrap;gap:20px 48px;align-items:center;margin-top:28px;justify-content:space-between}
.scene{background:#202326;color:#fff}
.toit{position:absolute;right:-2%;bottom:0;width:min(72vw,calc(100svh*1.45));height:auto}
.tu{opacity:0;transform:translateY(-34px);transition:transform .35s cubic-bezier(.2,.8,.3,1),opacity .15s}.tu.pose{opacity:1;transform:none}
.etape{top:max(110px,17vh);right:auto;max-width:470px;grid-template-columns:1fr}.etape h2{font-size:clamp(3.2rem,8vw,7rem);line-height:.88;margin-bottom:.22em}.etape p{font-size:clamp(1.05rem,1.5vw,1.25rem);line-height:1.5;max-width:36ch;color:#dfe3e6}
.duo{display:grid;grid-template-columns:7fr 5fr;gap:clamp(28px,5vw,72px);align-items:end}.duo .ph{aspect-ratio:16/11}
.zone{background:var(--acc);color:#fff;position:relative;overflow:hidden}.zone h2{font-size:clamp(3rem,9.6vw,9rem);line-height:.86}.zone .bt{background:#fff;color:#202326}
.photos{display:grid;grid-template-columns:4fr 8fr;gap:14px;padding-block:0 clamp(72px,10vw,136px)}.photos .ph{height:min(70vh,600px)}
@media(max-width:800px){.toit{--lt:min(200vw,94svh);width:var(--lt);max-width:none;right:calc(var(--lt)*-.34);bottom:76px;transform-origin:41% 100%}.hero{min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .large{padding-block:40px 34px}.etape{top:96px;right:0}.duo{grid-template-columns:1fr}.photos{grid-template-columns:1fr}.photos .ph{height:auto;aspect-ratio:4/3}}
.serv{list-style:none;padding:0;margin-top:clamp(36px,5vw,72px);display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:0 clamp(28px,4vw,56px)}.serv li{border-top:6px solid var(--acc);padding:20px 0 28px}.serv h3{font-size:clamp(1.9rem,3vw,2.7rem)}.serv p{margin-top:8px}
'''
    mots = F.get("mots") or ["Charpente", "Couverture", "Zinguerie"]
    et = F.get("etapes") or [("D’abord, le bois", "La structure porte tout le reste, en neuf comme en rénovation."), ("Puis, la tuile", "Posée rang par rang, pour garder la maison au sec."), ("Enfin, le zinc", "Il protège les arêtes et guide l’eau loin des murs.")]
    li = "".join(f'<li data-r><h3>{t}</h3><p>{p}</p>{confirmer(c)}</li>' for t, p, c in services(F))
    corps = f'''
<section class="hero"><div class="ph">{im(d, "chantier", "Deux couvreurs posent des tuiles sur une charpente neuve", tot=True)}</div><div class="large"><h1>{"".join(f"<span>{E(m)}</span>" for m in mots)}</h1><div class="li"><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div></div></section>
{scene("toit", "Un toit se construit", et, dessin(), 480)}
<section id="travaux"><div class="large"><div class="duo"><figure style="margin:0" data-r><div class="ph">{im(d, "tuiles", "Tuiles canal en terre cuite", "(max-width:800px) 100vw, 58vw")}</div>{legende(F, "tuiles")}</figure><div><h2 data-r>{F.get("titre_travaux") or "Un toit, un seul interlocuteur."}</h2></div></div><ul class="serv">{li}</ul></div></section>
<div class="large photos"><div class="ph" data-r>{im(d, "toits", "Toits de tuiles au soleil couchant", "(max-width:800px) 100vw, 33vw")}</div><div class="ph" data-r>{im(d, "bois", "Tuiles rangées avant la pose", "(max-width:800px) 100vw, 66vw")}</div></div>
<section class="zone" id="secteur"><div class="large"><h2 data-r>{", ".join(villes(F))}.</h2><p class="chapo" data-r style="margin-bottom:28px">{E(F["zone_texte"])}</p><a class="bt" href="#contact" data-r>Parler de mon toit</a></div></section>'''
    page(d, F, css, [("toit", "Le toit"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Un toit à refaire&nbsp;?", "Appelez, ou envoyez une photo du toit par e&#8209;mail.")
