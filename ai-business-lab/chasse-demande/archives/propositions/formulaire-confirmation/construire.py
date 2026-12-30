"""Applique le nouveau formulaire à une copie de l'accueil : python3 construire.py <index.html>"""
import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def un(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
un(""".msg{color:var(--or);min-height:1.5em}
.msg a{color:var(--or-clair)}
""",""".msg{color:var(--or);margin:0}.msg:empty{height:0;margin-top:-14px}
.msg a{color:var(--or-clair)}
/* formulaire (30/12) : erreur sous le champ concerné, panne sans rien perdre, confirmation à la place du formulaire */
.erreur{color:#ffb4a2;font-size:.86rem;line-height:1.4;margin:-6px 0 2px}
input[aria-invalid=true]{border-color:#ff9d87}
input[aria-invalid=true]:focus{box-shadow:0 0 0 3px rgba(255,157,135,.2)}
.panne{border:1px solid #ff9d87;border-radius:14px;padding:16px;display:grid;gap:12px;color:var(--ivoire);line-height:1.45;scroll-margin:110px;outline:none}
.panne p{margin:0}.panne .btn{width:100%;text-align:center;padding-inline:.8rem}
form input:focus-visible,form select:focus-visible,form textarea:focus-visible{border-radius:12px}
.recu{background:rgba(255,255,255,.04);border:1px solid var(--trait);border-radius:var(--r);padding:clamp(22px,5vw,34px);scroll-margin-top:96px}
.recu[hidden],form[hidden],.panne[hidden]{display:none}
.recu .coche{width:64px;height:64px;display:block;fill:none;stroke:var(--or);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.recu h3{font-size:clamp(1.9rem,7.4vw,2.5rem);line-height:1.08;margin:.9rem 0 1.2rem;outline:none}
.recu .rappel{margin:0;padding:16px 0;border:solid var(--trait);border-width:1px 0}
.recu .rappel span{display:block;color:var(--doux);font-size:.92rem}
.recu .rappel strong{display:block;font-weight:500;font-size:clamp(1.25rem,5.4vw,1.6rem);color:var(--or-clair);overflow-wrap:anywhere;margin:.15rem 0 .35rem}
.recu button.lien{background:none;border:0;padding:12px 0;margin:-6px 0 -10px;min-height:44px;color:var(--ivoire);font:inherit;font-size:.95rem;text-decoration:underline;text-underline-offset:4px;cursor:pointer}
.recu ol{list-style:none;counter-reset:etape;margin:1.3rem 0;padding:0;display:grid;gap:.95rem}
.recu li{counter-increment:etape;display:grid;grid-template-columns:1.5rem minmax(0,1fr);gap:.7rem;line-height:1.45}
.recu li::before{content:counter(etape);color:var(--or);font-family:var(--serif,'Instrument Serif',serif);font-size:1.45rem;line-height:1}
.recu .apres{margin:0;color:var(--doux);font-size:.95rem;line-height:1.5}.recu .apres a{color:var(--or-clair)}
@media (prefers-reduced-motion:no-preference){
 .recu .coche circle{stroke-dasharray:182;animation:trace .8s cubic-bezier(.22,1,.36,1) both}
 .recu .coche path{stroke-dasharray:40;animation:trace40 .35s .6s cubic-bezier(.22,1,.36,1) both}
 .recu h3,.recu .rappel,.recu li,.recu .apres{animation:recu-monte .55s cubic-bezier(.22,1,.36,1) both}
 .recu h3{animation-delay:.25s}.recu .rappel{animation-delay:.35s}.recu li{animation-delay:.45s}.recu li+li{animation-delay:.53s}.recu li+li+li{animation-delay:.61s}.recu .apres{animation-delay:.7s}
}
@keyframes trace{from{stroke-dashoffset:182}to{stroke-dashoffset:0}}
@keyframes trace40{from{stroke-dashoffset:40}to{stroke-dashoffset:0}}
@keyframes recu-monte{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:none}}
""")
un(""" style="display:none"><button class="btn principal" type="submit">Recevoir ma démo gratuite</button>""",""" style="display:none">
  <div class="panne" id="panne" tabindex="-1" hidden><p role="alert">Je n’ai pas reçu la confirmation de l’envoi. Rien n’est perdu, ce que vous avez écrit est toujours là&nbsp;: réessayez, ou choisissez&nbsp;:</p><a class="btn principal" href="tel:+33687910214"><span>Appeler le <span style="white-space:nowrap">06&nbsp;87&nbsp;91&nbsp;02&nbsp;14</span></span></a><a class="btn second" id="panne-mail" href="mailto:contact@dig16.fr">Envoyer par e-mail</a></div>
  <button class="btn principal" type="submit">Recevoir ma démo gratuite</button>""")
un("""<p class="msg" id="msg"></p></fieldset>
 </form>""","""<p class="msg" id="msg" role="status"></p></fieldset>
 </form>
 <div class="recu" id="recu" hidden>
  <svg class="coche" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29" transform="rotate(-90 32 32)"/><path d="m20 33 8.5 8.5L45 25"/></svg>
  <h3 tabindex="-1" id="recu-titre">Votre demande est bien arrivée</h3>
  <div class="rappel"><span id="recu-ou"></span><strong id="recu-contact"></strong><button type="button" class="lien" id="recu-corriger">Une erreur&nbsp;? Corriger et renvoyer</button></div>
  <ol><li>Je vous réponds sous 24&nbsp;h.</li><li>Je prépare votre page d’accueil.</li><li>Je vous la montre, sans engagement.</li></ol>
  <p class="apres">En attendant, faites <a href="/test-du-pouce/">le test du pouce</a>&nbsp;: vos clients vous trouvent-ils et vous appellent-ils du bout du pouce&nbsp;?</p>
 </div>""")
i=t.index("window.__t0=Date.now();document.getElementById('form').onsubmit"); j=t.index("\n</script>",i)
t=t[:i]+r"""window.__t0=Date.now();
/* Formulaire (30/12) : un numéro ou une adresse incomplets sont signalés avant l'envoi ; rien n'est jamais bloqué pour de bon : renvoyer la même valeur l'envoie telle quelle. */
(function(){
var f=document.getElementById('form'),m=document.getElementById('msg'),b=f.querySelector('button[type=submit]'),panne=document.getElementById('panne'),recu=document.getElementById('recu'),insiste='',envoi=false,appui=false,deja='';
f.noValidate=true;
var vides={nom:'Indiquez votre nom, pour que je sache qui rappeler.',entreprise:'Indiquez le nom de votre entreprise ou votre métier.',commune:'Indiquez votre commune.',contact:'Indiquez un téléphone ou un e-mail, pour que je puisse vous répondre.'};
function joindre(v){
 if(/[^\s@<>(),;]+@[^\s@<>(),;]+\.[a-z]{2,}/i.test(v))return'';
 if(/(?:^|\D)(?:(?:\+|00)?33[^\da-z@+]{0,4}(?:0[^\da-z@+]{0,3})?|0)[1-9](?:[^\da-z@+]{0,3}\d{2}){4}(?!\d)/i.test(v))return'';
 if(/(?:\+|00)(?!33)[1-9](?:[^\da-z@+]{0,3}\d){7,14}(?!\d)/i.test(v))return'';
 if(v.indexOf('@')>=0)return'Cette adresse e-mail semble incomplète. Exemple : nom@exemple.fr';
 var n=v.replace(/\D/g,'').length;
 if(n>10)return'Ce numéro semble avoir un chiffre de trop. Vérifiez-le.';
 if(n>=4)return'Il manque un chiffre ou plus à ce numéro. Vérifiez-le.';
 return'Je ne reconnais ni un téléphone ni un e-mail. Exemple : 06 12 34 56 78';
}
function faute(c){var v=c.value.trim();if(!v)return vides[c.name]||'';return c.name==='contact'&&v!==insiste?joindre(v):''}
function montrer(c,texte){
 var id='erreur-'+c.name,e=document.getElementById(id);
 if(!texte){if(e)e.remove();c.removeAttribute('aria-invalid');c.removeAttribute('aria-describedby');return}
 if(!e){e=document.createElement('p');e.className='erreur';e.id=id;c.closest('label').after(e)}
 e.textContent=texte;c.setAttribute('aria-invalid','true');c.setAttribute('aria-describedby',id);
}
var limites={nom:120,entreprise:160,commune:120,contact:160,message:3000};Object.keys(limites).forEach(function(k){f.elements[k].maxLength=limites[k]});
f.elements.message.addEventListener('input',function(){montrer(this,this.value.length>=3000?'Votre message a atteint la limite de 3 000 caractères : la suite ne sera pas gardée.':'')});
var champs=Object.keys(vides).map(function(n){return f.elements[n]});
champs.forEach(function(c){
 c.addEventListener('input',function(){if(c.getAttribute('aria-invalid')&&!faute(c))montrer(c,'')});
 if(c.name==='contact')c.addEventListener('blur',function(e){if(c.value.trim()&&!appui&&e.relatedTarget!==b)montrer(c,faute(c))});
});
b.addEventListener('pointerdown',function(){appui=true;setTimeout(function(){appui=false},800)});
function calme(){return matchMedia('(prefers-reduced-motion: reduce)').matches}
f.onsubmit=async function(e){
 e.preventDefault();if(envoi||(f._honey&&f._honey.value))return;panne.hidden=true;
 var premier=null;champs.forEach(function(c){var x=faute(c);montrer(c,x);if(x&&!premier)premier=c});
 if(premier){if(premier.name==='contact'&&premier.value.trim()){insiste=premier.value.trim();document.getElementById('erreur-contact').append(' S’il est juste, renvoyez : je le garde tel quel.')}
  premier.focus({preventScroll:true});premier.scrollIntoView({block:'center',behavior:calme()?'auto':'smooth'});return}
 envoi=true;b.setAttribute('aria-disabled','true');m.textContent='Envoi en cours…';b.textContent='Envoi en cours…';
 var d={},recue=false,arret=null,minuterie=0;
 try{
  new FormData(f).forEach(function(v,k){d[k]=v});d._duree=Math.round((Date.now()-window.__t0)/1000);
  if(deja&&deja!==d.contact.trim())d.message=('(Corrige ma demande précédente, où j’avais écrit : '+deja+') '+(d.message||'')).slice(0,3000);
  if(window.AbortController){arret=new AbortController();minuterie=setTimeout(function(){arret.abort()},20000)}
  var o={method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)};if(arret)o.signal=arret.signal;
  var r=await fetch('/api/contact',o),j=await r.json();recue=r.ok&&String(j.success)==='true';
 }catch(_){}
 clearTimeout(minuterie);envoi=false;b.removeAttribute('aria-disabled');m.textContent='';b.textContent='Recevoir ma démo gratuite';
 if(recue){
  var c=d.contact.trim(),chiffres=c.replace(/[\s.\-]/g,'');deja=c;
  document.getElementById('recu-ou').textContent=joindre(c)?'Vous m’avez laissé ce contact :':'Je vous réponds '+(c.indexOf('@')>=0?'à cette adresse :':'à ce numéro :');
  document.getElementById('recu-contact').textContent=/^0\d{9}$/.test(chiffres)?chiffres.replace(/(\d\d)(?=\d)/g,'$1\u00a0'):c;
  f.hidden=true;recu.hidden=false;document.getElementById('recu-titre').focus({preventScroll:true});recu.scrollIntoView({block:'start',behavior:calme()?'auto':'smooth'});
 }else{
  document.getElementById('panne-mail').href='mailto:contact@dig16.fr?subject='+encodeURIComponent('Ma démo gratuite')+'&body='+encodeURIComponent('Nom : '+f.elements.nom.value+'\nEntreprise et métier : '+f.elements.entreprise.value+'\nCommune : '+f.elements.commune.value+'\nTéléphone ou e-mail : '+f.elements.contact.value+'\nDéjà un site : '+f.elements.site.value+'\n\n'+f.elements.message.value);
  panne.hidden=false;panne.focus({preventScroll:true});panne.scrollIntoView({block:'center',behavior:calme()?'auto':'smooth'});
 }
};
document.getElementById('recu-corriger').addEventListener('click',function(){recu.hidden=true;f.hidden=false;insiste='';var c=f.elements.contact;c.focus({preventScroll:true});c.scrollIntoView({block:'center',behavior:calme()?'auto':'smooth'})});
})();"""+t[j:]
open(p,'w',encoding='utf-8').write(t)
