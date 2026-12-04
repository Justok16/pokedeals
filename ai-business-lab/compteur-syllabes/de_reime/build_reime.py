"""Pages du dictionnaire de rimes allemand : /de/reime et les pages statiques /de/reime-auf/<mot>.

    import build_reime
    urls = build_reime.construire(BASE, css, favicon)      # appelé par build.py

Écrit site/de/reime.html, site/de/reime-auf/*.html, copie reime_dict.js dans site/de/ et renvoie les adresses du sitemap.
Données : make_reime.py (reime_dict.js) puis make_seiten.js (reime_seiten.json).
"""
import os, sys, json, shutil
from urllib.parse import quote
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(ICI), "de"))
import seite_de as S

CSS = """
.sep{font-style:normal;color:var(--doux);margin:0 1px}
.nb{white-space:nowrap}
.cerca{display:flex;gap:8px;align-items:stretch}
.cerca input{flex:1;min-width:0;border:1.5px solid var(--trait);border-radius:12px;padding:12px 14px;background:var(--fond);color:var(--encre);font:21px/1.3 Georgia,"Times New Roman",serif}
.cerca input:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
.cerca button{background:var(--accent2);border-color:var(--accent2);color:var(--fond);border-radius:12px;padding:0 18px;white-space:nowrap}
.cerca button:hover{background:var(--accent);border-color:var(--accent);color:var(--fond)}
.scheda{margin-top:16px;padding-top:14px;border-top:1px dashed var(--trait)}
.scheda[hidden]{display:none}
.scheda p{margin:0 0 6px}
.div{font-family:Georgia,serif;font-size:30px;line-height:1.25;overflow-wrap:anywhere}
.dati{font-weight:600;font-size:16px}
.aiuto{color:var(--doux);font-size:14px}
.avviso{background:var(--kofond);border-radius:10px;padding:10px 12px;font-size:15px;margin:10px 0 0}
.avviso button{margin-left:6px}
.omografi{font-size:15px;color:var(--doux)}
.lett{font-family:Georgia,serif;font-size:16px;letter-spacing:.02em;padding:4px 12px;margin:2px 0}
.lett.attiva{background:var(--accent2);border-color:var(--accent2);color:var(--fond)}
.carica{display:flex;align-items:center;gap:10px;color:var(--doux);font-size:15px;margin:16px 0 0}
.giro{width:18px;height:18px;border-radius:50%;border:3px solid var(--trait);border-top-color:var(--accent);animation:giro .8s linear infinite;flex:none}
@keyframes giro{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.giro{animation:none}}
.risultati h3,.pagina-rime h3{display:flex;align-items:baseline;gap:10px;font-family:Georgia,serif;font-size:22px;margin:26px 0 2px}
.risultati h4,.pagina-rime h4{display:flex;align-items:baseline;gap:8px;font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:var(--doux);margin:16px 0 6px}
.quante{font:700 12px system-ui,sans-serif;letter-spacing:0;background:var(--puce);color:var(--encre);border-radius:999px;padding:2px 8px}
ul.rime{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
ul.rime li{margin:0}
ul.rime a,ul.rime span{display:block;font-family:Georgia,serif;font-size:17px;line-height:1.25;text-decoration:none;color:var(--encre);background:var(--fond);border:1px solid var(--trait);border-radius:8px;padding:5px 9px;overflow-wrap:anywhere}
ul.rime a:hover{border-color:var(--accent);color:var(--accent)}
.pagina-rime ul.rime a,.pagina-rime ul.rime span{background:var(--carte)}
.pagina-rime ul.rime a{border-color:color-mix(in srgb,var(--accent2) 35%,var(--trait))}
button.altre{margin-top:10px}
.conto{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.invito{display:inline-block;background:var(--accent2);color:var(--fond);text-decoration:none;font-weight:700;border-radius:999px;padding:10px 18px;margin:6px 8px 6px 0}
.invito:hover{background:var(--accent);color:var(--fond)}
.invito.zwei{background:transparent;color:var(--accent2);border:1.5px solid var(--accent2)}
.invito.zwei:hover{color:var(--fond);background:var(--accent2)}
.briciole{font-size:14px;color:var(--doux);margin:0 0 10px}
.briciole a{color:var(--doux)}
blockquote.versi b{color:var(--accent);font-weight:700}
.indice{columns:3 150px;column-gap:18px;list-style:none;padding:0;margin:8px 0 0;font-size:16px}
.indice li{margin:0 0 5px;break-inside:avoid}
@media (max-width:520px){.div{font-size:26px}.cerca button{padding:0 14px}}
"""

