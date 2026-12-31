<script>
/* Le trajet d'une demande : tout avance avec le défilement, rien ne se joue tout seul. Sans JavaScript, les trois étapes se lisent l'une sous l'autre. */
(function(){
var s=document.querySelector('.trajet');if(!s)return;
var L=[].slice.call(s.querySelectorAll('.temps>li')),plan=s.querySelector('.plan'),bloc=plan.querySelector('.bloc'),t=s.querySelector('.temps'),prevu=false;
var j=document.createElement('div');j.className='jauge';j.setAttribute('aria-hidden','true');j.innerHTML='<i></i><i></i><i></i>';bloc.appendChild(j);
var J=[].slice.call(j.children);
var T=[].slice.call(s.querySelectorAll('[data-tape]')).map(function(e){var b=e.getAttribute('data-tape').split(' ');return{e:e,t:e.textContent,a:+b[0],b:+b[1],n:-1,l:L.findIndex(function(x){return x.contains(e)})}});
var D=[].slice.call(s.querySelectorAll('[data-des]')).map(function(e){return{e:e,a:+e.getAttribute('data-des'),l:L.findIndex(function(x){return x.contains(e)})}});
// Écran trop bas (petit téléphone, téléphone couché) : pas de scène, les étapes se suivent.
var largeur=0,vit=false;
function choix(){if(innerWidth===largeur)return;largeur=innerWidth;vit=innerHeight>=620;document.documentElement.classList.toggle('vit',vit);if(!vit)T.forEach(function(o){o.n=-1;o.e.textContent=o.t;o.e.classList.remove('ecrit')})}
function borne(x){return Math.max(0,Math.min(1,x))}
function mesure(){choix();if(!vit)return;var tete=t.getBoundingClientRect().top-plan.getBoundingClientRect().top;s.style.setProperty('--tete',tete+'px');
if(innerWidth<900)s.style.setProperty('--haut',Math.round(tete+Math.max.apply(null,L.map(function(e){return e.querySelector('.dit').offsetHeight}))+30)+'px');else s.style.removeProperty('--haut');maj()}
function maj(){prevu=false;if(!vit)return;
var r=s.getBoundingClientRect(),c=r.height-innerHeight,p=borne(-r.top/c),x=p*3.12,k=Math.min(2,Math.floor(x));
s.style.setProperty('--g',(p*2-1).toFixed(3));
L.forEach(function(e,i){e.classList.toggle('la',i===k);e.classList.toggle('passe',i<k);J[i].style.setProperty('--j',borne(x-i).toFixed(3))});
T.forEach(function(o){var q=borne(x-o.l),n=Math.round(o.t.length*borne((q-o.a)/(o.b-o.a)));if(n!==o.n){o.n=n;o.e.textContent=o.t.slice(0,n)}o.e.classList.toggle('ecrit',q>=o.a&&q<o.b)});
D.forEach(function(o){o.e.classList.toggle('oui',x-o.l>=o.a)});
var q3=borne((x-2)/.34);s.style.setProperty('--q3',(1-Math.pow(1-q3,3)).toFixed(3));s.style.setProperty('--o3',borne(q3*2).toFixed(3))}
function bouge(){if(!prevu){prevu=true;requestAnimationFrame(maj)}}
addEventListener('scroll',bouge,{passive:true});addEventListener('resize',mesure);addEventListener('load',mesure);
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(mesure);
mesure()})();
// Barre d'appel : visible quand ni les boutons du haut, ni la scène, ni la carte de contact ne sont à l'écran.
(function(){var b=document.querySelector('.barre-pro'),s=document.querySelector('.trajet'),c=document.getElementById('contact');if(!b||!s||!c)return;
document.documentElement.classList.add('js-pro');var p=false;
function v(){p=false;b.hidden=!(s.getBoundingClientRect().bottom<innerHeight*.6&&c.getBoundingClientRect().top>innerHeight*.75)}
addEventListener('scroll',function(){if(!p){p=true;requestAnimationFrame(v)}},{passive:true});addEventListener('resize',v);v()})();
</script>
