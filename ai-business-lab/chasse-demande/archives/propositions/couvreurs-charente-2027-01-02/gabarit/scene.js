/* Visite du toit (DIG16, 02/01/2027). Une seule prise de vue : les gros plans ont été calculés depuis le même point,
   ils se superposent donc exactement à la vue large. La caméra suit le défilement ; aucune bibliothèque. */
(function () {
  "use strict";
  var visite = document.getElementById("toit"), c = visite && visite.querySelector("canvas");
  if (!c || !c.getContext) return;
  var g = c.getContext("2d"), scene = visite.querySelector(".scene"), zone = visite.querySelector(".reperes"), source = visite.querySelector("picture img");
  var haltes = [].slice.call(visite.querySelectorAll(".haltes > li"));
  var calme = matchMedia("(prefers-reduced-motion: reduce)");
  // Cadres : centre (u, v) et largeur, hauteur utiles dans l'image (0 à 1).
  var V = {
    arrivee:   { c: [.515, .545], w: .78, h: .74 },
    toit:      { c: [.515, .440], w: .78, h: .50 },
    cheminee:  { c: [.440, .322], w: .165, h: .215, r: [[.449, .3445, "Solin, le raccord en zinc", "d"]] },
    faitage:   { c: [.640, .405], w: .180, h: .215, r: [[.6883, .3513, "Faîtière déplacée", "g"], [.5897, .4559, "Tuile glissée", "d"]] },
    mousse:    { c: [.270, .375], w: .190, h: .240, r: [[.2709, .3446, "Mousse", "d"]] },
    gouttiere: { c: [.628, .600], w: .180, h: .220, r: [[.6165, .5752, "Feuilles dans la gouttière", "g"], [.6152, .6499, "Coulure", "d"]] },
    couverture:{ c: [.628, .440], w: .380, h: .330 },
    dessous:   { c: [.620, .452], w: .310, h: .290, r: [[.5924, .4709, "Tuiles de dessous", "d"]] },
    planches:  { c: [.632, .452], w: .330, h: .300, r: [[.6364, .4596, "Voliges", "d"]] },
    charpente: { c: [.636, .452], w: .310, h: .290, r: [[.6283, .4209, "Chevron", "d"], [.6514, .4759, "Panne", "g"]] },
    refait:    { c: [.515, .500], w: .78, h: .62 }
  };
  // Gros plans : rectangle dans l'image.
  var P = { cheminee: [.33, .17, .55, .53], faitage: [.53, .26, .75, .553333], mousse: [.15, .23, .39, .55], gouttiere: [.47, .43, .71, .75] };
  var R = [.42, .26, .85, .6067], G0 = [.5552, .3248], G1 = [.454, .516], D0 = [.8009, .3885], D1 = [.715, .6004];
  ["couche0", "couche1", "couche2", "couche3"].forEach(function (n) { P[n] = R; });
  var ORDRE = ["", "", "cheminee", "faitage", "mousse", "gouttiere", "couche0", "couche1", "couche2", "couche3", "neuf"];
  var ecran = matchMedia("(min-width:900px), (orientation:landscape) and (max-height:520px) and (min-width:560px)");
  var noms = haltes.map(function (h) { return h.getAttribute("data-vue"); }), iCouv = noms.indexOf("couverture");
  var bulles = {}, I = {}, L = 0, H = 0, dpr = 1, pc = false, pts = [], boite0 = null, pret = false, attendu = false, charge = false, demandees = {}, bords = [], cartes = [], debut = 0, fin0 = 0, racine = document.documentElement;
  var suffixe = "", ext = "webp";
  // Moment où la vue change entre deux haltes : au téléphone, quand le texte passe devant l'image ; à l'ordinateur, au milieu.
  var DEB = .2, DUR = .6, eco = navigator.connection && navigator.connection.saveData;

  function doux(t) { t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
  function entre(a, b, t) { return a + (b - a) * t; }

  function image(nom, fin) {
    var i = new Image(); i.decoding = "async";
    i.onload = function () {
      var r = P[nom]; if (!r) { I[nom] = i; fin(); return; }
      // Bords fondus : le gros plan se perd dans la vue large.
      var k = document.createElement("canvas"); k.width = i.naturalWidth; k.height = i.naturalHeight; var x = k.getContext("2d");
      x.drawImage(i, 0, 0); x.globalCompositeOperation = "destination-in";
      [[k.width, 0], [0, k.height]].forEach(function (s) { var d = x.createLinearGradient(0, 0, s[0], s[1]); d.addColorStop(0, "transparent"); d.addColorStop(.07, "#000"); d.addColorStop(.93, "#000"); d.addColorStop(1, "transparent"); x.fillStyle = d; x.fillRect(0, 0, k.width, k.height); });
      I[nom] = k; fin();
    };
    // Toit refait absent : on revient à la vue large plutôt que de laisser un toit ouvert.
    i.onerror = function () { if (nom === "neuf") I.neuf = I.large; fin(); };
    i.src = "/" + (nom === "neuf" ? "toit-neuf" : "toit-" + nom) + suffixe + "." + ext;
  }
  function gros() {
    if (charge) return; charge = true;
    var f = ["cheminee", "couche0"].concat(ORDRE.slice(3));
    (function suite() { var n = f.shift(); if (n) { if (demandees[n]) suite(); else { demandees[n] = 1; image(n, function () { demander(); suite(); }); } } })();
  }
  // Économie de données : seulement les gros plans proches de la halte en cours, et seulement si la visite est à l'écran.
  function charger(pos) { ORDRE.forEach(function (n, k) { if (n && !demandees[n] && Math.abs(pos - k) < 1.7) { demandees[n] = 1; image(n, demander); } }); }

  function mesurer() {
    dpr = Math.min(2, window.devicePixelRatio || 1); L = scene.clientWidth; H = scene.clientHeight; pc = ecran.matches; DEB = pc ? .18 : .30; DUR = pc ? .64 : .56;
    c.width = Math.round(L * dpr); c.height = Math.round(H * dpr);
    var haut = visite.getBoundingClientRect().top + scrollY, e = innerHeight;
    pts = haltes.map(function (li, k) {
      if (!k) return 0;
      var r = li.firstElementChild.getBoundingClientRect(), y = r.top + scrollY;
      return Math.max(0, pc ? y + r.height / 2 - e / 2 : y + r.height - e + 14);
    });
    var t = haltes[0].firstElementChild.getBoundingClientRect(), bas = t.bottom + scrollY - haut;
    var libre = e - haut - bas - 14;
    boite0 = { y: bas + 6, h: Math.max(190, libre > 290 ? libre - 62 : libre) };
    debut = haut; fin0 = haut + visite.offsetHeight;
    bords = haltes.map(function (li) { return li.firstElementChild.getBoundingClientRect().right; });
    cartes = haltes.slice(1).map(function (li) { var r = li.firstElementChild.getBoundingClientRect(); return [r.top + scrollY, r.bottom + scrollY]; });
    for (var id in bulles) placer(bulles[id]);
    demander();
  }
  // Étiquette d'un repère : le point reste sur sa cible ; le texte passe de l'autre côté, ou dessous, s'il manque de place.
  function placer(b) {
    var p = pt(b.r, cadre(noms[b.j], b.j)), g1 = pc ? bords[b.j] + 8 : 8, d1 = L - 8, w = b.w, d = 15, a = -15 - w, x = b.r[3] === "d" ? d : a, y = 0;
    if (p[0] + x < g1 || p[0] + x + w > d1) x = x === d ? a : d;
    if (p[0] + x < g1 || p[0] + x + w > d1) { x = Math.max(g1 - p[0], Math.min(d1 - w - p[0], -w / 2)); y = 29; }
    b.lastChild.style.transform = "translate(" + x.toFixed(1) + "px," + y + "px) translateY(-50%)";
  }
  // Place d'un cadre à l'écran : sur téléphone au-dessus du texte, sur ordinateur à droite du texte.
  function cadre(nom, k) {
    var v = V[nom], x, y, w, h;
    if (pc) {
      // À droite du texte ; les vues d'ensemble ne passent jamais dessous, les gros plans se fondent sous le voile.
      var g0 = Math.max(28, (L - 1104) / 2), large = v.w > .7;
      x = bords[k] + (large ? 14 : L < 900 ? 20 : 60); w = L - x - (large ? 0 : Math.min(60, g0 * .3)); y = H * .04; h = innerHeight * .92; if (!k) { y = 0; h = innerHeight - Math.min(90, debut); }
    }
    else { x = 0; w = L; y = 64; h = Math.max(200, innerHeight * .50 - 20); if (!k) { y = boite0.y; h = boite0.h; } }
    var s = Math.min(w / (v.w * 4), h / (v.h * 3));
    return { u: v.c[0] * 4, v: v.c[1] * 3, s: s, x: x + w / 2, y: y + h / 2, o: v.w > .7 ? 0 : 1 };
  }
  function melange(a, b, t) {
    var l = Math.hypot(a.u - b.u, a.v - b.v) * Math.sqrt(a.s * b.s) / Math.min(L, H), recul = Math.min(.55, l * .22) * Math.sin(Math.PI * t);
    return { u: entre(a.u, b.u, t), v: entre(a.v, b.v, t), s: Math.exp(entre(Math.log(a.s), Math.log(b.s), t) - recul), x: entre(a.x, b.x, t), y: entre(a.y, b.y, t), o: entre(a.o, b.o, t) };
  }
  function poser(i, r, k) { g.drawImage(i, (k.x + (r[0] * 4 - k.u) * k.s) * dpr, (k.y + (r[1] * 3 - k.v) * k.s) * dpr, (r[2] - r[0]) * 4 * k.s * dpr, (r[3] - r[1]) * 3 * k.s * dpr); }
  function pt(p, k) { return [k.x + (p[0] * 4 - k.u) * k.s, k.y + (p[1] * 3 - k.v) * k.s]; }
  // Partie déjà découverte : au-dessus d'une ligne parallèle au faîtage, qui descend vers la gouttière (ou remonte pour la repose).
  function decoupe(t, k, dessus) {
    var a = [entre(G0[0], G1[0], t), entre(G0[1], G1[1], t)], b = [entre(D0[0], D1[0], t), entre(D0[1], D1[1], t)], p = pt(a, k), q = pt(b, k), dx = q[0] - p[0], dy = q[1] - p[1], n = 9;
    var x0 = p[0] - dx * n, y0 = p[1] - dy * n, x1 = q[0] + dx * n, y1 = q[1] + dy * n, z = (dessus ? -1 : 1) * 9999;
    g.beginPath(); g.moveTo(x0 * dpr, y0 * dpr); g.lineTo(x1 * dpr, y1 * dpr); g.lineTo(x1 * dpr, (y1 + z) * dpr); g.lineTo(x0 * dpr, (y0 + z) * dpr); g.closePath(); g.clip();
  }
  var TOUT = [0, 0, 1, 1];
  function peindre(k, pos) {
    var large = I.large, e = pos - iCouv, fin = iCouv + 4;
    poser(large, TOUT, k);
    var pres = doux((k.s * 4 / Math.max(L * .62, 320) - 1) / .5);
    if (pres > 0 && e < 3.95) {
      g.globalAlpha = pres * alpha;
      if (I.couche0) poser(I.couche0, R, k);
      for (var n in P) if (n.indexOf("couche") && I[n]) poser(I[n], P[n], k);
      g.globalAlpha = alpha;
    }
    for (var j = 1; j <= 3; j++) {
      var i = I["couche" + j], t = (e - (j - 1) - DEB) / DUR; if (!i || t <= 0) continue;
      if (t >= 1) { if (!(e - j - DEB >= DUR && I["couche" + (j + 1)])) poser(i, R, k); continue; }
      g.save(); decoupe(entre(-.12, 1.1, t), k, true); poser(i, R, k); g.restore();
    }
    if (I.neuf && pos > fin - 1 + DEB) {
      var q = (pos - (fin - 1) - DEB) / DUR;
      if (q >= 1) poser(I.neuf, TOUT, k); else { g.save(); decoupe(entre(1.5, -1.5, doux(q)), k, false); poser(I.neuf, TOUT, k); g.restore(); }
    }
  }
  var alpha = 1;
  function reperes(k, pos) {
    noms.forEach(function (n, j) {
      (V[n].r || []).forEach(function (r, m) {
        var id = n + m, b = bulles[id];
        var e = pos - j, o = e < 0 ? doux((e + .24) / .12) : 1 - doux((e - .20) / .12);
        if (!b) { if (o <= 0) return; b = bulles[id] = document.createElement("div"); b.className = "repere"; b.innerHTML = "<i></i><b></b>"; b.lastChild.textContent = r[2]; zone.appendChild(b); b.w = b.lastChild.offsetWidth; b.r = r; b.j = j; placer(b); }
        b.style.opacity = o; if (o <= 0) return;
        var p = pt(r, k);
        b.style.transform = "translate(" + p[0].toFixed(1) + "px," + p[1].toFixed(1) + "px)";
      });
    });
  }
  function dessiner() {
    attendu = false; if (!I.large) return;
    // Consigne du pouce : en bas au départ, puis en haut ; elle s'efface quand un texte passe dessous.
    var bas = scrollY + innerHeight, premiere = cartes[0][0] - 96, depart = bas < premiere;
    racine.classList.toggle("depart", !pc && depart);
    racine.classList.toggle("sans-suite", !pc && !depart && (bas < premiere + 190 || cartes.some(function (q) { return q[0] - scrollY < 80 && q[1] - scrollY > 4; })));
    if (scrollY > fin0 || scrollY + innerHeight < debut) return;
    var y = scrollY, n = pts.length, k = 0; while (k < n - 1 && y >= pts[k + 1]) k++;
    var f = k < n - 1 ? Math.max(0, Math.min(1, (y - pts[k]) / Math.max(1, pts[k + 1] - pts[k]))) : 0, pos = k + f;
    charger(pos); if (!eco && scrollY > 4) gros();
    var a = cadre(noms[k], k), b = k < n - 1 ? cadre(noms[k + 1], k + 1) : a, t = doux((f - DEB) / DUR);
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = alpha = 1; g.fillStyle = "#dde8ea"; g.fillRect(0, 0, c.width, c.height);
    if (k === n - 1) { var d = Math.min(1, (y - pts[k]) / innerHeight); a.s *= 1 + .05 * d; }
    scene.style.setProperty("--voile", entre(a.o, b.o, t).toFixed(3));
    if (calme.matches) {
      // Mouvement réduit : pas de zoom ; la vue suivante apparaît en fondu et glisse avec le défilement.
      a.y -= 18 * f; b.y += 18 * (1 - f);
      peindre(a, pos); if (t > 0) { g.globalAlpha = alpha = t; peindre(b, pos); g.globalAlpha = alpha = 1; }
      reperes(t < .5 ? a : b, pos);
    } else {
      // Entre deux haltes la vue continue de s'approcher doucement : elle ne se fige jamais.
      var m = melange(a, b, t), pres = f < .5 ? f : 1 - f; if (k || f > .5) m.s *= 1 + .05 * (1 - Math.min(1, pres / .3)) * (k && k < n - 1 ? 1 : .5);
      peindre(m, pos); reperes(m, pos);
    }
    if (!pret) { pret = true; visite.classList.add("pret"); }
  }
  function demander() { if (!attendu) { attendu = true; requestAnimationFrame(dessiner); } }

  function lancer() {
    I.large = source; var u = source.currentSrc || source.src; ext = /\.avif/.test(u) ? "avif" : "webp"; suffixe = /-m\./.test(u) ? "-m" : "";
    mesurer();
    addEventListener("scroll", demander, { passive: true });
    var l = innerWidth; addEventListener("resize", function () { if (innerWidth !== l || pc) { l = innerWidth; mesurer(); } });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(mesurer);
    addEventListener("load", mesurer); if (calme.addEventListener) calme.addEventListener("change", demander);
  }
  // Image principale absente : on garde les textes, sans scène ni consigne.
  function sans() { visite.classList.add("sans"); visite.removeAttribute("data-suite"); racine.classList.remove("depart", "sans-suite"); }
  if (source.complete) { if (source.naturalWidth) lancer(); else sans(); }
  else { source.addEventListener("load", lancer, { once: true }); source.addEventListener("error", sans, { once: true }); }
})();
