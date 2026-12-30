window.PROPRE=($,$$)=>{const R=document.documentElement,v=$('.vague');$$('.nu input').forEach(x=>x.addEventListener('change',()=>{const c=x.dataset.c,t=x.dataset.t,b=x.nextElementSibling.getBoundingClientRect(),h=$('.hero').getBoundingClientRect();v.style.setProperty('--x',b.left+b.width/2-h.left+'px');v.style.setProperty('--y',b.top+b.height/2-h.top+'px');v.style.background=c;v.classList.remove('va');void v.offsetWidth;v.classList.add('va');$('.hero').style.color=t;setTimeout(()=>{R.style.setProperty('--mur',c);R.style.setProperty('--surmur',t);v.classList.remove('va')},620)}));
const s=$('.scene'),r=$('.roul'),B=$$('.bande'),U=$$('.sous'),n=10,w=124,
/* une couche : k = nombre de bandes faites (0 à 10) ; sens -1 = la couleur repart de la droite, là où la sous-couche s'est arrêtée */
couche=(L,k,sens)=>{k=Math.min(n,Math.max(0,k));const i=Math.min(n-1,Math.floor(k)),f=Math.min(1,k-i),y=i%2?540-f*500:40+f*500;L.forEach((b,j)=>{const z=sens>0?j:n-1-j;b.style.clipPath=z<i||k>=n?'none':z>i?'inset(0 0 100% 0)':i%2?`inset(${Math.max(0,(y+20)/6.1)}% 0 0 0)`:`inset(0 0 ${Math.max(0,100-(y+40)/6.1)}% 0)`});return[-20+(sens>0?i:n-1-i)*w+48,k>=n?40:y,sens>0?48+k*w:48+(n-k)*w]},
doux=t=>{t=Math.min(1,Math.max(0,t));return t*t*(3-2*t)},g=()=>{const q=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,-q.top/(q.height-innerHeight))),a=couche(U,(p-.25)/.0235,1),b=couche(B,(p-.5)/.0235,-1),d=p<.495?a:b;
r.style.transform=`translate(${d[0]}px,${d[1]}px)`;r.style.opacity=p<.235||p>.745?0:1;r.classList.toggle('blanc',p<.495);s.classList.toggle('range',p>=.75);const c=Math.min(1100,d[2]);s.style.setProperty('--cx',c+(672-c)*doux((p-.735)/.08))};addEventListener('scroll',()=>requestAnimationFrame(g),{passive:true});g()};
document.documentElement.classList.add('js');
addEventListener('DOMContentLoaded',()=>{const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const b=$('.burger'),n=$('.tete nav');b.onclick=()=>{const o=n.classList.toggle('ouv');b.setAttribute('aria-expanded',o)};n.onclick=e=>{if(e.target.closest('a')){n.classList.remove('ouv');b.setAttribute('aria-expanded',false)}};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]'),c=a&&$(a.getAttribute('href'));if(c&&!matchMedia('(prefers-reduced-motion:reduce)').matches){e.preventDefault();c.scrollIntoView({behavior:'smooth'});c.tabIndex=-1;c.focus({preventScroll:true})}});
addEventListener('keydown',e=>{if(e.key==='Escape'&&n.classList.contains('ouv')){b.click();b.focus()}});
const ht=()=>{const s=document.documentElement.style,h=$('.tete').offsetHeight,m=$('.mention');s.setProperty('--ht',h+'px');s.setProperty('--haut',h+(m?m.offsetHeight:0)+'px')};ht();addEventListener('resize',ht);if(document.fonts)document.fonts.ready.then(ht);
const io=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vu');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});$$('[data-r]').forEach(e=>io.observe(e));
const sc=$('.scene');if(sc){const et=$$('.etape',sc),pi=$$('[data-a]',sc);let prevu=false;const maj=()=>{prevu=false;const r=sc.getBoundingClientRect(),p=Math.min(1,Math.max(0,-r.top/(r.height-innerHeight)));sc.style.setProperty('--p',p.toFixed(4));
const k=Math.min(et.length-1,Math.floor(p*et.length));et.forEach((x,i)=>x.classList.toggle('on',i===k));pi.forEach(x=>x.classList.toggle('pose',p>=+x.dataset.a))};
addEventListener('scroll',()=>{if(!prevu){prevu=true;requestAnimationFrame(maj)}},{passive:true});addEventListener('resize',maj);maj()}
if(window.PROPRE)PROPRE($,$$)});
/* DIG16, indication de défilement (30/12/2026).
   Le geste d'abord : sur téléphone, un pouce qui glisse et « Continuez avec le pouce » (demande de l'utilisateur).
   Retour de vrais visiteurs : sur téléphone, une scène qui reste fixe pendant qu'on descend passe pour une panne.
   Toute section « data-suite » affiche donc cette consigne ; l'anneau se remplit à chaque mouvement du pouce,
   le texte revient dès qu'on s'arrête, et un appui fait descendre. Réglages CSS, sur la page ou la section :
   --suite-fond, --suite-texte, --suite-acc, --suite-bas (distance du bas), --suite-x et --suite-tx (place à gauche ou à droite). data-suite=".8" : la pastille s'efface à 80 % de la scène.
   Sans JavaScript : rien ne s'affiche. */