WERKZEUG = """<section class="outil" id="werkzeug" aria-label="Reimwörterbuch" data-reime="{url}" data-woerter="{n}">
  <form id="formular" role="search" action="/de/reime" method="get">
    <label class="champ" for="wort">Wort</label>
    <div class="cerca">
      <input id="wort" name="q" type="search" inputmode="text" maxlength="60" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" enterkeyhint="search" placeholder="Herz, Liebe, Zeit …">
      <button type="submit">Reime finden</button>
    </div>
  </form>
  <div class="scheda" id="karte" hidden></div>
  <div class="risultati" id="ergebnisse" aria-live="off"></div>
  <p class="conto" id="anzahl" role="status" aria-live="polite"></p>
  <p class="vide" id="leer">Geben Sie ein Wort ein: Die reinen Reime erscheinen nach Silbenzahl geordnet, die häufigsten zuerst, danach die unreinen Reime. Ein Klick auf ein Reimwort zeigt dessen Reime.</p>
  <div class="boutons">
    <button type="button" id="beispiel">Beispiel ausprobieren</button>
    <button type="button" id="loeschen">Löschen</button>
  </div>
  <noscript><p class="avviso">Das Reimwörterbuch braucht JavaScript. Die Seiten „Reime auf …“ weiter unten funktionieren auch ohne.</p></noscript>
</section>"""

KADENZ = {1: ("männlicher (stumpfer) Reim", "Die Betonung liegt auf der letzten Silbe des Verses: Der Vers endet hart und entschieden."),
          2: ("weiblicher (klingender) Reim", "Nach der betonten Silbe folgt eine unbetonte: Der Vers klingt weich aus."),
          3: ("gleitender Reim", "Nach der betonten Silbe folgen zwei unbetonte: Der Reim ist selten und fällt auf.")}


def liste_de(w):
    w = list(w)
    return w[0] if len(w) == 1 else ", ".join(w[:-1]) + " und " + w[-1]


