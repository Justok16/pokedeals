"""Page /de/silbentrennung : couper les mots allemands (Trennstellen) et compter les syllabes (Sprechsilben).

    import build_silben
    urls = build_silben.construire(BASE, css, favicon)     # appelé par build.py

Écrit site/de/silbentrennung.html, copie silben_daten.js et LIZENZ-DATEN.txt dans site/de/, renvoie les adresses du sitemap.
"""
import os, json, shutil, hashlib
import seite_de as S

ICI = os.path.dirname(os.path.abspath(__file__))
CHEMIN = "/de/silbentrennung"

CSS = """
.sep{font-style:normal;color:var(--doux);margin:0 1px}
textarea.kurz{min-height:120px}
.silben{white-space:nowrap}
.wort{flex-direction:column;gap:2px}
.wort .silben{font-size:21px}
.tipo{display:block;width:100%;font:14px/1.45 system-ui,sans-serif;color:var(--doux);margin-top:2px;white-space:normal}
.tipo b.trenn{font:700 16px Georgia,serif;color:var(--accent2);letter-spacing:.02em}
.legende{display:flex;flex-wrap:wrap;gap:6px 18px;margin:6px 0 0;font-size:14px;color:var(--doux)}
.legende b{font:700 16px Georgia,serif;color:var(--encre)}
.legende b.t{color:var(--accent2)}
.ansicht{display:flex;align-items:center;gap:8px;margin:12px 0 0;font-size:15px;color:var(--doux)}
.ansicht select{width:auto;min-width:0;padding:7px 10px;font-size:15px}
li.mehr{display:block!important;color:var(--doux);font-size:15px}
.status{min-height:1.4em;font-size:14px;color:var(--ok);margin:8px 0 0}
.hinweis{background:var(--kofond);border-radius:10px;padding:8px 12px;font-size:14px;margin:10px 0 0}
.hinweis[hidden]{display:none}
.zahlen{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:10px 0 16px}
.zahlen div{background:var(--carte);border:1px solid var(--trait);border-radius:12px;padding:10px 12px}
.zahlen strong{display:block;font:700 26px Georgia,serif;color:var(--accent2)}
.zahlen span{font-size:14px;color:var(--doux)}
@media (max-width:520px){.wort .silben{font-size:19px}}
"""

WERKZEUG = """<section class="outil" id="werkzeug" aria-label="Silbentrennung und Silbenzähler">
  <label class="champ" for="text">Wort oder Text</label>
  <textarea id="text" class="kurz" spellcheck="false" autocomplete="off" autocapitalize="none" placeholder="Schreiben Sie ein Wort oder fügen Sie einen Text ein …"></textarea>
  <div class="total" aria-live="polite">
    <span class="grand" id="gesamt">0</span><span id="einheit">Silben</span>
    <span class="menus" id="info">0 Wörter · 0 Zeilen</span>
  </div>
  <p class="legende"><span><b>Sil·ben</b> Sprechsilben (werden gezählt)</span><span><b class="t">Sil-ben</b> Trennstellen am Zeilenende</span></p>
  <p class="ansicht"><label for="ansicht">Ansicht</label>
    <select id="ansicht"><option value="woerter">Wort für Wort: Silben und Trennung</option><option value="zeilen">Zeile für Zeile: Silben zählen</option></select></p>
  <ol class="lignes" id="liste"></ol>
  <p class="vide" id="leer">Hier erscheint jedes Wort in Silben zerlegt, mit seinen Trennstellen. Bei mehreren Zeilen (Gedicht, Liedtext) sehen Sie die Silbenzahl jeder Zeile.</p>
  <p class="hinweis" id="hinweis" hidden>Das Wörterbuch ist nicht geladen: Die Trennung wird nur mit den Regeln berechnet und kann bei Zusammensetzungen ungenauer sein.</p>
  <div class="boutons">
    <button type="button" id="beispiel">Beispiel ausprobieren</button>
    <button type="button" id="kopieren">Getrennten Text kopieren</button>
    <button type="button" id="loeschen">Löschen</button>
  </div>
  <p class="status" id="status" role="status" aria-live="polite"></p>
  <noscript><p class="hinweis">Die Silbentrennung braucht JavaScript.</p></noscript>
</section>"""


