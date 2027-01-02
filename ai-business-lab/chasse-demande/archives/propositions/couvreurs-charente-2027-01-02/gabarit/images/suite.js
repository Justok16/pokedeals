/* DIG16, indication de défilement (30/12/2026).
   Le geste d'abord : sur téléphone, un pouce qui glisse et « Continuez avec le pouce » (demande de l'utilisateur).
   Retour de vrais visiteurs : sur téléphone, une scène qui reste fixe pendant qu'on descend passe pour une panne.
   Toute section « data-suite » affiche donc cette consigne ; l'anneau se remplit à chaque mouvement du pouce,
   le texte revient dès qu'on s'arrête, et un appui fait descendre. Réglages CSS, sur la page ou la section :
   --suite-fond, --suite-texte, --suite-acc, --suite-bas (distance du bas), --suite-x et --suite-tx (place à gauche ou à droite). data-suite=".8" : la pastille s'efface à 80 % de la scène.
   data-suite-haut=".34" : la consigne s'affiche dès que la scène commence dans le tiers haut de l'écran (en-tête haut).
   Le pouce bouge 3 fois (moins de 5 s), puis repart à chaque arrêt du défilement.
   Sans JavaScript : rien ne s'affiche. */
(function(){
function lancer(){
var S=[].slice.call(document.querySelectorAll('[data-suite]'));if(!S.length||document.querySelector('.suite'))return;
// Sur téléphone et tablette, on parle du pouce ; avec une souris, de la page.
var doigt=matchMedia('(pointer: coarse)').matches;
var T=doigt?{fr:['Faites défiler avec le pouce','Continuez avec le pouce','L’image avance avec vous'],en:['Scroll with your thumb','Keep going with your thumb','The picture moves with you']}
:{fr:['Faites défiler la page','Continuez à faire défiler','L’image avance avec vous'],en:['Scroll down','Keep scrolling','The picture moves with you']};
var c=document.createElement('style');
c.textContent='.suite{position:fixed;left:var(--suite-x,50%);bottom:calc(var(--suite-bas,24px) + env(safe-area-inset-bottom,0px));z-index:29;display:flex;align-items:center;min-height:56px;max-width:calc(100vw - 24px);margin:0;padding:6px;border:0;border-radius:999px;background:var(--suite-fond,#111315);color:var(--suite-texte,#fff);font:600 17px/1.2 var(--suite-police,inherit);letter-spacing:0;text-align:left;text-transform:none;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.38),0 0 0 1px rgba(255,255,255,.16);opacity:0;visibility:hidden;transform:translate(var(--suite-tx,-50%),14px);transition:opacity .3s,transform .35s cubic-bezier(.2,.7,.2,1),visibility 0s .3s;-webkit-tap-highlight-color:transparent}'
+'.suite.la{opacity:1;visibility:visible;transform:translate(var(--suite-tx,-50%),0);transition-delay:0s}'
+'.suite svg{width:44px;height:44px;flex:none;display:block;overflow:visible}.suite circle{fill:none;stroke:currentColor;stroke-opacity:.26;stroke-width:3}.suite .fait{stroke:var(--suite-acc,#ffd25e);stroke-opacity:1;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transform:rotate(-90deg);transform-origin:20px 20px}'
+'.suite rect{fill:none;stroke:currentColor;stroke-width:2}.suite .doigt{fill:currentColor;animation:pouce 1.6s cubic-bezier(.4,0,.2,1) 3}.suite .roue{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;animation:roue 1.6s ease-in-out 3}'
+'@keyframes pouce{0%,12%{transform:translateY(5px)}58%,72%{transform:translateY(-4px)}100%{transform:translateY(5px)}}@keyframes roue{0%{transform:translateY(-1px)}60%{transform:translateY(6px)}100%{transform:translateY(-1px)}}'
+'.suite span{display:block;overflow:hidden;white-space:nowrap;max-width:300px;padding:0 16px 0 12px;transition:max-width .4s cubic-bezier(.2,.7,.2,1),opacity .25s,padding .4s}.suite small{display:block;font-size:14px;font-weight:500;opacity:.86}.suite small[hidden]{display:none}'
+'.suite.mini .doigt,.suite.mini .roue{animation:none}.suite.mini span{max-width:0;opacity:0;padding:0}.suite:focus-visible{outline:3px solid var(--suite-acc,#ffd25e);outline-offset:3px}@media print{.suite{display:none}}';
document.head.appendChild(c);
var b=document.createElement('button');b.type='button';b.className='suite';
b.innerHTML='<svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18"/><circle class="fait" cx="20" cy="20" r="18" pathLength="1"/>'+(doigt?'<rect x="13.5" y="8.5" width="13" height="20" rx="3"/><path class="doigt" d="M20 18.4a3.3 3.3 0 0 1 3.3 3.3V34a14.6 14.6 0 0 1-6.6 0V21.7a3.3 3.3 0 0 1 3.3-3.3z"/>':'<rect x="13.5" y="9.5" width="13" height="21" rx="6.5"/><path class="roue" d="M20 14v3"/>')+'</svg><span><b></b><small></small></span>';
document.body.appendChild(b);
var anneau=b.querySelector('.fait'),titre=b.querySelector('b'),sous=b.querySelector('small');titre.style.fontWeight='inherit';
var cur=null,fin=1,vu=0,avant=scrollY,arret=true,attente,prevu=false;
function maj(){prevu=false;var h=innerHeight,y=scrollY,k=null,p=0,d=0;
S.forEach(function(s){if(!s.hasAttribute('data-suite'))return;var r=s.getBoundingClientRect(),o=r.height-h;if(o>h*.5&&r.top<h*(parseFloat(s.getAttribute('data-suite-haut'))||.14)&&r.bottom>=h-1){k=s;d=Math.max(0,-r.top);p=Math.min(1,d/o)}});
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
