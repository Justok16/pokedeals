#!/usr/bin/env python3
"""Cinq outils pratiques en six langues : pourcentage, nombre au hasard, dés, mot de passe, roue de la chance.

Appelé par build.py : construire(BASE, css, favicon) écrit 30 pages dans site/, ajoute les cartes « Outils pratiques » aux accueils
fr, es, it et en (ceux de de et pt sont complétés par mots/build_plus.py), et renvoie les adresses des pages pour le sitemap.
Les textes sont dans textes_fr.py … textes_pt.py ; les calculs dans gen.js ; l'interface dans interface_gen.js.
"""
import os, sys, json
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
import langues
import textes_gen

TX = textes_gen.TX
OUTILS = textes_gen.OUTILS

# Pour les lecteurs d'écran et sans JavaScript.
SANS_JS = {"fr": "Cet outil a besoin de JavaScript, qui est désactivé dans votre navigateur.",
           "en": "This tool needs JavaScript, which is turned off in your browser.",
           "es": "Esta herramienta necesita JavaScript, que está desactivado en tu navegador.",
           "it": "Questo strumento ha bisogno di JavaScript, che è disattivato nel tuo browser.",
           "de": "Dieses Werkzeug benötigt JavaScript, das in Ihrem Browser ausgeschaltet ist.",
           "pt": "Esta ferramenta precisa de JavaScript, que está desativado no seu navegador."}

CSS = """
[hidden]{display:none!important}
.grille{display:grid;grid-template-columns:1fr 1fr;gap:12px 14px}
.grille>div{min-width:0}
.grille .large{grid-column:1/-1}
input.txt,input[type=number]{display:block;width:100%;border:1.5px solid var(--trait);border-radius:10px;padding:11px 10px;background:var(--fond);color:var(--encre);font:inherit;font-size:16px}
input.txt:focus,input[type=number]:focus,input[type=range]:focus-visible,input[type=checkbox]:focus-visible,textarea:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
.resultat{margin-top:18px;padding-top:16px;border-top:1px dashed var(--trait);min-height:4.2em;overflow-wrap:anywhere}
.resultat p{margin:0 0 6px}
.grand-nb{font:700 clamp(34px,10vw,60px)/1.1 Georgia,"Times New Roman",serif;color:var(--accent2);font-variant-numeric:tabular-nums}
.phrase{color:var(--doux);font-size:16px}
.phrase.ko,.resultat.ko .phrase{color:var(--accent);font-weight:600}
.gagnant{font:700 clamp(26px,7vw,40px)/1.15 Georgia,"Times New Roman",serif;color:var(--accent2)}
.puces{list-style:none;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.puces li{background:var(--puce);border-radius:10px;padding:6px 12px;font:700 20px/1.3 Georgia,"Times New Roman",serif;font-variant-numeric:tabular-nums}
.des{list-style:none;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.de{min-width:48px;height:48px;padding:0 8px;border-radius:12px;display:grid;place-items:center;background:var(--accent2);color:var(--fond);font:700 20px Georgia,"Times New Roman",serif;font-variant-numeric:tabular-nums}
@media (prefers-reduced-motion:no-preference){.des.lance .de{animation:saut .35s ease-out}}
@keyframes saut{from{transform:translateY(-10px) rotate(-12deg);opacity:.3}to{transform:none;opacity:1}}
button.principal{background:var(--accent2);border-color:var(--accent2);color:var(--fond)}
button.principal:hover{background:var(--accent);border-color:var(--accent);color:#fff}
button[aria-disabled=true]{opacity:.55;cursor:progress}
.boutons.bas{margin-top:16px}
.info{margin:10px 0 0;font-size:15px;color:var(--ok);font-weight:600}
fieldset{border:0;margin:14px 0 0;padding:0}
legend{padding:0;font-size:13px;font-weight:700;color:var(--doux);letter-spacing:.02em;margin-bottom:2px}
.mdp{font:600 clamp(17px,4.6vw,24px)/1.4 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;letter-spacing:.02em;padding:14px 12px}
.regle{display:grid;grid-template-columns:1fr 110px;gap:12px;align-items:center}
input[type=range]{width:100%;accent-color:var(--accent)}
.niveau{display:flex;gap:4px;margin:10px 0 4px}
.niveau i{flex:1;height:8px;border-radius:99px;background:var(--puce)}
.niveau[data-n="0"] i:nth-child(-n+1){background:var(--accent)}
.niveau[data-n="1"] i:nth-child(-n+2){background:#c28a1a}
.niveau[data-n="2"] i:nth-child(-n+3){background:#5f9a3f}
.niveau[data-n="3"] i{background:var(--ok)}
.petit{font-size:15px;color:var(--doux);margin:2px 0 0}
.petit-note{margin-top:16px;font-size:15px}
.rows{display:grid;grid-template-columns:minmax(0,auto) minmax(0,1fr);gap:6px 16px;margin:10px 0}
.rows dt{color:var(--doux);font-size:15px}
.rows dd{margin:0;font-weight:600;overflow-wrap:anywhere}
textarea#durees{width:100%}
.roue-zone{display:grid;grid-template-columns:minmax(0,340px) minmax(0,1fr);gap:20px;align-items:start}
.roue-boite{position:relative;width:100%;max-width:340px;aspect-ratio:1;margin:0 auto}
.roue-rond{width:100%;height:100%;border-radius:50%;overflow:hidden;box-shadow:0 8px 24px -12px rgba(20,25,40,.55)}
.roue-rond canvas{display:block;width:100%;height:100%}
.repere{position:absolute;top:-6px;left:50%;width:0;height:0;margin-left:-14px;border-left:14px solid transparent;border-right:14px solid transparent;border-top:28px solid var(--accent2);filter:drop-shadow(0 2px 2px rgba(0,0,0,.35));pointer-events:none}
.roue-zone textarea{min-height:170px;font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
@media (max-width:720px){.roue-zone{grid-template-columns:minmax(0,1fr)}}
@media (max-width:520px){.grille{grid-template-columns:1fr}.regle{grid-template-columns:1fr 96px}}
"""