def corps(st):
    p = st["stichprobe"]
    pct = lambda x: ("%.1f" % x).replace(".", ",")
    return f"""<section>
<h2>Silben und Trennstellen: zwei verschiedene Dinge</h2>
<p>Das Werkzeug zeigt für jedes Wort zwei Ergebnisse. Die <strong>Sprechsilben</strong> sind die Silben, die man beim Sprechen hört: Sie bestimmen die Silbenzahl eines Wortes, eines Verses oder einer Liedzeile. Die <strong>Trennstellen</strong> sind die Stellen, an denen man ein Wort am Zeilenende nach der amtlichen Rechtschreibung trennen darf. Meist fallen beide zusammen: <em class="ex">Kin-der</em> hat zwei Silben und eine Trennstelle. Aber nicht immer.</p>
<table>
<thead><tr><th>Wort</th><th>Sprechsilben</th><th>Trennung</th><th>Warum</th></tr></thead>
<tbody>
<tr><td><em class="ex">Abend</em></td><td class="n">A·bend (2)</td><td>Abend</td><td>Ein einzelner Vokal am Wortanfang wird nicht abgetrennt.</td></tr>
<tr><td><em class="ex">Treue</em></td><td class="n">Treu·e (2)</td><td>Treue</td><td>Ebenso am Wortende.</td></tr>
<tr><td><em class="ex">Nation</em></td><td class="n">Na·tion (2)</td><td>Na-ti-on</td><td>Man trennt nach den Silben beim langsamen Vorlesen, spricht aber <em class="ex">-tion</em> als eine Silbe.</td></tr>
<tr><td><em class="ex">Zucker</em></td><td class="n">Zu·cker (2)</td><td>Zu-cker</td><td><em class="ex">ck</em> bleibt zusammen.</td></tr>
<tr><td><em class="ex">Fenster</em></td><td class="n">Fens·ter (2)</td><td>Fens-ter</td><td>Von mehreren Konsonanten kommt nur der letzte auf die neue Zeile, auch bei <em class="ex">st</em>.</td></tr>
<tr><td><em class="ex">Schifffahrt</em></td><td class="n">Schiff·fahrt (2)</td><td>Schiff-fahrt</td><td>Zusammensetzungen trennt man an der Fuge.</td></tr>
</tbody>
</table>
<p>Die große Zahl oben zählt die Sprechsilben. Mit der Schaltfläche „Getrennten Text kopieren“ erhalten Sie Ihren Text mit allen Trennstellen als Bindestriche.</p>
</section>

<section>
<h2>Die Regeln der Silbentrennung</h2>
<p>Die Worttrennung am Zeilenende regelt das <a href="https://www.rechtschreibrat.com/regeln-und-woerterverzeichnis/" rel="nofollow">Amtliche Regelwerk</a> des Rats für deutsche Rechtschreibung (Fassung 2024, §§ 84 bis 90). Grundsatz: Mehrsilbige Wörter trennt man nach den Silben, in die man sie beim langsamen Vorlesen zerlegt.</p>
<table>
<thead><tr><th>Regel</th><th>Beispiele</th></tr></thead>
<tbody>
<tr><td>Ein Konsonant zwischen zwei Vokalen kommt auf die neue Zeile (§ 87).</td><td><em class="ex">Au-ge, He-xe, bei-ßen, Rei-he</em></td></tr>
<tr><td>Bei mehreren Konsonanten kommt nur der letzte auf die neue Zeile (§ 87). Das gilt seit der Reform von 1996 auch für <em class="ex">st</em>.</td><td><em class="ex">El-tern, Kis-te, Wüs-te, sin-gen, Kat-ze, imp-fen</em></td></tr>
<tr><td><em class="ex">ch, sch, ph, rh, sh, th</em> und <em class="ex">ck</em> stehen für einen Laut und werden nicht getrennt (§ 88).</td><td><em class="ex">la-chen, wa-schen, Sa-phir, Zi-ther, Zu-cker, bli-cken</em></td></tr>
<tr><td>Zwischen zwei Vokalen, die zu verschiedenen Silben gehören, darf man trennen (§ 86).</td><td><em class="ex">Bau-er, Ei-er, Mu-se-um, na-iv, Ru-i-ne</em></td></tr>
<tr><td>Ein einzelner Vokalbuchstabe am Wortanfang oder Wortende wird nicht abgetrennt, auch nicht in Zusammensetzungen (§ 84 E1).</td><td><em class="ex">Abend, Ofen, Kleie, Bio-müll</em></td></tr>
<tr><td>Zusammensetzungen und Wörter mit Vorsilbe trennt man zwischen den Bestandteilen (§ 85).</td><td><em class="ex">Haus-tür, Heim-weg, Ent-wurf, be-inhalten</em></td></tr>
<tr><td>In Fremdwörtern dürfen Konsonant + <em class="ex">l, n, r</em> zusammen auf die neue Zeile (§ 89).</td><td><em class="ex">Mag-net / Ma-gnet, Feb-ru-ar / Fe-bru-ar, Hyd-rant / Hy-drant</em></td></tr>
<tr><td>Wörter, die man nicht mehr als Zusammensetzung erkennt, darf man auf beide Arten trennen (§ 90).</td><td><em class="ex">hin-auf / hi-nauf, war-um / wa-rum, Päd-ago-gik / Pä-da-go-gik</em></td></tr>
<tr><td>Irreführende Trennungen sollte man vermeiden (§ 84 E2).</td><td><em class="ex">Ur-instinkt</em> (nicht <em class="ex">Urin-stinkt</em>), <em class="ex">An-alphabet</em></td></tr>
</tbody>
</table>
<p class="note">Bei Wörtern mit Bindestrich, etwa <em class="ex">E-Mail-Adresse</em>, trennt man am besten am Bindestrich. Wo zwei Trennungen erlaubt sind, zeigt das Werkzeug eine davon.</p>
</section>

<section>
<h2>Silben zählen: Gedichte, Liedtexte und Schule</h2>
<p>Für ein Gedicht oder einen Liedtext geben Sie jede Zeile in eine eigene Zeile ein. Das Werkzeug zeigt dann die Silbenzahl jeder Zeile. So sehen Sie auf einen Blick, ob zwei Verse gleich lang sind, ob ein Haiku die Form 5-7-5 hat oder ob ein Refrain auf die Melodie passt.</p>
<table>
<thead><tr><th>Silben</th><th>Bezeichnung</th><th>Beispiele</th></tr></thead>
<tbody>
<tr><td class="n">1</td><td>einsilbig</td><td><em class="ex">Herz, Nacht, Licht</em></td></tr>
<tr><td class="n">2</td><td>zweisilbig</td><td><em class="ex">Lie·be, A·bend, Na·tion</em></td></tr>
<tr><td class="n">3</td><td>dreisilbig</td><td><em class="ex">Fa·mi·lie, The·a·ter, Ge·burts·tag</em></td></tr>
<tr><td class="n">4</td><td>viersilbig</td><td><em class="ex">Sil·ben·tren·nung, Wo·chen·en·de</em></td></tr>
</tbody>
</table>
<p>Gezählt wird die Standardaussprache, so wie man das Wort deutlich spricht. In Gedichten und Liedern werden Silben oft verschluckt: Aus <em class="ex">habe ich</em> wird <em class="ex">hab ich</em>, aus <em class="ex">wandern</em> beim schnellen Singen fast eine Silbe. Schreiben Sie den Text so, wie er gesungen oder gesprochen wird, dann stimmt auch die Zählung.</p>
<p class="note">Reime für Ihren Text finden Sie im <a href="/de/reime">Reimwörterbuch</a>: Es ordnet die Reimwörter nach ihrer Silbenzahl.</p>
</section>

<section>
<h2>Wie das Werkzeug trennt und zählt</h2>
<p>Das Werkzeug arbeitet in drei Schritten, ganz in Ihrem Browser:</p>
<p><strong>1. Wörterbuch.</strong> Für {S.migliaia(st["ausnahmen"])} Wörter, bei denen die Regeln allein falsch lägen, steht die Trennung des deutschen <a href="https://de.wiktionary.org/" rel="nofollow">Wiktionary</a> in einem Wörterbuch, zusammen mit der Silbenzahl seiner Lautschrift: etwa bei <em class="ex">Pullover</em>, <em class="ex">online</em> oder <em class="ex">Familien</em>.</p>
<p><strong>2. Trennmuster.</strong> Die Muster der Deutschsprachigen Trennmustermannschaft, die auch das Satzprogramm TeX verwendet, erkennen die Fugen in Zusammensetzungen: <em class="ex">Schiff-fahrt</em>, <em class="ex">Erd-öl</em>, <em class="ex">be-inhalten</em>.</p>
<p><strong>3. Silbenregeln.</strong> Innerhalb der Wortteile gelten die Regeln der Tabelle oben. Dazu kommt eine Ausspracheregel: Ein unbetontes <em class="ex">i</em> vor einem anderen Vokal spricht man mit diesem zusammen (<em class="ex">Na·tion</em>, <em class="ex">so·zial</em>, <em class="ex">Stu·dium</em>).</p>
<h3>Gemessene Genauigkeit</h3>
<p>Wir haben die Regeln ohne Wörterbuch mit dem Wiktionary verglichen, also so, wie das Werkzeug ein Wort behandelt, das es nicht kennt:</p>
<div class="zahlen">
<div><strong>{pct(100 * p["trenn"] / p["n"])} %</strong><span>richtige Trennstellen in einer Zufallsstichprobe von {p["n"]} Wörtern</span></div>
<div><strong>{pct(100 * p["silben"] / p["n"])} %</strong><span>richtige Silbenzahl in derselben Stichprobe</span></div>
<div><strong>{pct(st["regeln_trenn_liste"])} %</strong><span>richtige Trennstellen bei {S.migliaia(st["woerter_liste"])} geprüften Wörtern</span></div>
<div><strong>{pct(st["regeln_silben_liste"])} %</strong><span>richtige Silbenzahl bei denselben Wörtern</span></div>
</div>
<p>Mit dem Wörterbuch trennt das Werkzeug alle {S.migliaia(st["woerter_referenz"])} Wörter, deren Trennung im Wiktionary steht, wie dort angegeben. Als richtig gilt eine Silbenzahl, wenn sie der Silbenzahl der Lautschrift (IPA) im Wiktionary entspricht.</p>
<h3>Grenzen</h3>
<p><strong>Seltene Zusammensetzungen.</strong> Manche Wörter lassen sich auf zwei Arten lesen: <em class="ex">Staub-ecken</em> oder <em class="ex">Stau-becken</em>, <em class="ex">Wachs-tube</em> oder <em class="ex">Wach-stube</em>. Ohne den Zusammenhang wählt das Werkzeug eine Lesart. Bei neuen oder seltenen Zusammensetzungen kann eine Fuge übersehen werden.</p>
<p><strong>Namen und Fremdwörter.</strong> Eigennamen und englische oder französische Wörter, die nicht im Wörterbuch stehen, werden nach deutschen Regeln behandelt. Häufige Fremdwörter wie <em class="ex">Software</em> oder <em class="ex">Croissant</em> kennt das Wörterbuch. Bei einem seltenen wie <em class="ex">Timeline</em> wird das stumme <em class="ex">e</em> dagegen als Silbe gezählt: <em class="ex">Ti·me·li·ne</em> statt <em class="ex">Time·line</em>.</p>
<p><strong>Aussprache.</strong> Bei <em class="ex">-ie</em> und <em class="ex">-ien</em> schwankt die Aussprache: <em class="ex">Fa·mi·lie</em> hat drei Silben, <em class="ex">Me·lo·di·en</em> vier. Das Werkzeug folgt dem Wiktionary; bei unbekannten Wörtern kann es sich um eine Silbe verzählen.</p>
</section>
"""


