"""Plomberie, chauffage. Signature : une maison en coupe qui se réchauffe pièce par pièce ; thermostat à tourner en haut de page."""
import random

from socle import CSS, E, confirmer, im, legende, page, photo, police, pose, scene, services, trait, villes

SIGNATURE = "Maison en coupe sous la neige : l’eau chaude avance dans les tuyaux et chaque pièce passe du bleu à l’orange ; thermostat réglable en haut de page."
MANQUE = "Photos d’installations réelles."


def radiateur(x, y, w, h, a):
    c = "".join(f'<rect x="{x + i * 13}" y="{y}" width="9" height="{h}" rx="4" fill="#fff" stroke="#8a4a2c" stroke-width="1.5"/>' for i in range(int(w // 13)))
    return pose(c, a)


def dessin():
    rg = random.Random(19)
    n = "".join(f'<circle class="ne" cx="{rg.uniform(0, 1200):.0f}" cy="{rg.uniform(-40, 640):.0f}" r="{rg.uniform(1.8, 4.6):.1f}" style="--v:{rg.uniform(5, 13):.1f}s;--r:-{rg.uniform(0, 12):.1f}s"/>' for _ in range(64))
    s = '<rect x="-600" y="616" width="2400" height="104" fill="#fff"/><path d="M-600 622q300 -26 620 -4t600 -2 620 2 560 -6v110H-600z" fill="#f6fafc"/>'
    s += '<path d="M330 300H930V616H330z" fill="#24323d"/><path d="M282 312L630 118L978 312z" fill="#33444f"/><path d="M356 300L630 148L904 300z" fill="#e9c98f"/>'
    s += "".join(f'<path d="M{384 + i * 41} 298q10 -18 20 0t20 0" stroke="#cf9f52" stroke-width="4" fill="none"/>' for i in range(12))
    s += '<path d="M268 314L630 112L992 314" fill="none" stroke="#fff" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/><rect x="792" y="128" width="42" height="92" fill="#33444f"/><rect x="786" y="118" width="54" height="16" rx="8" fill="#fff"/>'
    R = {"ch": (342, 312, 290, 138), "sb": (644, 312, 274, 138), "se": (342, 462, 372, 142), "ce": (726, 462, 192, 142)}
    chaud = {"se": .46, "ce": .40, "ch": .64, "sb": .80}
    for k, (x, y, w, h) in R.items():
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b4cbdb"/>' + pose(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffcf95"/>', chaud[k], "fo")
    # mobilier
    s += '<path d="M372 450v-34h104v34zM372 428v-40h12v40" fill="#3f5565"/><rect x="386" y="406" width="34" height="14" rx="6" fill="#fff"/><rect x="556" y="336" width="54" height="58" fill="#e8f1f6" stroke="#24323d" stroke-width="5"/>'
    s += '<path d="M676 450q-10 -40 14 -40h108q24 0 14 40z" fill="#fff"/><path d="M700 410v-46q0-14 14-14t14 14" fill="none" stroke="#24323d" stroke-width="6"/>'
    s += '<path d="M392 604v-46q0-12 12-12h150q12 0 12 12v46z" fill="#3f5565"/><rect x="600" y="488" width="84" height="66" fill="#e8f1f6" stroke="#24323d" stroke-width="5"/>'
    s += '<rect x="768" y="484" width="58" height="114" rx="16" fill="#fff" stroke="#24323d" stroke-width="5"/><path d="M784 520h26" stroke="#24323d" stroke-width="5"/>'
    # pompe à chaleur
    s += '<rect x="150" y="522" width="122" height="96" rx="7" fill="#f4f7f8" stroke="#24323d" stroke-width="5"/><circle cx="198" cy="570" r="34" fill="#24323d"/><g class="he"><path d="M198 570q-6 -26 8 -30q12 10 -8 30zM198 570q26 -6 30 8q-10 12 -30 -8zM198 570q6 26 -8 30q-12 -10 8 -30zM198 570q-26 6 -30 -8q10 -12 30 8z" fill="#c9d6dd"/></g><path d="M246 540v60M256 540v60" stroke="#24323d" stroke-width="3"/>'
    r, b = "#e4501f", "#2f7fbd"
    s += trait([(272, 556), (308, 556), (308, 610), (748, 610), (748, 500), (768, 500)], r, 7, .03) + trait([(768, 590), (738, 590), (738, 598), (320, 598), (320, 572), (272, 572)], b, 5, .16)
    s += trait([(590, 610), (590, 570)], r, 7, .32) + trait([(826, 510), (856, 510), (856, 456), (420, 456)], r, 7, .48) + trait([(520, 456), (520, 432)], r, 7, .58) + trait([(856, 456), (890, 456), (890, 432)], r, 7, .70)
    s += trait([(690, 584), (712, 584), (712, 598)], b, 5, .40) + trait([(546, 434), (546, 465), (846, 465), (846, 582), (826, 582)], b, 5, .64) + trait([(908, 428), (908, 465), (846, 465)], b, 5, .76)
    s += radiateur(580, 566, 118, 34, .42) + radiateur(486, 398, 66, 40, .62)
    s += pose("".join(f'<path d="M866 {338 + i * 15}h42" stroke="#fff" stroke-width="7" stroke-linecap="round"/>' for i in range(6)), .75)
    s += pose('<path d="M728 366q-5 12 0 20M718 366q-7 14 -4 24M738 366q-2 14 5 24" stroke="#2f7fbd" stroke-width="4" stroke-linecap="round" fill="none"/>', .87)
    return f'<svg class="coupe" viewBox="0 0 1200 720" aria-hidden="true">{s}<g>{n}</g></svg><p class="deg" aria-hidden="true"><b>12</b>°<small>dans la maison</small></p>'


JS = '''window.PROPRE=($,$$)=>{const h=$('.hero'),r=$('#th'),o=$('#tho'),m=()=>{const t=(r.value-15)/8;h.style.setProperty('--t',t);o.textContent=r.value+' °C';r.setAttribute('aria-valuetext',r.value+' degrés')};r.addEventListener('input',m);m();
const s=$('.scene'),b=$('.deg b'),g=()=>{const q=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,-q.top/(q.height-innerHeight)));const v=Math.round(12+7*Math.min(1,Math.max(0,(p-.3)/.56)));if(b.textContent!=v)b.textContent=v;s.style.setProperty('--p',p)};addEventListener('scroll',()=>requestAnimationFrame(g),{passive:true});g()};
'''


def faire(d, F):
    f = police(d, "Ret", "rethink-sans", "400 800")
    photo(d, "hchauf_h2", "salon", F)
    photo(d, "hchauf_2", "exterieur", F)
    photo(d, "wplancher", "sol", F)
    css = f + CSS + '''
:root{--fond:#f1f5f7;--encre:#1b2a35;--acc:#c23d12;--acctxt:#fff;--trait:#cfdae1;--titre:Ret,Arial,sans-serif;--corps:Ret,Arial,sans-serif;--gt:700;--ls:-.045em;--ray:14px;--foyer:#1f6da6;--cf:#c23d12;--cb:#fff;--cbt:#8d2a0b}
.hero{padding:0;position:relative;overflow:hidden;color:#fff;background:#1b2a35;min-height:min(880px,calc(100svh - 108px));display:grid;--t:.5}.hero .ph{position:absolute;inset:0}.hero .ph img{object-position:62% 50%}
.hero .ph:before,.hero .ph:after{content:"";position:absolute;inset:0;transition:opacity .25s}.hero .ph:before{z-index:1;background:#2b6f9e;mix-blend-mode:color;opacity:calc(1 - var(--t)*1.5)}.hero .ph:after{z-index:2;background:linear-gradient(90deg,rgba(14,24,32,.9),rgba(14,24,32,.5) 46%,rgba(14,24,32,.12)),linear-gradient(0deg,rgba(214,78,22,.4),rgba(214,78,22,.4));background-blend-mode:normal;opacity:calc(.82 + var(--t)*.18)}
.hero .large{position:relative;z-index:3;display:grid;grid-template-columns:1fr auto;gap:40px;align-items:end;padding-block:clamp(48px,8vw,110px) clamp(34px,5vw,64px)}.hero h1{font-size:clamp(3.6rem,10.6vw,10.4rem);line-height:.86;letter-spacing:-.065em;max-width:8ch}.hero .chapo{max-width:38ch;margin:26px 0}
.ther{width:250px;background:rgba(14,24,32,.72);border-radius:26px;padding:22px 24px 26px}.ther label{display:block;font-weight:600;font-size:1rem}.ther output{display:block;font:700 3.6rem/1.1 var(--titre);letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.ther input{appearance:none;-webkit-appearance:none;width:100%;height:48px;background:none;margin:0;cursor:pointer}.ther input::-webkit-slider-runnable-track{height:10px;border-radius:9px;background:linear-gradient(90deg,#6db6e6,#f3d9a4 50%,#f0662f)}.ther input::-moz-range-track{height:10px;border-radius:9px;background:linear-gradient(90deg,#6db6e6,#f3d9a4 50%,#f0662f)}.ther input::-webkit-slider-thumb{-webkit-appearance:none;width:34px;height:34px;margin-top:-12px;border-radius:50%;background:#fff;box-shadow:0 2px 8px rgba(0,0,0,.4)}.ther input::-moz-range-thumb{width:34px;height:34px;border:0;border-radius:50%;background:#fff}
.scene{background:#9db8c9;color:#12202a}.coupe{position:absolute;right:0;transform:translateX(16%);bottom:0;width:min(calc(92svh*1.667),92vw);height:auto;max-width:none;overflow:visible}
.ne{fill:#fff;animation:neige var(--v) linear var(--r) infinite}@keyframes neige{from{transform:translateY(-60px);opacity:0}12%{opacity:.95}88%{opacity:.95}to{transform:translateY(240px);opacity:0}}.he{transform-box:fill-box;transform-origin:center;animation:helice 2.4s linear infinite}@keyframes helice{to{transform:rotate(360deg)}}
.deg{position:absolute;z-index:2;left:max(20px,calc((100vw - 1240px)/2));top:44svh;font:700 clamp(5rem,13vw,12.4rem)/.9 var(--titre);letter-spacing:-.06em;font-variant-numeric:tabular-nums;color:color-mix(in oklab,#1c5f8e,#a8320c calc(clamp(0,(var(--p,0) - .3)/.56,1)*100%))}.deg small{display:block;font:600 clamp(1rem,1.5vw,1.3rem)/1.2 var(--corps);letter-spacing:0;color:#12202a}.etape{right:auto;top:max(104px,14svh);max-width:min(480px,36vw);grid-template-columns:1fr}.scene .etape h2{font-size:clamp(2.1rem,4.4vw,4.3rem)}
.met{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,6vw,96px);align-items:start}.met .ph{aspect-ratio:4/5;border-radius:22px;position:sticky;top:96px}.liste{list-style:none;padding:0}.liste li{padding:26px 0;border-top:1px solid #9fb3bf}.liste h3{font-size:clamp(1.8rem,3.4vw,3rem);letter-spacing:-.04em}.liste p{margin-top:8px;max-width:50ch}
.solb{padding:0;height:min(64vh,600px)}.solb .ph{height:100%}.sect .v{font:700 clamp(2.2rem,6.8vw,6rem)/1.02 var(--titre);letter-spacing:-.055em}
@media(max-width:800px){.hero{min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .large{grid-template-columns:1fr;gap:18px;padding-block:34px 24px}.hero .ph:after{background:linear-gradient(180deg,rgba(14,24,32,.3),rgba(14,24,32,.52) 40%,rgba(14,24,32,.62) 62%,rgba(14,24,32,.9)),linear-gradient(0deg,rgba(214,78,22,.2),rgba(214,78,22,.2))}.hero .chapo{margin:16px 0}.ther{width:100%;padding:12px 18px 6px;display:grid;grid-template-columns:1fr auto;align-items:center;gap:0 14px;border-radius:18px}.ther output{font-size:2rem}.ther input{grid-column:1/-1}.met{grid-template-columns:1fr}.met .ph{position:static;aspect-ratio:3/2}.coupe{right:auto;left:50%;width:142vw;bottom:calc(67px + clamp(0px,8svh - 14px,56px) + env(safe-area-inset-bottom));transform:translateX(-47%)}.scene .colle:after{content:"";position:absolute;left:0;right:0;bottom:0;height:calc(69px + clamp(0px,8svh - 14px,56px) + env(safe-area-inset-bottom));background:#f6fafc}.deg{top:clamp(202px,42svh - 66px,300px);right:auto;left:20px;font-size:clamp(4.4rem,24.5svh - 85px,7.6rem)}.scene .etape{right:0;top:86px;max-width:none}.scene .etape h2{font-size:2.3rem}}
'''
    li = "".join(f'<li data-r><h3>{t}</h3><p>{p}</p>{confirmer(c)}</li>' for t, p, c in services(F))
    et = F.get("etapes") or [("Dehors, il gèle", "La maison est froide. Il faut une chaleur régulière, et une facture qui reste raisonnable."), ("La chaleur se fabrique", "Une machine bien choisie, à la taille de la maison : ni trop petite, ni trop grande."), ("Elle circule", "Dans chaque tuyau, l’eau chaude part et l’eau tiède revient. Pièce après pièce."), ("Il fait bon", "Le séjour, la chambre, la salle de bains : partout la même douceur.")]
    v = ", ".join(villes(F)) + "."
    corps = f'''
<section class="hero"><div class="ph">{im(d, "salon", "Salon en bois chauffé par un poêle", tot=True)}</div><div class="large"><div><h1>{F.get("titre") or "Il fait bon chez vous."}</h1><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div><div class="ther"><label for="th">Réglez la pièce</label><output id="tho" for="th">19 °C</output><input id="th" type="range" min="15" max="23" value="19" step="1"></div></div></section>
{scene("maison", "Une maison se réchauffe", et, dessin(), 460)}
<section id="travaux"><div class="large met"><div><div class="ph" data-r>{im(d, "exterieur", "Unité extérieure de pompe à chaleur contre un mur en bois", "(max-width:800px) 100vw, 40vw")}</div>{legende(F, "exterieur")}</div><div><h2 data-r>De l’arrivée d’eau au dernier radiateur.</h2><ul class="liste">{li}</ul></div></div></section>
<section class="solb"><div class="ph">{im(d, "sol", "Tuyaux rouges d’un plancher chauffant avant la chape")}</div></section>
<section class="sect" id="secteur"><div class="large"><p class="v" data-r>{v}</p><p class="chapo" data-r style="margin-top:26px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("maison", "La chaleur"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Une installation à changer, une salle de bains à refaire&nbsp;?", "Une photo de l’installation actuelle et quelques mots suffisent pour commencer.", JS)
