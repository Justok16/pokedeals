"""Texte der fünf Rechner (BMI, Mehrwertsteuer, Tage zwischen Datumsangaben, Alter, Stunden und Minuten): Deutsch."""

TX = dict(
    ui=dict(
        imc=dict(
            unite_label="Einheiten", unites=dict(metrique="Kilogramm und Zentimeter", imperial="Pfund und Zoll"),
            poids=dict(metrique="Gewicht (kg)", imperial="Gewicht (lb)"), taille=dict(metrique="Größe (cm)", imperial="Größe (Zoll)"), u=dict(metrique="kg", imperial="lb"),
            cat_label="Kategorie (WHO, Erwachsene)", valeur_label="BMI",
            cat=["Starkes Untergewicht", "Mäßiges Untergewicht", "Leichtes Untergewicht", "Normalgewicht", "Übergewicht", "Adipositas Grad I", "Adipositas Grad II", "Adipositas Grad III"],
            plage="Für diese Größe entspricht Normalgewicht (BMI 18,5 bis 24,9) einem Gewicht von {a} bis {b} {u}.",
            avert="Richtwert für Erwachsene. Er ersetzt nicht den Rat einer Fachperson im Gesundheitswesen.",
            vide="Geben Sie Ihr Gewicht und Ihre Größe ein.",
            err=dict(nombres="Geben Sie gültige Zahlen ein, zum Beispiel 70 und 175.", poids="Das Gewicht muss zwischen 20 und 400 kg liegen (44 und 880 lb).", taille="Die Größe muss zwischen 100 und 250 cm liegen (39 und 98 Zoll)."),
        ),
        tva=dict(
            sens_label="Richtung", sens=dict(ht="Nettopreis zu Bruttopreis", ttc="Bruttopreis zu Nettopreis"), montant=dict(ht="Nettobetrag (ohne Mehrwertsteuer)", ttc="Bruttobetrag (mit Mehrwertsteuer)"),
            taux="Steuersatz", taux_libre="Steuersatz (%)", autre="Anderer Satz", l_ht="Netto (ohne MwSt.)", l_tva="Mehrwertsteuer", l_ttc="Brutto (mit MwSt.)",
            vide="Geben Sie den Betrag und den Steuersatz ein.",
            err=dict(nombres="Geben Sie gültige Zahlen ein, zum Beispiel 100 und 10.", taux="Der Steuersatz muss zwischen 0 und 100 % liegen.", montant="Der Betrag muss positiv und sinnvoll sein."),
        ),
        jours=dict(
            d1="Startdatum", d2="Enddatum", inclure="Den Endtag mitzählen", l_sem="In Wochen", l_mois="In Monaten (ungefähr)", l_ymd="In Jahren, Monaten und Tagen", l_ouvres="Arbeitstage",
            approx="etwa {n} Monate", ouvres_note="Montag bis Freitag, Feiertage nicht abgezogen", inverse="Die Daten wurden in die richtige Reihenfolge gebracht.",
            un=dict(an=["Jahr", "Jahre"], mois=["Monat", "Monate"], sem=["Woche", "Wochen"], jour=["Tag", "Tage"], ouvre=["Arbeitstag", "Arbeitstage"]),
            vide="Wählen Sie beide Daten.", err=dict(dates="Eines der beiden Daten ist ungültig."),
        ),
        age=dict(
            naissance="Geburtsdatum", ref="Stichtag (standardmäßig heute)", l_age="Alter", l_jours="Tage seit der Geburt", l_anniv="Nächster Geburtstag",
            anniv="{date}, in {n}: {age} Jahre", aujourdhui="Heute ist Geburtstag: {age} Jahre alt!",
            un=dict(an=["Jahr", "Jahre"], mois=["Monat", "Monate"], jour=["Tag", "Tage"]),
            vide="Wählen Sie das Geburtsdatum.", err=dict(dates="Eines der beiden Daten ist ungültig.", futur="Das Geburtsdatum liegt nach dem Stichtag."),
        ),
        heures=dict(
            mode_label="Umrechnung", modes=dict(hm2dec="Stunden und Minuten in Dezimalstunden", dec2hm="Dezimalstunden in Stunden und Minuten", somme="Zeitdauern addieren"),
            h="Stunden", m="Minuten", dec="Dezimalstunden", durees="Zeitdauern, eine pro Zeile", durees_ph="1h45\n2:30\n45min",
            p_hm2dec="{h} Std. {m} Min. = {d} Std.", p_dec2hm="{d} Std. = {h} Std. {m} Min. (auf die Minute gerundet)", p_somme="{n} Zeitdauer(n) addiert: {d} Std. in Dezimalstunden.",
            vide="Geben Sie eine Zeitdauer ein.",
            err=dict(nombres="Geben Sie gültige, positive Zahlen ein.", minutes="Die Minuten müssen zwischen 0 und 59 liegen.", ligne="Zeile {n} ist nicht lesbar: „{t}“. Schreiben Sie zum Beispiel 1h45, 1:45 oder 45min.", vide="Geben Sie mindestens eine Zeitdauer ein."),
        ),
    ),
    pages=dict(
        imc=dict(
            chemin="/de/bmi-rechner", nav="BMI",
            titre="BMI-Rechner: Body-Mass-Index und WHO-Kategorien für Erwachsene",
            desc="Berechnen Sie Ihren BMI aus Gewicht und Größe und sehen Sie, in welche WHO-Kategorie für Erwachsene er fällt. Richtwert, kostenlos, nichts wird gesendet.",
            h1="BMI-Rechner",
            chapo="Geben Sie Gewicht und Größe ein. Der Body-Mass-Index erscheint mit seiner Kategorie, als Richtwert und nur für Erwachsene.",
            carte="Body-Mass-Index und WHO-Kategorie für Erwachsene.",
            sections=[dict(h2="Die Formel und die Kategorien", html="""<p>Der BMI ist das Gewicht in Kilogramm geteilt durch das Quadrat der Größe in Metern: 70 kg bei 1,75 m ergeben 70 ÷ 3,0625 = 22,9. Der Rechner rundet den BMI auf eine Nachkommastelle, bevor er die Kategorie wählt.</p>
<table>
<tr><th>BMI</th><th>WHO-Kategorie (Erwachsene)</th></tr>
<tr><td class="n">unter 16</td><td>Starkes Untergewicht</td></tr>
<tr><td class="n">16 bis 16,9</td><td>Mäßiges Untergewicht</td></tr>
<tr><td class="n">17 bis 18,4</td><td>Leichtes Untergewicht</td></tr>
<tr><td class="n">18,5 bis 24,9</td><td>Normalgewicht</td></tr>
<tr><td class="n">25 bis 29,9</td><td>Übergewicht</td></tr>
<tr><td class="n">30 bis 34,9</td><td>Adipositas Grad I</td></tr>
<tr><td class="n">35 bis 39,9</td><td>Adipositas Grad II</td></tr>
<tr><td class="n">40 und mehr</td><td>Adipositas Grad III</td></tr>
</table>"""),
                      dict(h2="Was der BMI nicht aussagt", html="""<p>Der BMI unterscheidet nicht zwischen Muskel- und Fettmasse und sagt nichts darüber, wo das Fett sitzt. Für Kinder und Jugendliche, deren Entwicklung mit eigenen Kurven beurteilt wird, ist er nicht geeignet, ebenso wenig in der Schwangerschaft. Er ist ein Richtwert für Bevölkerungen, keine Diagnose.</p>""")],
            note="Dieses Ergebnis ist ein Richtwert und ersetzt nicht den Rat einer Ärztin, eines Arztes oder einer anderen Fachperson im Gesundheitswesen. Das Werkzeug gibt keine medizinische Beratung und ist für Erwachsene gedacht.",
            faq=[("Wie wird der BMI berechnet?", "Man teilt das Gewicht in Kilogramm durch die Größe in Metern zum Quadrat. Bei 70 kg und 1,75 m: 70 ÷ (1,75 × 1,75) = 22,9."),
                 ("Welchen BMI-Bereich nennt die WHO normal?", "Bei Erwachsenen 18,5 bis 24,9. Unter 18,5 spricht man von Untergewicht, ab 25 von Übergewicht und ab 30 von Adipositas."),
                 ("Ist der BMI für Kinder, Sportler oder Schwangere geeignet?", "Nein, die Berechnung ist für Erwachsene gedacht. Sie trennt nicht zwischen Muskeln und Fett und ist für Kindheit und Schwangerschaft nicht geeignet. Bei gesundheitlichen Fragen wenden Sie sich an eine Fachperson."),
                 ("Werden mein Gewicht und meine Größe gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser; nichts wird gesendet oder aufbewahrt.")],
        ),
        tva=dict(
            chemin="/de/mehrwertsteuer-rechner", nav="Mehrwertsteuer",
            titre="Mehrwertsteuer-Rechner: Brutto und Netto online berechnen",
            desc="Rechnen Sie vom Nettopreis auf den Bruttopreis und zurück: Mehrwertsteuerbetrag mit dem Satz Ihrer Wahl. Kostenlos, im Browser berechnet, nichts wird gesendet.",
            h1="Mehrwertsteuer-Rechner",
            chapo="Wählen Sie die Richtung, geben Sie Betrag und Steuersatz ein: Nettopreis, Mehrwertsteuer und Bruttopreis erscheinen.",
            carte="Vom Nettopreis zum Bruttopreis und zurück.",
            sections=[dict(h2="Die Formeln", html="""<table>
<tr><th>Berechnung</th><th>Formel</th><th>Beispiel bei 10 %</th></tr>
<tr><td>Netto zu Brutto</td><td>Netto × (1 + Satz ÷ 100)</td><td><em class="ex">100 → 110</em></td></tr>
<tr><td>Brutto zu Netto</td><td>Brutto ÷ (1 + Satz ÷ 100)</td><td><em class="ex">110 → 100</em></td></tr>
<tr><td>Steuerbetrag</td><td>Brutto − Netto</td><td><em class="ex">10</em></td></tr>
</table>
<p>Um den Nettopreis zu finden, teilt man durch 1,1; man zieht nicht 10 % ab: 110 − 10 % ergibt 99, der Nettopreis war aber 100.</p>"""),
                      dict(h2="Steuersatz und Rundung", html="""<p>Den Steuersatz geben Sie selbst ein, von 0 bis 100 %. Welcher Satz gilt, hängt vom Land und von der Art der Ware oder Leistung ab: Das Werkzeug kennt ihn nicht, prüfen Sie ihn also, bevor Sie sich auf das Ergebnis verlassen.</p>
<p>Gerechnet wird in Cent: Der Steuerbetrag ist die Differenz zwischen Brutto- und Nettopreis, beide auf den Cent gerundet.</p>""")],
            note="Ein Rechenwerkzeug, keine Steuer- oder Buchhaltungsberatung. Prüfen Sie bei einer Rechnung die Regeln zu Steuersatz und Rundung, die für Sie gelten.",
            faq=[("Wie schlage ich die Mehrwertsteuer auf einen Preis auf?", "Multiplizieren Sie den Nettopreis mit 1 plus Steuersatz. Bei 10 % mit 1,1: Ein Artikel zu 100 netto kostet 110 brutto, davon 10 Steuer."),
                 ("Wie rechne ich die Mehrwertsteuer aus einem Bruttopreis heraus?", "Teilen Sie den Bruttopreis durch 1 plus Steuersatz. Bei 10 % durch 1,1: 110 brutto sind 100 netto. 10 % von 110 abzuziehen ergäbe 99, das wäre falsch."),
                 ("Welchen Steuersatz muss ich verwenden?", "Den, der in Ihrem Land für Ihre Ware oder Leistung gilt. Das Werkzeug schlägt keine Sätze vor: Sie geben ihn ein. Im Zweifel fragen Sie die Steuerbehörde oder einen Steuerberater."),
                 ("Werden die Beträge gerundet?", "Ja, auf den Cent. Es wird in Cent gerechnet, und die Steuer ist die Differenz der beiden gerundeten Preise, sodass Netto plus Steuer immer Brutto ergibt.")],
        ),
        jours=dict(
            chemin="/de/tage-zwischen-datumsangaben", nav="Tage zwischen Daten",
            titre="Tage zwischen zwei Daten: Dauer in Wochen, Monaten und Arbeitstagen",
            desc="Zählen Sie die Tage zwischen zwei Daten, in Wochen, ungefähren Monaten und Arbeitstagen (ohne Wochenenden, Feiertage nicht abgezogen). Kostenlos, ohne Versand.",
            h1="Tage zwischen zwei Daten",
            chapo="Wählen Sie ein Start- und ein Enddatum: Die Dauer erscheint in Tagen, Wochen, Monaten und Arbeitstagen.",
            carte="Dauer zwischen zwei Daten in Tagen, Wochen, Monaten und Arbeitstagen.",
            sections=[dict(h2="Wie die Tage gezählt werden", html="""<p>Standardmäßig zählt der Starttag mit und der Endtag nicht: Vom 1. bis zum 2. Januar beträgt die Dauer 1 Tag. Aktivieren Sie „Den Endtag mitzählen“, um 2 zu erhalten. Schaltjahre werden berücksichtigt: Vom 1. Januar bis zum 1. März 2024 sind es 60 Tage.</p>
<table>
<tr><th>Ergebnis</th><th>Definition</th></tr>
<tr><td>Wochen</td><td>Die Tage geteilt durch 7, mit den übrigen Tagen.</td></tr>
<tr><td>Monate (ungefähr)</td><td>Die Tage geteilt durch 30,4375, die durchschnittliche Länge eines Monats.</td></tr>
<tr><td>Jahre, Monate und Tage</td><td>Ganze Kalendermonate, dann die restlichen Tage (der 31. Januar plus ein Monat ergibt Ende Februar).</td></tr>
<tr><td>Arbeitstage</td><td>Die Tage von Montag bis Freitag.</td></tr>
</table>"""),
                      dict(h2="Arbeitstage und Feiertage", html="""<p>Arbeitstage werden von Montag bis Freitag gezählt. Feiertage werden nicht abgezogen: Sie unterscheiden sich von Land zu Land und von Region zu Region, manchmal auch von Jahr zu Jahr. Ziehen Sie sie bei Bedarf selbst vom Ergebnis ab.</p>""")],
            note="Die Berechnung folgt dem gregorianischen Kalender. Sie verwendet weder Zeitzone noch Sommerzeit: Es zählen nur die Daten.",
            faq=[("Wie berechne ich die Tage zwischen zwei Daten?", "Wählen Sie Start- und Enddatum, und die Zahl der Tage erscheint sofort. Schaltjahre werden berücksichtigt."),
                 ("Zählen Start- und Endtag mit?", "Standardmäßig zählt der Starttag mit, der Endtag nicht. Aktivieren Sie „Den Endtag mitzählen“, um beide zu zählen."),
                 ("Werden Feiertage von den Arbeitstagen abgezogen?", "Nein. Nur Wochenenden werden ausgeschlossen, weil Feiertage je nach Land und Region verschieden sind. Ziehen Sie sie selbst vom Ergebnis ab."),
                 ("Was passiert, wenn das Enddatum vor dem Startdatum liegt?", "Der Rechner bringt die Daten in die richtige Reihenfolge und weist darauf hin: Die Dauer ist in beiden Richtungen gleich.")],
        ),
        age=dict(
            chemin="/de/altersrechner", nav="Altersrechner",
            titre="Altersrechner: Jahre, Monate, Tage und nächster Geburtstag",
            desc="Geben Sie ein Geburtsdatum ein: das genaue Alter in Jahren, Monaten und Tagen, die gelebten Tage und der nächste Geburtstag. Kostenlos, das Datum bleibt im Browser.",
            h1="Altersrechner",
            chapo="Geben Sie das Geburtsdatum ein. Das Alter erscheint in Jahren, Monaten und Tagen, mit dem nächsten Geburtstag.",
            carte="Genaues Alter in Jahren, Monaten und Tagen und nächster Geburtstag.",
            sections=[dict(h2="Wie das Alter berechnet wird", html="""<p>Zum Geburtsdatum werden ganze Jahre und Monate addiert, solange der Stichtag nicht überschritten wird; dann zählt man die restlichen Tage. Wer am 15. Mai 1990 geboren ist, ist am 14. Mai 2026 35 Jahre, 11 Monate und 29 Tage alt, und der Geburtstag ist am Tag darauf.</p>
<p>Der Stichtag ist heute, Sie können ihn aber ändern, um ein Alter an einem vergangenen oder künftigen Datum zu erfahren, zum Beispiel am 1. September.</p>"""),
                      dict(h2="Geboren am 29. Februar", html="""<p>In Jahren ohne Schalttag wird der Geburtstag einer am 29. Februar geborenen Person auf den 1. März gelegt. Das ist eine Entscheidung dieser Website: Brauch und rechtliche Regeln unterscheiden sich je nach Land und Situation.</p>""")],
            note="Das berechnete Alter ist ein praktischer Richtwert. Für ein amtliches Verfahren können andere Regeln zur Altersberechnung gelten: Maßgeblich sind die für Sie einschlägigen Vorschriften.",
            faq=[("Wie berechne ich mein genaues Alter?", "Geben Sie das Geburtsdatum ein: Das Alter erscheint in Jahren, Monaten und Tagen, dazu die Zahl der Tage seit der Geburt."),
                 ("Wie erfahre ich das Alter an einem bestimmten Datum?", "Ändern Sie den Stichtag. Standardmäßig ist es das heutige Datum; setzen Sie zum Beispiel den 1. September ein, um das Alter zum Schulbeginn zu sehen."),
                 ("Wann hat jemand Geburtstag, der am 29. Februar geboren ist?", "Diese Website legt ihn in Schaltjahren auf den 29. Februar und in den übrigen Jahren auf den 1. März. Andere Bräuche gibt es auch."),
                 ("Wird mein Geburtsdatum gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser, und das Datum wird weder gesendet noch aufbewahrt.")],
        ),
        heures=dict(
            chemin="/de/stunden-minuten-umrechnen", nav="Stunden und Minuten",
            titre="Stunden und Minuten in Dezimal umrechnen: 1 Std. 45 Min. = 1,75 Std.",
            desc="Rechnen Sie Stunden und Minuten in Dezimalstunden um und zurück, und addieren Sie Zeitdauern: 1 Std. 45 Min. = 1,75 Std. Kostenlos, praktisch für die Zeiterfassung.",
            h1="Stunden und Minuten umrechnen",
            chapo="Rechnen Sie von Stunden und Minuten in Dezimalstunden um, und zurück, oder addieren Sie eine Liste von Zeitdauern.",
            carte="Stunden und Minuten in Dezimal, und Addition von Zeitdauern.",
            sections=[dict(h2="Die Formeln", html="""<p>Dezimalstunden = Stunden + Minuten ÷ 60. In der Gegenrichtung ergibt der Dezimalteil mal 60 die Minuten.</p>
<table>
<tr><th>Stunden und Minuten</th><th>Dezimalstunden</th></tr>
<tr><td>6 Min.</td><td class="n">0,1 Std.</td></tr>
<tr><td>15 Min.</td><td class="n">0,25 Std.</td></tr>
<tr><td>30 Min.</td><td class="n">0,5 Std.</td></tr>
<tr><td>45 Min.</td><td class="n">0,75 Std.</td></tr>
<tr><td>1 Std. 45 Min.</td><td class="n">1,75 Std.</td></tr>
<tr><td>7 Std. 30 Min.</td><td class="n">7,5 Std.</td></tr>
</table>
<p>Vorsicht: 1,30 Std. sind nicht 1 Std. 30 Min., sondern 1 Std. 18 Min., denn 0,30 × 60 = 18 Minuten.</p>"""),
                      dict(h2="Zeitdauern addieren", html="""<p>Schreiben Sie eine Zeitdauer pro Zeile: <em class="ex">1h45</em>, <em class="ex">1:45</em>, <em class="ex">45min</em> oder <em class="ex">1:45:30</em>. Eine einzelne Zahl wird abgelehnt, weil unklar ist, ob es Stunden oder Minuten sind. Summen über 24 Stunden werden in Stunden angezeigt.</p>""")],
            note="Umrechnungen in Stunden und Minuten werden auf die nächste Minute gerundet. Für Lohnabrechnung oder Rechnungsstellung wenden Sie die für Sie geltenden Rundungsregeln an.",
            faq=[("Wie rechne ich 1 Std. 45 Min. in Dezimalstunden um?", "Teilen Sie die Minuten durch 60 und addieren Sie sie zu den Stunden: 45 ÷ 60 = 0,75, also 1 Std. 45 Min. = 1,75 Std."),
                 ("Wie rechne ich 1,25 Stunden in Stunden und Minuten um?", "Multiplizieren Sie den Dezimalteil mit 60: 0,25 × 60 = 15. 1,25 Std. = 1 Std. 15 Min."),
                 ("Wie addiere ich Stunden, zum Beispiel 7 Std. 30 Min. und 8 Std. 15 Min.?", "Wählen Sie „Zeitdauern addieren“ und schreiben Sie eine Zeitdauer pro Zeile: 7h30 und 8h15 ergeben 15 Std. 45 Min., also 15,75 Std."),
                 ("Darf die Summe über 24 Stunden liegen?", "Ja. Eine Summe von 25 Std. 10 Min. wird so angezeigt, in Stunden. Der Rechner macht aus Zeitdauern keine Tage.")],
        ),
    ),
)
