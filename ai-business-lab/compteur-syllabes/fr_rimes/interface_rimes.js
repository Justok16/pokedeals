/* Dictionnaire de rimes — interface. Le dictionnaire (rimes_dict.js) est chargé après l'affichage de la page. */
(function(){
  var $=function(i){return document.getElementById(i)};
  var champ=$("mot"),genre=$("genre"),cat=$("cat"),etat=$("etat"),fiche=$("fiche"),res=$("resultats");
  var adresse=document.body.getAttribute("data-dict");
  var charge=0;            // 0 pas demandé, 1 en cours, 2 prêt, 3 échec
  var choix=0,dernier="",limites={},minuterie=null;
  var PAS=24,INS=" ",FINE=" ";
  var QUAL=[["riche","Rimes riches","3 sons communs ou plus"],["suffisante","Rimes suffisantes","2 sons communs"],["pauvre","Rimes pauvres","1 son commun"+INS+": la voyelle finale"]];
  if(window.Syllabes)Rimes.compteSyllabes=function(m){return Syllabes.compteLigne(m,"oral").total};

  function el(b,c,t){var e=document.createElement(b);if(c)e.className=c;if(t!==undefined)e.textContent=t;return e}
  function nombre(n){return String(n).replace(/\B(?=(\d{3})+$)/g,FINE)}
  function pl(n,s,p){return nombre(n)+INS+(n>1?p:s)}
  function categories(c){var l=[];if(c&1)l.push("nom");if(c&2)l.push("verbe");if(c&4)l.push("adjectif");if(c&8&&!l.length)l.push("mot-outil");return l.join(" ou ")}

  function charger(){
    if(charge===1||charge===2)return;
    charge=1;
    var s=document.createElement("script");s.src=adresse;s.async=true;
    s.onload=function(){charge=Rimes.pret?2:3;maj()};
    s.onerror=function(){charge=3;if(s.parentNode)s.parentNode.removeChild(s);maj()};
    document.head.appendChild(s);
    maj();
  }

  function attente(texte,tourne,bouton){
    etat.textContent="";etat.hidden=false;etat.className="etat"+(tourne?" charge":"");
    etat.appendChild(el("span",null,texte));
    if(bouton){var b=el("button",null,"Réessayer");b.type="button";b.addEventListener("click",charger);etat.appendChild(document.createTextNode(" "));etat.appendChild(b)}
  }

  function ligneFiche(v,i,plusieurs){
    var d=el(plusieurs?"button":"div","prononciation"+(plusieurs&&i===choix?" actif":""));
    if(plusieurs){d.type="button";d.setAttribute("aria-pressed",i===choix?"true":"false");d.addEventListener("click",function(){choix=i;limites={};maj()})}
    var titre=el("strong",null,"«"+INS+Rimes.ligature(v.mot)+INS+"»");
    d.appendChild(titre);
    var c=categories(v.cat);
    if(plusieurs&&c)d.appendChild(el("span","cat",c));
    var infos=el("span","infos");
    infos.appendChild(document.createTextNode("finit par le son «"+INS));
    var fin=Rimes.finAffichee(v.q);
    infos.appendChild(el("b",null,Rimes.lisible(fin)));
    infos.appendChild(document.createTextNode(INS+"» "));
    infos.appendChild(el("span","api","["+Rimes.phonetique(fin)+"]"));
    var suite=[];
    if(v.n)suite.push(pl(v.n,"syllabe","syllabes"));
    suite.push(v.fem?"rime féminine (e muet final)":"rime masculine");
    infos.appendChild(document.createTextNode(" · "+suite.join(" · ")));
    d.appendChild(infos);
    return d;
  }

  function groupe(v,q,n,mots,cle){
    var g=el("div","gr"),lim=limites[cle]||PAS,l=el("div","liste"),i;
    g.appendChild(el("div","nb",pl(n,"syllabe","syllabes")));
    for(i=0;i<mots.length&&i<lim;i++){
      var a=el("a",null,Rimes.ligature(mots[i].mot));
      a.href="?mot="+encodeURIComponent(mots[i].mot);
      a.setAttribute("data-mot",mots[i].mot);
      if(mots[i].double){var c=categories(mots[i].cat);if(c){a.appendChild(el("small",null," "+c))}}
      l.appendChild(a);
    }
    if(mots.length>lim){
      var b=el("button","plus","Voir plus (+"+nombre(Math.min(mots.length-lim,PAS*3))+")");b.type="button";
      b.setAttribute("aria-label","Voir plus de rimes "+q+"s de "+n+" syllabe"+(n>1?"s":""));
      b.addEventListener("click",function(){limites[cle]=lim+PAS*3;maj()});
      l.appendChild(b);
    }
    g.appendChild(l);
    return g;
  }

  function maj(){
    var brut=champ.value,m=Rimes.normalise(brut);
    fiche.textContent="";res.textContent="";
    if(!m){etat.hidden=false;etat.className="etat";etat.textContent="Tapez un mot"+INS+": ses rimes s'affichent ici, des plus riches aux plus pauvres.";dernier="";return}
    if(charge===3){attente("Le dictionnaire n'a pas pu être chargé. Vérifiez votre connexion.",false,true);return}
    if(charge!==2){attente("Chargement du dictionnaire…",true);if(charge===0)charger();return}
    if(m!==dernier){choix=0;limites={};dernier=m}
    var r=Rimes.chercher(m,{genre:genre.value,cat:+cat.value}),vs=r.variantes;
    if(!vs.length||!vs[0].q||!/[aeiouyàâäéèêëîïôöùûüÿ]/.test(vs[0].mot)){
      etat.hidden=false;etat.className="etat";etat.textContent="Aucune rime trouvée pour «"+INS+brut.trim()+INS+"». Vérifiez l'écriture du mot.";return}
    if(choix>=vs.length)choix=0;
    var v=vs[choix],plusieurs=vs.length>1,i;
    if(plusieurs)fiche.appendChild(el("p","deux","Ce mot se prononce de "+vs.length+" façons. Choisissez la vôtre"+INS+":"));
    for(i=0;i<vs.length;i++)fiche.appendChild(ligneFiche(vs[i],i,plusieurs));
    if(v.approx){
      var note=el("p","note approx");
      note.appendChild(el("strong",null,"Rimes approchées. "));
      note.appendChild(document.createTextNode("«"+INS+v.mot+INS+"» n'est pas dans notre lexique. Sa prononciation est devinée d'après les mots connus qui finissent par «"+INS+"-"+v.lettres+INS+"»"+INS+": vérifiez à l'oreille."));
      fiche.appendChild(note);
    }
    var total=v.rimes.riche.length+v.rimes.suffisante.length+v.rimes.pauvre.length;
    if(!total){
      etat.hidden=false;etat.className="etat";
      etat.textContent=(genre.value||+cat.value)?"Aucune rime avec ces réglages. Essayez «"+INS+"Toutes les rimes"+INS+"» et «"+INS+"Tous les mots"+INS+"».":"Aucun mot du lexique ne rime avec «"+INS+Rimes.ligature(v.mot)+INS+"».";
      return;
    }
    etat.hidden=true;
    var detail=[];
    if(v.rimes.riche.length)detail.push(pl(v.rimes.riche.length,"riche","riches"));
    if(v.rimes.suffisante.length)detail.push(pl(v.rimes.suffisante.length,"suffisante","suffisantes"));
    if(v.rimes.pauvre.length)detail.push(pl(v.rimes.pauvre.length,"pauvre","pauvres"));
    res.appendChild(el("p","bilan",pl(total,"rime","rimes")+INS+": "+detail.join(", ")+"."));
    QUAL.forEach(function(q){
      var liste=v.rimes[q[0]];if(!liste.length)return;
      var s=el("section","qual "+q[0]),h=el("h3",null,q[1]+" "),parN={},ordre=[],k;
      h.appendChild(el("span","compte",nombre(liste.length)));
      s.appendChild(h);s.appendChild(el("p","def",q[2]));
      for(k=0;k<liste.length;k++){if(!parN[liste[k].n]){parN[liste[k].n]=[];ordre.push(liste[k].n)}parN[liste[k].n].push(liste[k])}
      ordre.forEach(function(n){s.appendChild(groupe(v,q[0],n,parN[n],choix+q[0]+n))});
      res.appendChild(s);
    });
    try{var u=new URL(location.href);if(u.searchParams.get("mot")!==m){u.searchParams.set("mot",m);history.replaceState(null,"",u)}}catch(e){}
  }

  function differe(){clearTimeout(minuterie);minuterie=setTimeout(maj,140)}
  champ.addEventListener("input",differe);
  champ.addEventListener("focus",charger);
  genre.addEventListener("change",function(){limites={};maj()});
  cat.addEventListener("change",function(){limites={};maj()});
  $("form").addEventListener("submit",function(e){e.preventDefault();clearTimeout(minuterie);charger();maj();champ.blur()});
  res.addEventListener("click",function(e){
    var a=e.target.closest?e.target.closest("a[data-mot]"):null;if(!a)return;
    e.preventDefault();champ.value=Rimes.ligature(a.getAttribute("data-mot"));maj();
    var haut=$("form").getBoundingClientRect().top;if(haut<0)window.scrollBy(0,haut-12);
  });
  [].forEach.call(document.querySelectorAll("[data-ex]"),function(b){b.addEventListener("click",function(){champ.value=b.getAttribute("data-ex");charger();maj()})});
  $("effacer").addEventListener("click",function(){champ.value="";maj();champ.focus();try{history.replaceState(null,"",location.pathname)}catch(e){}});

  var initial="";
  try{initial=new URL(location.href).searchParams.get("mot")||""}catch(e){}
  if(initial){champ.value=initial.slice(0,60);charger()}
  else if(document.readyState==="complete")setTimeout(charger,300);
  else window.addEventListener("load",function(){setTimeout(charger,300)});
  maj();
})();
