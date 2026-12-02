(function(){
  var $=function(i){return document.getElementById(i)};
  var t=$("testo"),modo=document.body.getAttribute("data-modo");
  var ES={dividere:"aiuola",contare:"Nel mezzo del cammin di nostra vita\nmi ritrovai per una selva oscura,\nché la diritta via era smarrita."};
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function parolaNodo(p){
    var s=el("span","pal");
    p.sillabe.forEach(function(x,i){if(i)s.appendChild(el("i","sep","·"));s.appendChild(el("span",null,x))});
    return s;
  }
  function agg(){
    var r=Sillabe.testo(t.value),ol=$("righe");ol.textContent="";
    var piene=r.righe.filter(function(v){return v.parole.length});
    $("totale").textContent=r.totale;
    $("etichetta").textContent=r.totale===1?"sillaba":"sillabe";
    if(modo==="dividere"){
      var tutte=[];piene.forEach(function(v){v.parole.forEach(function(p){if(p.n)tutte.push(p)})});
      $("altro").textContent=pl(tutte.length,"parola","parole");
      tutte.slice(0,400).forEach(function(p){
        var li=el("li"),n=el("span","pastille",String(p.n)),d=el("div","mots");
        d.appendChild(parolaNodo(p));d.appendChild(el("small","tipo",Sillabe.nome(p.n)));
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
    }else{
      $("altro").textContent=pl(r.parole,"parola","parole")+" · "+pl(piene.length,"riga","righe");
      piene.forEach(function(v){
        var li=el("li"),n=el("span","pastille",String(v.totale)),d=el("div","mots");
        v.parole.forEach(function(p){d.appendChild(parolaNodo(p))});
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
    }
    $("vuoto").hidden=piene.length>0;
  }
  t.addEventListener("input",agg);
  $("esempio").addEventListener("click",function(){t.value=ES[modo];agg();t.scrollIntoView({behavior:"smooth",block:"start"})});
  $("cancella").addEventListener("click",function(){t.value="";agg();t.focus()});
  // adresse « ?q=mot » : l'outil s'ouvre déjà rempli (liens des pages « syllabes d'un mot »)
  try{var q0=new URL(location.href).searchParams.get("q");if(q0&&!t.value)t.value=q0.slice(0,2000)}catch(e){}
  agg();
})();
