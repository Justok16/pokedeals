"""Électricité. Signature : un vrai interrupteur allume la page ; puis la nuit tombe et la maison s'éclaire fenêtre après fenêtre."""
import random

from socle import CSS, E, confirmer, im, legende, page, photo, police, pose, scene, services, trait, villes

SIGNATURE = "Un interrupteur allume le haut de page ; au défilement, la nuit tombe et la maison s’éclaire circuit par circuit."
MANQUE = "Photos de chantier : tableau et ampoules sont des illustrations."


def dessin():
    rg = random.Random(50)
    s = "".join(f'<circle cx="{rg.uniform(-500, 1700):.0f}" cy="{rg.uniform(-260, 190):.0f}" r="{rg.uniform(1, 2.6):.1f}" fill="#fff"/>' for _ in range(110))
    s = pose(s + '<circle cx="1010" cy="60" r="34" fill="#fdf3cf"/><circle cx="996" cy="52" r="32" fill="#15224a"/>', .62, "fo")
    s += '<path d="M-600 560q300 -70 620 -30t620 -10 620 0 560 10v210H-600z" fill="#7fa48b"/>' + pose('<path d="M-600 560q300 -70 620 -30t620 -10 620 0 560 10v210H-600z" fill="#152a3a"/>', .46, "fo")
    # maison
    s += '<path d="M300 268H800V580H300z" fill="#fbf7ee"/><path d="M800 372H1030V580H800z" fill="#efe8da"/><path d="M262 278L550 96L838 278z" fill="#b1493b"/><path d="M788 378L816 322H1040L1062 378z" fill="#b1493b"/><rect x="662" y="118" width="44" height="86" fill="#d8cdb8"/>'
    s += pose('<path d="M300 268H800V580H300z" fill="#39466e"/><path d="M800 372H1030V580H800z" fill="#303c61"/><path d="M262 278L550 96L838 278z" fill="#4a2f45"/><path d="M788 378L816 322H1040L1062 378z" fill="#432a3f"/><rect x="662" y="118" width="44" height="86" fill="#333e62"/>', .46, "fo")
    F_ = [(352, 306, 84, 96, .50), (508, 306, 84, 96, .56), (664, 306, 84, 96, .59), (352, 446, 108, 96, .53), (508, 182, 84, 58, .65)]
    for x, y, w, h, a in F_:
        s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7fa0bb"/>' + pose(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffd25e"/><ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w * 1.15}" ry="{h * 1.05}" fill="url(#halo)"/>', a, "fo")
        s += f'<path d="M{x + w / 2} {y}v{h}M{x} {y + h / 2}h{w}" stroke="#fff" stroke-width="6"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="9"/>'
    s += '<rect x="586" y="436" width="76" height="144" fill="#1f45d6"/><circle cx="650" cy="512" r="5" fill="#ffd25e"/><rect x="850" y="430" width="146" height="150" fill="#dfe5ec"/><path d="M850 460h146M850 490h146M850 520h146M850 550h146" stroke="#b9c3ce" stroke-width="3"/>'
    s += '<path d="M616 414h16v14h-16z" fill="#24304f"/>' + pose('<circle cx="624" cy="428" r="9" fill="#ffd25e"/><path d="M624 424L540 580H708z" fill="url(#cone)"/>', .74, "fo")
    # poteau, coffret, borne
    s += '<path d="M120 580V150M92 176h56" stroke="#5a4a3c" stroke-width="13" stroke-linecap="round"/><rect x="306" y="484" width="30" height="50" rx="4" fill="#24304f"/><rect x="1008" y="470" width="24" height="60" rx="6" fill="#24304f"/>' + pose('<circle cx="1020" cy="484" r="5" fill="#74f0a7"/>', .78, "fo")
    c = "#1f45d6"
    s += trait([(120, 176), (206, 216), (290, 228), (290, 509), (306, 509)], "#24304f", 5, .02)
    # un départ de tableau par usage ; la recharge de la voiture a sa propre ligne, enterrée
    for i, p in enumerate([[(315, 484), (315, 411), (394, 411), (394, 402)], [(315, 534), (315, 562), (406, 562), (406, 542)], [(321, 484), (321, 418), (550, 418), (550, 402)], [(327, 484), (327, 425), (706, 425), (706, 402)], [(309, 484), (309, 291), (550, 291), (550, 240)], [(333, 484), (333, 432), (616, 432)], [(326, 534), (326, 596), (1020, 596), (1020, 530)]]):
        s += trait(p, c, 4.4, .08 + i * .05)
    for i, x in enumerate((170, 236, 1090, 1160)):
        s += f'<path d="M{x} 590v-34" stroke="#24304f" stroke-width="6"/><path d="M{x - 9} 556h18l-4 -12h-10z" fill="#24304f"/>' + pose(f'<ellipse cx="{x}" cy="590" rx="42" ry="13" fill="#ffd25e" opacity=".55"/><circle cx="{x}" cy="552" r="6" fill="#ffd25e"/>', .80 + i * .025, "fo")
    s += '<path d="M590 580h68l60 150H520z" fill="#d9cfbd" opacity=".75"/>'
    return f'<svg class="nuit" viewBox="0 0 1200 700" aria-hidden="true"><defs><radialGradient id="halo"><stop offset="0" stop-color="#ffd25e" stop-opacity=".5"/><stop offset="1" stop-color="#ffd25e" stop-opacity="0"/></radialGradient><linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd25e" stop-opacity=".8"/><stop offset="1" stop-color="#ffd25e" stop-opacity="0"/></linearGradient></defs>{s}</svg>'


JS = '''window.PROPRE=($,$$)=>{const h=$('.hero'),i=$('.inter');const m=o=>{h.classList.toggle('allume',o);i.setAttribute('aria-checked',o)};i.onclick=()=>m(!h.classList.contains('allume'));
const s=$('.scene'),g=()=>{const q=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,-q.top/(q.height-innerHeight)));s.style.setProperty('--p',p);s.classList.toggle('soir',p>=.46);s.classList.toggle('crepuscule',p>=.22)};addEventListener('scroll',()=>requestAnimationFrame(g),{passive:true});g()};
'''


def faire(d, F):
    f = police(d, "Out", "outfit", "100 900")
    photo(d, "helec_b", "ampoules", F)
    photo(d, "helec_1", "tableau", F)
    photo(d, "helec_4", "fils", F)
    css = f + CSS + '''
:root{--fond:#eef3fa;--encre:#121c3c;--acc:#1f45d6;--acctxt:#fff;--trait:#cbd6e8;--titre:Out,Arial,sans-serif;--corps:Out,Arial,sans-serif;--gt:600;--ls:-.045em;--ray:12px;--foyer:#1f45d6;--cf:#1f45d6;--cb:#ffd25e;--cbt:#121c3c}
.hero{padding:0;position:relative;overflow:hidden;color:#fff;background:#0b1230;min-height:min(880px,calc(100svh - 108px));display:grid}.hero .ph{position:absolute;inset:0;filter:brightness(.16) saturate(.4);transition:filter .5s ease-out}.hero.allume .ph{filter:none;animation:grille .55s steps(1)}@keyframes grille{0%{filter:brightness(.2)}18%{filter:brightness(1.25)}30%{filter:brightness(.35)}48%{filter:brightness(1.1)}60%{filter:brightness(.7)}100%{filter:none}}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(0deg,rgba(11,18,48,.92),rgba(11,18,48,.25) 62%,rgba(11,18,48,.5))}.hero .large{position:relative;z-index:2;display:grid;grid-template-columns:1fr auto;gap:40px;align-items:end;padding-block:clamp(48px,8vw,110px) clamp(36px,5vw,68px)}
.hero h1{font-size:clamp(3.7rem,11.4vw,11.4rem);line-height:.86;letter-spacing:-.065em;max-width:8ch}.hero .chapo{max-width:38ch;margin:26px 0}.hero .bt{background:#ffd25e;color:#121c3c}
.inter{display:block;width:172px;height:172px;border:0;border-radius:24px;padding:22px;background:linear-gradient(160deg,#fff,#dfe5ec);box-shadow:0 24px 60px rgba(0,0,0,.5),inset 0 0 0 1px #fff}.inter i{display:block;height:100%;border-radius:12px;background:linear-gradient(180deg,#d2dae3,#fff 60%);box-shadow:inset 0 9px 14px rgba(18,28,60,.24),0 2px 0 #fff;position:relative;transition:background .2s}.inter i:after{content:"";position:absolute;left:50%;top:16px;width:9px;height:9px;margin-left:-4px;border-radius:50%;background:#e2542c;box-shadow:0 0 10px #e2542c}
.inter[aria-checked=true] i{background:linear-gradient(0deg,#d2dae3,#fff 60%);box-shadow:inset 0 -9px 14px rgba(18,28,60,.24)}.inter[aria-checked=true] i:after{background:#9aa6b5;box-shadow:none}.ig{text-align:center}.ig p{margin-top:12px;font-weight:500}
.scene{background:#bcd8ee;transition:background 1s}.scene.crepuscule{background:#e8b48d}.scene.soir{background:#15224a;color:#fff}.scene .etapes{transition:color .6s}.scene.soir .etape{background:linear-gradient(#15224a 86%,rgba(21,34,74,0));padding-bottom:26px}.nuit{position:absolute;left:50%;transform:translateX(-50%);bottom:0;width:calc(86svh*1.714);height:auto;max-width:none;overflow:visible}
.met{display:grid;grid-template-columns:repeat(12,1fr);gap:clamp(18px,2.4vw,34px);align-items:start}.met .tb{grid-column:1/8;aspect-ratio:4/3;border-radius:18px}.met .fl{grid-column:8/13;aspect-ratio:3/4;border-radius:18px;margin-top:clamp(0px,9vw,140px)}.met h2{grid-column:1/13;margin:0 0 .3em}
.liste{list-style:none;padding:0;margin-top:clamp(40px,6vw,88px);counter-reset:c}.liste li{display:grid;grid-template-columns:5fr 6fr;gap:8px 40px;padding:26px 0;border-top:2px solid var(--encre);align-items:baseline}.liste h3{font-size:clamp(1.9rem,4vw,3.6rem);letter-spacing:-.05em}
.sect{background:#ffd25e;color:#121c3c}.sect .v{font:600 clamp(2.3rem,7.2vw,6.4rem)/1 var(--titre);letter-spacing:-.06em}
@media(max-width:800px){.hero{min-height:calc(100svh - var(--haut,127px) - 67px - env(safe-area-inset-bottom))}.hero .large{grid-template-columns:1fr;gap:20px;padding-block:32px 24px}.hero h1{font-size:clamp(3.4rem,17vw,5rem)}.hero .chapo{margin:16px 0}.ig{display:flex;align-items:center;gap:16px;text-align:left}.ig p{margin:0}.inter{width:92px;height:92px;padding:11px;border-radius:16px;flex:none}.met .tb,.met .fl{grid-column:1/13;margin:0;aspect-ratio:4/3}.liste li{grid-template-columns:1fr}.nuit{width:max(168vw,calc(52svh*1.714));bottom:calc(66px + env(safe-area-inset-bottom));transform:translateX(calc(-27% - clamp(0,var(--p,0)/.26,1)*19% - clamp(0,(var(--p,0) - .7)/.2,1)*21%))}}
'''
    li = "".join(f'<li data-r><h3>{t}</h3><div><p>{p}</p>{confirmer(c)}</div></li>' for t, p, c in services(F))
    et = F.get("etapes") or [("Tout part du tableau", "C’est lui qui protège la maison et ceux qui l’habitent."), ("Puis les circuits", "Chaque usage a le sien, protégé au tableau, caché dans les murs."), ("La nuit tombe", "Une pièce, puis l’autre : la lumière arrive là où vous vivez."), ("Dehors aussi", "L’entrée, l’allée, la recharge de la voiture.")]
    v = ", ".join(villes(F)) + "."
    corps = f'''
<section class="hero allume"><div class="ph">{im(d, "ampoules", "Ampoules suspendues devant un mur de briques", tot=True)}</div><div class="large"><div><h1>{F.get("titre") or "Et la lumière reste."}</h1><p class="chapo">{E(F["chapo"])}</p><a class="bt" href="#contact">Demander un devis</a></div><div class="ig"><button type="button" class="inter" role="switch" aria-checked="true" aria-label="Lumière du haut de page"><i></i></button><p>Appuyez pour voir</p></div></div></section>
{scene("maison", "La nuit tombe, la maison s’éclaire", et, dessin(), 460)}
<section id="travaux"><div class="large"><div class="met"><h2 data-r>Du tableau à la dernière prise.</h2><div class="ph tb" data-r>{im(d, "tableau", "Contrôle d’un tableau électrique avec des gants isolants", "(max-width:800px) 100vw, 58vw")}</div><div class="ph fl" data-r>{im(d, "fils", "Main gantée tenant des fils dénudés", "(max-width:800px) 100vw, 40vw")}</div></div>{legende(F, "tableau", "fils")}<ul class="liste">{li}</ul></div></section>
<section class="sect" id="secteur"><div class="large"><p class="v" data-r>{v}</p><p class="chapo" data-r style="margin-top:26px">{E(F["zone_texte"])}</p></div></section>'''
    page(d, F, css, [("maison", "La maison"), ("travaux", "Travaux"), ("secteur", "Secteur")], corps, "Un tableau à refaire, une pièce à équiper&nbsp;?", "Une photo du tableau et la liste de vos besoins : c’est déjà un bon début.", JS)
