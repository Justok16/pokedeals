(function () {
  "use strict";

  // Pour envoyer les demandes à un serveur : mettre ici l'adresse de l'API
  // (fonction Cloudflare Pages functions/api/demande.js). Vide = email pré-rempli (mailto).
  // Si l'envoi échoue, le visiteur se voit proposer l'email pré-rempli.
  var ADRESSE_API = "/api/demande";

  var EMAIL = "contact@dig16.fr";
  var DEBUT = Date.now();
  var form = document.getElementById("formulaire");
  var retour = document.getElementById("retour");
  if (!form || !retour) return;

  function valeur(id) {
    return (document.getElementById(id).value || "").trim();
  }

  function lireDemande() {
    return {
      besoin: (form.querySelector("[name=Besoin]:checked") || {}).value || "",
      commune: valeur("commune"),
      description: valeur("description").replace(/\r?\n/g, "\r\n"),
      nom: valeur("nom"),
      telephone: valeur("telephone"),
      accord: document.getElementById("accord").checked,
      page: location.pathname,
      piege: valeur("site-web"),
      duree: Math.round((Date.now() - DEBUT) / 1000)
    };
  }

  function objet(d) {
    return "Demande couvreur – " + d.commune;
  }

  function texte(d) {
    return [
      "Bonjour,",
      "",
      "Je cherche un couvreur.",
      "",
      "Besoin : " + d.besoin,
      "Commune : " + d.commune,
      "Nom : " + d.nom,
      "Téléphone : " + d.telephone,
      "",
      "Description :",
      d.description,
      "",
      "J'accepte que DIG16 reçoive ma demande et mes coordonnées et me rappelle, et qu'il la transmette à un couvreur local seulement si je suis d'accord au rappel.",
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

  function afficher(titre, lignes, d, avecSecours, lien) {
    retour.textContent = "";
    retour.appendChild(el("h3", titre));
    lignes.forEach(function (l) { retour.appendChild(el("p", l)); });
    if (lien) { var p = el("p"); p.appendChild(el("a", lien[0], { href: lien[1] })); retour.appendChild(p); }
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
    var texteBouton = bouton.textContent;
    bouton.disabled = true; bouton.textContent = "Envoi en cours…";
    // Au bout de 15 secondes sans réponse, on propose l'email.
    var arret = window.AbortController ? new AbortController() : null, minuterie = setTimeout(function () { if (arret) arret.abort(); }, 15000);
    fetch(ADRESSE_API, {
      method: "POST",
      signal: arret ? arret.signal : undefined,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(d)
    }).then(function (r) {
      if (!r.ok) throw new Error("statut " + r.status);
      form.reset();
      afficher("Demande bien reçue", [
        "Merci. DIG16 a bien reçu votre demande. Aucun couvreur n'est engagé à l'avance : nous cherchons un couvreur disponible dans votre secteur et nous vous rappelons au numéro indiqué pour vous dire franchement si c'est possible.",
        "En attendant, vous pouvez appeler vous-même un couvreur."
      ], d, false, ["Voir la liste de couvreurs en Charente", "/liste-couvreurs-charente"]);
    }).catch(function () {
      afficher("L’envoi n’a pas fonctionné", [
        "Votre demande n’est pas partie. Vous pouvez l’envoyer par email : le message est déjà rédigé."
      ], d, true);
    }).then(function () { clearTimeout(minuterie); bouton.disabled = false; bouton.textContent = texteBouton; });
  }

  // Téléphone : tirets, barres et parenthèses acceptés ; il faut de 10 à 15 chiffres.
  var tel = document.getElementById("telephone");
  function verifierTel() {
    var n = tel.value.replace(/\D/g, "").length;
    tel.setCustomValidity(tel.value && (n < 10 || n > 15) ? "Indiquez un numéro de téléphone complet, par exemple 06 12 34 56 78." : "");
  }
  tel.addEventListener("input", verifierTel); tel.addEventListener("change", verifierTel);

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var d = lireDemande();
    if (ADRESSE_API) parApi(d); else parEmail(d);
  });

  // « C'est mon cas » coche le besoin dans le formulaire.
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("[data-besoin]") : null;
    if (!a) return;
    [].forEach.call(form.querySelectorAll("[name=Besoin]"), function (r) { if (r.value === a.getAttribute("data-besoin")) r.checked = true; });
  });
})();