def corps_reime(n, seiten):
    indice = "".join('<li><a href="/de/reime-auf/%s">%s</a></li>' % (p["slug"], escape(p["wort"]))
                     for p in sorted(seiten, key=lambda x: x["slug"]))
    return f"""<section>
<h2>Was ist ein Reim?</h2>
<p>Zwei Wörter reimen sich, wenn sie vom Vokal der letzten betonten Silbe an gleich klingen: <em class="ex">H<b>erz</b></em> und <em class="ex">Schm<b>erz</b></em>, <em class="ex">L<b>iebe</b></em> und <em class="ex">D<b>iebe</b></em>. Was davor steht, zählt nicht: <em class="ex">Wind</em> reimt sich auf <em class="ex">Kind</em>, und <em class="ex">Sonnenschein</em> auf <em class="ex">mein</em>.</p>
<p>Entscheidend ist der Klang, nicht die Schreibung. <em class="ex">Meer</em>, <em class="ex">mehr</em>, <em class="ex">leer</em> und <em class="ex">schwer</em> reimen sich, obwohl sie verschieden geschrieben werden. <em class="ex">Staat</em> und <em class="ex">statt</em> dagegen reimen sich nicht: Das <em class="ex">a</em> ist einmal lang, einmal kurz. Deshalb arbeitet dieses Reimwörterbuch mit der Aussprache von {S.migliaia(n)} Wörtern, nicht mit den letzten Buchstaben.</p>

<h3>Reine und unreine Reime</h3>
<table>
<thead><tr><th>Art</th><th>Was gleich klingt</th><th>Beispiele</th></tr></thead>
<tbody>
<tr><td>Reiner Reim</td><td>Alle Laute ab dem betonten Vokal, auch die Länge des Vokals.</td><td><em class="ex">Herz – Schmerz, Wind – Kind, Rose – Hose</em></td></tr>
<tr><td>Unreiner Reim</td><td>Die Laute stimmen fast überein: ü und i, ö und e, eu und ei, langes ä und e.</td><td><em class="ex">Glück – Blick, Höhle – Seele, Freude – Seide</em></td></tr>
</tbody>
</table>
<p>Unreine Reime sind in der deutschen Dichtung häufig. Heinrich Heine beginnt die <em>Loreley</em> mit einem unreinen und einem reinen Reim:</p>
<blockquote class="versi">Ich weiß nicht, was soll es bed<b>eu</b>ten,<br>Dass ich so traurig b<b>in</b>;<br>Ein Märchen aus uralten Z<b>ei</b>ten,<br>Das kommt mir nicht aus dem S<b>inn</b>.<cite>Heinrich Heine, Die Loreley (1824)</cite></blockquote>
<p><em class="ex">Bedeuten</em> und <em class="ex">Zeiten</em> unterscheiden sich nur durch <em class="ex">eu</em> und <em class="ex">ei</em>: ein unreiner Reim. <em class="ex">Bin</em> und <em class="ex">Sinn</em> reimen sich rein.</p>

<h3>Männlicher, weiblicher und gleitender Reim</h3>
<p>Der <strong>männliche</strong> oder stumpfe Reim endet auf der betonten Silbe: <em class="ex">Wind – Kind</em>, <em class="ex">Arm – warm</em>. Beim <strong>weiblichen</strong> oder klingenden Reim folgt eine unbetonte Silbe: <em class="ex">Liebe – Diebe</em>. Beim <strong>gleitenden</strong> Reim folgen zwei: <em class="ex">schwebende – lebende</em>. Goethe beginnt den <em>Erlkönig</em> mit männlichen Reimen:</p>
<blockquote class="versi">Wer reitet so spät durch Nacht und W<b>ind</b>?<br>Es ist der Vater mit seinem K<b>ind</b>;<br>Er hat den Knaben wohl in dem <b>Arm</b>,<br>Er fasst ihn sicher, er hält ihn w<b>arm</b>.<cite>Johann Wolfgang von Goethe, Erlkönig (1782)</cite></blockquote>

<h3>Paarreim, Kreuzreim, umarmender Reim</h3>
<table>
<thead><tr><th>Reimschema</th><th>Muster</th><th>Beispiel</th></tr></thead>
<tbody>
<tr><td>Paarreim</td><td class="n">aabb</td><td>Goethe, <em>Erlkönig</em>: <em class="ex">Wind – Kind, Arm – warm</em></td></tr>
<tr><td>Kreuzreim</td><td class="n">abab</td><td>Heine, <em>Loreley</em>: <em class="ex">bedeuten – bin – Zeiten – Sinn</em></td></tr>
<tr><td>Umarmender Reim</td><td class="n">abba</td><td>Der erste und der vierte Vers reimen sich, dazwischen der zweite und der dritte.</td></tr>
</tbody>
</table>
</section>

<section>
<h2>So finden Sie den passenden Reim</h2>
<p><strong>1. Geben Sie das Wort ein,</strong> das am Ende des Verses steht. Das Werkzeug zeigt seine Silben und die Endung, auf die es sich reimt.</p>
<p><strong>2. Wählen Sie die Länge.</strong> Die reinen Reime sind nach Silbenzahl geordnet: So finden Sie schnell ein Wort, das in den Rhythmus Ihres Verses passt. In jeder Gruppe stehen die häufigsten Wörter vorn.</p>
<p><strong>3. Nehmen Sie einen unreinen Reim,</strong> wenn es nur wenige reine gibt. In Liedern, Raps und Glückwünschen fällt das kaum auf.</p>
<p><strong>4. Klicken Sie auf ein Reimwort,</strong> um seine Reime zu sehen: praktisch, wenn Sie das Wort am Versende austauschen möchten.</p>
<p class="note">Wörter, die nicht im Wörterbuch stehen, etwa neue Zusammensetzungen wie <em class="ex">Liebeskummerherz</em>, werden über ihr letztes bekanntes Wortteil gereimt: hier <em class="ex">Herz</em>.</p>
</section>

<section>
<h2>Reime auf häufige Wörter</h2>
<p>Für Wörter, die in Gedichten, Liedern und Glückwünschen oft am Versende stehen, gibt es eine eigene Seite mit allen Reimen.</p>
<ul class="indice">{indice}</ul>
</section>

<section>
<h2>Woher die Wörter kommen</h2>
<p>Das Reimwörterbuch enthält {S.migliaia(n)} deutsche Wörter samt Beugungsformen. Ihre Aussprache stammt aus dem deutschen <a href="https://de.wiktionary.org/" rel="nofollow">Wiktionary</a>, über den Auszug von <a href="https://kaikki.org/dewiktionary/Deutsch/" rel="nofollow">kaikki.org</a>. Der Reimteil beginnt beim Vokal der letzten betonten Silbe; bei Zusammensetzungen ist das oft der letzte Wortteil (<em class="ex">Sonnen<b>schein</b></em>, <em class="ex">Geburts<b>tag</b></em>). Die Reihenfolge, von den häufigsten zu den seltensten Wörtern, folgt den Häufigkeitslisten <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a> von Hermit Dave aus Filmuntertiteln. Die Daten stehen unter der Lizenz CC BY-SA 4.0: <a href="/de/LIZENZ-DATEN.txt">Quellen, Namensnennung und Änderungen</a>.</p>
<p>Zur Kontrolle haben wir den Reimteil, ab der Hauptbetonung berechnet, mit den Reimangaben des Wiktionary verglichen: Bei 98,5 % der rund 64.000 Wörter mit solchen Angaben stimmen beide überein. Die Abweichungen betreffen vor allem Wörter, deren Betonung das Wiktionary an verschiedenen Stellen unterschiedlich angibt.</p>
<p><strong>Grenzen.</strong> Das Wörterbuch folgt der Standardaussprache. Regional reimen sich auch Wörter, die es nicht zusammenstellt (im Süden etwa <em class="ex">König</em> mit <em class="ex">wenig</em> auf <em class="ex">-ik</em>). Eigennamen, Abkürzungen und seltene Fremdwörter fehlen. Grobe und beleidigende Wörter haben wir nach einer festen Liste entfernt. Identische Reime wie <em class="ex">Schein – Sonnenschein</em> werden nicht angezeigt.</p>
</section>
"""


