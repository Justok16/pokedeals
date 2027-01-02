<script>
(function(){var f=document.getElementById("nuit");if(!f)return;
function v(i){var t=document.getElementById(i).value.replace(/[\s\u00a0\u202f]/g,"").replace(",",".");return /^\d+(\.\d+)?$/.test(t)?parseFloat(t):null}
function n(x,d){return x.toLocaleString("fr-FR",{maximumFractionDigits:d,minimumFractionDigits:d})}
var r=document.getElementById("n-resultat"),a=document.getElementById("c-noir"),b=document.getElementById("c-rouge");
function cadran(m){var l=Math.min(9999999,Math.round(m*1000)),s=("0000000"+l).slice(-7);a.textContent=s.slice(0,4);b.textContent=s.slice(4)}
function calc(){var s=v("n-soir"),m=v("n-matin"),h=v("n-heures"),x=v("n-prix");
if(s===null||m===null||!h||h<1||!x){cadran(0);r.textContent="Entrez vos deux relevés, avec les chiffres rouges après la virgule, un nombre d'heures d'au moins 1 (7,5 pour 7 h 30) et le prix du mètre cube.";return}
if(m<s){cadran(0);r.textContent="Le relevé du matin est plus petit que celui du soir : vérifiez les chiffres.";return}
var l=Math.round((m-s)*1000);if(l===0){cadran(0);r.textContent="Le compteur n'a pas bougé : pas de fuite repérée après compteur pendant ce test. Il ne montre ni une très petite fuite, ni une évacuation, ni une infiltration.";return}
var j=l*24/h,mois=j*30/1000;cadran(mois);
r.textContent=n(l,0)+" litre"+(l>1?"s":"")+" en "+n(h,h%1?1:0)+" h, soit environ "+n(j,0)+" litres par jour et "+(mois*x<1?"moins de 1":n(mois*x,0))+" € par mois si rien ne change."+(j>20000?" C'est énorme : vérifiez que les chiffres rouges sont bien après la virgule.":"")}
f.addEventListener("input",calc);f.addEventListener("submit",function(e){e.preventDefault();calc()})})();
</script>