FAQ = [
    ("Wie trennt man „Abend“?", "Gar nicht. <em class=\"ex\">Abend</em> hat zwei Silben (<em class=\"ex\">A·bend</em>), aber ein einzelner Vokalbuchstabe am Wortanfang wird nach § 84 E1 des Amtlichen Regelwerks nicht abgetrennt. Dasselbe gilt für <em class=\"ex\">Ofen</em>, <em class=\"ex\">Idee</em> und am Wortende für <em class=\"ex\">Treue</em>."),
    ("Wird „ck“ getrennt?", "Nein. <em class=\"ex\">ck</em> bleibt seit der Rechtschreibreform von 1996 zusammen und kommt auf die neue Zeile: <em class=\"ex\">Zu-cker</em>, <em class=\"ex\">ba-cken</em>, <em class=\"ex\">Ja-cke</em>. Früher trennte man <em class=\"ex\">Zuk-ker</em>."),
    ("Darf man „st“ trennen?", "Ja, seit 1996. Der alte Merksatz „Trenne nie st, denn es tut ihm weh“ gilt nicht mehr. Wie bei anderen Konsonanten kommt nur der letzte auf die neue Zeile: <em class=\"ex\">Kis-te</em>, <em class=\"ex\">Fens-ter</em>, <em class=\"ex\">ros-ten</em>."),
    ("Wie viele Silben hat „Familie“?", "Drei: <em class=\"ex\">Fa·mi·lie</em>, denn die Endung <em class=\"ex\">-lie</em> spricht man als eine Silbe. Trennen kann man <em class=\"ex\">Fa-mi-lie</em>. Bei der Mehrzahl <em class=\"ex\">Familien</em> erlaubt die Rechtschreibung auch <em class=\"ex\">Fa-mi-li-en</em>, obwohl man meist drei Silben spricht."),
    ("Warum zeigt das Werkzeug manchmal mehr Trennstellen als Silben?", "Die Rechtschreibung trennt nach den Silben beim langsamen, deutlichen Vorlesen. So darf man <em class=\"ex\">Na-ti-on</em> trennen, obwohl man im normalen Sprechen <em class=\"ex\">Na·tion</em> sagt, mit zwei Silben. Die Silbenzahl folgt der normalen Aussprache, die Trennung der Rechtschreibung."),
    ("Wie trennt man zusammengesetzte Wörter?", "Zwischen den Bestandteilen: <em class=\"ex\">Haus-tür</em>, <em class=\"ex\">Schiff-fahrt</em>, <em class=\"ex\">Ent-wurf</em>. Innerhalb der Bestandteile gelten die normalen Regeln: <em class=\"ex\">Sil-ben-tren-nung</em>."),
    ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser. Ihr Text wird nirgendwohin gesendet."),
]


