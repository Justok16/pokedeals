"""Texte der fünf Werkzeuge (Prozentrechner, Zufallszahl, Würfel, Passwort, Glücksrad): Deutsch."""

TX = dict(
    pc=" %",
    outils_titre="Praktische Werkzeuge",
    outils_intro="Fünf kleine kostenlose Werkzeuge, ohne Anmeldung. Berechnung und Ziehung laufen auf Ihrem Gerät.",
    pied="Kostenlose Werkzeuge zum Rechnen, Auslosen und Erzeugen. Alles läuft auf Ihrem Gerät, nichts wird gesendet. Website von <a href=\"https://dig16.fr/\">DIG16</a>.",
    ui=dict(
        commun=dict(copier="Kopieren", copie="Kopiert.", echec="Kopieren nicht möglich: Markieren Sie den Text und kopieren Sie ihn.", resultat="Ergebnis"),
        pct=dict(
            op="Berechnung",
            ops=dict(partDe="X % von Y", quel="Wie viel Prozent von Y sind X?", evolution="Veränderung von A auf B",
                     appliquer="Y um X % erhöhen oder senken", retrouver="Ausgangswert zurückrechnen", inverse="Erhöhung oder Senkung ausgleichen"),
            sens_label="Richtung der Veränderung", sens=dict(plus="Erhöhung", moins="Senkung"),
            champs=dict(partDe=["Prozentsatz (X)", "Wert (Y)"], quel=["Wert (X)", "Gesamtwert (Y)"], evolution=["Ausgangswert (A)", "Endwert (B)"],
                        appliquer=["Prozentsatz (X)", "Ausgangswert (Y)"], retrouver=["Prozentsatz der Veränderung (X)", "Wert nach der Veränderung (B)"],
                        inverse=["Prozentsatz der Veränderung (X)", ""]),
            phrases=dict(
                partDe="{a}{p} von {b} = {r}",
                quel="{a} sind {r}{p} von {b}.",
                evolution=dict(haut="Von {a} auf {b}: Anstieg um {r}{p}.", bas="Von {a} auf {b}: Rückgang um {r}{p}.", egal="{a} und {b} sind gleich: keine Veränderung."),
                appliquer=dict(plus="{b} erhöht um {a}{p} = {r}", moins="{b} gesenkt um {a}{p} = {r}"),
                retrouver=dict(plus="Nach einer Erhöhung um {a}{p} ergibt sich {b}: Der Ausgangswert war {r}.",
                               moins="Nach einer Senkung um {a}{p} ergibt sich {b}: Der Ausgangswert war {r}."),
                inverse=dict(plus="Um eine Erhöhung um {a}{p} auszugleichen, ist eine Senkung um {r}{p} nötig.", moins="Um eine Senkung um {a}{p} auszugleichen, ist eine Erhöhung um {r}{p} nötig."),
            ),
            vide="Geben Sie die Zahlen ein, um das Ergebnis zu sehen.",
            err_nombre="Geben Sie gültige Zahlen ein, zum Beispiel 12,5 oder 1.234.",
            err_zero_a="Nicht berechenbar: Eine Veränderung lässt sich nicht von 0 aus messen.",
            err_zero_b="Nicht berechenbar: Der Gesamtwert darf nicht 0 sein.",
            err_impossible="Nicht berechenbar: Eine Senkung um 100 % (oder eine Veränderung, die den Wert auf 0 bringt) lässt sich nicht umkehren.",
        ),
        nombre=dict(
            min="Minimum", max="Maximum", quantite="Wie viele Zahlen", decimales="Nachkommastellen", unique="Ohne Wiederholungen", tri="Von klein nach groß sortieren",
            tirer="Ziehen", copier="Zahlen kopieren", attente="Legen Sie die Grenzen fest und drücken Sie auf „Ziehen“.", somme="Summe: {s}",
            err=dict(nombres="Geben Sie ein gültiges Minimum und Maximum ein, zum Beispiel 1 und 100.", quantite="Wählen Sie zwischen 1 und 1.000 Zahlen.",
                     decimales="Wählen Sie 0 bis 6 Nachkommastellen.", intervalle="In diesem Bereich liegt mit dieser Zahl an Nachkommastellen keine Zahl.",
                     trop_grand="Bereich zu groß: Er darf höchstens 4.294.967.296 mögliche Werte enthalten.",
                     pas_assez="Ohne Wiederholungen lassen sich zwischen diesen Grenzen nur {n} Zahl(en) ziehen: Verringern Sie die Anzahl oder erweitern Sie den Bereich."),
        ),
        des=dict(
            nombre="Anzahl der Würfel", faces="Seiten pro Würfel", autre="Andere …", faces_n="{f} Seiten", faces_perso="Anzahl der Seiten (2 bis 1.000)", lancer="Würfeln",
            total="Summe: {t}", plage="{n}d{f}: mögliche Summe von {min} bis {max}.", attente="Wählen Sie die Würfel und drücken Sie auf „Würfeln“.",
            err=dict(nombre="Wählen Sie zwischen 1 und 100 Würfeln.", faces="Wählen Sie zwischen 2 und 1.000 Seiten."),
        ),
        mdp=dict(
            longueur="Länge", familles="Zu verwendende Zeichen", min="Kleinbuchstaben (a-z)", maj="Großbuchstaben (A-Z)", chi="Ziffern (0-9)", sym="Sonderzeichen (! @ # …)",
            amb="Verwechselbare Zeichen vermeiden (I, l, 1, O, 0, o)", generer="Neues Passwort erzeugen", copier="Passwort kopieren", champ="Erzeugtes Passwort",
            entropie="Entropie: {b} Bit", jeu="{k} mögliche Zeichen", niveaux=["Richtwert zur Stärke: schwach", "Richtwert zur Stärke: mittel", "Richtwert zur Stärke: gut", "Richtwert zur Stärke: sehr gut"],
            statut="Passwort mit {n} Zeichen erzeugt.",
            err=dict(familles="Wählen Sie mindestens eine Zeichenart.", longueur="Wählen Sie eine Länge von {min} bis 128 Zeichen.", tirage="Die Ziehung ist fehlgeschlagen, bitte erneut versuchen."),
        ),
        roue=dict(
            liste="Ihre Auswahl, eine pro Zeile", exemple=["Pizza", "Sushi", "Burger", "Salat", "Currywurst", "Pfannkuchen"], tourner="Rad drehen",
            retirer="Gewinner vor der nächsten Drehung aus der Liste entfernen", gagnant="Gewinner: {nom}", tourne="Das Rad dreht sich …",
            nombre="{n} Einträge", trop="Es werden nur die ersten 100 Zeilen verwendet.", roue_label="Glücksrad mit {n} Feldern: {liste}",
            err=dict(min="Schreiben Sie mindestens zwei Einträge, einen pro Zeile."),
        ),
    ),
    pages=dict(
        pct=dict(
            chemin="/de/prozentrechner", nav="Prozentrechner",
            titre="Prozentrechner online: Prozentwert, Veränderung, Erhöhung, Senkung",
            desc="Prozente in Sekunden berechnen: X % von Y, Veränderung zwischen zwei Werten, Erhöhung, Senkung und Ausgangswert. Kostenlos, ohne Anmeldung.",
            h1="Prozentrechner",
            chapo="Wählen Sie die Berechnung und geben Sie die Zahlen ein. Das Ergebnis erscheint sofort, mit einem Satz, der es erklärt.",
            carte="Prozentwert, Veränderung, Erhöhung und Senkung.",
            sections=[dict(h2="Die sechs Berechnungen und ihre Formeln", html="""<table>
<tr><th>Berechnung</th><th>Formel</th><th>Beispiel</th></tr>
<tr><td>X % von Y</td><td>Y × X ÷ 100</td><td><em class="ex">20 % von 150 = 30</em></td></tr>
<tr><td>Wie viel Prozent von Y sind X</td><td>X ÷ Y × 100</td><td><em class="ex">30 sind 20 % von 150</em></td></tr>
<tr><td>Veränderung von A auf B</td><td>(B − A) ÷ A × 100</td><td><em class="ex">von 80 auf 100: +25 %</em></td></tr>
<tr><td>Y um X % erhöhen oder senken</td><td>Y × (1 ± X ÷ 100)</td><td><em class="ex">100 + 20 % = 120</em></td></tr>
<tr><td>Ausgangswert zurückrechnen</td><td>B ÷ (1 ± X ÷ 100)</td><td><em class="ex">120 nach +20 %: 100</em></td></tr>
<tr><td>Erhöhung oder Senkung ausgleichen</td><td>(1 ÷ (1 ± X ÷ 100) − 1) × 100</td><td><em class="ex">+25 % → −20 %</em></td></tr>
</table>
<p>Zahlen können mit Komma oder Punkt eingegeben werden (12,5 oder 12.5), mit oder ohne Tausendertrennzeichen (1.234,5). Ein einzelner Punkt vor genau drei Ziffern gilt als Tausenderpunkt: „1.234“ ist also 1234. Die Ergebnisse werden auf höchstens vier Nachkommastellen gerundet.</p>"""),
                      dict(h2="Warum +25 % und dann −25 % nicht zum Anfang zurückführt", html="""<p>Ein Prozentsatz bezieht sich immer auf den Wert, den Sie gerade haben. 100 um 25 % erhöht ergibt 125. Um wieder auf 100 zu kommen, müssen Sie 25 von 125 abziehen, das sind 20 % und nicht 25 %. Die sechste Berechnung übernimmt das für Sie.</p>
<p>Dieselbe Überlegung hilft, einen Preis vor einem Aufschlag oder einer Steuer zurückzurechnen: Ein Preis von 120 nach einer Erhöhung um 20 % war vorher 100, nicht 96.</p>""")],
            note="Die Berechnung läuft in Ihrem Browser: Die eingegebenen Zahlen werden nicht gesendet. Steuersätze, Rabatte und Zinsen geben Sie selbst ein: Prüfen Sie immer, welcher Satz in Ihrem Fall gilt.",
            faq=[("Wie berechne ich 20 % von 150?", "Multiplizieren Sie 150 mit 20 und teilen Sie durch 100: 150 × 20 ÷ 100 = 30. Wählen Sie im Rechner „X % von Y“ und geben Sie 20 und 150 ein."),
                 ("Wie berechne ich die prozentuale Erhöhung oder Senkung zwischen zwei Preisen?", "Wählen Sie „Veränderung von A auf B“. Die Formel lautet (B − A) ÷ A × 100. Von 80 auf 100 beträgt die Erhöhung 25 %, von 100 auf 80 die Senkung 20 %."),
                 ("Wie komme ich vom Bruttopreis auf den Nettopreis?", "Wählen Sie „Ausgangswert zurückrechnen“, die Richtung „Erhöhung“, den Steuersatz und den Bruttopreis. Bei einer Steuer von 20 % entspricht ein Preis von 120 einem Nettopreis von 100. Welcher Satz gilt, hängt von Ihrem Fall ab."),
                 ("Was passiert, wenn der Ausgangswert 0 ist?", "Eine Veränderung von 0 aus hat keinen Prozentwert, denn durch 0 lässt sich nicht teilen: Der Rechner weist darauf hin, statt ein falsches Ergebnis zu zeigen. Dasselbe gilt für „wie viel Prozent von 0“.")],
        ),
        nombre=dict(
            chemin="/de/zufallszahl", nav="Zufallszahl",
            titre="Zufallszahl-Generator online: Zahlen zwischen zwei Grenzen ziehen",
            desc="Ziehen Sie eine oder mehrere Zufallszahlen zwischen zwei Grenzen, mit oder ohne Wiederholungen, mit Nachkommastellen, auf Wunsch sortiert. Kostenlos und fair.",
            h1="Zufallszahl",
            chapo="Geben Sie ein Minimum, ein Maximum und die Anzahl der Zahlen an. Auf Wunsch zieht der Generator ohne Wiederholungen, mit Nachkommastellen und sortiert das Ergebnis.",
            carte="Eine oder mehrere Zahlen zwischen zwei Grenzen, auf Wunsch ohne Wiederholungen.",
            sections=[dict(h2="Eine faire Ziehung", html="""<p>Der Zufall stammt aus <em class="ex">crypto.getRandomValues</em>, dem Zufallsgenerator des Browsers, und nicht aus <em class="ex">Math.random</em>. Damit jede Zahl exakt die gleiche Chance hat, verwirft die Ziehung Werte, welche die Verteilung verzerren würden (Rejection Sampling): Kleine Zahlen haben nicht den leichten Vorteil, den ein einfacher Divisionsrest mit sich brächte.</p>
<p>Keine Ziehung wird gespeichert oder gesendet: Jeder Klick auf „Ziehen“ ist unabhängig von den vorherigen.</p>"""),
                      dict(h2="Die Optionen", html="""<ul>
<li><strong>Ohne Wiederholungen</strong>: Jede Zahl kommt höchstens einmal vor, wie Kugeln, die aus einem Beutel gezogen werden. Es lassen sich dann nicht mehr Zahlen anfordern, als der Bereich enthält.</li>
<li><strong>Nachkommastellen</strong>: von 0 bis 6. Zwischen 0 und 1 mit zwei Nachkommastellen gibt es 101 mögliche Werte (0,00 bis 1,00), alle gleich wahrscheinlich.</li>
<li><strong>Sortieren</strong>: bringt die Zahlen in aufsteigende Reihenfolge.</li>
</ul>
<p>Grenzen: 1 bis 1.000 Zahlen pro Ziehung und ein Bereich von höchstens 4.294.967.296 Werten.</p>""")],
            note="Das ist keine amtliche Ziehung. Für Gewinnspiele oder Lotterien, die gesetzlichen Regeln unterliegen, gelten die jeweiligen Vorschriften: Dieses Werkzeug ersetzt sie nicht.",
            faq=[("Sind diese Zahlen wirklich zufällig?", "Sie stammen aus dem kryptografischen Zufallsgenerator des Browsers (crypto.getRandomValues), der nicht vorhersagbar sein soll. Es wird kein Verlauf gespeichert und nichts gesendet."),
                 ("Wie ziehe ich sechs verschiedene Zahlen zwischen 1 und 49?", "Setzen Sie das Minimum auf 1, das Maximum auf 49, die Anzahl auf 6 und aktivieren Sie „Ohne Wiederholungen“ und „Sortieren“. Das ist eine Ziehung zum Spaß: Ihre Chancen bei einem Glücksspiel ändern sich dadurch nicht."),
                 ("Kann ich Dezimalzahlen ziehen?", "Ja, bis zu 6 Nachkommastellen. Jeder mögliche Wert ist gleich wahrscheinlich: Zwischen 0 und 1 gibt es mit zwei Nachkommastellen zum Beispiel 101 Werte."),
                 ("Warum verweigert das Werkzeug die Ziehung ohne Wiederholungen?", "Ohne Wiederholungen lassen sich nicht mehr Zahlen anfordern, als der Bereich enthält: 10 verschiedene Zahlen zwischen 1 und 6 sind unmöglich. Erweitern Sie den Bereich oder verringern Sie die Anzahl.")],
        ),
        des=dict(
            chemin="/de/wuerfel", nav="Würfel",
            titre="Würfel online: 1 bis 100 Würfel mit 2 bis 1.000 Seiten",
            desc="Würfeln Sie online mit einem oder mehreren Würfeln: W4, W6, W8, W10, W12, W20, W100 oder beliebig vielen Seiten. Mit Summe, fair und kostenlos.",
            h1="Würfel",
            chapo="Wählen Sie Anzahl und Seiten der Würfel und würfeln Sie. Jede Seite hat genau die gleiche Chance.",
            carte="Bis zu 100 Würfel mit 2 bis 1.000 Seiten, mit Summe.",
            sections=[dict(h2="Die Würfelschreibweise", html="""<p>Man schreibt <em class="ex">2d6</em> für zwei sechsseitige Würfel und <em class="ex">d20</em> für einen zwanzigseitigen Würfel (im Deutschen auch W6 und W20). Die Schreibweise stammt aus den Rollenspielen und findet sich in vielen Brettspielen.</p>
<p>Mit zwei sechsseitigen Würfeln liegt die Summe zwischen 2 und 12. Die 7 ist am häufigsten: 6 Kombinationen von 36, also eine Chance von 1 zu 6. Die 2 und die 12 entstehen nur durch je eine Kombination von 36.</p>"""),
                      dict(h2="Faire Würfel", html="""<p>Jeder Würfel wird mit dem Zufallsgenerator des Browsers (<em class="ex">crypto.getRandomValues</em>) gezogen, mit einem Verfahren ohne Verzerrung: Alle Seiten sind gleich wahrscheinlich. Die Würfe sind unabhängig: Eine gewürfelte 6 erhöht oder verringert die Chance auf eine weitere 6 im nächsten Wurf nicht.</p>""")],
            note="Die Würfel sind für Brettspiele, Rollenspiele und kleine Entscheidungen im Alltag gedacht. Sie sind kein zertifiziertes Glücksspielgerät.",
            faq=[("Sind die Würfel manipuliert?", "Nein. Jede Seite wird mit dem kryptografischen Zufallsgenerator des Browsers ohne Verzerrung gezogen: Alle haben die gleiche Wahrscheinlichkeit. Nichts wird gespeichert oder gesendet."),
                 ("Wie würfle ich 2d6?", "Stellen Sie 2 Würfel ein und wählen Sie 6 Seiten. Die Summe erscheint zusammen mit dem Ergebnis jedes Würfels."),
                 ("Kann ich einen Würfel mit 20 oder 100 Seiten werfen?", "Ja: d4, d6, d8, d10, d12, d20 und d100 stehen zur Auswahl, und mit „Andere …“ wählen Sie 2 bis 1.000 Seiten. Sie können bis zu 100 Würfel auf einmal werfen."),
                 ("Warum kommt manchmal mehrmals hintereinander dieselbe Zahl?", "Weil der Zufall kein Gedächtnis hat: Jeder Wurf ist unabhängig. Bei einem sechsseitigen Würfel kommen zwei gleiche Ergebnisse hintereinander in einem von sechs Fällen vor.")],
        ),
        mdp=dict(
            chemin="/de/passwort-generator", nav="Passwort",
            titre="Passwort-Generator: zufällige Passwörter mit bis zu 128 Zeichen",
            desc="Erzeugen Sie ein zufälliges Passwort mit 4 bis 128 Zeichen, mit berechneter Entropie. Es entsteht in Ihrem Browser: nie gesendet, nie gespeichert. Kostenlos.",
            h1="Passwort-Generator",
            chapo="Stellen Sie Länge und Zeichenarten ein. Das Passwort entsteht in Ihrem Browser: Es wird weder gesendet noch gespeichert.",
            carte="Ein zufälliges Passwort, erzeugt in Ihrem Browser.",
            sections=[dict(h2="So entsteht es", html="""<p>Jedes Zeichen wird mit <em class="ex">crypto.getRandomValues</em> zufällig gezogen, dem für Sicherheit gedachten Generator des Browsers, mit einem Verfahren, das allen Zeichen die gleiche Chance gibt. Wenn Sie mehrere Zeichenarten wählen, beginnt der Generator so lange von vorn, bis jede vertreten ist: So sind alle gültigen Passwörter gleich wahrscheinlich.</p>
<p>Das Passwort wird nicht gesendet, nicht gespeichert und nicht in einem Cookie abgelegt. Es verschwindet, wenn Sie die Seite verlassen oder neu laden: Kopieren Sie es vorher.</p>"""),
                      dict(h2="Was bedeutet Entropie?", html="""<p>Die Entropie misst die Unvorhersehbarkeit in Bit. Eine Ziehung unter 2<sup>n</sup> gleich wahrscheinlichen Möglichkeiten entspricht n Bit: Jedes weitere Bit verdoppelt die Zahl der Möglichkeiten. Für ein Passwort aus L Zeichen, die aus N gezogen werden, sind das etwa L × log<sub>2</sub>(N) Bit. Der angezeigte Wert berücksichtigt, dass alle gewählten Zeichenarten vorkommen müssen.</p>
<p>Sie hat nur für ein zufällig gezogenes Passwort Aussagekraft, wie hier, nicht für ein selbst ausgedachtes. Die Einstufung von „schwach“ bis „sehr gut“ ist ein von dieser Website gewählter Richtwert (unter 40 Bit, 40 bis 60, 60 bis 80, ab 80), keine Garantie.</p>"""),
                      dict(h2="Ein paar gute Gewohnheiten", html="""<ul>
<li>Für jedes Konto ein anderes Passwort, gemerkt von einem Passwortmanager.</li>
<li>Die Länge zählt mehr als Sonderzeichen: Jedes zusätzliche Zeichen erhöht die Entropie.</li>
<li>Die Zwei-Faktor-Authentifizierung schützt, wo es sie gibt, auch dann, wenn ein Passwort bekannt wird.</li>
</ul>""")],
            note="Dieses Werkzeug schützt weder vor einem infizierten Gerät noch vor einer Website, die Passwörter schlecht speichert: Es liefert nur ein schwer zu erratendes Passwort.",
            faq=[("Wird mein Passwort gesendet oder gespeichert?", "Nein. Es entsteht in Ihrem Browser und wird an keinen Server übertragen. Es wird auch nicht gespeichert: Schließen oder laden Sie die Seite neu, und es ist weg."),
                 ("Welche Länge soll ich wählen?", "Je länger, desto höher die Entropie: Mit allen vier Zeichenarten ergeben 16 Zeichen etwa 102 Bit. Wenn eine Website eine Höchstlänge vorgibt oder bestimmte Sonderzeichen ablehnt, passen Sie die Länge an und deaktivieren Sie die betreffende Zeichenart."),
                 ("Wozu dient die Option „Verwechselbare Zeichen vermeiden“?", "Sie entfernt I, l, 1, O, 0, o und einige ähnliche Zeichen, die beim Abtippen von Hand leicht verwechselt werden. Der Zeichenvorrat ist dann kleiner und die Entropie etwas niedriger: Fügen Sie ein oder zwei Zeichen hinzu."),
                 ("Ist der verwendete Zufall für Passwörter geeignet?", "Ja: Der kryptografische Generator des Browsers (crypto.getRandomValues) ist für diesen Zweck gemacht, anders als Math.random, das nicht für Sicherheit ausgelegt ist.")],
        ),
        roue=dict(
            chemin="/de/gluecksrad", nav="Glücksrad",
            titre="Glücksrad online: Namen aus einer Liste zufällig auslosen",
            desc="Schreiben Sie Namen oder Auswahlmöglichkeiten, eine pro Zeile, und drehen Sie das Rad: Ein Gewinner wird fair ausgelost. Kostenlos, ohne Anmeldung.",
            h1="Glücksrad",
            chapo="Schreiben Sie pro Zeile einen Namen oder eine Möglichkeit und drehen Sie das Rad. Gewinner ist das Feld, das unter der Markierung oben stehen bleibt.",
            carte="Zufällige Auslosung aus einer Liste von 2 bis 100 Namen oder Möglichkeiten.",
            sections=[dict(h2="Wie das Rad auswählt", html="""<p>Der Gewinner wird zuerst gezogen, mit dem Zufallsgenerator des Browsers (<em class="ex">crypto.getRandomValues</em>), fair: Jede Zeile hat die gleiche Chance, egal wie lang ihr Text ist. Die Animation wird danach so berechnet, dass das Rad genau auf diesem Gewinner stehen bleibt, und der angesagte Name ist der aus der Ziehung.</p>"""),
                      dict(h2="Das Rad benutzen", html="""<ul>
<li>2 bis 100 Zeilen, eine pro Eintrag. Leere Zeilen werden ignoriert.</li>
<li>Eine Zeile, die doppelt vorkommt, zählt doppelt: Sie hat die doppelte Chance.</li>
<li>Mit „Gewinner aus der Liste entfernen“ lassen sich mehrere Gewinner ohne Wiederholung ziehen: Bei der nächsten Drehung wird der vorherige Gewinner entfernt.</li>
<li>Wenn Ihr Gerät reduzierte Animationen verlangt, zeigt das Rad das Ergebnis, ohne sich zu drehen.</li>
</ul>""")],
            note="Das Rad hilft beim Aussuchen eines Restaurants, beim Einteilen von Teams oder beim Entscheiden unter Freunden. Es ersetzt keine beaufsichtigte Auslosung und eignet sich nicht für Lotterien oder Gewinnspiele, die gesetzlichen Regeln unterliegen.",
            faq=[("Ist das Glücksrad manipuliert?", "Nein. Das Ergebnis steht durch eine faire Ziehung fest, bevor sich das Rad dreht; das Rad zeigt es nur an. Es gibt kein Gedächtnis früherer Ziehungen und keine versteckte Einstellung."),
                 ("Wie viele Einträge akzeptiert das Rad?", "2 bis 100, einer pro Zeile. Leere Zeilen werden ignoriert, und ab 100 zählen nur die ersten 100 Zeilen."),
                 ("Wie lose ich mehrere Gewinner aus, ohne dass derselbe zweimal kommt?", "Aktivieren Sie „Gewinner aus der Liste entfernen“. Bei der nächsten Drehung wird der vorherige Gewinner aus der Liste genommen und das Rad mit den übrigen Einträgen neu gezeichnet."),
                 ("Kann ich das Rad für ein Gewinnspiel verwenden?", "Unter Freunden, im Unterricht oder um etwas zu entscheiden, ja. Ein öffentliches Gewinnspiel oder eine Lotterie unterliegt gesetzlichen Regeln, die ein Online-Werkzeug nicht ersetzt: Informieren Sie sich über die geltenden Vorschriften.")],
        ),
    ),
)