def champ_nombre(ident, libelle, valeur="", classe="", mode="decimal", extra=""):
    return ('<div%s><label class="champ" for="%s">%s</label><input class="txt" type="text" id="%s" inputmode="%s" autocomplete="off" value="%s"%s></div>'
            % (' class="%s"' % classe if classe else "", ident, escape(libelle), ident, mode, escape(valeur), extra))


def case(ident, libelle, cochee=True):
    return '<label class="case"><input type="checkbox" id="%s"%s><span>%s</span></label>' % (ident, " checked" if cochee else "", escape(libelle))


def resultat_html(c):
    return (f'''<div class="resultat" id="resultat" role="status" aria-live="polite" aria-atomic="true" aria-label="{escape(c['resultat'])}">
    <p class="grand-nb" id="grand">—</p>
    <dl class="rows" id="rows"></dl>
    <p class="phrase" id="phrase"></p>
  </div>''')


def outil_html(cle, t, p, lang="fr"):
    u = t["ui"][cle]
    c = t["ui"]["commun"]
    aria = escape(p["h1"])
    if cle == "pct":
        ops = "".join('<option value="%s">%s</option>' % (k, escape(u["ops"][k])) for k in ("partDe", "quel", "evolution", "appliquer", "retrouver", "inverse"))
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div class="large"><label class="champ" for="op">{escape(u['op'])}</label><select id="op">{ops}</select></div>
    <div class="large" id="bloc-sens" hidden><label class="champ" for="sens">{escape(u['sens_label'])}</label><select id="sens"><option value="plus">{escape(u['sens']['plus'])}</option><option value="moins">{escape(u['sens']['moins'])}</option></select></div>
    <div><label class="champ" for="a" id="la">{escape(u['champs']['partDe'][0])}</label><input class="txt" type="text" id="a" inputmode="decimal" autocomplete="off" value="20"></div>
    <div id="bloc-b"><label class="champ" for="b" id="lb">{escape(u['champs']['partDe'][1])}</label><input class="txt" type="text" id="b" inputmode="decimal" autocomplete="off" value="150"></div>
  </div>
  <div class="resultat" id="resultat" role="status" aria-live="polite" aria-atomic="true" aria-label="{escape(c['resultat'])}">
    <p class="grand-nb" id="grand">—</p>
    <p class="phrase" id="phrase"></p>
  </div>
  <div class="boutons"><button type="button" id="copier">{escape(c['copier'])}</button></div>
  <p class="info" id="info" role="status" hidden></p>
