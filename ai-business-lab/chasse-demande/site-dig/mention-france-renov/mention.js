/* Mention France Rénov' (01/01/2027) : le test lit la page indiquée par /api/test-pouce (rien n'est enregistré), puis regles.js
   cherche les travaux cités et la mention, dans le navigateur. */
(function () {
  const $ = (s) => document.querySelector(s), R = window.MentionRenov;
  const ins = (t) => t.replace(/« /g, "«\u00a0").replace(/ ([»:;?!])/g, "\u00a0$1").replace(/'/g, "’");
  const el = (n, c, t) => { const e = document.createElement(n); if (c) e.className = c; if (t !== undefined) e.textContent = ins(t); return e; };
  const court = (u) => u.replace(/^https?:\/\//, "").replace(/^www\./, "").replace(/\/$/, "");
  const dire = (t) => { $("#etat").textContent = ins(t); };

  /* ---- le test ---- */
  async function lirePage(adresse) {
    const r = await fetch("/api/test-pouce?complet=1&url=" + encodeURIComponent(adresse));
    return r.json();
  }
  function ligne(classe, signe, titre, texte) {
    const d = el("div", "ligne " + classe), p = el("div", "pastille", signe), t = el("div");
    p.setAttribute("aria-hidden", "true"); t.append(el("b", "", titre), el("span", "", texte)); d.append(p, t); return d;
  }
  const OEIL = "Une bannière ajoutée par un script m'échappe : regardez aussi votre page sur votre téléphone.";
  const VERDICTS = {
    absente: ["Je ne trouve pas la mention", "Cette page parle de travaux de rénovation énergétique, et je n'y vois ni le lien, ni le message officiel. " + OEIL],
    partielle: ["Je ne trouve qu'une partie", "La règle demande la bannière officielle, avec son message, et un lien vers la bonne adresse. " + OEIL],
    averifier: ["À vérifier à l'œil", "Un lien vers le service public est là, mais je n'y retrouve pas le message exact. Ouvrez la page : voyez-vous la bannière officielle, avec ses deux logos et le message entier ?"],
    presente: ["Le lien et le texte sont là", "Mon test ne voit pas le dessin. Vérifiez sur votre téléphone que c'est bien la bannière officielle, avec ses deux logos, et qu'elle s'ouvre quand on la touche."],
    doute: ["Peut-être concerné", "Je n'ai pas trouvé la mention. Elle est demandée si cette page propose des travaux ou des équipements qui font économiser l'énergie d'un logement."],
    hors: ["Pas de travaux reconnus ici", "Je n'ai reconnu aucun travail d'économie d'énergie. Si cette page en propose quand même, la mention est demandée. Si une autre page de votre site en parle, testez-la."],
    illisible: ["Cette page ne se lit pas", "Son texte n'apparaît qu'après coup, dans un navigateur : mon test ne le voit pas. Cherchez la bannière vous-même, sur votre téléphone."],
  };
  function liste(l) { return l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " et " + l[l.length - 1]; }
  function dessiner(etat, adresse, travaux) {
    const d = $(".mention .dessin"); d.dataset.etat = etat; d.querySelector(".site").textContent = court(adresse).split("/")[0];
    const t = travaux.slice(0, 3).join(", "); if (t) d.querySelector(".travaux").textContent = ins(t[0].toUpperCase() + t.slice(1));
    const copie = d.cloneNode(false); copie.append(d.querySelector(".ecran").cloneNode(true)); $("#temoin").replaceChildren(copie); // à côté du résultat, sur ordinateur
  }
  /* les autres pages du même site qui parlent de ces travaux, d'après les liens de la page lue */
  function autresPages(html, base) {
    const doc = new DOMParser().parseFromString(html, "text/html"), vues = new Map(), ici = court(base).replace(/[?#].*/, "");
    for (const a of doc.querySelectorAll("a[href]")) {
      let u; try { u = new URL(a.getAttribute("href"), base); } catch { continue; }
      if (!/^https?:$/.test(u.protocol) || u.hostname.replace(/^www\./, "") !== new URL(base).hostname.replace(/^www\./, "")) continue;
      if (/\.(?:pdf|jpe?g|png|webp|zip|docx?)$/i.test(u.pathname)) continue;
      u.hash = ""; u.search = ""; const cle = court(u.href); if (cle === ici || cle === court(base).split("/")[0] || vues.has(cle)) continue;
      let chemin = u.pathname; try { chemin = decodeURIComponent(chemin); } catch {}
      if (R.lire("<p>" + a.textContent.replace(/[<>&]/g, " ") + " " + chemin.replace(/[-_/.]+/g, " ") + "</p>").travaux.length) vues.set(cle, u.href);
    }
    return [...vues.values()];
  }
  const AUTRES = { presente: ["v-ok", "Lien et texte présents"], averifier: ["v-info", "À vérifier à l'œil"], partielle: ["v-ko", "Incomplète"], absente: ["v-ko", "Introuvable"], doute: ["v-info", "Peut-être concernée"], hors: ["v-info", "Travaux non reconnus"], illisible: ["v-info", "Illisible"] };
  function proposerAutres(toutes) {
    const z = $("#autres"), pages = toutes.slice(0, 6), n = pages.length, t = toutes.length; z.replaceChildren(); if (!n) return;
    z.append(el("h3", "", "Vos autres pages"), el("p", "", "Chaque page qui parle de ces travaux doit porter la mention. " + (t > 1 ? t + " autres pages de votre site semblent" : "Une autre page de votre site semble") + " en parler." + (t > n ? " Je peux lire les " + n + " premières." : "")));
    const b = el("button", "btn", n > 1 ? "Vérifier ces " + n + " pages" : "Vérifier cette page"), ul = el("ul"); b.type = "button"; z.append(b, ul);
    b.onclick = async () => {
      b.disabled = true; ul.replaceChildren(); let lues = 0, trouve = 0, manque = 0;
      for (const p of pages) {
        const li = el("li"), c = new URL(p).pathname; let nom = c; try { nom = decodeURIComponent(c); } catch {}
        const v = el("span", "v-info", "Lecture…"); const b2 = el("b"); b2.textContent = nom; li.append(b2, v); ul.append(li);
        try {
          const j = await lirePage(p), e = j.joignable && j.html ? R.verdict(R.lire(j.html)) : "";
          v.className = e ? AUTRES[e][0] : "v-info"; v.textContent = ins(e ? AUTRES[e][1] : "Page fermée au test");
          if (e && e !== "illisible") lues++; if (e === "presente") trouve++; if (v.className === "v-ko") manque++;
        } catch { v.textContent = "Non lue"; }
      }
      b.hidden = true; const fin = el("p", "", !lues ? "Aucune de ces pages n'a pu être lue. Regardez-les sur votre téléphone." : "Pages lues : " + lues + " sur " + n + ". Lien et texte trouvés sur " + trouve + ", à corriger : " + manque + ".");
      fin.setAttribute("role", "status"); fin.style.marginTop = "1rem"; z.append(fin);
    };
  }
  $("#test").onsubmit = async (ev) => {
    ev.preventDefault(); const adresse = $("#url").value.trim(), b = $("#go"), z = $("#resultats");
    if (!adresse) { dire("Entrez l'adresse de votre site, par exemple monentreprise.fr"); $("#url").focus(); return; }
    b.disabled = true; z.classList.remove("montre"); dire("Je lis votre page…");
    try {
      const j = await lirePage(adresse);
      if (j.erreur && !j.adresse) { dire(j.erreur); return; }
      if (!j.joignable || !j.html) { dire(j.statut === 403 || j.statut === 429 || j.statut === 503 ? "Ce site refuse les lectures automatiques. Cherchez la bannière vous-même : elle doit se voir sur chaque page qui parle de ces travaux." : "La page ne répond pas. Vérifiez l'adresse, puis réessayez."); return; }
      const saisie = /^https?:\/\//i.test(adresse) ? adresse : "https://" + adresse; let chemin = "/"; try { chemin = new URL(saisie).pathname; } catch {}
      const base = (j.https ? "https://" : "http://") + j.adresse + chemin, r = R.lire(j.html), e = R.verdict(r);
      $("#adresse-lue").textContent = "Page lue : " .replace(" :", "\u00a0:") + court(base);
      $("#titre-res").textContent = ins(VERDICTS[e][0]); $("#texte-res").textContent = ins(VERDICTS[e][1]);
      $("#vers-code").hidden = !["absente", "partielle", "averifier", "doute"].includes(e);
      const l = $("#lignes"); l.replaceChildren();
      if (e !== "illisible") {
        l.append(r.travaux.length ? ligne("info", "i", "Travaux reconnus", "La page parle de : " + liste(r.travaux) + ".")
          : r.doute.length ? ligne("info", "i", "À vous de voir", "La page parle de : " + liste(r.doute) + ". " + (r.doute.length === 1 && r.doute[0] === "fenêtres" ? "Présentées comme de simples produits, la mention n'est pas demandée. Proposées comme une rénovation énergétique, elle l'est." : "Si vous les proposez pour faire économiser l'énergie d'un logement, la mention est demandée."))
          : ligne("info", "i", "Aucun travail d'économie d'énergie reconnu", "Je cherche l'isolation, la pompe à chaleur, le solaire, le chauffage au bois, l'audit énergétique et quelques autres."));
        if (r.modele) l.append(ligne("ko", "✗", "Le code est collé, mais pas terminé", "Remplacez les deux adresses en majuscules (ADRESSE-BANNIERE…) par celles de vos images : pour l'instant, une image au moins manque."));
        if (!["hors", "doute"].includes(e) || r.lien || r.message || r.image) {
          l.append(r.officiel ? ligne("ok", "✓", "Lien vers le service public", "Il mène à l'adresse demandée, france-renov.gouv.fr/servicepublic.")
            : r.indirect ? ligne("info", "~", "Lien indirect", "Il passe par une autre adresse avant le service public. Le plus sûr est un lien direct vers france-renov.gouv.fr/servicepublic.")
            : r.lien ? ligne("ko", "✗", "Lien vers une autre page", "L'arrêté demande l'adresse france-renov.gouv.fr/servicepublic. Votre lien mène à : " + court(r.liens[0]) + ".")
            : ligne("ko", "✗", "Pas de lien vers le service public", "Je ne vois aucun lien vers france-renov.gouv.fr dans cette page. Un lien raccourci m'échappe."));
          l.append(r.dansLien === "exact" ? ligne("ok", "✓", "Message officiel", "Le texte de l'arrêté est là, mot pour mot, avec l'adresse.")
            : r.message === "exact" ? ligne("info", "~", "Message officiel, mais hors du lien", "Le texte est là. La bannière entière doit s'ouvrir quand on la touche : placez-la dans le lien.")
            : r.message === "proche" ? ligne("ko", "✗", "Message à comparer", "Un texte proche est là, mais il diffère de celui de l'arrêté : accents, ponctuation ou adresse. Aucun changement n'est admis : copiez le message officiel.")
            : r.image ? ligne("info", "~", "Une image « France Rénov' » est là", "Je ne lis pas le texte d'une image. Si c'est la bannière officielle, écrivez le message dans la description de l'image : il sera lu aux personnes aveugles. Si c'est seulement le logo, il ne suffit pas.")
            : ligne(r.officiel ? "info" : "ko", r.officiel ? "~" : "✗", "Message officiel introuvable", "Je ne vois pas son texte. Si votre bannière est une image, écrivez le message dans sa description : il sera lu aux personnes aveugles, et mon test le trouvera."));
        }
      }
      dessiner(["illisible", "doute"].includes(e) ? "hors" : e, j.adresse, r.travaux); proposerAutres(autresPages(j.html, base));
      dire(""); z.classList.add("montre"); $("#titre-res").focus({ preventScroll: true });
      z.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth", block: "start" });
    } catch { dire("Le test n'a pas pu se faire. Réessayez dans un instant."); }
    finally { b.disabled = false; }
  };

  /* ---- copier ---- */
  document.querySelectorAll("[data-copier]").forEach((b) => { b.hidden = false; b.onclick = async () => {
    const t = document.getElementById(b.dataset.copier).textContent.trim(), s = b.parentNode.querySelector("[role=status]");
    try { await navigator.clipboard.writeText(t); s.textContent = "Copié"; }
    catch { const r = document.createRange(); r.selectNodeContents(document.getElementById(b.dataset.copier)); const x = getSelection(); x.removeAllRanges(); x.addRange(r); s.textContent = "Texte sélectionné : copiez-le".replace(" :", "\u00a0:"); }
    setTimeout(() => { s.textContent = ""; }, 4000);
  }; });

  /* ---- mesures d'un imprimé : 7 % de la hauteur au moins, 2 % de marge en bas au moins (annexes II et III) ---- */
  const S = $("#support"), H = $("#hauteur"), P = $(".planche .support"), B = $(".planche .bande");
  const sup = (v) => (Math.ceil(v * 10 - 1e-9) / 10).toLocaleString("fr-FR", { maximumFractionDigits: 1 }); // dixième supérieur : jamais sous le minimum
  const mm = (v) => v > 99.9 ? sup(v / 10) + "\u00a0cm" : sup(v) + "\u00a0mm";
  function mesurer() {
    const o = S.selectedOptions[0], libre = S.value === "libre"; $("#libre").hidden = !libre;
    let l = +o.dataset.l, h = +o.dataset.h; if (libre) { h = Math.max(0, parseFloat(String(H.value).replace(",", ".")) || 0) * 10; l = h * 1.4; }
    const ok = h >= 20; $("#bandeau-mm").textContent = ok ? mm(h * .07) : "–"; $("#marge-mm").textContent = ok ? mm(h * .02) : "–";
    if (ok) { P.style.aspectRatio = l + "/" + h; P.style[l > h ? "width" : "height"] = "100%"; P.style[l > h ? "height" : "width"] = "auto"; }
    B.style.height = "7%"; B.style.bottom = "2%";
  }
  S.onchange = mesurer; H.oninput = mesurer; mesurer();
})();
