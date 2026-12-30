"""Accueil plus court sur téléphone : part de la page publiée et écrit la proposition (à relancer après chaque retouche)."""
import re, sys
SRC, DST = sys.argv[1], sys.argv[2]
t = open(SRC, encoding='utf-8').read()
def un(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90]); t = t.replace(a, b)
# 0. liens directs /#contact, /#offres… : le défilement doux du navigateur était coupé par le calcul des animations
un('</title>', '''</title>
<script>
/* 30/12/2026 : arrivée par un lien direct (/#contact depuis une autre page). Le défilement doux de départ était interrompu par
   le calcul des animations : le visiteur restait en haut. Ici, arrivée immédiate, puis replacée une fois les animations prêtes. */
(function(){var h=document.documentElement,n=performance.getEntriesByType&&performance.getEntriesByType('navigation')[0],geste=false;
if(location.hash.length<2||(n&&n.type!=='navigate'))return;
h.style.scrollBehavior='auto';
['touchstart','wheel','keydown','pointerdown'].forEach(function(e){addEventListener(e,function(){geste=true},{once:true,passive:true})});
window.viser=function(){var e=null;try{e=document.getElementById(decodeURIComponent(location.hash.slice(1)))}catch(x){}if(e&&!geste){var y=0,p=e;while(p){y+=p.offsetTop;p=p.offsetParent}scrollTo({top:y-Math.max(0,84-parseFloat(getComputedStyle(e).paddingTop)),behavior:'instant'})}h.style.scrollBehavior=''};
setTimeout(function(){h.style.scrollBehavior=''},6000);
})();
</script>''')
i = t.index("ScrollTrigger.refresh();\n}\n</script>"); t = t[:i] + "ScrollTrigger.refresh();\nif(window.viser)viser();\n}\n</script>" + t[i+len("ScrollTrigger.refresh();\n}\n</script>"):]
if len(sys.argv) > 3: open(DST, 'w', encoding='utf-8').write(t); print('correction seule', len(t)); sys.exit()
# 1. la méthode passe après les prix et le conseil : même ordre que le menu (Démos, Offres, Méthode, Questions)
m = re.search(r'<section id="methode".*?</section>\n+', t, re.S); bloc = m.group(0); t = t.replace(bloc, '', 1)
c = re.search(r'<section id="conseil".*?</section>\n+', t, re.S); t = t[:c.end()] + bloc + t[c.end():]
# 2. garanties : repliées à l'arrivée sur téléphone, ouvertes partout ailleurs (et sans JavaScript)
un('<div class="garanties" id="garanties" data-in><h3>Vos garanties, noir sur blanc</h3><ul>', '<details class="garanties" id="garanties" open data-in><summary><h3>Vos garanties, noir sur blanc</h3></summary><ul>')
i = t.index('id="garanties"'); j = t.index('</ul></div>', i); t = t[:j] + '</ul></details>' + t[j+len('</ul></div>'):]
# 3. questions : six d'abord sur téléphone, les autres d'un toucher
for q in ('La démo est-elle vraiment gratuite et sans engagement ?', 'Y a-t-il des frais cachés ?', 'Le site m’appartient-il vraiment ?', 'Que se passe-t-il si j’arrête ?', 'Serai-je bien placé sur Google ?', 'Vous vous déplacez ? Et si je ne suis pas en Charente ?'):
    motif = '<details>(?=<summary>' + r'(?:\s|&nbsp;|\u00a0|\u202f)+'.join(map(re.escape, q.split())) + '</summary>)'
    t, nb = re.subn(motif, '<details data-cle>', t); assert nb == 1, (nb, q)