</section>
"""
    if cle == "nombre":
        return f"""<section class="outil" aria-label="{aria}">
  <form id="form" novalidate>
    <div class="grille">
      {champ_nombre("min", u['min'], "1")}
      {champ_nombre("max", u['max'], "100")}
      {champ_nombre("quantite", u['quantite'], "1", mode="numeric")}
      {champ_nombre("decimales", u['decimales'], "0", mode="numeric")}
    </div>
    {case("unique", u['unique'], False)}
    {case("tri", u['tri'], False)}
    <div class="boutons bas"><button type="submit" class="principal" id="tirer">{escape(u['tirer'])}</button><button type="button" id="copier" hidden>{escape(u['copier'])}</button></div>
  </form>
  <div class="resultat" id="resultat" role="status" aria-live="polite" aria-atomic="true" aria-label="{escape(c['resultat'])}"><p class="phrase">{escape(u['attente'])}</p></div>
  <p class="info" id="info" role="status" hidden></p>
</section>
"""
    if cle == "des":
        opts = "".join('<option value="%d"%s>%s</option>' % (f, " selected" if f == 6 else "", escape("d%d · %s" % (f, u["faces_n"].format(f=f)))) for f in (4, 6, 8, 10, 12, 20, 100))
        opts += '<option value="autre">%s</option>' % escape(u["autre"])
        return f"""<section class="outil" aria-label="{aria}">
  <form id="form" novalidate>
    <div class="grille">
      {champ_nombre("nombre", u['nombre'], "2", mode="numeric")}
      <div><label class="champ" for="faces">{escape(u['faces'])}</label><select id="faces">{opts}</select></div>
      <div id="bloc-perso" hidden><label class="champ" for="faces-perso">{escape(u['faces_perso'])}</label><input class="txt" type="text" id="faces-perso" inputmode="numeric" autocomplete="off" value="6"></div>
    </div>
    <div class="boutons bas"><button type="submit" class="principal" id="lancer">{escape(u['lancer'])}</button></div>
  </form>
  <div class="resultat" id="resultat" role="status" aria-live="polite" aria-atomic="true" aria-label="{escape(c['resultat'])}"><p class="phrase">{escape(u['attente'])}</p></div>
</section>
"""
    if cle == "mdp":
        return f"""<section class="outil" aria-label="{aria}">
  <label class="champ" for="mdp">{escape(u['champ'])}</label>
  <input class="txt mdp" type="text" id="mdp" readonly spellcheck="false" autocomplete="off" autocapitalize="off" value="">
  <div class="niveau" id="niveau" data-n="-1" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <p class="petit" id="details"></p>
  <p class="petit" id="niveau-nom"></p>
  <p class="phrase" id="statut" role="status" aria-live="polite"></p>
  <div class="boutons"><button type="button" class="principal" id="copier">{escape(u['copier'])}</button><button type="button" id="generer">{escape(u['generer'])}</button></div>
  <p class="info" id="info" role="status" hidden></p>
  <div class="regle" style="margin-top:18px">
    <div><label class="champ" for="longueur-r">{escape(u['longueur'])}</label><input type="range" id="longueur-r" min="4" max="128" value="16"></div>
    <div><label class="champ" for="longueur">&nbsp;</label><input class="txt" type="text" id="longueur" inputmode="numeric" autocomplete="off" value="16" aria-label="{escape(u['longueur'])}"></div>
  </div>
  <fieldset><legend>{escape(u['familles'])}</legend>
    {case("c-min", u['min'])}
    {case("c-maj", u['maj'])}
    {case("c-chi", u['chi'])}
    {case("c-sym", u['sym'])}
    {case("c-amb", u['amb'], False)}
  </fieldset>
