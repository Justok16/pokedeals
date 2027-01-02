(function(){
  var $=function(i){return document.getElementById(i)};
  var campo=$("palabra"),seseo=$("seseo"),url=document.body.getAttribute("data-dict");
  var estadoLista="espera";            // espera | lista | fallo
  var pestana="consonantes",elegida=false,ultima="",abiertos={};
  var PRIMERAS=36,PASO=180;
  var EJ=["corazón","luna","camino","tristeza","rápidamente","-ura","pájaro","sueño"],iEj=0;
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function num(n){var s=String(n);return n<10000?s:s.replace(/\B(?=(\d{3})+$)/g," ")}
  function pl(n,s,p){return num(n)+" "+(n===1?s:p)}

  function ficha(a,term){
    var f=$("ficha");f.textContent="";
    var p=el("p","palabra");
    if(term){                               // se ha escrito una terminación («-ura»), no una palabra
      p.appendChild(el("span",null,"-"+a.palabra));f.appendChild(p);
      var dt=el("p","datos");
      if(a.sinVocal)dt.textContent="Sin vocales: no se puede calcular la rima.";
      else ["terminación","rima en -"+a.terminacion,"asonancia "+a.asonante].forEach(function(t){dt.appendChild(el("span",null,t))});
      f.appendChild(dt);f.hidden=false;return;
    }
    a.silabas.forEach(function(s,i){
      if(i)p.appendChild(el("i","sep","·"));
      p.appendChild(el(i===a.tonica&&!a.sinVocal?"strong":"span",null,s));
    });
    f.appendChild(p);
    var d=el("p","datos");
    if(a.sinVocal){d.textContent="Sin vocales: no se puede calcular la rima.";f.appendChild(d);f.hidden=false;return}
    [a.tipo,pl(a.n,"sílaba","sílabas"),"terminación -"+a.terminacion,"asonancia "+a.asonante].forEach(function(t){d.appendChild(el("span",null,t))});
    f.appendChild(d);f.hidden=false;
  }
  function grupo(g,clave){
    var s=el("section","grupo"),h=el("h3",null,g.n===1?"1 sílaba":g.n+" sílabas");
    h.appendChild(el("small",null,num(g.palabras.length)));s.appendChild(h);
    var ul=el("ul","rimas"),id=clave+g.n,hasta=Math.min(g.palabras.length,abiertos[id]||PRIMERAS);
    function pon(desde,fin){
      for(var i=desde;i<fin;i++){
        var li=el("li"),b=el("button",null,g.palabras[i]);b.type="button";b.setAttribute("data-p",g.palabras[i]);
        li.appendChild(b);ul.appendChild(li);
      }
    }
    pon(0,hasta);s.appendChild(ul);
    if(hasta<g.palabras.length){
      var mas=el("button","mas");mas.type="button";
      var rot=function(){mas.textContent="Ver más ("+num(g.palabras.length-hasta)+")"};rot();
      mas.addEventListener("click",function(){
        var fin=Math.min(g.palabras.length,hasta+PASO);pon(hasta,fin);hasta=fin;abiertos[id]=hasta;
        if(hasta>=g.palabras.length)mas.remove();else rot();
      });
      s.appendChild(mas);
    }
    return s;
  }
  function pintar(){
    var r=Rimas.buscar(campo.value,{seseo:seseo.checked}),res=$("resultados"),est=$("estado"),tabs=$("pestanas");
    res.textContent="";
    if(!r){$("ficha").hidden=true;tabs.hidden=true;est.textContent="";est.className="estado";$("vacio").hidden=false;ultima="";return}
    $("vacio").hidden=true;
    var a=r.analisis,term=/^\s*-/.test(campo.value);ficha(a,term);
    if(a.palabra!==ultima){ultima=a.palabra;elegida=false;abiertos={};pestana="consonantes"}
    if(a.sinVocal){tabs.hidden=true;est.textContent="";return}
    if(estadoLista!=="lista"){
      tabs.hidden=true;
      est.className="estado"+(estadoLista==="espera"?" espera":" fallo");
      est.textContent=estadoLista==="espera"?"Cargando la lista de palabras…":"No se ha podido cargar la lista de palabras. Comprueba la conexión y vuelve a cargar la página.";
      return;
    }
    est.className="estado";
    est.textContent=r.enLista||term?"":"Palabra no incluida en la lista; rimas calculadas a partir de su terminación.";
    if(!elegida&&!r.totalConsonantes&&r.totalAsonantes)pestana="asonantes";
    tabs.hidden=false;
    [["consonantes",r.totalConsonantes,"Consonantes"],["asonantes",r.totalAsonantes,"Asonantes"]].forEach(function(t){
      var b=$("tab-"+t[0]);b.textContent=t[2]+" ";b.appendChild(el("small",null,num(t[1])));
      b.setAttribute("aria-selected",pestana===t[0]?"true":"false");
    });
    var grupos=r[pestana];
    if(!grupos.length){
      res.appendChild(el("p","vide",pestana==="consonantes"
        ?"Ninguna palabra de la lista rima en consonante con «"+a.palabra+"» (terminación -"+a.terminacion+")."+(r.totalAsonantes?" Mira las rimas asonantes.":"")
        :"Ninguna otra palabra de la lista rima solo en asonante con «"+a.palabra+"»."));
      return;
    }
    res.appendChild(el("p","leyenda",pestana==="consonantes"
      ?"Coinciden todos los sonidos desde la vocal tónica: -"+a.terminacion+"."
      :"Coinciden solo las vocales desde la vocal tónica: "+a.asonante+"."));
    grupos.forEach(function(g){res.appendChild(grupo(g,pestana))});
  }
  var reloj=null;
  function pronto(){clearTimeout(reloj);reloj=setTimeout(pintar,70)}
  campo.addEventListener("input",pronto);
  seseo.addEventListener("change",pintar);
  ["consonantes","asonantes"].forEach(function(t){$("tab-"+t).addEventListener("click",function(){pestana=t;elegida=true;pintar()})});
  $("resultados").addEventListener("click",function(e){
    var p=e.target&&e.target.getAttribute&&e.target.getAttribute("data-p");
    if(p){campo.value=p;pintar();$("ficha").scrollIntoView({behavior:"smooth",block:"nearest"})}
  });
  $("ejemplo").addEventListener("click",function(){campo.value=EJ[iEj++%EJ.length];pintar()});
  $("borrar").addEventListener("click",function(){campo.value="";pintar();campo.focus()});
  $("buscador").addEventListener("submit",function(e){e.preventDefault();pintar();campo.blur()});
  try{var q=new URLSearchParams(location.search).get("q");if(q)campo.value=q.slice(0,60)}catch(e){}
  pintar();
  // La lista de palabras es un archivo aparte: se pide cuando la página ya se puede usar y se prepara por tandas.
  function cargar(){
    var s=document.createElement("script");s.src=url;s.async=true;
    s.onload=function(){
      if(!window.RIMAS_DATOS){estadoLista="fallo";pintar();return}
      Rimas.cargar(window.RIMAS_DATOS,function(){estadoLista="lista";pintar()});
    };
    s.onerror=function(){estadoLista="fallo";pintar()};
    document.head.appendChild(s);
  }
  if(document.readyState==="complete")setTimeout(cargar,0);else window.addEventListener("load",function(){setTimeout(cargar,0)});
})();
