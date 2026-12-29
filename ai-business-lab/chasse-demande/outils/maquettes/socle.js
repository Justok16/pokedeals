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