</section>
"""
    if cle == "roue":
        exemple = "\n".join(u["exemple"])
        return f"""<section class="outil" aria-label="{aria}">
  <div class="roue-zone">
    <div class="roue-boite"><div class="roue-rond"><canvas id="roue" width="680" height="680" role="img" aria-label=""></canvas></div><div class="repere" aria-hidden="true"></div></div>
    <div>
      <label class="champ" for="liste">{escape(u['liste'])}</label>
      <textarea id="liste" spellcheck="false" autocomplete="off">{escape(exemple)}</textarea>
      <p class="petit" id="compte"></p>
      {case("retirer", u['retirer'], False)}
      <div class="boutons bas"><button type="button" class="principal" id="tourner" aria-disabled="false">{escape(u['tourner'])}</button></div>
      <div class="resultat" id="resultat" role="status" aria-live="polite" aria-atomic="true" aria-label="{escape(c['resultat'])}"></div>
    </div>
  </div>
</section>
"""
    if cle == "imc":
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div class="large"><label class="champ" for="unite">{escape(u['unite_label'])}</label><select id="unite"><option value="metrique">{escape(u['unites']['metrique'])}</option><option value="imperial">{escape(u['unites']['imperial'])}</option></select></div>
    <div><label class="champ" for="poids" id="lp">{escape(u['poids']['metrique'])}</label><input class="txt" type="text" id="poids" inputmode="decimal" autocomplete="off" value="70"></div>
    <div><label class="champ" for="taille" id="lt">{escape(u['taille']['metrique'])}</label><input class="txt" type="text" id="taille" inputmode="decimal" autocomplete="off" value="175"></div>
  </div>
  {resultat_html(c)}
  <p class="note petit-note">{escape(u['avert'])}</p>
</section>
"""
    if cle == "tva":
        if lang == "fr":
            taux = ('<div><label class="champ" for="taux-s">%s</label><select id="taux-s"><option value="20" selected>20\u00a0%%</option><option value="10">10\u00a0%%</option>'
                    '<option value="5.5">5,5\u00a0%%</option><option value="2.1">2,1\u00a0%%</option><option value="autre">%s</option></select></div>\n'
                    '    <div id="bloc-taux" hidden><label class="champ" for="taux">%s</label><input class="txt" type="text" id="taux" inputmode="decimal" autocomplete="off" value=""></div>'
                    % (escape(u["taux"]), escape(u["autre"]), escape(u["taux_libre"])))
        else:
            taux = ('<div id="bloc-taux"><label class="champ" for="taux">%s</label><input class="txt" type="text" id="taux" inputmode="decimal" autocomplete="off" value=""></div>'
                    % escape(u["taux_libre"]))
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div class="large"><label class="champ" for="sens">{escape(u['sens_label'])}</label><select id="sens"><option value="ht">{escape(u['sens']['ht'])}</option><option value="ttc">{escape(u['sens']['ttc'])}</option></select></div>
    <div><label class="champ" for="montant" id="lm">{escape(u['montant']['ht'])}</label><input class="txt" type="text" id="montant" inputmode="decimal" autocomplete="off" value="100"></div>
    {taux}
  </div>
  {resultat_html(c)}
  <div class="boutons"><button type="button" id="copier">{escape(c['copier'])}</button></div>
  <p class="info" id="info" role="status" hidden></p>
