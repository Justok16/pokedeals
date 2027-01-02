// Interface des outils de mots. Les libellés viennent de window.MOTS_TXT (écrit par build_mots.py).
// Modes : "anagramme" et "lettres" (une saisie de lettres, jokers ? permis), "motif" (mots à trous type Wordle).
(function () {
  "use strict";
  var T = window.MOTS_TXT, M = window.Mots, mode = T.mode;
  var etat = document.getElementById("etat"), sortie = document.getElementById("sortie");
  var PAGE = 150;   // mots montrés par groupe avant le bouton « voir tout »

  function el(nom, cls, texte) { var e = document.createElement(nom); if (cls) e.className = cls; if (texte != null) e.textContent = texte; return e; }
  function nb(n) { return n.toLocaleString(T.locale); }
  function accord(n, p) { return nb(n) + " " + (n > 1 ? p[1] : p[0]); }
  function vide(n) { while (n.firstChild) n.removeChild(n.firstChild); }

  // Un groupe de mots : en-tête, pastilles, bouton pour tout voir.
  function groupe(titre, indices, ouvert) {
    var sec = el("section", "groupe"), h = el("h3", null, titre), liste = el("p", "mots-liste"), i, n = Math.min(indices.length, PAGE);
    sec.appendChild(h);
    function ajoute(de, a) {
      for (i = de; i < a; i++) {
        var s = el("span", "mot", M.mot(indices[i]));
        s.setAttribute("lang", T.lang);
        liste.appendChild(s); liste.appendChild(document.createTextNode(" "));
      }
    }
    ajoute(0, n);
    sec.appendChild(liste);
    if (indices.length > n) {
      var b = el("button", null, T.voirTout.replace("{n}", nb(indices.length)));
      b.type = "button";
      b.addEventListener("click", function () { ajoute(n, indices.length); b.parentNode.removeChild(b); });
      sec.appendChild(b);
    }
    return sec;
  }

  function rendreLettres(saisie) {
    vide(sortie);
    var r = M.anagrammes(saisie);
    if (!r.total) { etat.textContent = T.consigne; return; }
    if (r.total < 2) { etat.textContent = T.troisLettres; return; }
    if (!r.nombre) { etat.textContent = T.aucun; return; }
    var lettres = M.vers(r.lettres).split("").map(function (c) { return c === "ß" ? "ẞ" : c.toUpperCase(); }).join(" ") + (r.jokers ? " " + new Array(r.jokers + 1).join("?") : "");
    etat.textContent = T.resume.replace("{n}", accord(r.nombre, T.mot)).replace("{lettres}", lettres);
    var tout = r.exact.length > 0 ? r.exact : null;
    if (tout) sortie.appendChild(groupe(T.exact.replace("{n}", accord(r.exact.length, T.mot)).replace("{k}", r.total), tout));
    else sortie.appendChild(el("p", "aucun", T.aucunExact.replace("{k}", r.total)));
    var i, l;
    for (i = 0; i < r.longueurs.length; i++) {
      l = r.longueurs[i];
      sortie.appendChild(groupe(T.deLettres.replace("{k}", l).replace("{n}", accord(r.partiels[l].length, T.mot)), r.partiels[l]));
    }
  }

  function rendreMotif() {
    vide(sortie);
    var o = {
      modele: document.getElementById("modele").value, mal: document.getElementById("mal").value,
      contient: document.getElementById("contient").value, exclut: document.getElementById("exclut").value,
      debut: document.getElementById("debut").value, fin: document.getElementById("fin").value
    };
    var rien = !(M.lettres(o.modele) || /[?_.*]/.test(o.modele) || M.lettres(o.mal) || M.lettres(o.contient) || M.lettres(o.exclut) || M.lettres(o.debut) || M.lettres(o.fin));
    if (rien) { etat.textContent = T.consigne; return; }
    var r = M.motif(o);
    if (!r.length) { etat.textContent = T.aucun; return; }
    etat.textContent = T.resumeMotif.replace("{n}", accord(r.length, T.mot));
    sortie.appendChild(groupe(T.premiers, r));
  }

  var saisie = document.getElementById("lettres");
  function maj() { if (mode === "motif") rendreMotif(); else rendreLettres(saisie.value); }

  function demarrer() {
    var q = new URLSearchParams(location.search);
    if (mode === "motif") {
      var champs = ["modele", "mal", "contient", "exclut", "debut", "fin"], i;
      for (i = 0; i < champs.length; i++) {
        var v = q.get(champs[i] === "modele" ? "m" : champs[i]);
        if (v) document.getElementById(champs[i]).value = v.slice(0, 40);
      }
      for (i = 0; i < champs.length; i++) document.getElementById(champs[i]).addEventListener("input", maj);
    } else {
      if (q.get("q")) saisie.value = q.get("q").slice(0, 30);
      saisie.addEventListener("input", maj);
    }
    document.getElementById("exemple").addEventListener("click", function () {
      if (mode === "motif") { document.getElementById("modele").value = T.exemple.modele; document.getElementById("mal").value = T.exemple.mal || ""; document.getElementById("contient").value = T.exemple.contient || ""; document.getElementById("exclut").value = T.exemple.exclut || ""; }
      else saisie.value = T.exemple;
      maj();
    });
    document.getElementById("effacer").addEventListener("click", function () {
      var cs = mode === "motif" ? ["modele", "mal", "contient", "exclut", "debut", "fin"] : ["lettres"], i;
      for (i = 0; i < cs.length; i++) document.getElementById(cs[i]).value = "";
      maj();
    });
    maj();
  }

  // Le dictionnaire se charge après l'affichage de la page, une seule fois.
  etat.textContent = T.chargement;
  var charge = false;
  function chargerListe() {
    if (charge) return; charge = true;
    var s = document.createElement("script");
    s.src = T.liste; s.async = true;
    s.onerror = function () {
      etat.textContent = T.erreur;
      var b = el("button", null, T.reessayer); b.type = "button";
      b.addEventListener("click", function () { charge = false; etat.textContent = T.chargement; chargerListe(); });
      sortie.appendChild(b);
    };
    document.head.appendChild(s);
  }
  M.quandPret(function () { demarrer(); });
  if (document.readyState === "complete") chargerListe(); else window.addEventListener("load", chargerListe);
})();
