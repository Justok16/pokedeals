(function(){
  var $=function(i){return document.getElementById(i)};
  var feld=$("text"),ansicht=$("ansicht"),bereit=false,gewaehlt=false;
  var BEISPIELE=["Silbentrennung","Abend","Zucker","Fenster","Nation","Schifffahrt","Februar",
    "Ich weiß nicht, was soll es bedeuten,\nDass ich so traurig bin;\nEin Märchen aus uralten Zeiten,\nDas kommt mir nicht aus dem Sinn."];
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function silbenNodo(r){
    var s=el("span","silben");
    s.setAttribute("aria-label",r.wort+": "+pl(r.n,"Silbe","Silben")+", "+r.silben.join(" · "));
    r.silben.forEach(function(x,i){
      if(i&&x.charAt(0)!=="-")s.appendChild(el("i","sep","·"));
      s.appendChild(el("span",null,x));
    });
    return s;
  }
  // Warum ein Wort weniger Trennstellen als Silben hat (oder mehr)
  function grund(r){
    if(r.teile)return "";
    var w=r.wort.toLowerCase(),n=r.n,t=r.trenn.length;
    if(n<=1&&t===0)return "einsilbig: Einsilbige Wörter trennt man nicht.";
    var g=[];
    var erste=r.silben[0],letzte=r.silben[r.silben.length-1];
    if(n>1&&erste.length===1)g.push("Ein einzelner Vokal am Wortanfang wird nicht abgetrennt (A-bend ist falsch).");
    if(n>1&&letzte.length===1)g.push("Ein einzelner Vokal am Wortende wird nicht abgetrennt.");
    if(t>n-1)g.push("Hier erlaubt die Rechtschreibung mehr Trennstellen, als man Silben spricht: Man trennt nach Silben beim langsamen Vorlesen (na-ti-o-nal).");
    else if(t<n-1&&!g.length)g.push("Ein einzelner Vokal am Anfang eines Wortteils wird nicht abgetrennt (gegen-über, Bio-müll).");
    return g.join(" ");
  }
  function trennNodo(r){
    var p=el("small","tipo");
    var tf=Silben.trennform(r);
    p.appendChild(document.createTextNode(Silben.name(r.n)+" · Trennung: "));
    var b=el("b","trenn",tf.indexOf("-")===-1?tf+" (nicht trennbar)":tf);p.appendChild(b);
    var x=grund(r);if(x){p.appendChild(document.createTextNode(" — "+x))}
    return p;
  }
  function modus(z){
    if(gewaehlt)return ansicht.value;
    var volle=z.filter(function(v){return v.woerter.length}).length;
    return volle>1?"zeilen":"woerter";
  }
  function zeigen(){
    var r=Silben.text(feld.value),ol=$("liste");ol.textContent="";
    var volle=r.zeilen.filter(function(v){return v.woerter.length});
    var m=modus(r.zeilen);if(!gewaehlt)ansicht.value=m;
    $("gesamt").textContent=r.gesamt;
    $("einheit").textContent=r.gesamt===1?"Silbe":"Silben";
    $("info").textContent=pl(r.woerter,"Wort","Wörter")+" · "+pl(volle.length,"Zeile","Zeilen");
    if(m==="woerter"){
      var alle=[];volle.forEach(function(v){v.woerter.forEach(function(w){alle.push(w)})});
      alle.slice(0,300).forEach(function(w){
        var li=el("li"),n=el("span","pastille",String(w.n)),d=el("div","mots wort");
        d.appendChild(silbenNodo(w));d.appendChild(trennNodo(w));
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
      if(alle.length>300)ol.appendChild(el("li","mehr","… und "+(alle.length-300)+" weitere Wörter. Für lange Texte ist die Ansicht „Zeile für Zeile“ übersichtlicher."));
    }else{
      volle.forEach(function(v){
        var li=el("li"),n=el("span","pastille",String(v.gesamt)),d=el("div","mots");
        v.woerter.forEach(function(w){d.appendChild(silbenNodo(w))});
        li.appendChild(n);li.appendChild(d);ol.appendChild(li);
      });
    }
    $("leer").hidden=volle.length>0;
    $("hinweis").hidden=bereit;
  }
  // Text mit allen Trennstellen (Bindestriche) zum Kopieren
  function getrennt(){
    return feld.value.replace(/[A-Za-zÄÖÜäöüßÀ-ÖØ-öø-ÿ]+(?:-[A-Za-zÄÖÜäöüßÀ-ÖØ-öø-ÿ]+)*/g,function(w){return Silben.trennform(Silben.wort(w))});
  }
  function melden(t){var s=$("status");s.textContent=t;clearTimeout(melden.z);melden.z=setTimeout(function(){s.textContent=""},4000)}
  var warte=null;
  feld.addEventListener("input",function(){clearTimeout(warte);warte=setTimeout(zeigen,60)});
  ansicht.addEventListener("change",function(){gewaehlt=true;zeigen()});
  $("beispiel").addEventListener("click",function(){
    var i=BEISPIELE.indexOf(feld.value);feld.value=BEISPIELE[(i+1)%BEISPIELE.length];gewaehlt=false;zeigen();
  });
  $("loeschen").addEventListener("click",function(){feld.value="";gewaehlt=false;zeigen();feld.focus()});
  $("kopieren").addEventListener("click",function(){
    var t=getrennt();if(!t.trim()){melden("Nichts zu kopieren.");return}
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(t).then(function(){melden("Getrennter Text kopiert.")},function(){melden("Kopieren nicht möglich.")});
    }else melden("Kopieren nicht möglich.");
  });
  function start(){
    if(window.SilbenDaten){Silben.laden(window.SilbenDaten);bereit=true}
    try{var q=new URL(location.href).searchParams.get("q");if(q&&!feld.value)feld.value=q.slice(0,2000)}catch(e){}
    zeigen();
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();
