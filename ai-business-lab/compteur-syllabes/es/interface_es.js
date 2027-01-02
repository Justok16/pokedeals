(function(){
  var $=function(i){return document.getElementById(i)};
  var t=$("texto"),modo=document.body.getAttribute("data-modo");
  var NOMBRES={2:"bisílabo",3:"trisílabo",4:"tetrasílabo",5:"pentasílabo",6:"hexasílabo",7:"heptasílabo",8:"octosílabo",9:"eneasílabo",10:"decasílabo",11:"endecasílabo",12:"dodecasílabo",13:"tridecasílabo",14:"alejandrino"};
  var EJ={separar:"murciélago",contar:"Caminante, son tus huellas\nel camino y nada más;\ncaminante, no hay camino,\nse hace camino al andar.",metrica:"Volverán las oscuras golondrinas\nen tu balcón sus nidos a colgar,\ny otra vez con el ala a sus cristales\njugando llamarán."};
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function tonicaIdx(sil){
    var i,n=sil.length;for(i=0;i<n;i++)if(/[áéíóúÁÉÍÓÚ]/.test(sil[i]))return i;
    var tp=Silabas.tipo(sil);return tp==="aguda"?n-1:tp==="llana"?n-2:n-3;
  }
  function palabraNodo(p,conTonica){
    var s=el("span","pal");
    p.silabas.forEach(function(x,i){
      if(i)s.appendChild(el("i","sep","·"));
      var b=el(conTonica&&i===tonicaIdx(p.silabas)&&p.silabas.length>1?"strong":"span",null,x);s.appendChild(b);
    });
    return s;
  }
  function maj(){
    var r=Silabas.texto(t.value),ol=$("lineas");ol.textContent="";
    var llenos=r.versos.filter(function(v){return v.palabras.length});
    if(modo==="separar"){
      var todas=[];llenos.forEach(function(v){v.palabras.forEach(function(p){todas.push(p)})});
      $("total").textContent=todas.length===1?todas[0].silabas.length:r.gramaticales;
      $("rotulo").textContent=r.gramaticales===1?"sílaba":"sílabas";
      $("menus").textContent=pl(r.palabras,"palabra","palabras");
      todas.slice(0,400).forEach(function(p){
        var li=el("li"),n=el("span","pastille",String(p.silabas.length)),d=el("div","mots");
        d.appendChild(palabraNodo(p,true));
        d.appendChild(el("small","tipo",p.silabas.length>1?Silabas.tipo(p.silabas):"monosílaba"));
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
    }else{
      var met=modo==="metrica";
      $("total").textContent=met?r.metricas:r.gramaticales;
      $("rotulo").textContent=met?"sílabas métricas":(r.gramaticales===1?"sílaba":"sílabas");
      $("menus").textContent=pl(r.palabras,"palabra","palabras")+" · "+pl(llenos.length,met?"verso":"línea",met?"versos":"líneas");
      llenos.forEach(function(v){
        var li=el("li"),n=el("span","pastille",String(met?v.metricas:v.gramaticales)),d=el("div","mots");
        v.palabras.forEach(function(p){
          if(met&&p.sinalefa)d.appendChild(el("i","lig","‿"));
          d.appendChild(palabraNodo(p,false));
        });
        if(met){
          var txt=v.gramaticales+" gramaticales";
          if(v.sinalefas)txt+=" − "+pl(v.sinalefas,"sinalefa","sinalefas");
          if(v.ajuste)txt+=(v.ajuste>0?" + 1":" − 1")+" (final "+v.final+")";
          txt+=" = "+v.metricas+(NOMBRES[v.metricas]?" · "+NOMBRES[v.metricas]:"");
          d.appendChild(el("small","tipo",txt));
        }
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
    }
    $("vacio").hidden=llenos.length>0;
  }
  t.addEventListener("input",maj);
  $("ejemplo").addEventListener("click",function(){t.value=EJ[modo];maj();t.scrollIntoView({behavior:"smooth",block:"start"})});
  $("borrar").addEventListener("click",function(){t.value="";maj();t.focus()});
  // adresse « ?q=mot » : l'outil s'ouvre déjà rempli (liens des pages « syllabes d'un mot »)
  try{var q0=new URL(location.href).searchParams.get("q");if(q0&&!t.value)t.value=q0.slice(0,2000)}catch(e){}
  maj();
})();