FAQ = [
    ("Was reimt sich auf Herz?", "Rein reimen sich auf <em class=\"ex\">Herz</em> zum Beispiel <em class=\"ex\">Schmerz</em>, <em class=\"ex\">März</em>, <em class=\"ex\">Nerz</em> und <em class=\"ex\">Terz</em>, dazu Zusammensetzungen wie <em class=\"ex\">Weltschmerz</em> und Wörter auf <em class=\"ex\">-wärts</em> wie <em class=\"ex\">rückwärts</em>. Alle stehen auf der Seite <a href=\"/de/reime-auf/herz\">Reime auf Herz</a>."),
    ("Was ist der Unterschied zwischen reinem und unreinem Reim?", "Beim reinen Reim klingen alle Laute ab dem betonten Vokal gleich (<em class=\"ex\">Wind – Kind</em>). Beim unreinen Reim weichen die Vokale leicht ab, etwa ü und i oder eu und ei (<em class=\"ex\">Glück – Blick</em>, <em class=\"ex\">Freude – Seide</em>)."),
    ("Warum reimt sich „Staat“ nicht auf „statt“?", "Weil das <em class=\"ex\">a</em> in <em class=\"ex\">Staat</em> lang und in <em class=\"ex\">statt</em> kurz ist. Für einen reinen Reim muss auch die Länge des betonten Vokals übereinstimmen. <em class=\"ex\">Staat</em> reimt sich auf <em class=\"ex\">Rat</em> und <em class=\"ex\">Tat</em>, <em class=\"ex\">statt</em> auf <em class=\"ex\">satt</em> und <em class=\"ex\">Blatt</em>."),
    ("Warum stehen die Reime nach Silben geordnet?", "Damit Sie ein Wort finden, das in den Rhythmus Ihres Verses passt. Ein einsilbiges Reimwort ersetzt man schlecht durch ein viersilbiges, ohne den ganzen Vers umzubauen."),
    ("Was macht das Werkzeug mit Wörtern, die es nicht kennt?", "Es sucht das längste bekannte Wort, auf das Ihr Wort endet, und zeigt dessen Reime. Bei Zusammensetzungen wie <em class=\"ex\">Liebeskummerherz</em> ist das meist richtig, weil der letzte Wortteil den Reim trägt. Ein Hinweis zeigt Ihnen, welches Wort verwendet wurde."),
    ("Werden meine Eingaben gespeichert?", "Nein. Die Suche läuft in Ihrem Browser, mit einer Wortliste, die einmal geladen wird. Was Sie eingeben, wird nirgendwohin gesendet."),
]


