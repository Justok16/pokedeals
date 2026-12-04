(function(){
  var $=function(i){return document.getElementById(i)};
  var t=$("text"),mode=document.body.getAttribute("data-mode"),dictUrl=document.body.getAttribute("data-dict");
  var haiku=mode==="haiku",TARGET=[5,7,5],choices={},dictState="wait";
  var EX={count:"Twinkle, twinkle, little star,\nHow I wonder what you are!\nUp above the world so high,\nLike a diamond in the sky.",
          haiku:"Morning on the lake\na heron lifts from the reeds\nripples reach the shore"};
  function pl(n,s,p){return n+" "+(n===1?s:p)}
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}

  function wordNode(w){
    var two=w.opts&&w.opts.length>1,s;
    if(two){
      s=el("button","w two");s.type="button";
      s.title="Said with "+w.opts.join(" or ")+" syllables. Click to switch.";
      s.setAttribute("aria-label",w.word+": "+w.n+" syllables, can also be "+w.opts.filter(function(o){return o!==w.n}).join(" or ")+". Switch.");
      s.addEventListener("click",function(){
        var i=w.opts.indexOf(w.n);choices[w.key]=w.opts[(i+1)%w.opts.length];render();
      });
    }else s=el("span","w"+(w.src==="est"&&Syllables.ready?" est":""));
    s.appendChild(document.createTextNode(w.word));
    var sup=el("sup");
    if(two)w.opts.forEach(function(o,i){if(i)sup.appendChild(document.createTextNode("/"));sup.appendChild(el(o===w.n?"b":"span",null,String(o)))});
    else sup.textContent=w.n;
    s.appendChild(sup);
    if(w.src==="est"&&Syllables.ready&&!two)s.title="Not in the dictionary: estimated from the spelling.";
    if(w.src==="num")s.title="Read as “"+w.read+"”.";
    return s;
  }
  // One word of the line that, said the other way, brings the line to the target.
  function fix(line,target){
    for(var i=0;i<line.words.length;i++){
      var w=line.words[i];if(!w.opts)continue;
      for(var k=0;k<w.opts.length;k++)if(line.total-w.n+w.opts[k]===target)return {word:w.word,n:w.opts[k]};
    }
    return null;
  }
  function render(){
    var r=Syllables.text(t.value,choices),ol=$("lines");ol.textContent="";
    var full=r.lines.filter(function(l){return l.words.length});
    $("total").textContent=r.total;$("label").textContent=r.total===1?"syllable":"syllables";
    var meta=pl(r.words,"word","words")+" · "+pl(full.length,"line","lines");
    $("meta").textContent=meta;
    var est=false,two=false,good=0,notes=[];
    full.slice(0,400).forEach(function(l,i){
      var li=el("li"),p=el("span","pastille",String(l.total)),d=el("div","mots");
      l.words.forEach(function(w){
        if(w.opts)two=true;else if(w.src==="est"&&Syllables.ready)est=true;
        d.appendChild(wordNode(w));d.appendChild(document.createTextNode(" "));
      });
      if(haiku){
        var goal=TARGET[i],hint;
        if(goal===undefined){p.className+=" ko";hint="Extra line: a haiku has three lines.";}
        else if(l.total===goal){p.className+=" ok";good++;hint=goal+" of "+goal;}
        else{
          p.className+=" ko";var diff=l.total-goal;
          hint=l.total+" of "+goal+": "+(diff>0?pl(diff,"syllable","syllables")+" too many":pl(-diff,"syllable","syllables")+" missing");
          var f=fix(l,goal);
          if(f)notes.push("Line "+(i+1)+" fits if “"+f.word+"” is said with "+pl(f.n,"syllable","syllables")+": tap the word to switch.");
        }
        p.title=goal===undefined?"Extra line":"Target: "+goal;
        d.appendChild(el("small","hint",hint));
      }
      li.appendChild(p);li.appendChild(d);ol.appendChild(li);
    });
    $("empty").hidden=full.length>0;
    var lg=[];
    if(two)lg.push("Two numbers (1/2): the word is said both ways. Tap it to switch.");
    if(est)lg.push("Dotted underline: a word that is not in the dictionary, estimated from its spelling.");
    if(full.length&&dictState==="wait")lg.push("Loading the pronunciation dictionary… counts are estimates for a moment.");
    if(full.length&&dictState==="fail")lg.push("The pronunciation dictionary could not be loaded: every count is an estimate from the spelling.");
    if(full.length>400)lg.push("Only the first 400 lines are detailed. The total covers the whole text.");
    $("legend").textContent=lg.join(" ");$("legend").hidden=!lg.length;
    if(haiku){
      var v=$("verdict");
      if(!full.length){v.hidden=true}
      else{
        var perfect=full.length===3&&good===3;
        v.hidden=false;v.className="verdict "+(perfect?"ok":"ko");
        if(perfect)v.textContent="This is a 5-7-5 haiku: 17 syllables.";
        else if(full.length<3)v.textContent="A haiku has three lines of 5, 7 and 5 syllables. "+(full.length===1?"Two lines":"One line")+" to go."+(notes.length?" "+notes.join(" "):"");
        else if(full.length>3)v.textContent="A haiku has three lines: you have "+full.length+"."+(notes.length?" "+notes.join(" "):"");
        else v.textContent="Not 5-7-5 yet: "+pl(good,"line","lines")+" out of 3 "+(good===1?"is":"are")+" right."+(notes.length?" "+notes.join(" "):"");
      }
    }
  }
  function loadDict(){
    if(Syllables.ready){dictState="ok";render();return}
    var s=document.createElement("script");s.src=dictUrl;s.async=true;
    s.onload=function(){dictState=Syllables.ready?"ok":"fail";render()};
    s.onerror=function(){dictState="fail";render()};
    document.head.appendChild(s);
  }
  t.addEventListener("input",render);
  $("example").addEventListener("click",function(){t.value=EX[mode];render();t.scrollIntoView({behavior:"smooth",block:"start"})});
  $("clear").addEventListener("click",function(){t.value="";choices={};render();t.focus()});
  // ?q=word in the address: the tool opens already filled in (links from the per-word pages)
  try{var q0=new URL(location.href).searchParams.get("q");if(q0&&!t.value)t.value=q0.slice(0,2000)}catch(e){}
  render();
  // The dictionary is a separate file fetched once the page is usable; the rules give estimates until it arrives.
  if(document.readyState==="complete")setTimeout(loadDict,0);else window.addEventListener("load",function(){setTimeout(loadDict,0)});
})();
