// Interface des cinq outils : pourcentage, nombre au hasard, dés, mot de passe, roue de la chance.
// Les libellés viennent de window.GEN_TXT (écrit par build_gen.py), les calculs de window.Gen (gen.js). Aucune donnée n'est envoyée ni conservée.
(function () {
  "use strict";
  var T = window.GEN_TXT, G = window.Gen, U = T.t, C = T.commun;
  function $(id) { return document.getElementById(id); }
  function sub(s, o) { return String(s).replace(/\{(\w+)\}/g, function (m, k) { return Object.prototype.hasOwnProperty.call(o, k) ? o[k] : m; }); }
  function num(texte) { return G.parseNombre(texte, T.sepDec); }
  function fixe(v, dec) { return v.toLocaleString(T.locale, { minimumFractionDigits: dec, maximumFractionDigits: dec }); }
  function vider(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function el(nom, classe, texte) { var e = document.createElement(nom); if (classe) e.className = classe; if (texte != null) e.textContent = texte; return e; }

  var minuteur = null;
  function info(message) {
    var e = $("info"); if (!e) return;
    e.textContent = message; e.hidden = false;
    clearTimeout(minuteur); minuteur = setTimeout(function () { e.hidden = true; }, 2500);
  }
  function copier(texte, source) {
    if (!texte) return;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texte).then(function () { info(C.copie); }, function () { if (source && source.select) source.select(); info(C.echec); });
    } else { if (source && source.select) source.select(); info(C.echec); }
  }

  // ------------------------------------------------------------------ pourcentage
  function initPct() {
    var op = $("op"), sens = $("sens"), a = $("a"), b = $("b"), la = $("la"), lb = $("lb"), blocB = $("bloc-b"), blocSens = $("bloc-sens"),
        grand = $("grand"), phrase = $("phrase");
    var AVEC_SENS = { appliquer: 1, retrouver: 1, inverse: 1 };
    function f(v) { return G.formater(v, T.locale, 4); }
    function afficher(g, p, erreur) { grand.textContent = g; phrase.textContent = p; phrase.className = "phrase" + (erreur ? " ko" : ""); }
    function maj() {
      var o = op.value, ch = U.champs[o], s = sens.value === "moins" ? -1 : 1, besoinB = !!ch[1];
      la.textContent = ch[0]; lb.textContent = ch[1]; blocB.hidden = !besoinB; blocSens.hidden = !AVEC_SENS[o];
      var ta = a.value.trim(), tb = b.value.trim();
      if (!ta || (besoinB && !tb)) { afficher("—", U.vide, false); return; }
      var x = num(ta), y = besoinB ? num(tb) : 0;
      if (isNaN(x) || isNaN(y)) { afficher("—", U.err_nombre, true); return; }
      var P = G.pct, r, g, d = { p: T.pc, a: f(x), b: f(y) }, ph = U.phrases[o], cle = s === 1 ? "plus" : "moins";
      if (o === "partDe") { r = P.partDe(x, y); g = f(r); }
      else if (o === "quel") {
        if (y === 0) { afficher("—", U.err_zero_b, true); return; }
        r = P.quelPourcentage(x, y); g = f(r) + T.pc;
      } else if (o === "evolution") {
        if (x === 0) { afficher("—", U.err_zero_a, true); return; }
        r = P.evolution(x, y);
        if (isFinite(r)) { g = (f(r) === "0" ? "" : r > 0 ? "+" : "") + f(r) + T.pc; ph = f(r) === "0" ? ph.egal : r > 0 ? ph.haut : ph.bas; r = Math.abs(r); }
      } else if (o === "appliquer") { r = P.appliquer(y, x, s); g = f(r); ph = ph[cle]; }
      else if (o === "retrouver") { r = P.retrouver(y, x, s); g = f(r); ph = ph[cle]; }
      else { r = P.inverse(x, s); g = f(r) + T.pc; ph = ph[cle]; if (isFinite(r)) r = Math.abs(r); }
      if (!isFinite(r)) { afficher("—", o === "retrouver" || o === "inverse" ? U.err_impossible : U.err_nombre, true); return; }
      d.r = f(r);
      afficher(g, sub(typeof ph === "string" ? ph : "", d), false);
    }
    op.addEventListener("change", maj); sens.addEventListener("change", maj); a.addEventListener("input", maj); b.addEventListener("input", maj);
    $("copier").addEventListener("click", function () { var t = grand.textContent; if (t && t !== "—") copier(t); });
    maj();
  }

  // ------------------------------------------------------------------ nombre au hasard
  function initNombre() {
    var res = $("resultat"), dernier = "", btn = $("copier");
    function afficher(noeud, erreur) { vider(res); res.className = "resultat" + (erreur ? " ko" : ""); res.appendChild(noeud); }
    $("form").addEventListener("submit", function (e) {
      e.preventDefault();
      var mn = num($("min").value), mx = num($("max").value), n = num($("quantite").value), dec = num($("decimales").value);
      var erreur = null;
      if (isNaN(mn) || isNaN(mx)) erreur = U.err.nombres;
      else if (isNaN(dec)) erreur = U.err.decimales;
      if (!erreur) {
        var r = G.nombresAleatoires({ min: mn, max: mx, nombre: n, decimales: dec, unique: $("unique").checked, tri: $("tri").checked });
        if (r.erreur) erreur = sub(U.err[r.erreur] || U.err.nombres, { n: r.disponible != null ? fixe(r.disponible, 0) : "" });
        else {
          var bloc = el("div"), liste = r.valeurs.map(function (v) { return fixe(v, dec); });
          if (liste.length === 1) bloc.appendChild(el("p", "grand-nb", liste[0]));
          else {
            var ul = el("ul", "puces");
            liste.forEach(function (t) { ul.appendChild(el("li", null, t)); });
            bloc.appendChild(ul);
            bloc.appendChild(el("p", "phrase", sub(U.somme, { s: fixe(r.somme, dec) })));
          }
          dernier = liste.join("; "); btn.hidden = false;
          afficher(bloc, false);
          return;
        }
      }
      dernier = ""; btn.hidden = true; afficher(el("p", "phrase ko", erreur), true);
    });
    btn.addEventListener("click", function () { copier(dernier); });
  }

  // ------------------------------------------------------------------ dés
  function initDes() {
    var res = $("resultat"), faces = $("faces"), perso = $("faces-perso"), blocPerso = $("bloc-perso");
    function majFaces() { blocPerso.hidden = faces.value !== "autre"; }
    faces.addEventListener("change", majFaces); majFaces();
    $("form").addEventListener("submit", function (e) {
      e.preventDefault();
      var n = num($("nombre").value), f = faces.value === "autre" ? num(perso.value) : +faces.value;
      var r = G.lancerDes(n, f);
      vider(res);
      if (r.erreur) { res.className = "resultat ko"; res.appendChild(el("p", "phrase ko", U.err[r.erreur])); return; }
      res.className = "resultat";
      var ul = el("ul", "des");
      r.valeurs.forEach(function (v) { ul.appendChild(el("li", "de", fixe(v, 0))); });
      res.appendChild(ul);
      if (r.valeurs.length > 1) res.appendChild(el("p", "grand-nb", sub(U.total, { t: fixe(r.total, 0) })));
      res.appendChild(el("p", "phrase", sub(U.plage, { n: fixe(n, 0), f: fixe(f, 0), min: fixe(r.min, 0), max: fixe(r.max, 0) })));
      ul.classList.remove("lance"); void ul.offsetWidth; ul.classList.add("lance");
    });
  }

  // ------------------------------------------------------------------ mot de passe
  function initMdp() {
    var len = $("longueur"), rng = $("longueur-r"), champ = $("mdp"), statut = $("statut"), details = $("details"), niveau = $("niveau"), nom = $("niveau-nom");
    var cases = { minuscules: $("c-min"), majuscules: $("c-maj"), chiffres: $("c-chi"), symboles: $("c-sym"), sansAmbigus: $("c-amb") };
    function erreur(message) {
      champ.value = ""; details.textContent = ""; niveau.setAttribute("data-n", "-1"); nom.textContent = "";
      statut.textContent = message; statut.className = "phrase ko";
    }
    function generer(annoncer) {
      var o = { longueur: num(len.value) }, k, familles = 0;
      for (k in cases) { o[k] = cases[k].checked; if (o[k] && k !== "sansAmbigus") familles++; }
      if (!familles) { erreur(U.err.familles); return; }
      if (isNaN(o.longueur)) { erreur(sub(U.err.longueur, { min: familles })); return; }
      var r = G.motDePasse(o);
      if (r.erreur) { erreur(sub(U.err[r.erreur] || U.err.tirage, { min: familles })); return; }
      var bits = Math.floor(r.entropie), n = G.niveau(r.entropie);
      champ.value = r.mot;
      details.textContent = sub(U.entropie, { b: fixe(bits, 0) }) + " · " + sub(U.jeu, { k: fixe(r.taille, 0) });
      niveau.setAttribute("data-n", String(n)); nom.textContent = U.niveaux[n];
      statut.className = "phrase";
      statut.textContent = annoncer ? sub(U.statut, { n: fixe(r.mot.length, 0) }) + " " + sub(U.entropie, { b: fixe(bits, 0) }) + "." : "";
    }
    rng.addEventListener("input", function () { len.value = rng.value; generer(true); });
    len.addEventListener("change", function () {
      var v = num(len.value);
      if (!isNaN(v)) rng.value = Math.max(+rng.min, Math.min(+rng.max, v));
      generer(true);
    });
    Object.keys(cases).forEach(function (k) { cases[k].addEventListener("change", function () { generer(true); }); });
    $("generer").addEventListener("click", function () { generer(true); });
    $("copier").addEventListener("click", function () { if (champ.value) copier(champ.value, champ); });
    champ.addEventListener("focus", function () { champ.select(); });
    generer(false);
  }

  // ------------------------------------------------------------------ roue de la chance
  function initRoue() {
    var liste = $("liste"), canvas = $("roue"), bouton = $("tourner"), retirer = $("retirer"), res = $("resultat"), compte = $("compte");
    var ctx = canvas.getContext("2d"), PALETTE = ["#b8432b", "#1d2b4f", "#2f7a4f", "#7a4b9a", "#b8741a", "#1f6f8b", "#a63a63", "#5a6b2a"];
    var angle = 0, tourne = false, jeton = 0, aRetirer = null, attente = null;
    var reduit = function () { return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches); };

    function couleur(i, n) { var c = i % PALETTE.length; if (i === n - 1 && c === 0 && n > 1) c = 3; return PALETTE[c]; }
    function dessiner(items) {
      var n = items.length, S = canvas.width, c = S / 2, r = c - 8, part = 2 * Math.PI / Math.max(n, 1), i;
      ctx.clearRect(0, 0, S, S);
      if (n < 2) {
        ctx.beginPath(); ctx.arc(c, c, r, 0, 2 * Math.PI); ctx.fillStyle = "#8a8f9c"; ctx.fill();
        ctx.fillStyle = "#fff"; ctx.font = "bold " + Math.round(r * 0.5) + "px system-ui, sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText("?", c, c);
        return;
      }
      var taille = Math.max(9, Math.min(r * 0.11, part * r * 0.5));
      for (i = 0; i < n; i++) {
        var debut = -Math.PI / 2 + i * part;
        ctx.beginPath(); ctx.moveTo(c, c); ctx.arc(c, c, r, debut, debut + part); ctx.closePath();
        ctx.fillStyle = couleur(i, n); ctx.fill();
        ctx.lineWidth = 2; ctx.strokeStyle = "rgba(255,255,255,.85)"; ctx.stroke();
      }
      ctx.font = "bold " + Math.round(taille) + "px system-ui, sans-serif"; ctx.textAlign = "right"; ctx.textBaseline = "middle"; ctx.fillStyle = "#fff";
      for (i = 0; i < n; i++) {
        var t = items[i], maxi = r * 0.72;
        if (ctx.measureText(t).width > maxi) { while (t.length > 1 && ctx.measureText(t + "…").width > maxi) t = t.slice(0, -1); t += "…"; }
        ctx.save(); ctx.translate(c, c); ctx.rotate(-Math.PI / 2 + (i + 0.5) * part); ctx.fillText(t, r - 16, 0); ctx.restore();
      }
      ctx.beginPath(); ctx.arc(c, c, r * 0.09, 0, 2 * Math.PI); ctx.fillStyle = "#f6f1e7"; ctx.fill(); ctx.lineWidth = 3; ctx.strokeStyle = "#1d2b4f"; ctx.stroke();
    }
    function aplatir() { canvas.style.transition = "none"; canvas.style.transform = "rotate(0rad)"; angle = 0; canvas.removeAttribute("data-gagnant"); canvas.removeAttribute("data-angle"); }
    function nbLignes() { return liste.value.split(/\r\n|\r|\n/).filter(function (s) { return s.trim(); }).length; }
    function redessiner() {
      var items = G.lignes(liste.value);
      aplatir(); dessiner(items);
      canvas.setAttribute("aria-label", sub(U.roue_label, { n: items.length, liste: items.slice(0, 12).join(", ") + (items.length > 12 ? "…" : "") }));
      var total = nbLignes();
      compte.textContent = sub(U.nombre, { n: Math.min(total, 100) }) + (total > 100 ? " · " + U.trop : "");
    }
    function planifier() { if (attente) return; attente = requestAnimationFrame(function () { attente = null; redessiner(); }); }
    function retirerLigne(idx) {
      var brut = liste.value.split(/\r\n|\r|\n/), k = -1, sortie = [], i;
      for (i = 0; i < brut.length; i++) { if (brut[i].trim()) { k++; if (k === idx) continue; } sortie.push(brut[i]); }
      liste.value = sortie.join("\n");
    }
    function message(noeud, erreur) { vider(res); res.className = "resultat" + (erreur ? " ko" : ""); res.appendChild(noeud); }

    function tourner() {
      if (tourne) return;
      if (aRetirer && retirer.checked && G.lignes(liste.value).join("\n") === aRetirer.snap) { retirerLigne(aRetirer.idx); redessiner(); }
      aRetirer = null;
      var items = G.lignes(liste.value);
      if (items.length < 2) { message(el("p", "phrase ko", U.err.min), true); return; }
      var tirage = G.tirerRoue(items.length), cible = tirage.angle + 2 * Math.PI * Math.ceil(angle / (2 * Math.PI)), mon = ++jeton;
      function fin() {
        if (mon !== jeton || !tourne) return;
        tourne = false; angle = cible; bouton.setAttribute("aria-disabled", "false"); liste.readOnly = false; res.removeAttribute("aria-busy");
        canvas.setAttribute("data-gagnant", String(tirage.gagnant)); canvas.setAttribute("data-angle", String(cible));
        aRetirer = { idx: tirage.gagnant, snap: items.join("\n") };
        var p = el("p", "gagnant"); p.textContent = sub(U.gagnant, { nom: items[tirage.gagnant] });
        message(p, false);
      }
      tourne = true; bouton.setAttribute("aria-disabled", "true"); liste.readOnly = true; res.setAttribute("aria-busy", "true");
      message(el("p", "phrase", U.tourne), false);
      if (reduit()) {
        canvas.style.transition = "none"; canvas.style.transform = "rotate(" + cible + "rad)"; fin();
      } else {
        canvas.style.transition = "none"; canvas.style.transform = "rotate(" + angle + "rad)"; void canvas.offsetWidth;
        canvas.style.transition = "transform 4.8s cubic-bezier(.15,.62,.12,1)"; canvas.style.transform = "rotate(" + cible + "rad)";
        canvas.addEventListener("transitionend", function onFin(e) { if (e.propertyName === "transform") { canvas.removeEventListener("transitionend", onFin); fin(); } });
        setTimeout(fin, 5400);
      }
    }
    bouton.addEventListener("click", tourner);
    liste.addEventListener("input", planifier);
    liste.addEventListener("keydown", function (e) { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); tourner(); } });
    redessiner();
  }

  var outils = { pct: initPct, nombre: initNombre, des: initDes, mdp: initMdp, roue: initRoue };
  if (outils[T.tool]) outils[T.tool]();
})();