def construire(BASE, css, favicon):
    dati = json.load(open(os.path.join(ICI, "reime_seiten.json"), encoding="utf-8"))
    stat = json.load(open(os.path.join(ICI, "reime_stat.json"), encoding="utf-8"))
    seiten, n = dati["seiten"], dati["woerter"]
    mit_seite = {p["wort"].lower(): "/de/reime-auf/" + p["slug"] for p in seiten}
    S.langues.RIMES["de"] = dict(mit_seite)
    os.makedirs("site/de/reime-auf", exist_ok=True)
    shutil.copyfile(os.path.join(ICI, "reime_dict.js"), "site/de/reime_dict.js")
    if not os.path.isfile("site/de/LIZENZ-DATEN.txt"):
        shutil.copyfile(os.path.join(os.path.dirname(ICI), "de", "LIZENZ-DATEN.txt"), "site/de/LIZENZ-DATEN.txt")
    url_daten = "/de/reime_dict.js?v=" + stat["impronta"]
    silben = open(os.path.join(os.path.dirname(ICI), "de", "silben.js"), encoding="utf-8").read()
    daten_silben = open(os.path.join(os.path.dirname(ICI), "de", "silben_daten.js"), encoding="utf-8").read()
    import hashlib
    v_silben = hashlib.sha256(daten_silben.encode("utf-8")).hexdigest()[:12]
    reime = open(os.path.join(ICI, "reime.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_reime.js"), encoding="utf-8").read()
    css = css + CSS
    urls = []

    # ---------- /de/reime
    titre = "Reime finden: Was reimt sich auf …? Deutsches Reimwörterbuch"
    desc = ("Was reimt sich auf Ihr Wort? Reine und unreine Reime nach der Aussprache, nach Silbenzahl geordnet, für Gedichte und Lieder. "
            "Kostenlos.")
    graphe = [{"@type": "WebApplication", "name": "Reimwörterbuch", "url": BASE + "/de/reime", "inLanguage": "de",
               "applicationCategory": "UtilitiesApplication", "operatingSystem": "Alle",
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": desc}, S.faq_ld(FAQ)]
    scripts = (S.ld(graphe) + '\n<script src="/de/silben_daten.js?v=%s" defer></script>\n<script>\n%s\n</script>\n<script>\n%s\n</script>\n<script>\n%s\n</script>'
               % (v_silben, silben, reime, interface))
    autres = S.cartes([("/de/silbentrennung", "Silbentrennung", "Wörter trennen und Silben zählen, auch für ganze Gedichte."),
                       ("/de/anagramm", "Anagramm", "Alle Anagramme eines Wortes finden."),
                       ("/de/wortzaehler", "Wortzähler", "Wörter, Zeichen, Sätze und Lesezeit.")])
    corps = WERKZEUG.replace("{url}", url_daten).replace("{n}", S.migliaia(n)) + "\n" + corps_reime(n, seiten) + S.faq_html(FAQ) + autres
    html = S.page(BASE, css, favicon, "/de/reime", titre, desc, "Reimwörterbuch",
                  "Geben Sie ein Wort ein: Sie finden die reinen Reime, nach Silbenzahl geordnet, und die unreinen Reime. "
                  "Das Wörterbuch kennt die Aussprache von " + S.migliaia(n) + " Wörtern.", corps, scripts)
    open("site/de/reime.html", "w", encoding="utf-8").write(html)
    urls.append(BASE + "/de/reime")

    # ---------- /de/reime-auf/<wort>
    def eintrag(w):
        if w.lower() in mit_seite:
            return '<li><a href="%s">%s</a></li>' % (mit_seite[w.lower()], escape(w))
        return "<li><span>%s</span></li>" % escape(w)

    ordnung = sorted(seiten, key=lambda x: x["slug"])
    for i, p in enumerate(ordnung):
        w, e, tot = p["wort"], p["endung"], p["gesamt"]
        chemin = "/de/reime-auf/" + p["slug"]
        q = "?q=" + quote(w)
        beispiele = []
        for g in p["gruppen"]:
            beispiele += g["woerter"][:2]
        beispiele = beispiele[:5]
        titre = "Reime auf %s: %s Reimwörter auf -%s" % (w, S.migliaia(tot), e)
        if len(titre) > 70:
            titre = "Reime auf %s: %s Reimwörter" % (w, S.migliaia(tot))
        desc = ""
        for k in range(len(beispiele), 0, -1):
            desc = ("Was reimt sich auf %s? %s … %s reine Reime auf -%s, nach Silbenzahl geordnet, dazu unreine Reime."
                    % (w, ", ".join(beispiele[:k]), S.migliaia(tot), e))
            if len(desc) <= 165:
                break
        nk = _kerne(p["reim"])
        kurz = [g for g in p["gruppen"] if g["n"] <= 2]
        lang = [g for g in p["gruppen"] if g["n"] >= 3]
        rat = []
        if kurz:
            ws = [x for g in kurz for x in g["woerter"][:3]][:3]
            rat.append("Kurze Reimwörter wie %s passen ans Ende knapper Verse, etwa in Liedern und Kinderreimen." % liste_de("<em class=\"ex\">%s</em>" % escape(x) for x in ws))
        if lang:
            ws = [x for g in lang for x in g["woerter"][:2]][:3]
            rat.append("Längere wie %s füllen einen Vers und tragen selbst Bedeutung: Mit ihnen lässt sich ein Gedanke zu Ende führen." % liste_de("<em class=\"ex\">%s</em>" % escape(x) for x in ws))
        if p["unreinGesamt"]:
            rat.append("Wenn kein reiner Reim passt, helfen die %s unreinen Reime, etwa %s." % (S.migliaia(p["unreinGesamt"]), liste_de("<em class=\"ex\">%s</em>" % escape(x) for x in p["unrein"][:2])))
        silben_html = "<i class=\"sep\">·</i>".join(escape(s) for s in p["silben"])
        trennung = p["trennung"] if "-" in p["trennung"] else p["trennung"] + " (nicht trennbar)"
        bloecke = [f"""<section class="outil" aria-label="Das Wort">
  <div class="scheda" style="margin-top:0;padding-top:0;border-top:0">
    <p class="div">{silben_html}</p>
    <p class="dati">{p["n"]} {"Silbe" if p["n"] == 1 else "Silben"} · Trennung: {escape(trennung)}{" · Aussprache " + escape(p["ipa"]) if p["ipa"] else ""}</p>
    <p class="aiuto"><em class="ex">{escape(w)}</em> reimt sich auf die Wörter, die vom betonten Vokal an wie <em class="ex nb">-{escape(e)}</em> klingen: ein {KADENZ[min(nk, 3)][0]}. {KADENZ[min(nk, 3)][1]}</p>
  </div>
  <p style="margin:12px 0 0"><a class="invito" href="/de/reime{q}">„{escape(w)}“ im Reimwörterbuch öffnen</a><a class="invito zwei" href="/de/silbentrennung{q}">Silben prüfen</a></p>
{S.langues.lien_syllabes("de", w.lower())}</section>
<section class="pagina-rime">
<h2>Reine Reime auf „{escape(w)}“</h2>
<p>{S.migliaia(tot)} {"Wort reimt" if tot == 1 else "Wörter reimen"} sich rein auf <em class="ex">{escape(w)}</em>. Sie sind nach Silbenzahl geordnet; in jeder Gruppe stehen die häufigsten Wörter vorn.</p>"""]
        for g in p["gruppen"]:
            bloecke.append('<h4>%d %s<span class="quante">%s</span></h4>\n<ul class="rime">%s</ul>'
                           % (g["n"], "Silbe" if g["n"] == 1 else "Silben", S.migliaia(g["gesamt"]), "".join(eintrag(x) for x in g["woerter"])))
            if g["gesamt"] > len(g["woerter"]):
                bloecke.append('<p class="aiuto">Die %d häufigsten von %s. <a href="/de/reime%s">Alle Reime mit %d Silben im Reimwörterbuch</a>.</p>'
                               % (len(g["woerter"]), S.migliaia(g["gesamt"]), q, g["n"]))
        bloecke.append("</section>")
        if p["unrein"]:
            mehr = ('<p class="aiuto">Die %d häufigsten von %s. <a href="/de/reime%s">Weitere im Reimwörterbuch</a>.</p>'
                    % (len(p["unrein"]), S.migliaia(p["unreinGesamt"]), q)) if p["unreinGesamt"] > len(p["unrein"]) else ""
            bloecke.append(f"""<section class="pagina-rime">
<h2>Unreine Reime auf „{escape(w)}“</h2>
<p>Diese Wörter klingen fast wie <em class="ex">{escape(w)}</em>: Nur die Vokale weichen leicht ab (ü/i, ö/e, eu/ei oder langes ä/e). In Liedern und Gedichten sind solche Reime üblich.</p>
<ul class="rime">{"".join(eintrag(x) for x in p["unrein"])}</ul>
{mehr}
</section>""")
        bloecke.append("<section>\n<h2>Tipps für Ihren Reim auf „%s“</h2>\n<p>%s</p>\n</section>" % (escape(w), " ".join(rat)))
        gleich = [x for x in ordnung if x["reim"] == p["reim"] and x["wort"] != w]
        nachbarn = [ordnung[(i + d) % len(ordnung)] for d in (1, 2, 3, 4, 5, 6, 7, -1, -2, -3, -4)]
        gesehen, andere = set(), []
        for x in gleich + nachbarn:
            if x["wort"] not in gesehen and x["wort"] != w:
                gesehen.add(x["wort"]); andere.append(x)
        bloecke.append('<section>\n<h2>Weitere Reime</h2>\n<ul class="indice">' + "".join(
            '<li><a href="/de/reime-auf/%s">Reime auf %s</a></li>' % (x["slug"], escape(x["wort"])) for x in andere[:12])
            + '</ul>\n<p style="margin-top:14px">Sie suchen ein anderes Wort? Das <a href="/de/reime">Reimwörterbuch</a> kennt die Aussprache von '
            + S.migliaia(n) + " Wörtern.</p>\n</section>")
        briciole = [{"@type": "ListItem", "position": 1, "name": "Werkzeuge auf Deutsch", "item": BASE + "/de"},
                    {"@type": "ListItem", "position": 2, "name": "Reimwörterbuch", "item": BASE + "/de/reime"},
                    {"@type": "ListItem", "position": 3, "name": "Reime auf " + w, "item": BASE + chemin}]
        sopra = '<p class="briciole"><a href="/de/reime">Reimwörterbuch</a> › Reime auf %s</p>\n  ' % escape(w)
        html = S.page(BASE, css, favicon, chemin, titre, desc, "Reime auf „%s“" % escape(w),
                      "%s reine Reime auf <em class=\"ex nb\">-%s</em>, nach Silbenzahl geordnet%s."
                      % (S.migliaia(tot), escape(e), ", dazu die unreinen Reime" if p["unrein"] else ""),
                      "\n".join(bloecke), S.ld([{"@type": "BreadcrumbList", "itemListElement": briciole}]), sopra=sopra, par_mot=CSS)
        open("site" + chemin + ".html", "w", encoding="utf-8").write(html)
        urls.append(BASE + chemin)
    return urls


def _kerne(k):
    n = 0
    for i, c in enumerate(k):
        if c in "aɐeɛəiɪoɔuʊyʏøœæ" and k[i + 1:i + 2] != "̯":
            n += 1
    return max(1, n)
