/* Calendriers : compte à rebours vers le prochain jour férié, semaine ISO du jour, jour courant dans le calendrier.
   Aucune dépendance, aucun cookie, aucune requête réseau. Le texte affiché sans JavaScript reste juste à la date de génération. */
(function () {
  "use strict";
  var L = document.documentElement.lang || "fr";
  var T = {
    fr: { j: ["jour", "jours"], auj: "C'est aujourd'hui", dem: "C'est demain", dans: "Dans", fin: "Plus de date connue après celle-ci." },
    de: { j: ["Tag", "Tagen"], auj: "Heute ist", dem: "Morgen ist", dans: "In", fin: "Keine weiteren Daten bekannt." },
    es: { j: ["día", "días"], auj: "Hoy es", dem: "Mañana es", dans: "Dentro de", fin: "No hay fechas posteriores conocidas." }
  }[L] || null;
  if (!T) return;

  function aujourdhui() {
    var d = new Date();
    return new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
  }
  function lire(iso) {
    var p = iso.split("-");
    return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2]));
  }
  function iso(d) {
    return d.toISOString().slice(0, 10);
  }
  var fmt = new Intl.DateTimeFormat(L, { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  var auj = aujourdhui();

  // Compte à rebours : <div data-compte='[["2026-12-25","Noël"], ...]'> contenant .n et .t
  var blocs = document.querySelectorAll("[data-compte]");
  for (var i = 0; i < blocs.length; i++) {
    var b = blocs[i], liste;
    try { liste = JSON.parse(b.getAttribute("data-compte")); } catch (e) { continue; }
    var suivant = null;
    for (var k = 0; k < liste.length; k++) {
      if (lire(liste[k][0]) >= auj) { suivant = liste[k]; break; }
    }
    var n = b.querySelector(".n"), t = b.querySelector(".t");
    if (!n || !t) continue;
    if (!suivant) { n.textContent = "–"; t.textContent = T.fin; continue; }
    var jours = Math.round((lire(suivant[0]) - auj) / 864e5);
    var tete = jours === 0 ? T.auj : jours === 1 ? T.dem : T.dans + " " + jours + " " + T.j[1];
    n.textContent = String(jours);
    t.innerHTML = "";
    var s = document.createElement("strong");
    s.textContent = suivant[1];
    var sp = document.createElement("span");
    sp.textContent = tete + " · " + fmt.format(lire(suivant[0]));
    t.appendChild(s);
    t.appendChild(sp);
    b.setAttribute("data-prochain", suivant[0]);
    b.setAttribute("data-jours", String(jours));
  }

  // Semaine ISO 8601 du jour : <span data-semaine-iso>, <span data-semaine-du>, <span data-semaine-au>
  function semaineIso(d) {
    var j = new Date(d.getTime());
    var wd = (j.getUTCDay() + 6) % 7;            // lundi = 0
    j.setUTCDate(j.getUTCDate() - wd + 3);       // jeudi de la même semaine
    var annee = j.getUTCFullYear();
    var premierJeudi = new Date(Date.UTC(annee, 0, 4));
    premierJeudi.setUTCDate(premierJeudi.getUTCDate() - ((premierJeudi.getUTCDay() + 6) % 7) + 3);
    return { annee: annee, semaine: 1 + Math.round((j - premierJeudi) / (7 * 864e5)) };
  }
  var sem = semaineIso(auj);
  var lundi = new Date(auj.getTime() - ((auj.getUTCDay() + 6) % 7) * 864e5);
  var dimanche = new Date(lundi.getTime() + 6 * 864e5);
  var court = new Intl.DateTimeFormat(L, { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  var champs = { "data-semaine-iso": String(sem.semaine), "data-semaine-annee": String(sem.annee),
                 "data-semaine-du": court.format(lundi), "data-semaine-au": court.format(dimanche),
                 "data-jour-long": fmt.format(auj) };
  for (var c in champs) {
    var els = document.querySelectorAll("[" + c + "]");
    for (var e = 0; e < els.length; e++) els[e].textContent = champs[c];
  }
  var ligne = document.querySelector('[data-sem="' + sem.annee + "-" + sem.semaine + '"]');
  if (ligne) ligne.classList.add("courante");

  // Jour courant dans les calendriers annuels
  var cel = document.querySelector('td[data-d="' + iso(auj) + '"]');
  if (cel) { cel.classList.add("auj"); cel.setAttribute("aria-current", "date"); }

  // Bouton imprimer
  var imp = document.querySelectorAll("[data-imprimer]");
  for (var p = 0; p < imp.length; p++) {
    imp[p].hidden = false;
    imp[p].addEventListener("click", function () { window.print(); });
  }
})();
