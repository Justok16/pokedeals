(function(){
  var $=function(i){return document.getElementById(i)};
  var campo=$("parola"),urlDati=document.body.getAttribute("data-rime"),nParole=document.body.getAttribute("data-parole");
  var stato="attesa";            // attesa | pronto | errore
  var scelta=null;               // lettura scelta dall'utente (omografi o sillaba toccata): {parola,k}
  var aperti={};                 // quante parole mostrare per ogni gruppo
  var PRIMA=36,PASSO=150;
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function migliaia(n){return String(n).replace(/\B(?=(\d{3})+$)/g," ")}
  var TIPI={monosillabo:"monosillabo",tronca:"parola tronca (accento sull'ultima sillaba)",piana:"parola piana (accento sulla penultima)",
    sdrucciola:"parola sdrucciola (accento sulla terzultima)",bisdrucciola:"parola bisdrucciola (accento sulla quartultima)"};

  function parolaCliccabile(p){
    var a=el("a","rima",p);a.href="?q="+encodeURIComponent(p);
    a.addEventListener("click",function(ev){
      if(ev.metaKey||ev.ctrlKey||ev.shiftKey)return;
      ev.preventDefault();campo.value=p;scelta=null;aperti={};mostra();
      $("strumento").scrollIntoView({behavior:"smooth",block:"start"});
    });
    return a;
  }
  // Elenco di parole con il pulsante «Mostra altre»
  function elenco(id,voci){
    var box=el("div","gruppo"),ul=el("ul","rime"),quante=aperti[id]||PRIMA,i;
    for(i=0;i<voci.length&&i<quante;i++){var li=el("li");li.appendChild(parolaCliccabile(voci[i].p));ul.appendChild(li)}
    box.appendChild(ul);
    if(voci.length>quante){
      var b=el("button","altre","Mostra altre ("+migliaia(voci.length-quante)+")");b.type="button";
      b.addEventListener("click",function(){aperti[id]=quante+PASSO;mostra(true)});
      box.appendChild(b);
    }
    return box;
  }
  function scheda(l,letture,terminazione){
    var s=$("scheda");s.textContent="";s.hidden=false;
    if(terminazione){
      s.appendChild(el("p","div","-"+terminazione.fine));
      s.appendChild(el("p","dati","Terminazione · rima in -"+terminazione.chiave));
      return;
    }
    var d=el("p","div");d.setAttribute("aria-label","Divisione in sillabe: "+l.sillabe.join("-")+". Sillaba tonica: "+l.sillabe[l.tonica]);
    l.sillabe.forEach(function(x,i){
      if(i)d.appendChild(el("i","sep","·"));
      var b=el("button","sil"+(i===l.tonica?" ton":""),x);b.type="button";
      b.title=i===l.tonica?"Sillaba tonica":"Metti l'accento su questa sillaba";
      b.setAttribute("aria-pressed",i===l.tonica?"true":"false");
      b.addEventListener("click",function(){
        var n=Rimario.conSillaba(l.parola,l.sillabe,i);
        if(n){scelta={parola:n.parola,k:n.k};aperti={};mostra()}
      });
      d.appendChild(b);
    });
    s.appendChild(d);
    s.appendChild(el("p","dati",pl(l.n,"sillaba","sillabe")+" · "+TIPI[l.tipo]+" · rima in -"+l.chiave));
    if(letture.length>1){
      var o=el("p","omografi");o.appendChild(document.createTextNode("Questa parola si legge in più modi: "));
      letture.forEach(function(x){
        var b=el("button","lett"+(x.parola===l.parola&&x.k===l.k?" attiva":""),x.sillabe.map(function(s,j){return j===x.tonica?s.toUpperCase():s}).join("-"));b.type="button";
        b.setAttribute("aria-pressed",x.parola===l.parola&&x.k===l.k?"true":"false");
        b.addEventListener("click",function(){scelta={parola:x.parola,k:x.k};aperti={};mostra()});
        o.appendChild(b);o.appendChild(document.createTextNode(" "));
      });
      s.appendChild(o);
    }
    if(!l.noto){
      var nota=stato==="pronto"
        ?(l.supposta?"Parola non presente nel rimario: l'accento è supposto "+(l.tipo==="tronca"||l.tipo==="monosillabo"?"sull'ultima sillaba":"sulla penultima sillaba")+". Se è una parola sdrucciola (come tà-vo-lo), tocca la sillaba su cui cade l'accento."
          :"Accento scelto da te: le rime qui sotto seguono questa pronuncia.")
        :(stato==="attesa"?"Accento provvisorio: il rimario non è ancora caricato.":"Accento supposto: il rimario non è disponibile.");
      s.appendChild(el("p","avviso",nota));
    }else if(letture.length<2){
      s.appendChild(el("p","aiuto","Tocca un'altra sillaba per spostare l'accento."));
    }
  }
  function attesa(){
    var r=$("risultati");r.textContent="";
    if(stato==="attesa"){
      var p=el("p","carica");p.appendChild(el("span","giro"));p.appendChild(document.createTextNode("Carico il rimario: "+nParole+" parole…"));
      r.appendChild(p);
    }else{
      var e=el("p","avviso","Non riesco a caricare il rimario. Controlla la connessione e riprova. ");
      var b=el("button",null,"Riprova");b.type="button";b.addEventListener("click",function(){stato="attesa";mostra();carica()});
      e.appendChild(b);r.appendChild(e);
    }
  }
  function mostra(senzaIndirizzo){
    var testo=campo.value.trim(),r=$("risultati");
    var eTerm=/^[-‐‑–—]/.test(testo),p=Rimario.pulisci(testo);
    $("vuoto").hidden=!!p;
    if(!p){$("scheda").hidden=true;r.textContent="";$("conto").textContent="";indirizzo("");return}
    if(senzaIndirizzo!==true)indirizzo(testo);
    var term=null,l=null,letture=[];
    if(eTerm){
      if(stato!=="pronto"){$("scheda").hidden=true;attesa();return}
      term=Rimario.terminazione(p);
      if(!term){
        $("scheda").hidden=true;r.textContent="";$("conto").textContent="";
        r.appendChild(el("p","avviso","Nessuna parola del rimario finisce in «-"+p+"». Prova una terminazione più corta o scrivi una parola intera."));
        return;
      }
      scheda(null,[],term);
    }else{
      letture=Rimario.letture(p);
      if(!letture.length){$("scheda").hidden=true;r.textContent="";r.appendChild(el("p","avviso","Scrivi una parola con almeno una vocale."));return}
      l=letture[0];
      if(scelta){
        var i,trovata=null;
        for(i=0;i<letture.length;i++)if(letture[i].parola===scelta.parola&&letture[i].k===scelta.k)trovata=letture[i];
        if(!trovata&&Rimario.pulisci(scelta.parola)===letture[0].parola){
          var n=Rimario.letturaLibera(scelta.parola,scelta.k);if(n)trovata=n;
        }
        if(trovata)l=trovata;else scelta=null;
      }
      if(!l.noto&&!scelta)l.supposta=true;
      scheda(l,letture.filter(function(x){return x.noto}),null);
    }
    if(stato!=="pronto"){attesa();$("conto").textContent="";return}
    r.textContent="";
    var chiave=term?term.chiave:l.chiave,propria=term?"":l.parola;
    var gruppi=Rimario.rime(chiave,propria,term&&term.filtro?term.filtro:""),tot=0;
    gruppi.forEach(function(g){tot+=g.parole.length});
    var h=el("h3",null,term?"Parole in -"+term.fine:"Rime perfette con «"+l.parola+"»");
    h.appendChild(el("span","quante",migliaia(tot)));r.appendChild(h);
    if(!tot){
      r.appendChild(el("p","avviso",term?"Nessuna parola trovata.":"Nessuna rima perfetta nel rimario per la terminazione -"+chiave+". Succede spesso con le parole sdrucciole: guarda le assonanze qui sotto."));
    }
    gruppi.forEach(function(g){
      var t=el("h4",null,pl(g.n,"sillaba","sillabe"));t.appendChild(el("span","quante",migliaia(g.parole.length)));
      r.appendChild(t);r.appendChild(elenco("r"+g.n,g.parole));
    });
    if(!term||!term.filtro){
      var ass=Rimario.assonanze(chiave,propria);
      if(ass.length){
        var h2=el("h3",null,"Assonanze");h2.appendChild(el("span","quante",migliaia(ass.length)));r.appendChild(h2);
        r.appendChild(el("p","aiuto","Stesse vocali dalla sillaba tonica in poi ("+Rimario.vocali(chiave).split("").join("-")+"), consonanti diverse."));
        r.appendChild(elenco("a",ass));
      }
    }
    $("conto").textContent=term?pl(tot,"parola trovata","parole trovate")+" in -"+term.fine+".":pl(tot,"rima perfetta","rime perfette")+" con "+l.parola+".";
  }
  function indirizzo(q){
    try{var u=new URL(location.href);if(q)u.searchParams.set("q",q);else u.searchParams.delete("q");history.replaceState(null,"",u.pathname+u.search)}catch(e){}
  }
  function carica(){
    if(Rimario.pronto){stato="pronto";mostra(true);return}
    var s=document.createElement("script");s.src=urlDati;s.async=true;
    s.onload=function(){stato=Rimario.pronto?"pronto":"errore";mostra(true)};
    s.onerror=function(){stato="errore";mostra(true)};
    document.head.appendChild(s);
  }
  var attendi=null;
  campo.addEventListener("input",function(){scelta=null;aperti={};clearTimeout(attendi);attendi=setTimeout(mostra,120)});
  $("modulo").addEventListener("submit",function(ev){ev.preventDefault();clearTimeout(attendi);mostra();campo.blur()});
  $("esempio").addEventListener("click",function(){var es=["amore","cuore","-ore","ancora","città","tavolo"],i=es.indexOf(campo.value);campo.value=es[(i+1)%es.length];scelta=null;aperti={};mostra()});
  $("cancella").addEventListener("click",function(){campo.value="";scelta=null;aperti={};mostra();campo.focus()});
  try{var q=new URL(location.href).searchParams.get("q");if(q)campo.value=q.slice(0,60)}catch(e){}
  mostra(true);
  // I dati sono un file a parte, scaricato quando la pagina è già utilizzabile.
  if(document.readyState==="complete")setTimeout(carica,0);else window.addEventListener("load",function(){setTimeout(carica,0)});
})();
