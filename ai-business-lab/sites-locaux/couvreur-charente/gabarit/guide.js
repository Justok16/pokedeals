(function () {
  var champ = document.getElementById("signe"), d7 = document.getElementById("d7"), d14 = document.getElementById("d14"),
    etat = document.getElementById("etat"), JOUR = 86400000;
  function jour(a, m, j) { return Date.UTC(a, m - 1, j); }
  function paques(a) {
    var g = a % 19, s = Math.floor(a / 100), h = (s - Math.floor(s / 4) - Math.floor((8 * s + 13) / 25) + 19 * g + 15) % 30,
      i = h - Math.floor(h / 28) * (1 - Math.floor(29 / (h + 1)) * Math.floor((21 - g) / 11)),
      k = (a + Math.floor(a / 4) + i + 2 - s + Math.floor(s / 4)) % 7, l = i - k, m = 3 + Math.floor((l + 40) / 44);
    return jour(a, m, l + 28 - 31 * Math.floor(m / 4));
  }
  function chome(t) {
    var d = new Date(t), a = d.getUTCFullYear(), p = paques(a), n = d.getUTCDay();
    return n === 0 || n === 6 || [[1, 1], [5, 1], [5, 8], [7, 14], [8, 15], [11, 1], [11, 11], [12, 25]].some(function (f) { return jour(a, f[0], f[1]) === t; }) ||
      [1, 39, 50].some(function (e) { return p + e * JOUR === t; });
  }
  function limite(t) { t += 14 * JOUR; while (chome(t)) t += JOUR; return t; }
  function ecrit(t) { return new Date(t).toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).replace(/ 1 /, " 1er "); }
  function calcule() {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(champ.value);
    if (!m || +m[1] < 2020 || +m[1] > 2099) { d7.textContent = "pendant 7 jours"; d14.textContent = "pendant 14 jours"; etat.hidden = true; return; }
    var s = jour(+m[1], +m[2], +m[3]), fin = limite(s), n = new Date(), auj = jour(n.getFullYear(), n.getMonth() + 1, n.getDate());
    etat.hidden = false;
    if (s > auj) { d7.textContent = "pendant 7 jours"; d14.textContent = "pendant 14 jours"; etat.textContent = "Cette date n’est pas encore passée. Vérifiez le jour de la signature."; return; }
    d7.textContent = "jusqu’au " + ecrit(s + 7 * JOUR) + " inclus";
    d14.textContent = "jusqu’au " + ecrit(fin) + " inclus";
    var an = new Date(fin); an.setUTCFullYear(an.getUTCFullYear() + 1);
    etat.textContent = auj <= fin ? "D’après cette date, vous pouvez encore annuler, sauf exception indiquée plus bas." : auj > an.getTime() ? "Le délai semble terminé, même avec la prolongation de 12 mois. Pour connaître vos autres recours, appelez RéponseConso, au 0809 540 550." : "Le délai de 14 jours semble passé. Si l’on ne vous a pas informé du droit d’annuler, il est prolongé de 12 mois : appelez RéponseConso, au 0809 540 550.";
  }
  champ.addEventListener("input", calcule); champ.addEventListener("change", calcule); calcule();
  var b = document.getElementById("copier"), r = document.getElementById("copie"), l = document.getElementById("lettre");
  b.addEventListener("click", function () {
    function choisir() { var s = getSelection(), z = document.createRange(); z.selectNodeContents(l); s.removeAllRanges(); s.addRange(z); r.textContent = "Le texte est sélectionné : copiez-le."; }
    if (!navigator.clipboard) return choisir();
    navigator.clipboard.writeText(l.innerText).then(function () { r.textContent = "Lettre copiée. Collez-la où vous voulez, puis complétez les crochets."; }, choisir);
  });
})();