</section>
"""
    if cle == "jours":
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div><label class="champ" for="d1">{escape(u['d1'])}</label><input class="txt" type="date" id="d1" value="2026-01-01" min="1000-01-01" max="9999-12-31"></div>
    <div><label class="champ" for="d2">{escape(u['d2'])}</label><input class="txt" type="date" id="d2" value="2026-12-31" min="1000-01-01" max="9999-12-31"></div>
  </div>
  {case("inclure", u['inclure'], False)}
  {resultat_html(c)}
</section>
"""
    if cle == "age":
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div><label class="champ" for="naissance">{escape(u['naissance'])}</label><input class="txt" type="date" id="naissance" value="" min="1000-01-01" max="9999-12-31"></div>
    <div><label class="champ" for="ref">{escape(u['ref'])}</label><input class="txt" type="date" id="ref" value="" min="1000-01-01" max="9999-12-31"></div>
  </div>
  {resultat_html(c)}
</section>
"""
    if cle == "heures":
        modes = "".join('<option value="%s">%s</option>' % (k, escape(u["modes"][k])) for k in ("hm2dec", "dec2hm", "somme"))
        return f"""<section class="outil" aria-label="{aria}">
  <div class="grille">
    <div class="large"><label class="champ" for="mode">{escape(u['mode_label'])}</label><select id="mode">{modes}</select></div>
  </div>
  <div class="grille" id="b-hm" style="margin-top:12px">
    {champ_nombre("h", u['h'], "1", mode="numeric")}
    {champ_nombre("m", u['m'], "45", mode="numeric")}
  </div>
  <div class="grille" id="b-dec" style="margin-top:12px" hidden>
    {champ_nombre("dec", u['dec'], "1,75" if lang != "en" else "1.75", "large")}
  </div>
  <div id="b-somme" style="margin-top:12px" hidden>
    <label class="champ" for="durees">{escape(u['durees'])}</label>
    <textarea id="durees" spellcheck="false" autocomplete="off" placeholder="{escape(u['durees_ph'])}" style="min-height:120px;font:17px/1.5 system-ui,-apple-system,sans-serif"></textarea>
  </div>
  {resultat_html(c)}
