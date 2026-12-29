// DIG16, pages à lire (29/12/2026) : le sommaire indique la partie en cours de lecture (ordinateur). Sans JavaScript, il reste cliquable.
(function(){
 var l=[].slice.call(document.querySelectorAll('.sommaire a[href^="#"]'));if(!l.length||!('IntersectionObserver' in window))return;
 var t=l.map(function(a){return document.getElementById(a.hash.slice(1))}),f=0;
 function dire(){f=0;var h=innerHeight*.35,n=-1;t.forEach(function(e,i){if(e&&e.getBoundingClientRect().top<h)n=i});
  if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)n=t.length-1;
  l.forEach(function(a,i){i===n?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})}
 addEventListener('scroll',function(){if(!f)f=requestAnimationFrame(dire)},{passive:true});addEventListener('resize',dire);dire();
})();
