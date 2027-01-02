(function () {
  var b = document.querySelector(".menu-b"), t = b && b.closest(".tete"); if (!b) return;
  function fermer() { t.classList.remove("ouvert"); b.setAttribute("aria-expanded", "false"); b.textContent = "Menu"; }
  b.addEventListener("click", function () { if (t.classList.contains("ouvert")) fermer(); else { t.classList.add("ouvert"); b.setAttribute("aria-expanded", "true"); b.textContent = "Fermer"; } });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && t.classList.contains("ouvert")) { fermer(); b.focus(); } });
})();
// Rangée de matériaux : accessible au clavier seulement quand elle glisse vraiment.
(function () {
  var m = document.querySelector(".matieres"); if (!m) return;
  function regler() { if (m.scrollWidth > m.clientWidth + 4) { m.tabIndex = 0; m.setAttribute("aria-label", "Six sortes de toiture, à faire glisser sur le côté"); } else { m.removeAttribute("tabindex"); m.setAttribute("aria-label", "Six sortes de toiture"); } }
  regler(); addEventListener("resize", regler);
})();
