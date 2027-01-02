<script>
(function(){var f=document.getElementById("double");if(!f)return;var EAU=2.2266,ASS=1.9844;
function v(i){var t=document.getElementById(i).value.replace(/[\s\u00a0\u202f]/g,"").replace(",",".");return /^\d+(\.\d+)?$/.test(t)?parseFloat(t):null}
function n(x){return x.toLocaleString("fr-FR",{maximumFractionDigits:0})}
function g(i){return document.getElementById(i)}
function barres(m,q){var p=Math.max(m,q),x=Math.max(0,q-2*m);g("b-moy").style.width=100*m/p+"%";g("b-fac").style.width=100*(q-x)/p+"%";g("b-exc").style.width=100*x/p+"%"}
function calc(){var m=v("d-moy"),q=v("d-fac"),r=g("d-resultat");
if(!m||!q){g("b-moy").style.width=g("b-fac").style.width=g("b-exc").style.width="0";r.textContent="Entrez les deux volumes en mètres cubes, pour deux périodes de même durée.";return}
barres(m,q);var x=q-2*m;
if(x<=0){r.textContent="Cette facture ne dépasse pas le double ("+n(2*m)+" m³) : la réduction prévue par la loi ne s'applique pas. "+(q>1.3*m?"La hausse mérite quand même une vérification du compteur.":"");return}
r.textContent="Le double est dépassé de "+(x<1?"moins de 1":n(x))+" m³. Si la fuite est prise en compte et le dossier accepté, environ "+n(x*EAU+(q-m)*ASS)+" € pourraient être retirés."}
f.addEventListener("input",calc);f.addEventListener("submit",function(e){e.preventDefault();calc()})})();
</script>