def construire(BASE, css, favicon):
    st = json.load(open(os.path.join(ICI, "silben_stat.json"), encoding="utf-8"))
    os.makedirs("site/de", exist_ok=True)
    daten = open(os.path.join(ICI, "silben_daten.js"), encoding="utf-8").read()
    v = hashlib.sha256(daten.encode("utf-8")).hexdigest()[:12]
    shutil.copyfile(os.path.join(ICI, "silben_daten.js"), "site/de/silben_daten.js")
    shutil.copyfile(os.path.join(ICI, "LIZENZ-DATEN.txt"), "site/de/LIZENZ-DATEN.txt")
    moteur = open(os.path.join(ICI, "silben.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_silben.js"), encoding="utf-8").read()
    titre = "Silbentrennung online: Wörter trennen und Silben zählen"
    desc = ("Silbentrennung nach der amtlichen Rechtschreibung: Wort oder Text eingeben und Trennstellen und Silbenzahl sofort sehen. "
            "Kostenlos, ohne Anmeldung.")
    graphe = [{"@type": "WebApplication", "name": "Silbentrennung", "url": BASE + CHEMIN, "inLanguage": "de",
               "applicationCategory": "UtilitiesApplication", "operatingSystem": "Alle",
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": desc},
              S.faq_ld(FAQ)]
    scripts = (S.ld(graphe) + '\n<script src="/de/silben_daten.js?v=%s" defer></script>\n<script>\n%s\n</script>\n<script>\n%s\n</script>'
               % (v, moteur, interface))
    autres = S.cartes([("/de/reime", "Reime", "Reimwörter für Gedichte und Lieder, nach Silbenzahl geordnet."),
                       ("/de/wortzaehler", "Wortzähler", "Wörter, Zeichen, Sätze und Lesezeit."),
                       ("/de/zeichenzaehler", "Zeichenzähler", "Zeichen mit und ohne Leerzeichen."),
                       ("/de/anagramm", "Anagramm", "Alle Anagramme eines Wortes finden.")])
    html = S.page(BASE, css + CSS, favicon, CHEMIN, titre, desc, "Silbentrennung",
                  "Geben Sie ein Wort oder einen Text ein: Sie sehen sofort die Silben, ihre Anzahl und die Stellen, an denen man "
                  "am Zeilenende trennen darf, nach der amtlichen Rechtschreibung.",
                  WERKZEUG + "\n" + corps(st) + S.faq_html(FAQ) + autres, scripts)
    open("site/de/silbentrennung.html", "w", encoding="utf-8").write(html)
    return [BASE + CHEMIN]
