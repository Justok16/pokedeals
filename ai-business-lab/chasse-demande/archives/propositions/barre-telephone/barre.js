/* DIG16, barre « Appeler / Démo gratuite » des pages à lire, sur téléphone (30/12/2026).
   Constat : sept pages se lisaient sur 5 à 10 écrans sans un seul bouton pour joindre DIG16.
   Elle n'apparaît qu'après le premier écran et s'efface dès qu'un autre bouton « démo » ou « appeler » est visible,
   pendant les scènes à faire défiler au pouce (data-suite), quand on écrit dans un champ et au bas de page.
   Sans JavaScript : rien ne s'affiche, les boutons de la page restent. */
(function(){
if(document.getElementById('barre')||!('IntersectionObserver' in window))return;
var c=document.createElement('style');
c.textContent='.barre{display:none}@media (max-width:820px){html{scroll-padding-bottom:90px}.barre{display:flex;position:fixed;left:12px;right:12px;bottom:max(12px,env(safe-area-inset-bottom));z-index:60;gap:6px;max-width:460px;margin:auto;padding:6px;border-radius:999px;background:#0f0e0c;border:1px solid rgba(239,233,223,.16);box-shadow:0 14px 34px rgba(0,0,0,.34);transition:opacity .22s cubic-bezier(.22,1,.36,1),transform .22s cubic-bezier(.22,1,.36,1),visibility .22s}'
+'.barre a{flex:1 1 0;min-width:0;display:flex;align-items:center;justify-content:center;min-height:48px;padding:.5rem .8rem;border-radius:999px;font-size:1rem;font-weight:500;line-height:1.2;text-align:center;text-decoration:none;color:#efe9df;-webkit-tap-highlight-color:transparent}'
+'.barre a+a{background:#c8a46e;color:#14110d;flex-grow:1.25}.barre a:active{transform:scale(.97)}.barre a:focus-visible{outline:2px solid #efe9df;outline-offset:2px}'
+'.barre.cache{opacity:0;visibility:hidden;transform:translateY(18px)}}@media (prefers-reduced-motion:reduce){.barre{transition:none}}@media print{.barre{display:none!important}}';
document.head.appendChild(c);
var b=document.createElement('div');b.className='barre cache';b.id='barre';b.setAttribute('role','navigation');b.setAttribute('aria-label','Me joindre');
b.innerHTML='<a href="tel:+33687910214">Appeler</a><a href="/#contact">Démo gratuite</a>';
document.body.appendChild(b);
var vus=new Set(),saisie=false,passe=false;
function dire(){b.classList.toggle('cache',!passe||saisie||vus.size>0)}
var o=new IntersectionObserver(function(l){l.forEach(function(x){x.isIntersecting?vus.add(x.target):vus.delete(x.target)});dire()});
[].forEach.call(document.querySelectorAll('a[href$="#contact"],a[href^="tel:"],a[href^="mailto:"],[data-suite],body>footer,dialog'),function(e){if(!b.contains(e))o.observe(e)});
addEventListener('scroll',function(){var p=scrollY>innerHeight*.6;if(p!==passe){passe=p;dire()}},{passive:true});
document.addEventListener('focusin',function(e){saisie=e.target.matches('textarea,input:not([type=checkbox]):not([type=radio]):not([type=button]):not([type=submit])');dire()});
document.addEventListener('focusout',function(){saisie=false;dire()});
passe=scrollY>innerHeight*.6;dire();
})();