f0 = t.index('<section id="faq"'); f1 = t.index('</div></section>', f0); n = t[f0:f1].count('<details')
lire = f''' <button type="button" class="btn second faq-tout" id="faq-tout" hidden>Voir les {n} questions</button>
 <div class="lectures" role="navigation" aria-labelledby="lectures-titre"><h3 id="lectures-titre">À lire avant de choisir</h3>
  <a href="/site-internet-artisan/">Site internet pour artisan&nbsp;: le guide</a>
  <a href="/contrat-site-internet-artisan/">Contrat de site&nbsp;: 4 questions à poser avant de signer</a>
  <a href="/etude-sites-artisans-rge-france/">Étude&nbsp;: 57&nbsp;% des artisans RGE n’indiquent aucun site à eux</a>
  <a href="/facturation-electronique-artisans/"><span>Facturation électronique&nbsp;: le guide <span style="white-space:nowrap">2026-2027</span></span></a>
 </div>
'''
t = t[:f1] + lire + t[f1:]
k = t.index('</section>', f1) + len('</section>')
t = t[:k] + '''
<script>
/* téléphone (30/12) : garanties et questions repliées à l'arrivée ; tout s'ouvre d'un toucher, ou par le lien direct #garanties */
(function(){var g=document.getElementById('garanties'),f=document.getElementById('faq'),b=document.getElementById('faq-tout'),
petit=matchMedia('(max-width:820px)'),n=performance.getEntriesByType&&performance.getEntriesByType('navigation')[0],vu=false;
try{vu=!!(n&&n.type!=='navigate'&&sessionStorage.getItem('faq-tout'))}catch(x){}
function voulu(){return location.hash==='#garanties'}
function recalculer(){if(window.ScrollTrigger)ScrollTrigger.refresh()}
function regler(){var p=petit.matches;g.firstElementChild.tabIndex=p?0:-1;if(!p)g.open=true;f.classList.toggle('court',p&&!vu);b.hidden=!p||vu}
if(petit.matches&&!voulu())g.open=false;
regler();petit.addEventListener('change',function(){regler();recalculer()});
addEventListener('hashchange',function(){if(voulu())g.open=true});
g.addEventListener('toggle',function(){if(!petit.matches&&!g.open)g.open=true;recalculer()});
b.addEventListener('click',function(e){vu=true;try{sessionStorage.setItem('faq-tout','1')}catch(x){}regler();var s=f.querySelector('details:not([data-cle]) summary');if(s)s.focus({preventScroll:e.detail>0});recalculer()});
})();
</script>''' + t[k:]
# 4. méthode : cartes empilées sur grand écran, fil doré qui se trace sur téléphone
a = "gsap.utils.toArray('.etape').forEach(function(c,i,all){"
assert t.count(a) == 1; i = t.index(a); j = t.index('\n', i); ligne = t[i:j]
t = t[:i] + "ScrollTrigger.matchMedia({'(min-width:821px)':function(){" + ligne + "},\n '(max-width:820px)':function(){gsap.fromTo('.etapes-fil i',{scaleY:0},{scaleY:1,ease:'none',scrollTrigger:{trigger:'.etapes',start:'top 72%',end:'bottom 62%',scrub:.3}})}});" + t[j:]
un('<div class="etapes">', '<div class="etapes"><span class="etapes-fil" aria-hidden="true"><i></i></span>')
# 4 bis. engagements : le vrai chiffre d'emblée (le comptage affichait un instant « 9 jours » pour 14)
t = re.sub(r' data-compte="\d+"', '', t)
i = t.index("gsap.utils.toArray('[data-compte]')"); i = t.rindex('\n', 0, i); i = t.rindex('\n', 0, i); j = t.index('\n', t.index("gsap.utils.toArray('[data-compte]')")); t = t[:i] + t[j:]
# 5. styles
un('</head>', '''<style>
/* 30/12/2026 : accueil plus court sur téléphone (26 écrans avant), mêmes textes et mêmes prix */
.garanties>summary{padding:0;min-height:0;cursor:default;pointer-events:none}.garanties>summary::after{content:none}
.garanties>summary h3{margin:0 0 .9rem}
.etapes-fil{display:none}
section#methode{padding-top:0;scroll-margin-top:40px}html:not(.lenis) section#methode{scroll-margin-top:100px}.garanties{scroll-margin-top:84px}
.faq .faq-tout{display:flex;margin:1.2rem auto 0}.faq .faq-tout[hidden]{display:none}
.lectures{margin-top:2.6rem}.lectures h3{margin:0 0 .4rem}
.lectures a{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:52px;padding:.55rem 0;border-top:1px solid var(--trait-clair);color:var(--texte);text-decoration:none;font-weight:500;line-height:1.35}
.lectures a:last-child{border-bottom:1px solid var(--trait-clair)}
.lectures a::after{content:"";flex:none;width:.5rem;height:.5rem;border-right:2px solid var(--or-fonce);border-top:2px solid var(--or-fonce);transform:rotate(45deg);margin-right:.3rem}
@media (hover:hover) and (pointer:fine){.lectures a:hover{color:var(--or-fonce)}}
@media (max-width:820px){
 section.bloc{padding:58px 0}html:not(.lenis) section.bloc{scroll-margin-top:26px}
 .titre{margin-bottom:1.6rem}.titre .sur{margin-bottom:.6rem}.titre p{margin-top:.7rem;font-size:1.02rem}
 /* presse : la coupure à gauche, le texte à droite */
 .presse{padding:28px 0 0}
 .presse-carte{grid-template-columns:minmax(120px,36%) minmax(0,1fr);gap:1rem;align-items:start;justify-items:stretch;padding:1rem}
 .presse-image{width:auto}.presse-texte{gap:.55rem}.presse-texte h2{font-size:1.45rem;line-height:1.1}
 .presse-texte .sur{letter-spacing:.12em}
 .presse-texte blockquote{font-size:1.02rem;line-height:1.3;padding-left:.7rem}.presse-source{font-size:.84rem;line-height:1.4}
 .presse-actions{margin:0}.presse-actions a{font-size:.92rem;line-height:1.3}
 .presse-image .article-vignette{gap:.4rem}.article-loupe{padding:.4rem .8rem;font-size:.85rem}
 /* avant / après : même scène, un défilement plus court */
 .js .avant-apres{height:235vh;height:235svh}
 /* pourquoi : l'icône à gauche, le texte à droite ; les quatre métiers en bandeau */
 #pourquoi .titre{margin-bottom:1rem!important}
 .manifeste{font-size:1.42rem;line-height:1.25;max-width:none}
 .raisons{grid-template-columns:1fr;gap:0;margin-top:1.4rem}
 .raisons div{display:grid;grid-template-columns:30px minmax(0,1fr);column-gap:1rem;padding:.95rem 0}
 .raisons svg{grid-row:1/3;margin:.15rem 0 0;width:26px;height:26px}
 .raisons h3{font-size:1.4rem;margin-bottom:.2rem}.raisons p{font-size:.95rem;line-height:1.45}
 .galerie-metiers{grid-template-columns:repeat(4,1fr);gap:.5rem}
 .galerie-metiers figure,.galerie-metiers figure:nth-child(2),.galerie-metiers figure:nth-child(3){margin:0;border-radius:12px}
 .galerie-metiers figcaption{display:none}
 /* une démo en grand, les trois autres en fiches */
 .vitrine-piste{gap:.8rem}
 /* prix : le nom et le montant sur la même ligne */
 .prix{gap:.8rem}
 .carte.formule{padding:18px 20px;display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:1rem;align-items:baseline}
 .formule .montant{grid-column:2;grid-row:1;font-size:2.7rem;margin:0;white-space:nowrap}
 .formule .nom{grid-row:1;font-size:.82rem}
 .formule .mini,.formule .pour,.formule ul,.formule .btn{grid-column:1/-1}
 .formule .mini{margin:.15rem 0 0;text-align:right}
 .formule .pour{min-height:0;margin:.35rem 0 0}
 .formule ul{margin:.7rem 0 1rem;gap:.3rem}.formule li{font-size:.95rem}
 .formule .badge{left:20px}.carte.formule.vedette{margin-top:.55rem}
 .garanties{margin-top:.8rem;padding:0}
 .garanties>summary{padding:.95rem 3rem .95rem 1.2rem;cursor:pointer;pointer-events:auto}.garanties>summary::after{content:"+";top:.8rem}
 .garanties>summary h3{font-size:1.35rem;margin:0}.garanties>ul{padding:0 1.2rem 1.2rem}
 .options{display:block;margin-top:.8rem;background:var(--carte);border:1px solid var(--trait-clair);border-radius:var(--r);padding:.2rem 1.2rem}
 .options span{display:block;background:none;border:0;border-radius:0;padding:.7rem 0}.options span+span{border-top:1px solid var(--trait-clair)}
 .prestige-bloc{margin-top:.8rem;padding:1.6rem 1.3rem;gap:0}.prestige-bloc .maison{display:none}
 .prestige-bloc h3{font-size:1.9rem;margin:.5rem 0 .6rem}.prestige-bloc p{font-size:1rem}.clair .prestige-bloc .btn.second{margin-top:1.1rem}
 .note{margin-top:1rem;font-size:.8rem;line-height:1.5}
 /* conseil */
 .q{margin-bottom:1.1rem}.q p{margin-bottom:.5rem}
 /* méthode : un fil, quatre étapes */
 section#methode{scroll-margin-top:16px}html:not(.lenis) section#methode{scroll-margin-top:84px}
 .etapes{position:relative;gap:0}
 .etapes-fil{display:block;position:absolute;left:17px;top:18px;bottom:64px;width:2px;background:rgba(239,233,223,.12)}
 .etapes-fil i{display:block;width:100%;height:100%;background:var(--or);transform-origin:50% 0}
 .etape,.etape:nth-of-type(n){position:relative;top:auto;grid-template-columns:minmax(0,1fr) 84px;gap:1rem;align-items:center;padding:0 0 1.5rem 3.4rem;background:none;border:0;border-radius:0;box-shadow:none}
 .etape b{position:absolute;left:0;top:0;width:36px;height:36px;display:grid;place-items:center;margin:0;font-size:1.35rem;border-radius:50%;background:var(--encre);border:1px solid var(--or)}
 .etape h3{font-size:1.4rem;margin-bottom:.25rem}.etape p{font-size:.95rem;line-height:1.45}
 .etape figure{order:0;aspect-ratio:1;max-height:none;border-radius:14px}
 .etapes-fin{display:none}
 .etape:last-child::before{content:"";position:absolute;left:8px;top:36px;bottom:0;width:20px;background:var(--encre)}
 /* engagements : deux par ligne */
 .engagements{grid-template-columns:1fr 1fr;gap:1.4rem 1rem}.engagements div{padding-left:.9rem}
 .engagements b{font-size:1.75rem}.engagements p{font-size:.9rem;line-height:1.4}
 /* questions */
 .faq h3{margin:1.4rem 0 .6rem}.faq.titre{margin:0}
 #faq.court details:not([data-cle]),#faq.court .cadre>h3{display:none}
 .lectures h3{margin:0 0 .4rem}
 /* contact : le formulaire arrive plus tôt */
 .contact .cadre{gap:1.3rem}
 .coord{grid-template-columns:auto minmax(0,1fr);column-gap:1.4rem;row-gap:0;margin-top:1rem}
 .coord>*{padding:.6rem 0;gap:0}.coord svg{display:none}.coord>:last-child{grid-column:1/-1}
 .coord small{letter-spacing:.12em;font-size:.7rem}
 form{padding:18px;gap:11px}form label{gap:.28rem}form textarea{height:78px}
 /* pied de page */
 footer{padding:28px 0 104px}.signature{font-size:clamp(4rem,20vw,8rem);margin-bottom:1rem}
 .pied-liens{display:grid;grid-template-columns:1fr 1fr;column-gap:1.2rem}.pied-liens a{line-height:1.3;font-size:.87rem}
}
@media (max-width:560px){
 .demo:not(:first-child){grid-template-columns:92px minmax(0,1fr);gap:1.1rem;align-items:center;padding:14px}
 .demo:not(:first-child) .pc{display:none}
 .demo:not(:first-child) .mob{grid-area:1/1;margin:0;transform:none}
 .demo:not(:first-child) .mob img{aspect-ratio:560/1000}
 .demo:not(:first-child) .txt{grid-area:1/2;margin:0}
 .demo:not(:first-child) h3{font-size:1.35rem;margin:.25rem 0 .3rem}
 .demo:not(:first-child) p{font-size:.92rem;line-height:1.4}
 .demo .formule{letter-spacing:.12em}
 .demo .voir{margin-top:.4rem}
}
@media (max-width:360px){.etape,.etape:nth-of-type(n){grid-template-columns:minmax(0,1fr)}.etape figure{display:none}}
@media (prefers-reduced-motion:reduce) and (max-width:820px){.avant-apres{height:auto}.aa-scene{padding:58px 0}}
</style>
</head>''')
t = t.replace('.etape:nth-child(', '.etape:nth-of-type(')
open(DST, 'w', encoding='utf-8').write(t); print('écrit', len(t), 'questions', n)
