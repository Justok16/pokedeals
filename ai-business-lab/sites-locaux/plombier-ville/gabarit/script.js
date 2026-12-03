(function () {
  "use strict";

  // Pour envoyer les demandes à un serveur : mettre ici l'adresse de l'API
  // (fonction Cloudflare Pages functions/api/demande.js). Vide = email pré-rempli (mailto).
  // Si l'envoi échoue, le visiteur se voit proposer l'email pré-rempli.
  var ADRESSE_API = "/api/demande";

  var EMAIL = "contact@dig16.fr";
  // Rempli par build.py quand la page de liste existe : ["/liste-plombiers-<ville>", "liste de plombiers à …"].
  var LISTE = "";
  var DEBUT = Date.now();
  var form = document.getElementById("formulaire");
  var retour = document.getElementById("retour");
  if (!form || !retour) return;

  function valeur(id) {
    return (document.getElementById(id).value || "").trim();
  }

  function lireDemande() {
    return {
      besoin: valeur("besoin"),
      commune: valeur("commune"),
      description: valeur("description").replace(/\r?\n/g, "\r\n"),
      nom: valeur("nom"),
      telephone: valeur("telephone"),
      urgent: document.getElementById("urgent").checked,
      accord: document.getElementById("accord").checked,
      page: location.pathname,
      piege: valeur("site-web"),
      duree: Math.round((Date.now() - DEBUT) / 1000)
    };
  }

  function objet(d) {
    return (d.urgent ? "[URGENT] " : "") + "Demande plombier – " + d.commune;
  }

  function texte(d) {
    return [
      "Bonjour,",
      "",
      "Je cherche un plombier.",
      "",
      d.urgent ? "Demande marquée URGENTE (aucun délai garanti)." : "Demande non marquée urgente.",
      "Besoin : " + d.besoin,
      "Commune : " + d.commune,
      "Nom : " + d.nom,
      "Téléphone : " + d.telephone,
      "",
      "Description :",
      d.description,
      "",
      "J'accepte que DIG16 reçoive ma demande et mes coordonnées et me rappelle.",
      "Page : " + d.page
    ].join("\r\n");
  }

  function lienEmail(d) {
    return "mailto:" + EMAIL + "?subject=" + encodeURIComponent(objet(d)) + "&body=" + encodeURIComponent(texte(d));
  }

  function el(nom, contenu, attrs) {
    var e = document.createElement(nom);
    if (contenu) e.textContent = contenu;
    for (var k in attrs || {}) e.setAttribute(k, attrs[k]);
    return e;
  }

  function afficher(titre, lignes, d, avecSecours) {
    retour.textContent = "";
    retour.appendChild(el("h3", titre));
    lignes.forEach(function (l) { retour.appendChild(el("p", l)); });
    if (avecSecours) {
      var actions = el("div", "", { "class": "actions" });
      actions.appendChild(el("a", "Ouvrir l’email", { href: lienEmail(d), id: "lien-email", "class": "bouton second" }));
      var copier = el("button", "Copier le texte", { type: "button", "class": "bouton second" });
      actions.appendChild(copier);
      retour.appendChild(actions);
      var zone = el("textarea", "", { readonly: "", "aria-label": "Texte de votre demande", rows: "8" });
      zone.value = objet(d) + "\r\n\r\n" + texte(d);
      retour.appendChild(zone);
      copier.addEventListener("click", function () {
        zone.select();
        var fini = function () { copier.textContent = "Texte copié"; };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(zone.value).then(fini, function () { document.execCommand("copy"); fini(); });
        } else {
          document.execCommand("copy"); fini();
        }
      });
    }
    retour.hidden = false;
    retour.focus({ preventScroll: true });
    retour.scrollIntoView({ block: "start" });
  }

  function parEmail(d) {
    afficher("Votre email est prêt", [
      "Votre messagerie s’ouvre avec la demande déjà rédigée. Il vous reste à appuyer sur « Envoyer ». Rien n’est transmis tant que cet email n’est pas parti.",
      "Rien ne s’ouvre ? Copiez le texte ci-dessous et envoyez-le à " + EMAIL + " depuis votre messagerie habituelle."
    ], d, true);
    location.href = lienEmail(d);
  }

  function parApi(d) {
    var bouton = document.getElementById("envoyer");
    bouton.disabled = true;
    fetch(ADRESSE_API, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(d)
    }).then(function (r) {
      if (!r.ok) throw new Error("statut " + r.status);
      form.reset();
      afficher("Demande bien reçue", [
        "Merci. DIG16 a bien reçu votre demande. Aucun plombier n'est engagé à l'avance : nous cherchons un plombier disponible dans votre secteur et nous vous rappelons au numéro indiqué pour vous dire franchement si c'est possible. Nous ne pouvons pas promettre de délai, même pour une demande marquée urgente. En cas de fuite importante, coupez l'arrivée d'eau au robinet d'arrêt. En cas de danger (odeur de gaz, électricité), appelez le 18 ou le 112."
      ], d, false);
      if (LISTE) {
        var p = el("p", "En attendant notre appel, vous pouvez aussi appeler vous-même une entreprise : ");
        p.appendChild(el("a", LISTE[1], { href: LISTE[0] }));
        p.appendChild(document.createTextNode("."));
        retour.appendChild(p);
      }
    }).catch(function () {
      afficher("L’envoi n’a pas fonctionné", [
        "Votre demande n’est pas partie. Vous pouvez l’envoyer par email : le message est déjà rédigé."
      ], d, true);
    }).then(function () { bouton.disabled = false; });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = lireDemande();
    if (ADRESSE_API) parApi(d); else parEmail(d);
  });

  // Les cartes « besoin » pré-remplissent le formulaire.
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("[data-besoin]") : null;
    if (!a) return;
    var s = document.getElementById("besoin");
    for (var i = 0; i < s.options.length; i++) {
      if (s.options[i].text === a.getAttribute("data-besoin")) s.selectedIndex = i;
    }
  });
})();
