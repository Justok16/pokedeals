
(function(){
  var $=function(i){return document.getElementById(i)};
  var t=$("texte"),mode=$("mode"),cible=$("cible"),die=$("dierese"),caseD=$("caseDierese");
  var EX={haiku:"Brume du matin\nle vieux pont de bois s'efface\nun héron attend",alex:"Demain, dès l'aube, à l'heure où blanchit la campagne,\nJe partirai. Vois-tu, je sais que tu m'attends."};
  function pl(n,m){return n+" "+m+(n>1?"s":"")}
  function maj(){
    var m=mode.value;caseD.hidden=m!=="poesie";
    var r=Syllabes.compteTexte(t.value,m,{dierese:die.checked});
    $("total").textContent=r.total;$("libelle").textContent=r.total>1?"syllabes":"syllabe";
    var pleines=r.lignes.filter(function(l){return l.mots.length});
    $("menus").textContent=pl(r.mots,"mot")+" · "+pl(pleines.length,"ligne");
    var c=cible.value,attendu=null;
    if(c==="haiku")attendu=[5,7,5];
    var ol=$("lignes");ol.textContent="";var bons=0;
    pleines.forEach(function(l,i){
      var li=document.createElement("li"),p=document.createElement("span"),d=document.createElement("div");
      p.className="pastille";p.textContent=l.total;
      var vise=c==="haiku"?attendu[i]:(c?+c:null);
      if(c){var ok=vise!==undefined&&l.total===vise;p.className+=ok?" ok":" ko";if(ok)bons++;p.title=vise!==undefined?"Attendu : "+vise:"Ligne en trop"}
      d.className="mots";
      l.mots.forEach(function(w){var s=document.createElement("span");s.textContent=w.mot;if(w.n){var u=document.createElement("sup");u.textContent=w.n;s.appendChild(u)}d.appendChild(s)});
      li.appendChild(p);li.appendChild(d);ol.appendChild(li);
    });
    $("vide").hidden=pleines.length>0;
    var v=$("verdict");
    if(!c||!pleines.length){v.hidden=true}else{
      var parfait=bons===pleines.length&&(c!=="haiku"||pleines.length===3);
      v.hidden=false;v.className="verdict "+(parfait?"ok":"ko");
      if(c==="haiku")v.textContent=parfait?"Haïku respecté : 5 – 7 – 5.":"Haïku attendu : 3 lignes de 5, 7 et 5 syllabes. Lignes justes : "+bons+" sur "+pleines.length+".";
      else v.textContent=parfait?"Tous les vers font "+c+" syllabes.":"Vers de "+c+" syllabes : "+bons+" sur "+pleines.length+".";
    }
  }
  t.addEventListener("input",maj);mode.addEventListener("change",maj);die.addEventListener("change",maj);
  cible.addEventListener("change",function(){if(cible.value)mode.value="poesie";maj()});
  document.querySelectorAll("button[data-ex]").forEach(function(b){b.addEventListener("click",function(){
    var k=b.getAttribute("data-ex");t.value=EX[k];cible.value=k==="haiku"?"haiku":"12";mode.value="poesie";maj();t.scrollIntoView({behavior:"smooth",block:"start"})})});
  $("effacer").addEventListener("click",function(){t.value="";cible.value="";maj();t.focus()});
  // adresse « ?q=mot » : l'outil s'ouvre déjà rempli (liens des pages « syllabes d'un mot »)
  try{var q0=new URL(location.href).searchParams.get("q");if(q0&&!t.value)t.value=q0.slice(0,2000)}catch(e){}
  maj();
})();
