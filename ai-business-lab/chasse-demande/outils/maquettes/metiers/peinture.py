"""Peinture, ravalement, sols. Signature : le visiteur choisit sa couleur et toute la page est repeinte ; puis le rouleau passe au défilement."""
from socle import CSS, E, confirmer, im, legende, page, photo, police, pose, scene, services, trait, villes

SIGNATURE = "Six teintes au choix : la page entière est repeinte dans la couleur choisie, puis un rouleau couvre le mur au défilement."
MANQUE = "Photos de chantier : le peintre et le nuancier sont des illustrations."
TEINTES = [("Terre cuite", "#c4533a", "#fff"), ("Ocre", "#e0a02e", "#1c1a17"), ("Sauge", "#8fae8b", "#1c1a17"), ("Canard", "#0f5c66", "#fff"), ("Lilas", "#b7a3d9", "#1c1a17"), ("Encre", "#22305c", "#fff")]


def dessin():
    s = '<rect x="-600" y="-900" width="2400" height="1460" fill="#d8cfbf"/>'                      # le vieux mur : jauni, fissuré, percé
    s += '<path d="M150 90l22 60-14 46 30 70-12 52M610 60l-20 66 26 40-10 72 22 44M1190 140l-18 50 22 62" fill="none" stroke="#a89c86" stroke-width="4"/>'
    trous = ((96, 300), (246, 180), (330, 400), (470, 250), (760, 420), (880, 60), (1180, 330))
    s += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#8f836e"/>' for x, y in trous)
    s += pose("".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="17" fill="#f7f4ee"/>' for x, y in trous) + '<path d="M150 90l22 60-14 46 30 70-12 52M610 60l-20 66 26 40-10 72 22 44M1190 140l-18 50 22 62" fill="none" stroke="#f7f4ee" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>', .17)
    n, w = 10, 124
    for i in range(n):
        x, l = (-600, 580 + w + 3) if i == 0 else (-20 + i * w, w + 3 if i < n - 1 else 800)      # les deux bandes du bord vont jusqu'au bout du mur
        s += f'<rect class="sous" x="{x}" y="-40" width="{l}" height="610" fill="#fbfaf6"/>'
    for i in range(n):
        x, l = (-600, 580 + w + 3) if i == 0 else (-20 + i * w, w + 3 if i < n - 1 else 800)
        s += f'<rect class="bande" x="{x}" y="-40" width="{l}" height="610"/>'
    s += '<rect x="-600" y="556" width="2400" height="26" fill="#fff"/><rect x="-600" y="582" width="2400" height="140" fill="#cfa878"/><path d="M-600 622H1800M-600 668H1800" stroke="#b28a58" stroke-width="3"/>'
    s += '<rect x="926" y="110" width="210" height="260" fill="#cfe3ee" stroke="#fff" stroke-width="16"/><path d="M1031 110v260M926 240h210" stroke="#fff" stroke-width="9"/>'
    # on protège : bâche au sol, ruban le long des plinthes et de la fenêtre ; tout est retiré à la fin
    plis = "".join(f'<path d="M{-130 + i * 104} 588l{30 + i % 3 * 14} 60-26 74" fill="none" stroke="#b9c6cc" stroke-width="3"/>' for i in range(14))
    s += '<g class="abri">' + trait([(-320, 654), (1500, 654)], "#e3eaed", 146, .015) + pose(plis, .05) + trait([(-320, 556), (1500, 556)], "#2f7fc4", 13, .06) + trait([(914, 98), (1148, 98), (1148, 382), (914, 382), (914, 98)], "#2f7fc4", 13, .10) + "</g>"
    s += pose('<path d="M560 600v-96q0-22 22-22h322q22 0 22 22v96z" fill="#f5efe4"/><path d="M536 600v-62q0-18 20-18t20 18v24h334v-24q0-18 20-18t20 18v62z" fill="#e3d8c5"/><rect x="600" y="490" width="110" height="72" rx="12" class="cou"/><path d="M572 600v18M914 600v18" stroke="#5b4a38" stroke-width="10"/>', .80)
    s += '<g class="cadre">' + pose('<rect x="640" y="170" width="220" height="160" fill="#fff"/><rect x="658" y="188" width="184" height="124" fill="#f0ede7"/><path d="M658 312l60 -70 46 44 34 -30 44 56z" class="cou"/><circle cx="800" cy="222" r="15" fill="#e0a02e"/>', .85) + "</g>"
    s += pose('<path d="M492 612V360" stroke="#2a2723" stroke-width="7"/><path d="M442 366l18 -88h64l18 88z" fill="#2a2723"/><path d="M456 612h72" stroke="#2a2723" stroke-width="9" stroke-linecap="round"/>', .90)
    r = '<g class="roul"><rect x="-52" y="-30" width="128" height="52" rx="12" class="cou manchon"/><rect x="-60" y="-22" width="10" height="36" fill="#8c8a86"/><path d="M80 -4h26v64h-92v44" fill="none" stroke="#6a6863" stroke-width="9" stroke-linejoin="round"/><rect x="2" y="100" width="24" height="104" rx="9" fill="#2a2723"/></g>'
    return f'<svg class="mur" viewBox="0 0 1200 720" aria-hidden="true">{s}{r}</svg>'


JS = '''window.PROPRE=($,$$)=>{const R=document.documentElement,v=$('.vague');$$('.nu input').forEach(x=>x.addEventListener('change',()=>{const c=x.dataset.c,t=x.dataset.t,b=x.nextElementSibling.getBoundingClientRect(),h=$('.hero').getBoundingClientRect();v.style.setProperty('--x',b.left+b.width/2-h.left+'px');v.style.setProperty('--y',b.top+b.height/2-h.top+'px');v.style.background=c;v.classList.remove('va');void v.offsetWidth;v.classList.add('va');$('.hero').style.color=t;setTimeout(()=>{R.style.setProperty('--mur',c);R.style.setProperty('--surmur',t);v.classList.remove('va')},620)}));
const s=$('.scene'),r=$('.roul'),B=$$('.bande'),U=$$('.sous'),n=10,w=124,
/* une couche : k = nombre de bandes faites (0 à 10) ; sens -1 = la couleur repart de la droite, là où la sous-couche s'est arrêtée */
couche=(L,k,sens)=>{k=Math.min(n,Math.max(0,k));const i=Math.min(n-1,Math.floor(k)),f=Math.min(1,k-i),y=i%2?540-f*500:40+f*500;L.forEach((b,j)=>{const z=sens>0?j:n-1-j;b.style.clipPath=z<i||k>=n?'none':z>i?'inset(0 0 100% 0)':i%2?`inset(${Math.max(0,(y+20)/6.1)}% 0 0 0)`:`inset(0 0 ${Math.max(0,100-(y+40)/6.1)}% 0)`});return[-20+(sens>0?i:n-1-i)*w+48,k>=n?40:y,sens>0?48+k*w:48+(n-k)*w]},
doux=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t)},g=()=>{const q=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,-q.top/(q.height-innerHeight))),a=couche(U,(p-.25)/.0235,1),b=couche(B,(p-.5)/.0235,-1),d=p<.495?a:b;
r.style.transform=`translate(${d[0]}px,${d[1]}px)`;r.style.opacity=p<.235||p>.745?0:1;r.classList.toggle('blanc',p<.495);s.classList.toggle('range',p>=.75);const c=Math.min(1100,d[2]);s.style.setProperty('--cx',c+(672-c)*doux((p-.735)/.08))};addEventListener('scroll',()=>requestAnimationFrame(g),{passive:true});g()};
'''


def faire(d, F):
    f = police(d, "Syn", "syne", "400 800") + police(d, "Public", "public-sans", "100 900")
    photo(d, "hpeint_1", "peintre", F)
    photo(d, "hpeint_b", "nuancier", F)
    photo(d, "hpeint_0", "facade", F)
    t0 = next((t for t in TEINTES if t[0] == F.get("teinte")), TEINTES[0])
    css = f + CSS + f":root{{--mur:{t0[1]};--surmur:{t0[2]}}}" + '''
:root{--fond:#fbfaf8;--encre:#1c1a17;--acc:#1c1a17;--acctxt:#fff;--trait:#dedbd5;--titre:Syn,Arial,sans-serif;--corps:Public,Arial,sans-serif;--gt:800;--ls:-.045em;--ray:0;--foyer:#1c1a17;--cf:#1c1a17;--cb:var(--mur);--cbt:var(--surmur)}
.hero{padding:0;position:relative;overflow:hidden;background:var(--mur);color:var(--surmur);min-height:min(900px,calc(100svh - 108px));display:grid}.vague{position:absolute;inset:0;clip-path:circle(0 at var(--x,50%) var(--y,50%));pointer-events:none}.vague.va{animation:vague .64s cubic-bezier(.3,.1,.2,1) both}@keyframes vague{from{clip-path:circle(0 at var(--x) var(--y))}to{clip-path:circle(160vmax at var(--x) var(--y))}}
.hero .large{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:clamp(26px,4vw,56px);padding-block:clamp(34px,6vw,84px) clamp(30px,4vw,52px)}.hero h1{font-size:clamp(3rem,min(10.6vw,14.5svh),10.8rem);line-height:.88;letter-spacing:-.06em;max-width:10ch}.hero .bas{display:grid;grid-template-columns:1fr auto;gap:28px 60px;align-items:end}.hero .chapo{max-width:40ch;margin-bottom:22px}
.nu{border:0;padding:0;margin:0}.nu legend{font-weight:600;margin-bottom:12px;padding:0}.nu div{display:flex;gap:10px;flex-wrap:wrap}.nu label{position:relative;display:block;width:86px;background:#fff;color:#1c1a17;padding:0 0 8px;font-size:.875rem;font-weight:500;text-align:center;cursor:pointer;transition:transform .18s ease-out}.nu label:before{content:"";display:block;height:84px;background:var(--c);margin-bottom:8px}.nu input{position:absolute;opacity:0;width:100%;height:100%;inset:0;cursor:pointer}.nu input:checked+label{transform:translateY(-10px);box-shadow:0 14px 24px rgba(0,0,0,.28)}.nu input:focus-visible+label{outline:3px solid currentColor;outline-offset:3px}.nu span{position:relative;display:block}
.scene{background:#eceae6;overflow:clip}.mur{position:absolute;left:50%;transform:translateX(-50%);bottom:0;width:max(100vw,calc(100svh*1.667));height:auto;max-width:none;overflow:visible}.manchon{stroke:rgba(0,0,0,.28);stroke-width:3}.bande,.cou{fill:var(--mur);transition:fill .5s}.blanc .manchon{fill:#fbfaf6}.abri{transition:opacity .5s}.range .abri{opacity:0}.barre a:first-child{background:var(--mur);color:var(--surmur)}.scene .roul{transform-box:view-box}
.scene .etape{inline-size:fit-content;background:#fff;padding:22px 26px;grid-template-columns:1fr;max-width:440px;top:104px;right:auto;left:0}.scene .etape h2{font-size:clamp(1.9rem,3.6vw,3.1rem)}
.trav{display:grid;grid-template-columns:7fr 5fr;gap:clamp(28px,5vw,80px)}.trav .ph{aspect-ratio:3/2}.trav .b{margin-top:clamp(0px,8vw,130px);aspect-ratio:4/5}.liste{list-style:none;padding:0;margin-top:clamp(36px,5vw,72px);display:grid;grid-template-columns:1fr 1fr;gap:0 clamp(28px,5vw,80px)}.liste li{padding:24px 0 26px;border-top:8px solid var(--mur);transition:border-color .5s}.liste h3{font-size:clamp(1.6rem,2.7vw,2.4rem);letter-spacing:-.035em}.liste p{margin-top:8px;max-width:44ch}
.fac{padding:0;height:min(82vh,760px)}.fac .ph{height:100%}.nom,.tel{letter-spacing:-.05em}.tel{font-family:var(--corps);font-weight:700}.sect{background:var(--mur);color:var(--surmur);transition:background .5s}.sect .v{font:800 clamp(1.5rem,6.4vw,5.8rem)/1.02 var(--titre);letter-spacing:-.055em}
@media(max-width:800px){.hero{min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .bas{grid-template-columns:1fr;gap:18px}.nu div{gap:6px;display:grid;grid-template-columns:repeat(6,1fr)}.nu label{width:auto;font-size:0;padding:0}.nu label:before{height:52px;margin:0;border:3px solid #fff}.hero .chapo{margin-bottom:16px}.nom{font-size:1.08rem}.nom.long{font-size:.9rem}h2{font-size:clamp(1.6rem,8vw,2.1rem)}.liste h3{font-size:1.28rem}.cadre{transform:translate(-74px,140px)}.trav,.liste{grid-template-columns:1fr}.trav .b{margin:0;aspect-ratio:4/3}.mur{width:calc(100svh*1.667);transform:translateX(calc(var(--cx,672)/-1200*100%));bottom:66px}.scene .etape{left:0;right:0;top:88px;max-width:none;inline-size:auto;padding:16px 18px}}
'''
    li = "".join(f'<li data-r><h3>{t}</h3><p>{p}</p>{confirmer(c)}</li>' for t, p, c in services(F))
    nu = "".join(f'<span><input type="radio" name="teinte" id="t{i}" data-c="{c}" data-t="{t}"{" checked" if n == t0[0] else ""}><label for="t{i}" style="--c:{c}">{n}</label></span>' for i, (n, c, t) in enumerate(TEINTES))
    et = F.get("etapes") or [("On protège", "Le sol, les meubles, les fenêtres : rien ne doit être taché."), ("On prépare", "Reboucher, poncer, passer la sous-couche. C’est là que se joue le résultat."), ("On peint", "Bande après bande, sans reprise, dans la teinte que vous avez choisie."), ("On remet en place", "La pièce est rendue propre, prête à vivre.")]
    v = ", ".join(villes(F)) + "."
    corps = f'''
<section class="hero"><div class="vague" aria-hidden="true"></div><div class="large"><h1>{F.get("titre") or "Quelle couleur chez vous&nbsp;?"}</h1><div class="bas"><div><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div><fieldset class="nu"><legend>Choisissez, la page se repeint</legend><div>{nu}</div></fieldset></div></div></section>
{scene("chantier", "Une pièce repeinte", et, dessin(), 560)}
<section id="travaux"><div class="large"><div class="trav"><div><h2 data-r>Dedans, dehors, du sol au plafond.</h2><div class="ph" data-r>{im(d, "peintre", "Peintre de dos passant un rouleau jaune sur un mur", "(max-width:800px) 100vw, 56vw")}</div></div><div class="ph b" data-r>{im(d, "nuancier", "Nuancier ouvert et pinceau", "(max-width:800px) 100vw, 40vw")}</div></div>{legende(F, "peintre", "nuancier")}<ul class="liste">{li}</ul></div></section>
<section class="fac"><div class="ph">{im(d, "facade", "Façade blanche en cours de peinture, artisan sur une échelle")}</div></section>
<section class="sect" id="secteur"><div class="large"><p class="v" data-r>{v}</p><p class="chapo" data-r style="margin-top:26px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("chantier", "Le chantier"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Une pièce, une façade, un escalier&nbsp;?", "Donnez la surface et une photo : c’est assez pour un premier avis.", JS)
