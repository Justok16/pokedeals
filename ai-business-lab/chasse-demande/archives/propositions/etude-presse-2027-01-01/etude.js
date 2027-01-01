/* Étude RGE, département par département (DIG16, 01/01/2027).
   Cent lumières dans la silhouette du département : allumée = un site à soi, éteinte = aucun.
   Sous cent établissements (Guadeloupe, Martinique, Guyane, Mayotte) : un point par établissement, sans pourcentage.
   Le même code dessine la page et l'image à télécharger (et, hors du site, les images pour la presse). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  // Préposition + nom, comme on le dit.
  var OU = {
    "01": "dans l’Ain", "02": "dans l’Aisne", "03": "dans l’Allier", "04": "dans les Alpes-de-Haute-Provence", "05": "dans les Hautes-Alpes",
    "06": "dans les Alpes-Maritimes", "07": "en Ardèche", "08": "dans les Ardennes", "09": "en Ariège", "10": "dans l’Aube", "11": "dans l’Aude",
    "12": "en Aveyron", "13": "dans les Bouches-du-Rhône", "14": "dans le Calvados", "15": "dans le Cantal", "16": "en Charente", "17": "en Charente-Maritime",
    "18": "dans le Cher", "19": "en Corrèze", "2A": "en Corse-du-Sud", "2B": "en Haute-Corse", "21": "en Côte-d’Or", "22": "dans les Côtes-d’Armor",
    "23": "dans la Creuse", "24": "en Dordogne", "25": "dans le Doubs", "26": "dans la Drôme", "27": "dans l’Eure", "28": "en Eure-et-Loir",
    "29": "dans le Finistère", "30": "dans le Gard", "31": "en Haute-Garonne", "32": "dans le Gers", "33": "en Gironde", "34": "dans l’Hérault",
    "35": "en Ille-et-Vilaine", "36": "dans l’Indre", "37": "en Indre-et-Loire", "38": "en Isère", "39": "dans le Jura", "40": "dans les Landes",
    "41": "en Loir-et-Cher", "42": "dans la Loire", "43": "en Haute-Loire", "44": "en Loire-Atlantique", "45": "dans le Loiret", "46": "dans le Lot",
    "47": "en Lot-et-Garonne", "48": "en Lozère", "49": "en Maine-et-Loire", "50": "dans la Manche", "51": "dans la Marne", "52": "en Haute-Marne",
    "53": "en Mayenne", "54": "en Meurthe-et-Moselle", "55": "dans la Meuse", "56": "dans le Morbihan", "57": "en Moselle", "58": "dans la Nièvre",
    "59": "dans le Nord", "60": "dans l’Oise", "61": "dans l’Orne", "62": "dans le Pas-de-Calais", "63": "dans le Puy-de-Dôme",
    "64": "dans les Pyrénées-Atlantiques", "65": "dans les Hautes-Pyrénées", "66": "dans les Pyrénées-Orientales", "67": "dans le Bas-Rhin",
    "68": "dans le Haut-Rhin", "69": "dans le Rhône", "70": "en Haute-Saône", "71": "en Saône-et-Loire", "72": "dans la Sarthe", "73": "en Savoie",
    "74": "en Haute-Savoie", "75": "à Paris", "76": "en Seine-Maritime", "77": "en Seine-et-Marne", "78": "dans les Yvelines", "79": "dans les Deux-Sèvres",
    "80": "dans la Somme", "81": "dans le Tarn", "82": "en Tarn-et-Garonne", "83": "dans le Var", "84": "dans le Vaucluse", "85": "en Vendée",
    "86": "dans la Vienne", "87": "en Haute-Vienne", "88": "dans les Vosges", "89": "dans l’Yonne", "90": "dans le Territoire de Belfort",
    "91": "dans l’Essonne", "92": "dans les Hauts-de-Seine", "93": "en Seine-Saint-Denis", "94": "dans le Val-de-Marne", "95": "dans le Val-d’Oise",
    "971": "en Guadeloupe", "972": "en Martinique", "973": "en Guyane", "974": "à La Réunion", "976": "à Mayotte", FR: "en France"
  };
  var D = window.ETUDE_RGE, C = document.querySelector(".carte-fr svg");
  if (!D || !C) return;
  var traces = {}; C.querySelectorAll("path").forEach(function (p) { traces[p.getAttribute("data-d")] = p; });
  function $(i) { return document.getElementById(i); }
  function nb(x) { return x.toLocaleString("fr-FR").replace(/\s/g, "\u202f"); }
  function pc(x) { return x.toLocaleString("fr-FR", { minimumFractionDigits: 1, maximumFractionDigits: 1 }) + "\u00a0%"; }
  function maj(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  // Rang, calculé sur la valeur exacte, parmi les départements d'au moins 100 établissements.
  var rangs = Object.keys(D).filter(function (c) { return c !== "FR" && D[c][1] >= 100; })
    .sort(function (a, b) { return D[b][4] / D[b][1] - D[a][4] / D[a][1]; });
  function rang(c) {
    var i = rangs.indexOf(c), n = rangs.length;
    if (i < 0) return "";
    if (i === 0) return "La part la plus élevée de France.";
    if (i < 10) return "Parmi les dix parts les plus élevées de France.";
    if (i === n - 1) return "La part la plus faible de France.";
    if (i >= n - 10) return "Parmi les dix parts les plus faibles de France.";
    return "";
  }

  // --- silhouette et cent points, calculés d'avance (contours.py) : un petit fichier par département ---
  var cache = {}, ICI = "/etude-sites-artisans-rge-france/contours/";
  function forme(c) {
    return cache[c] || (cache[c] = fetch(ICI + c + ".json?v=20270101").then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .catch(function (e) { delete cache[c]; throw e; }));
  }
  function petit(c) { return D[c][1] < 100; }
  function points(c) { return petit(c) ? D[c][1] : 100; }
  function eteintes(c) { return petit(c) ? D[c][4] : Math.round(100 * D[c][4] / D[c][1]); }
  // Les deux phrases sous le titre, communes à la page et à l'image.
  function total(c) { return "France entière : " + pc(D.FR[5]) + "."; }
  function compte(c) {
    var v = D[c];
    if (petit(c)) return "Trop peu d’établissements pour comparer. " + total(c);
    return nb(v[4]) + " établissements sur " + nb(v[1]) + ", soit " + pc(v[5]) + "." + (c === "FR" ? "" : " " + total(c));
  }

  // --- dans la page ---
  var nuit = $("lumieres"), courant = "FR";
  function el(n, a) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); return e; }
  function dessiner(c) {
    if (!nuit) return;
    forme(c).then(function (f) {
      if (c !== courant) return; // un autre département a été choisi entre-temps
      var n = points(c), allumees = n - eteintes(c), r = f.pas * 0.17, m = 6, i, x, y, on, e;
      nuit.setAttribute("viewBox", [-m, -m, f.l + 2 * m, f.h + 2 * m].join(" ")); nuit.textContent = "";
      var g = el("radialGradient", { id: "lueur" }); g.appendChild(el("stop", { offset: "0", "stop-color": "#e8c892", "stop-opacity": ".6" })); g.appendChild(el("stop", { offset: "1", "stop-color": "#e8c892", "stop-opacity": "0" })); nuit.appendChild(g);
      nuit.appendChild(el("path", { d: f.d, "class": "bord" }));
      for (i = 0; i < n; i++) {
        x = f.p[2 * i]; y = f.p[2 * i + 1]; on = i < allumees;
        if (on) { e = el("circle", { cx: x, cy: y, r: r * 3, "class": "halo" }); e.style.animationDelay = (i * 22) + "ms"; nuit.appendChild(e); }
        e = el("circle", { cx: x, cy: y, r: on ? r : r * 0.62, "class": on ? "on" : "off" });
        if (on) e.style.animationDelay = (i * 22) + "ms";
        nuit.appendChild(e);
      }
      nuit.setAttribute("aria-label", maj(OU[c]) + " : sur " + n + " points, " + allumees + " sont allumés.");
    }).catch(function () {
      if (c !== courant) return; // échec tardif d'un département qui n'est plus affiché
      nuit.textContent = ""; nuit.setAttribute("aria-label", "Dessin non chargé."); $("lu-dit").textContent = "Le dessin n’a pas pu être chargé. Vérifiez votre connexion.";
    });
  }
  function voir(c, sansAdresse) {
    var v = D[c]; if (!v) return; courant = c; var reste = v[4] - v[2] - v[3];
    $("lu-dit").textContent = "";
    $("fd-n").textContent = v[0];
    $("fd-t").textContent = pc(v[5]) + " n’indiquent aucun site à eux : " + nb(v[4]) + " établissements RGE sur " + nb(v[1]) + " (" + nb(v[2]) +
      " sans adresse, " + nb(v[3]) + " avec une fiche d’annuaire" + (reste ? ", " + nb(reste) + " avec un réseau social ou une adresse inutilisable" : "") + "). Nom de domaine introuvable : " + nb(v[6]) + ".";
    Object.keys(traces).forEach(function (k) { var o = k === c; traces[k].classList.toggle("choisi", o); if (o) C.appendChild(traces[k]); });
    $("dep").value = c; $("dep2").value = c;
    $("lu-ou").textContent = maj(OU[c]) + ",";
    $("lu-nb").textContent = eteintes(c); $("lu-sur").textContent = points(c);
    $("lu-place").textContent = petit(c) ? "un établissement" : "1 % des professionnels";
    $("lu-detail").textContent = compte(c) + (rang(c) ? " " + rang(c) : "");
    dessiner(c);
    preparer(c);
    if (!sansAdresse && history.replaceState) history.replaceState(null, "", c === "FR" ? location.pathname : "?dep=" + c);
  }

  // --- l'image à publier, 1080 × 1350 (ou plus grande) ---
  function image(c, k, f) {
    var L = 1080, H = 1350, M = 84, v = D[c], t = document.createElement("canvas"), x = t.getContext("2d"), tot = points(c), on = tot - eteintes(c);
    t.width = L * k; t.height = H * k; x.scale(k, k);
    x.fillStyle = "#0f0e0c"; x.fillRect(0, 0, L, H);
    x.textBaseline = "alphabetic"; x.fillStyle = "#efe9df";
    var serif = '"Instrument Serif",Georgia,serif', sans = "Geist,system-ui,sans-serif";
    function ligne(txt, y, police, couleur, serre) { x.font = police; x.fillStyle = couleur; if ("letterSpacing" in x) x.letterSpacing = serre || "0px"; x.fillText(txt, M, y); return x.measureText(txt).width; }
    function tenir(txt, taille, max, famille) { do { x.font = "400 " + taille + "px " + famille; } while (x.measureText(txt).width > max && taille-- > 30); return taille; }
    var lieu = maj(OU[c]) + ",", tl = tenir(lieu, 92, L - 2 * M, serif);
    ligne(lieu, 168, "400 " + tl + "px " + serif, "#efe9df", "-1px");
    var n = ligne(String(eteintes(c)), 262, "400 82px " + sans, "#d9bb8a", "-4px");
    x.font = "400 92px " + serif; x.fillStyle = "#efe9df"; if ("letterSpacing" in x) x.letterSpacing = "-1px"; x.fillText("professionnels RGE", M + n + 20, 262);
    ligne("sur", 356, "400 92px " + serif, "#efe9df", "-1px"); var w = x.measureText("sur").width;
    x.font = "400 82px " + sans; if ("letterSpacing" in x) x.letterSpacing = "-4px"; x.fillText(String(tot), M + w + 18, 356); w += 18 + x.measureText(String(tot)).width;
    x.font = "400 92px " + serif; if ("letterSpacing" in x) x.letterSpacing = "-1px"; x.fillText("n’indiquent", M + w + 22, 356);
    ligne("aucun site à eux", 450, "400 92px " + serif, "#efe9df", "-1px");
    ligne("dans l’annuaire officiel des professionnels RGE", 502, "400 31px " + sans, "#cfc7ba", "-.3px");
    // silhouette
    var z = { x: M, y: 542, l: L - 2 * M, h: 490 }, e = Math.min(z.l / f.l, z.h / f.h), ch = new Path2D(f.d), i;
    x.save(); x.translate(z.x + (z.l - f.l * e) / 2, z.y + (z.h - f.h * e) / 2); x.scale(e, e);
    x.fillStyle = "#171511"; x.fill(ch); x.lineJoin = "round"; x.lineWidth = 1.6 / e; x.strokeStyle = "rgba(200,164,110,.6)"; x.stroke(ch);
    var r = Math.min(f.pas * 0.17, 10 / e);
    for (i = tot - 1; i >= 0; i--) {
      var px = f.p[2 * i], py = f.p[2 * i + 1];
      if (i < on) {
        var h = x.createRadialGradient(px, py, 0, px, py, r * 3.3); h.addColorStop(0, "rgba(232,200,146,.6)"); h.addColorStop(1, "rgba(232,200,146,0)");
        x.fillStyle = h; x.beginPath(); x.arc(px, py, r * 3.3, 0, 7); x.fill();
        x.fillStyle = "#f1d6a6"; x.beginPath(); x.arc(px, py, r, 0, 7); x.fill();
      } else { x.strokeStyle = "#8b8171"; x.lineWidth = 1.7 / e; x.beginPath(); x.arc(px, py, r * 0.66, 0, 7); x.stroke(); }
    }
    x.restore();
    // légende et source
    var y = 1086; x.fillStyle = "#f1d6a6"; x.beginPath(); x.arc(M + 9, y - 9, 9, 0, 7); x.fill();
    x.font = "500 29px " + sans; x.fillStyle = "#efe9df"; if ("letterSpacing" in x) x.letterSpacing = "-.3px"; x.fillText("un site à soi", M + 32, y);
    var d = M + 32 + x.measureText("un site à soi").width + 46; x.strokeStyle = "#a59a88"; x.lineWidth = 2; x.beginPath(); x.arc(d + 8, y - 9, 7.5, 0, 7); x.stroke(); x.fillText("aucun site indiqué", d + 30, y);
    ligne(compte(c), 1134, "400 29px " + sans, "#cfc7ba", "-.3px");
    ligne("Certains peuvent avoir un site qu’ils n’ont pas déclaré.", 1175, "400 29px " + sans, "#cfc7ba", "-.3px");
    x.fillStyle = "rgba(239,233,223,.2)"; x.fillRect(M, 1208, L - 2 * M, 1);
    ligne("Étude DIG16, décembre 2026, d’après les données ouvertes de l’ADEME.", 1250, "400 24px " + sans, "#a8a093", "0px");
    ligne("dig16.fr/etude-sites-artisans-rge-france", 1286, "500 24px " + sans, "#d9bb8a", "0px");
    x.font = "400 24px " + sans; x.fillStyle = "#a8a093"; x.fillText("Contour : IGN", L - M - x.measureText("Contour : IGN").width, 1286);
    return t;
  }
  function nomImage(c) { return "etude-rge-" + D[c][0].normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-") + ".png"; }
  function polices() {
    var F = document.fonts;
    return F && F.load ? Promise.all([F.load('400 92px "Instrument Serif"'), F.load("400 82px Geist"), F.load("500 29px Geist")]).catch(function () {}) : Promise.resolve();
  }
  function fabriquer(c, k) { return Promise.all([forme(c), polices()]).then(function (z) { return image(c, k || 1, z[0]); }); }
  function fichier(c) { return fabriquer(c).then(function (t) { return new Promise(function (ok, non) { t.toBlob(function (b) { if (b) ok(b); else non(new Error("image")); }, "image/png"); }); }); }
  window.ETUDE_IMAGE = fabriquer;

  $("dep").addEventListener("change", function () { voir(this.value); });
  $("dep2").addEventListener("change", function () { voir(this.value); });
  Object.keys(traces).forEach(function (k) { traces[k].addEventListener("click", function () { voir(k); }); });
  $("lu-image").addEventListener("click", function () {
    var c = courant, dit = $("lu-dit");
    fichier(c).then(function (b) {
      var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = nomImage(c);
      document.body.appendChild(a); a.click(); a.remove(); setTimeout(function () { URL.revokeObjectURL(a.href); }, 40000); // Safari demande d'abord une confirmation
      dit.textContent = "Téléchargement lancé.";
    }).catch(function () { dit.textContent = "L’image n’a pas pu être préparée. Vérifiez votre connexion, puis touchez de nouveau le bouton."; });
  });
  var partage = $("lu-partage");
  try { if (navigator.canShare && navigator.canShare({ files: [new File([""], "a.png", { type: "image/png" })] })) partage.hidden = false; } catch (e) { /* partage de fichier absent : le bouton reste caché */ }
  // Le partage doit suivre le geste sans attendre (règle de Safari) : l'image du département affiché est prête d'avance.
  var pret = null;
  function preparer(c) {
    if (partage.hidden) return;
    pret = null; partage.disabled = true;
    fichier(c).then(function (b) { if (c === courant) { pret = new File([b], nomImage(c), { type: "image/png" }); partage.disabled = false; } }).catch(function () { /* hors connexion : le bouton reste inactif */ });
  }
  partage.addEventListener("click", function () {
    var c = courant; if (!pret) return;
    navigator.share({ files: [pret], text: maj(OU[c]) + ", " + eteintes(c) + " professionnels RGE sur " + points(c) + " n’indiquent aucun site à eux dans l’annuaire officiel. https://dig16.fr/etude-sites-artisans-rge-france/" + (c === "FR" ? "" : "?dep=" + c) })
      .catch(function () { /* partage annulé par la personne */ });
  });

  // Connexion revenue : on redessine ce qui manquait.
  window.addEventListener("online", function () { voir(courant, true); });

  var demande = (new URLSearchParams(location.search).get("dep") || "").toUpperCase();
  voir(D[demande] ? demande : "FR", true);
  if (D[demande] && demande !== "FR") window.addEventListener("load", function () { $("lu-titre").scrollIntoView({ block: "start" }); });
})();