</section>
"""
    raise ValueError(cle)


def verifier(lang, cle, p):
    assert len(p["titre"]) <= 78, (lang, cle, "titre", len(p["titre"]), p["titre"])
    assert len(p["desc"]) <= 165, (lang, cle, "desc", len(p["desc"]), p["desc"])
    assert len(p["faq"]) == 4, (lang, cle, "faq")


def page(lang, cle, BASE, css, favicon, moteur, interface):
    t = TX[lang]
    p = t["pages"][cle]
    verifier(lang, cle, p)
    chap = langues.NAVS[lang]
    L = _chrome(lang)
    chemin = p["chemin"]
    canon = BASE + chemin
    nav = f'<nav class="outils" aria-label="{escape(L["aria_nav"])}">' + "".join(f'<a href="{c}">{escape(n)}</a>' for c, n in chap) + "</nav>"
    nav2 = f'<nav class="outils" aria-label="{escape(t["outils_titre"])}">' + "".join(
        f'<a href="{t["pages"][o]["chemin"]}"' + (' aria-current="page"' if o == cle else "") + f'>{escape(t["pages"][o]["nav"])}</a>' for o in OUTILS) + "</nav>"
    sections = "".join(f'<section>\n<h2>{escape(s["h2"])}</h2>\n{s["html"]}\n</section>\n' for s in p["sections"])
    note = f'<section>\n<p class="note">{escape(p["note"])}</p>\n</section>\n'
    faq = f"<section>\n<h2>{escape(L['faq_titre'])}</h2>\n" + "".join(
        f"<details><summary>{escape(q)}</summary><p>{escape(r)}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
    cartes = [(t["pages"][o]["chemin"], t["pages"][o]["h1"], t["pages"][o]["carte"]) for o in OUTILS if o != cle] + [langues.CARTE_COMPTEUR[lang]]
    autres = f'<section>\n<h2>{escape(L["autres"])}</h2>\n<div class="cartes">' + "".join(
        f'<a href="{c}"><strong>{escape(ti)}</strong><span>{escape(d)}</span></a>' for c, ti, d in cartes) + "</div>\n</section>\n"
    graph = [{"@type": "WebApplication", "name": p["h1"], "url": canon, "inLanguage": lang, "applicationCategory": "UtilitiesApplication",
              "operatingSystem": L["os"], "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}]
    ui = t["ui"][cle]
    txt = dict(tool=cle, locale=L["locale"], pc=t["pc"], sepDec=textes_gen.SEP_DEC[lang], commun=t["ui"]["commun"], t=ui)
    liens = L["liens"].format(compteurs=langues.PIED_COMPTEURS[lang])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(p["titre"])}</title>
<meta name="description" content="{escape(p["desc"])}">
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, chemin)}
<meta property="og:type" content="website">
<meta property="og:locale" content="{L["og"]}">
<meta property="og:title" content="{escape(p["titre"])}">
<meta property="og:description" content="{escape(p["desc"])}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}{CSS}</style>
</head>
<body>
<div class="page">
{langues.selecteur(lang, chemin)}
<header>
  <p class="sur">{L["sur"]}</p>
  <h1>{escape(p["h1"])}</h1>
  <p class="chapo">{escape(p["chapo"])}</p>
</header>
{nav}
{nav2}
<main>
{outil_html(cle, t, p, lang)}<noscript><p class="note">{escape(SANS_JS[lang])}</p></noscript>
{sections}{note}{faq}{autres}</main>
<footer>
  <p>{t["pied"]}</p>
  <p>{liens}</p>
</footer>
</div>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
<script>
{moteur}
</script>
<script>window.GEN_TXT = {json.dumps(txt, ensure_ascii=False).replace("</", "<\\/")};</script>
<script>
{interface}
</script>
</body>
</html>
"""


def _chrome(lang):
    """Libellés communs de la page (en-tête, pied, FAQ) : les mêmes que ceux des compteurs de mots, dans chaque langue."""
    import build_compte
    return build_compte.L[lang]


def injecter_accueils(dossier="site"):
    """Ajoute la section « Outils pratiques » aux accueils fr, es, it et en (de et pt : voir mots/build_plus.py)."""
    for lang in ("fr", "es", "it", "en"):
        chemin = langues.ACCUEILS[lang]
        fichier = os.path.join(dossier, "index.html" if chemin == "/" else chemin.lstrip("/") + "/index.html")
        if not os.path.isfile(fichier):
            fichier = os.path.join(dossier, chemin.lstrip("/") + ".html")
        s = open(fichier, encoding="utf-8").read()
        assert s.count("</main>") == 1, fichier
        s = s.replace("</main>", langues.section_outils(lang) + "</main>")
        open(fichier, "w", encoding="utf-8").write(s)


def construire(BASE, css, favicon, dossier="site"):
    sys.path.insert(0, os.path.join(os.path.dirname(ICI), "compteur"))
    moteur = open(os.path.join(ICI, "gen.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_gen.js"), encoding="utf-8").read()
    urls = []
    for lang in langues.LANGUES_PUBLIEES:
        for cle in OUTILS:
            chemin = TX[lang]["pages"][cle]["chemin"]
            fichier = os.path.join(dossier, chemin.lstrip("/") + ".html")
            os.makedirs(os.path.dirname(fichier), exist_ok=True)
            open(fichier, "w", encoding="utf-8").write(page(lang, cle, BASE, css, favicon, moteur, interface))
            urls.append(BASE + chemin)
    injecter_accueils(dossier)
    return urls


if __name__ == "__main__":
    print(construire("https://syllabeo.com", "", "", sys.argv[1] if len(sys.argv) > 1 else "site"))
