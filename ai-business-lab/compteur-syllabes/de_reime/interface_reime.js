(function(){
  var $=function(i){return document.getElementById(i)};
  var feld=$("wort"),urlDaten=$("werkzeug").getAttribute("data-reime"),nWoerter=$("werkzeug").getAttribute("data-woerter");
  var stand="warten";            // warten | bereit | fehler
  var lesart=0;                  // gewählte Lesart bei Wörtern mit zwei Aussprachen
  var offen={};                  // wie viele Wörter je Gruppe angezeigt werden
  var ERST=40,SCHRITT=200;
  var BEISPIELE=["Herz","Liebe","Zeit","Nacht","dich","Sonnenschein","Geburtstag"];
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function tausend(n){return String(n).replace(/\B(?=(\d{3})+$)/g,".")}
  function kerne(k){var n=0;for(var i=0;i<k.length;i++)if("aɐeɛəiɪoɔuʊyʏøœæ".indexOf(k[i])!==-1&&k[i+1]!=="̯")n++;return n}
  function endung(w,k){
    if(!window.Silben)return "";
    var s=Silben.wort(w).silben,n=kerne(k),t=s.slice(Math.max(0,s.length-n)).join(""),m=/[aeiouyäöü].*$/i.exec(t);
    return (m?m[0]:t).toLowerCase();
  }
  function wortLink(w){
    var a=el("a","reim",w);a.href="?q="+encodeURIComponent(w);
    a.addEventListener("click",function(ev){
      if(ev.metaKey||ev.ctrlKey||ev.shiftKey)return;
      ev.preventDefault();feld.value=w;lesart=0;offen={};zeigen();
      $("werkzeug").scrollIntoView({behavior:"smooth",block:"start"});
    });
    return a;
  }
  function liste(id,woerter){
    var box=el("div"),ul=el("ul","rime"),n=offen[id]||ERST,i;
    for(i=0;i<woerter.length&&i<n;i++){var li=el("li");li.appendChild(wortLink(woerter[i]));ul.appendChild(li)}
    box.appendChild(ul);
    if(woerter.length>n){
      var b=el("button","altre","Weitere anzeigen ("+tausend(woerter.length-n)+")");b.type="button";
      b.addEventListener("click",function(){offen[id]=n+SCHRITT;zeigen(true)});
      box.appendChild(b);
    }
    return box;
  }
  function karte(w,l,alle,abgeleitet){
    var s=$("karte");s.textContent="";s.hidden=false;
    if(window.Silben){
      var r=Silben.wort(w),d=el("p","div");
      r.silben.forEach(function(x,i){if(i)d.appendChild(el("i","sep","·"));d.appendChild(el("span",null,x))});
      s.appendChild(d);
    }else s.appendChild(el("p","div",w));
    if(!l)return;
    var e=endung(abgeleitet?abgeleitet.basis.w:w,l.k);
    s.appendChild(el("p","dati",(abgeleitet?"":pl(l.n,"Silbe","Silben")+" · ")+"Reim auf -"+e+" · Reimteil in Lautschrift ["+l.k+"]"));
    if(abgeleitet){
      s.appendChild(el("p","avviso","„"+w+"“ steht nicht im Reimwörterbuch. Die Reime unten gelten für das Wortende „"+abgeleitet.basis.w.toLowerCase()+"“, wie bei „"+abgeleitet.basis.w+"“: Bei Zusammensetzungen trägt meist der letzte Wortteil den Reim."));
    }
    if(alle&&alle.length>1){
      var o=el("p","omografi");o.appendChild(document.createTextNode("Dieses Wort hat zwei Aussprachen: "));
      alle.forEach(function(x,i){
        var b=el("button","lett"+(i===lesart?" attiva":""),"["+x.k+"]");b.type="button";
        b.setAttribute("aria-pressed",i===lesart?"true":"false");
        b.addEventListener("click",function(){lesart=i;offen={};zeigen(true)});
        o.appendChild(b);o.appendChild(document.createTextNode(" "));
      });
      s.appendChild(o);
    }
  }
  function warten(){
    var r=$("ergebnisse");r.textContent="";
    if(stand==="warten"){
      var p=el("p","carica");p.appendChild(el("span","giro"));p.appendChild(document.createTextNode("Das Reimwörterbuch wird geladen: "+nWoerter+" Wörter …"));
      r.appendChild(p);
    }else{
      var e=el("p","avviso","Das Reimwörterbuch konnte nicht geladen werden. Prüfen Sie Ihre Internetverbindung. ");
      var b=el("button",null,"Erneut versuchen");b.type="button";b.addEventListener("click",function(){stand="warten";zeigen(true);laden()});
      e.appendChild(b);r.appendChild(e);
    }
  }
  function zeigen(ohneAdresse){
    var w=Reime.sauber(feld.value),r=$("ergebnisse");
    $("leer").hidden=!!w;
    if(!w){$("karte").hidden=true;r.textContent="";$("anzahl").textContent="";adresse("");return}
    if(ohneAdresse!==true)adresse(w);
    if(stand!=="bereit"){karte(w,null);warten();$("anzahl").textContent="";return}
    var alle=Reime.lesarten(w),abg=null,l;
    if(alle.length){if(lesart>=alle.length)lesart=0;l=alle[lesart]}
    else{abg=Reime.ableiten(w);l=abg?abg.basis:null}
    r.textContent="";
    if(!l){
      karte(w,null);
      r.appendChild(el("p","avviso","„"+w+"“ steht nicht im Reimwörterbuch, und es endet auf kein bekanntes Wort. Prüfen Sie die Schreibung oder versuchen Sie ein verwandtes Wort."));
      $("anzahl").textContent="Keine Reime gefunden.";return;
    }
    karte(w,l,abg?null:alle,abg);
    var eigen=abg?abg.basis.w:w;
    var gruppen=Reime.reine(l.k,eigen),tot=Reime.anzahl(gruppen);
    var h=el("h3",null,"Reine Reime auf „"+w+"“");h.appendChild(el("span","quante",tausend(tot)));r.appendChild(h);
    if(!tot)r.appendChild(el("p","avviso","Für diesen Reimteil gibt es im Wörterbuch keinen reinen Reim. Sehen Sie sich die unreinen Reime an oder stellen Sie den Vers um, sodass ein anderes Wort am Ende steht."));
    gruppen.forEach(function(g){
      var t=el("h4",null,pl(g.n,"Silbe","Silben"));t.appendChild(el("span","quante",tausend(g.woerter.length)));
      r.appendChild(t);r.appendChild(liste("r"+g.n,g.woerter));
    });
    var un=Reime.unreine(l.k,eigen);
    if(un.length){
      var h2=el("h3",null,"Unreine Reime");h2.appendChild(el("span","quante",tausend(un.length)));r.appendChild(h2);
      r.appendChild(el("p","aiuto","Gleiche Laute bis auf ü/i, ö/e, eu/ei oder langes ä/e: in Liedern und Gedichten oft verwendet."));
      r.appendChild(liste("u",un));
    }
    $("anzahl").textContent=pl(tot,"reiner Reim","reine Reime")+" auf "+w+".";
  }
  function adresse(q){
    try{var u=new URL(location.href);if(q)u.searchParams.set("q",q);else u.searchParams.delete("q");history.replaceState(null,"",u.pathname+u.search)}catch(e){}
  }
  function laden(){
    if(Reime.pronto){stand="bereit";zeigen(true);return}
    var s=document.createElement("script");s.src=urlDaten;s.async=true;
    s.onload=function(){if(window.ReimDaten){Reime.laden(window.ReimDaten);stand="bereit"}else stand="fehler";zeigen(true)};
    s.onerror=function(){stand="fehler";zeigen(true)};
    document.head.appendChild(s);
  }
  var warte=null;
  feld.addEventListener("input",function(){lesart=0;offen={};clearTimeout(warte);warte=setTimeout(zeigen,150)});
  $("formular").addEventListener("submit",function(ev){ev.preventDefault();clearTimeout(warte);zeigen();feld.blur()});
  $("beispiel").addEventListener("click",function(){var i=BEISPIELE.indexOf(feld.value);feld.value=BEISPIELE[(i+1)%BEISPIELE.length];lesart=0;offen={};zeigen()});
  $("loeschen").addEventListener("click",function(){feld.value="";lesart=0;offen={};zeigen();feld.focus()});
  function start(){
    if(window.SilbenDaten&&window.Silben)Silben.laden(window.SilbenDaten);
    try{var q=new URL(location.href).searchParams.get("q");if(q)feld.value=q.slice(0,60)}catch(e){}
    zeigen(true);
    if(document.readyState==="complete")setTimeout(laden,0);else window.addEventListener("load",function(){setTimeout(laden,0)});
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
