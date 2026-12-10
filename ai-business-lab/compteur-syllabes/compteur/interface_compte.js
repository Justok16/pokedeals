// Interface du compteur de mots et de caractères. Les libellés viennent de window.COMPTE_TXT (écrit par build_compte.py).
(function () {
  "use strict";
  var T = window.COMPTE_TXT, C = window.Compte;
  var zone = document.getElementById("texte"), grand = document.getElementById("grand"), libelle = document.getElementById("libelle"),
      menus = document.getElementById("menus"), info = document.getElementById("info");
  function nb(n) { return n.toLocaleString(T.locale); }
  function accord(n, paire) { return nb(n) + " " + (n > 1 ? paire[1] : paire[0]); }
  function poser(id, valeur) { var e = document.getElementById("v-" + id); if (e) e.textContent = valeur; }

  function maj() {
    var r = C.analyser(zone.value);
    if (T.mode === "mots") {
      grand.textContent = nb(r.mots); libelle.textContent = r.mots > 1 ? T.mot[1] : T.mot[0];
      menus.textContent = accord(r.caracteres, T.car) + " · " + accord(r.phrases, T.phrase);
    } else {
      grand.textContent = nb(r.caracteres); libelle.textContent = r.caracteres > 1 ? T.car[1] : T.car[0];
      menus.textContent = accord(r.sansEspaces, T.car) + " " + T.sans + " · " + accord(r.mots, T.mot);
    }
    poser("mots", nb(r.mots)); poser("car", nb(r.caracteres)); poser("sans", nb(r.sansEspaces)); poser("lettres", nb(r.lettres));
    poser("phrases", nb(r.phrases)); poser("lignes", nb(r.lignes)); poser("parag", nb(r.paragraphes));
    poser("lecture", C.duree(r.lecture)); poser("parole", C.duree(r.parole));
    var lignes = document.querySelectorAll(".lim"), i, l, limite, valeur, texte;
    for (i = 0; i < lignes.length; i++) {
      l = lignes[i];
      if (l.getAttribute("data-lim") === "sms") {
        limite = r.sms.limite; valeur = r.sms.unites;
        texte = nb(valeur) + " / " + nb(limite) + (r.sms.messages > 1 ? " · " + r.sms.messages + " SMS" : "");
        l.querySelector(".nom").textContent = r.sms.gsm ? T.sms : T.smsSpecial;
      } else {
        limite = +l.getAttribute("data-lim"); valeur = r.caracteres;
        texte = nb(valeur) + " / " + nb(limite);
      }
      l.querySelector(".val").textContent = texte;
      l.querySelector(".jauge i").style.width = Math.min(100, limite ? valeur / limite * 100 : 0) + "%";
      l.classList.toggle("ko", valeur > limite);
    }
  }

  var minuteur = null;
  function dire(message) {
    info.textContent = message; info.hidden = false;
    clearTimeout(minuteur); minuteur = setTimeout(function () { info.hidden = true; }, 2500);
  }
  zone.addEventListener("input", maj);
  document.getElementById("exemple").addEventListener("click", function () { zone.value = T.exemple; maj(); zone.focus(); });
  document.getElementById("effacer").addEventListener("click", function () { zone.value = ""; maj(); zone.focus(); });
  document.getElementById("copier").addEventListener("click", function () {
    if (!zone.value) { dire(T.rienACopier); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(zone.value).then(function () { dire(T.copie); }, function () { zone.select(); dire(T.selection); });
    } else { zone.select(); dire(T.selection); }
  });
  maj();
})();