(function(){
function lancer(){
var S=[].slice.call(document.querySelectorAll('[data-suite]'));if(!S.length||document.querySelector('.suite'))return;
// Sur téléphone et tablette, on parle du pouce ; avec une souris, de la page.
var doigt=matchMedia('(pointer: coarse)').matches;
var T=doigt?{fr:['Faites défiler avec le pouce','Continuez avec le pouce','L’image avance avec vous'],en:['Scroll with your thumb','Keep going with your thumb','The picture moves with you']}
:{fr:['Faites défiler la page','Continuez à faire défiler','L’image avance avec vous'],en:['Scroll down','Keep scrolling','The picture moves with you']};
var c=document.createElement('style');
c.textContent='.suite{position:fixed;left:var(--suite-x,50%);bottom:calc(var(--suite-bas,24px) + env(safe-area-inset-bottom,0px));z-index:29;display:flex;align-items:center;min-height:56px;max-width:calc(100vw - 24px);margin:0;padding:6px;border:0;border-radius:999px;background:var(--suite-fond,#111315);color:var(--suite-texte,#fff);font:600 1.0625rem/1.2 var(--suite-police,inherit);letter-spacing:0;text-align:left;text-transform:none;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.38),0 0 0 1px rgba(255,255,255,.16);opacity:0;visibility:hidden;transform:translate(var(--suite-tx,-50%),14px);transition:opacity .3s,transform .35s cubic-bezier(.2,.7,.2,1),visibility 0s .3s;-webkit-tap-highlight-color:transparent}'
+'.suite.la{opacity:1;visibility:visible;transform:translate(var(--suite-tx,-50%),0);transition-delay:0s}'
+'.suite svg{width:44px;height:44px;flex:none;display:block;overflow:visible}.suite circle{fill:none;stroke:currentColor;stroke-opacity:.26;stroke-width:3}.suite .fait{stroke:var(--suite-acc,#ffd25e);stroke-opacity:1;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transform:rotate(-90deg);transform-origin:20px 20px}'
+'.suite rect{fill:none;stroke:currentColor;stroke-width:2}.suite .doigt{fill:currentColor;animation:pouce 1.9s cubic-bezier(.4,0,.2,1) infinite}.suite .roue{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;animation:roue 1.6s ease-in-out infinite}'
+'@keyframes pouce{0%,12%{transform:translateY(5px)}58%,72%{transform:translateY(-4px)}100%{transform:translateY(5px)}}@keyframes roue{0%{transform:translateY(-1px)}60%{transform:translateY(6px)}100%{transform:translateY(-1px)}}'
+'.suite span{display:block;overflow:hidden;white-space:nowrap;max-width:300px;padding:0 16px 0 12px;transition:max-width .4s cubic-bezier(.2,.7,.2,1),opacity .25s,padding .4s}.suite small{display:block;font-size:.875rem;font-weight:500;opacity:.86}.suite small[hidden]{display:none}'
+'.suite.mini span{max-width:0;opacity:0;padding:0}.suite:focus-visible{outline:3px solid var(--suite-acc,#ffd25e);outline-offset:3px}@media print{.suite{display:none}}';
document.head.appendChild(c);
var b=document.createElement('button');b.type='button';b.className='suite';
b.innerHTML='<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18"/><circle class="fait" cx="20" cy="20" r="18" pathLength="1"/>'+(doigt?'<rect x="13.5" y="8.5" width="13" height="20" rx="3"/><path class="doigt" d="M20 18.4a3.3 3.3 0 0 1 3.3 3.3V34a14.6 14.6 0 0 1-6.6 0V21.7a3.3 3.3 0 0 1 3.3-3.3z"/>':'<rect x="13.5" y="9.5" width="13" height="21" rx="6.5"/><path class="roue" d="M20 14v3"/>')+'</svg><span><b></b><small></small></span>';
document.body.appendChild(b);
var anneau=b.querySelector('.fait'),titre=b.querySelector('b'),sous=b.querySelector('small');titre.style.fontWeight='inherit';
var cur=null,fin=1,vu=0,avant=scrollY,arret=true,attente,prevu=false;
function maj(){prevu=false;var h=innerHeight,y=scrollY,k=null,p=0,d=0;
S.forEach(function(s){var r=s.getBoundingClientRect(),o=r.height-h;if(o>h*.5&&r.top<h*.14&&r.bottom>=h-1){k=s;d=Math.max(0,-r.top);p=Math.min(1,d/o)}});
if(k){vu+=Math.abs(y-avant)/h;var t=T[document.documentElement.lang==='en'?'en':'fr'];
if(k!==cur){cur=k;fin=parseFloat(k.getAttribute('data-suite'))||.965;var g=getComputedStyle(k);[['bas','24px'],['x','50%'],['tx','-50%']].forEach(function(v){b.style.setProperty('--suite-'+v[0],g.getPropertyValue('--suite-'+v[0])||v[1])})}
var i=d<8&&vu<.2?0:1;if(titre.textContent!==t[i])titre.textContent=t[i];if(sous.textContent!==t[2])sous.textContent=t[2];sous.hidden=vu>3;
anneau.style.strokeDashoffset=1-Math.min(1,p/fin)}
avant=y;b.classList.toggle('la',!!k&&p<fin);b.classList.toggle('mini',!arret&&vu>1&&d>h*.6)}
function bouge(){arret=false;clearTimeout(attente);attente=setTimeout(function(){arret=true;maj()},1300);if(!prevu){prevu=true;requestAnimationFrame(maj)}}
addEventListener('scroll',bouge,{passive:true});addEventListener('resize',maj);
b.addEventListener('click',function(){scrollBy({top:innerHeight*.7,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})});
maj()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',lancer);else lancer();
})();

/* exemple public : aucun appel ni message ne part, on explique ce que ferait le bouton */
document.addEventListener('click',function(e){var a=e.target.closest('[data-essai]');if(!a)return;e.preventDefault();e.stopImmediatePropagation();var d=document.querySelector('.dit');d.textContent=a.dataset.essai==='tel'?'Sur votre site, ce bouton appelle votre entreprise. Ici, c’est un exemple : aucun appel ne part.':'Sur votre site, ce bouton vous envoie un message. Ici, c’est un exemple : rien ne part.';d.hidden=false;clearTimeout(d._t);d._t=setTimeout(function(){d.hidden=true},5200)},true);
