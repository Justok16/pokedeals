"""Deutsch (de) : textes des outils de mots, des compteurs de mots et de caractères, de l'accueil et des mentions légales.

La liste de mots est mots/listes/de.txt (fabriquée par make_liste_de.py : 135 000 mots). Tous les exemples d'anagrammes ont été
vérifiés avec le moteur mots.js sur cette liste. Forme imposée : mêmes clés que textes.L["fr"] et build_compte.L["fr"].
"""

AIDE_JOKER = ("Ein Fragezeichen (?) steht für einen unbekannten Buchstaben: A?C?E. Höchstens vier Joker. "
              "Groß- und Kleinschreibung wird ignoriert. Ä, Ö, Ü und ß zählen als eigene Buchstaben.")

MOTS = dict(
    lang="de", locale="de-DE", og="de_DE", os="Alle", sur="Kostenloses Tool · ohne Anmeldung", aria_nav="Werkzeuge",
    liste_nom="135.000 Wörter", nom_liste="die Wortliste",
    mot=["Wort", "Wörter"], anagramme=["Anagramm", "Anagramme"],
    ui=dict(
        chargement="Wortliste wird geladen …", consigne="Geben Sie Buchstaben ein, um Ergebnisse zu sehen.",
        troisLettres="Geben Sie mindestens zwei Buchstaben ein.", aucun="Kein Wort gefunden. Versuchen Sie es mit einem Joker (?) oder weniger Vorgaben.",
        aucunExact="Kein Wort verwendet genau diese {k} Buchstaben.", resume="{n} aus den Buchstaben: {lettres}",
        exact="Anagramme: Wörter mit {k} Buchstaben, alle verwendet ({n})", deLettres="Wörter mit {k} Buchstaben ({n})",
        voirTout="Alle {n} Wörter anzeigen", erreur="Die Wortliste konnte nicht geladen werden. Prüfen Sie Ihre Internetverbindung.",
        reessayer="Erneut versuchen", premiers="Gefundene Wörter", resumeMotif="Gefunden: {n}",
    ),
    champs=dict(
        lettres="Ihre Buchstaben", lettres_ph="Insel, a?c?e, Ordnung …",
        modele="Bekanntes Wort (_ für einen unbekannten Buchstaben)", modele_ph="A_E__",
        mal="Buchstaben im Wort, aber am falschen Platz (an der Stelle, wo sie erschienen sind)", mal_ph="_R___",
        contient="Buchstaben, die im Wort vorkommen", contient_ph="ET", exclut="Auszuschließende Buchstaben", exclut_ph="SLOM",
        debut="Beginnt mit", fin="Endet auf", exemple="Beispiel ausprobieren", effacer="Löschen",
    ),
    exemples=dict(anagramme="Insel", lettres="aeilmnrst", motif=dict(modele="A_E__", mal="_N___", contient="D", exclut="STL")),
    pages=dict(
        anagramme=dict(
            chemin="/de/anagramm", mode="anagramme",
            titre="Anagramm-Löser: Anagramme eines Wortes finden",
            desc="Wort oder Buchstaben eingeben: Die Anagramme erscheinen sofort, dann kürzere Wörter. Joker ?, 135.000 Wörter. Kostenlos, ohne Anmeldung.",
            h1="Anagramm", chapo="Geben Sie ein Wort oder Buchstaben ein. Die Anagramme erscheinen sofort, danach die kürzeren Wörter, die sich aus denselben Buchstaben bilden lassen.",
            contenu="""<section>
<h2>So funktioniert der Anagramm-Löser</h2>
<p>Geben Sie ein Wort oder eine Buchstabenfolge ein. Zuerst sucht das Tool die Wörter, die <strong>alle</strong> Ihre Buchstaben verwenden: Das sind die Anagramme. Danach zeigt es die kürzeren Wörter, die sich aus einem Teil der Buchstaben bilden lassen, vom längsten zum kürzesten.</p>
<h3>Der Joker</h3>
<p>Ein Fragezeichen steht für einen beliebigen Buchstaben. Mit <em class="ex">A?C?E</em> erhalten Sie die Wörter mit fünf Buchstaben, die A, C und E enthalten. Sie können bis zu vier Joker setzen.</p>
<h3>Umlaute, ß und Großschreibung</h3>
<p>Groß- und Kleinschreibung spielt keine Rolle: „Insel“ und „INSEL“ liefern dasselbe Ergebnis. Ä, Ö, Ü und ß zählen als eigene Buchstaben: „Süden“ und „Suden“ sind verschiedene Eingaben, und ein ß ist kein „ss“. Die Wörter werden so angezeigt, wie sie im Wörterbuch stehen.</p>
<h3>Ein paar Beispiele</h3>
<table>
<tr><th>Sie geben ein</th><th>Anagramme</th></tr>
<tr><td><em class="ex">Insel</em></td><td>senil, Linse</td></tr>
<tr><td><em class="ex">Süden</em></td><td>Sünde, düsen</td></tr>
<tr><td><em class="ex">Abend</em></td><td>Bande, baden</td></tr>
<tr><td><em class="ex">Bier</em></td><td>Brei, reib, rieb</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("Was ist ein Anagramm?", "Ein Anagramm ist ein Wort, das entsteht, wenn man die Buchstaben eines anderen Wortes umstellt. „Senil“ und „Linse“ sind Anagramme von „Insel“."),
                 ("Welche Wortliste verwendet das Tool?", "Rund 135.000 Wörter der deutschen Gegenwartssprache samt ihren Beugungsformen (Mehrzahl, Konjugation, Steigerung), vom häufigsten zum seltensten Wort geordnet. Es ist nicht die offizielle Liste eines bestimmten Spiels: Ein sehr seltenes Wort kann fehlen."),
                 ("Wie suche ich mit einem unbekannten Buchstaben?", "Geben Sie an seiner Stelle ein Fragezeichen ein, zum Beispiel A?C?E. Sie können bis zu vier Joker verwenden."),
                 ("Spielen Umlaute und ß eine Rolle?", "Ja. Ä, Ö, Ü und ß gelten als eigene Buchstaben. Andere Akzente, etwa bei „Café“, werden ignoriert, ebenso Groß- und Kleinschreibung und Leerzeichen."),
                 ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser. Ihre Buchstaben werden nirgendwohin gesendet.")]),
        lettres=dict(
            chemin="/de/woerter-aus-buchstaben", mode="lettres",
            titre="Wörter aus Buchstaben bilden: alle möglichen Wörter finden",
            desc="Buchstaben eingeben: Alle Wörter, die sich daraus bilden lassen, erscheinen, vom längsten zum kürzesten. Joker möglich, 135.000 Wörter. Kostenlos.",
            h1="Wörter aus Buchstaben", chapo="Geben Sie Ihre Buchstaben ein, zum Beispiel die aus Ihrem Spiel. Alle Wörter, die sich bilden lassen, erscheinen, vom längsten zum kürzesten.",
            contenu="""<section>
<h2>Die Wörter in einer Buchstabenmischung finden</h2>
<p>Geben Sie die Buchstaben ein, die Sie haben, in beliebiger Reihenfolge. Das Tool listet alle Wörter auf, die sich mit einem Teil oder mit allen davon schreiben lassen. Jeder Buchstabe wird dabei nur einmal verwendet.</p>
<p>Die längsten Wörter stehen oben. Innerhalb jeder Gruppe kommen die häufigen Wörter vor den seltenen.</p>
<h3>Mit einem Blanko-Buchstaben</h3>
<p>Wenn Sie einen Buchstaben nicht kennen oder einen Joker haben, geben Sie ein Fragezeichen (<em class="ex">?</em>) ein. Es steht für einen beliebigen Buchstaben, und Sie können bis zu vier davon verwenden.</p>
<p class="note">Für das genaue Anagramm eines Wortes nutzen Sie besser den <a href="/de/anagramm">Anagramm-Löser</a>.</p>
</section>
""",
            faq=[("Darf ich einen Buchstaben mehrfach verwenden?", "Nein. Jeder Buchstabe wird so oft verwendet, wie Sie ihn eingegeben haben: Wenn Sie nur ein „a“ eingegeben haben, enthalten die Wörter nur ein „a“."),
                 ("Wie suche ich mit einem Joker?", "Geben Sie ein Fragezeichen ein. Es steht für einen beliebigen Buchstaben. Sie können bis zu vier verwenden."),
                 ("Woher stammen die Wörter?", "Aus einer Liste von rund 135.000 deutschen Wörtern samt ihren Beugungsformen, vom häufigsten zum seltensten geordnet. Es ist nicht die offizielle Liste eines bestimmten Spiels."),
                 ("Gibt es Wörter mit einem Buchstaben?", "Die Ergebnisse beginnen bei zwei Buchstaben."),
                 ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser.")]),
        motif=dict(
            chemin="/de/5-buchstaben-woerter", mode="motif",
            titre="5-Buchstaben-Wörter und Wordle-Lösung: Wort mit bekannten Buchstaben finden",
            desc="Für Wordle, Kreuzworträtsel und Wortspiele: bekannte, falsch platzierte und auszuschließende Buchstaben eingeben und passende Wörter finden. Kostenlos.",
            h1="5-Buchstaben-Wörter", chapo="Für Wordle und Kreuzworträtsel: Geben Sie die Buchstaben ein, die Sie kennen, die am falschen Platz stehen und die ausgeschlossen sind.",
            contenu="""<section>
<h2>So füllen Sie die Felder aus</h2>
<table>
<tr><th>Feld</th><th>Was Sie eingeben</th></tr>
<tr><td class="n">Bekanntes Wort</td><td>Die Buchstaben am richtigen Platz, mit einem Unterstrich für jeden unbekannten: <em class="ex">A_E__</em>. Die Anzahl der Zeichen bestimmt die Länge des Wortes: fünf für ein Wort mit 5 Buchstaben.</td></tr>
<tr><td class="n">Falscher Platz</td><td>Ein Buchstabe an der Stelle, an der er gelb erschienen ist: <em class="ex">_R___</em> bedeutet „Es gibt ein R, aber nicht an zweiter Stelle“.</td></tr>
<tr><td class="n">Enthält</td><td>Buchstaben, die im Wort vorkommen, ohne dass Sie die Stelle kennen.</td></tr>
<tr><td class="n">Ausschließen</td><td>Die Buchstaben, die nicht im Wort vorkommen.</td></tr>
</table>
<p>Die Wörter sind vom häufigsten zum seltensten geordnet: Die ersten sind die wahrscheinlichsten.</p>
<p class="note">Diese Liste ist groß. Sie kann Wörter vorschlagen, die Wordle nicht akzeptiert, und manche auslassen, die das Spiel annimmt.</p>
</section>
""",
            faq=[("Wie finde ich bei Wordle ein Wort mit 5 Buchstaben?", "Geben Sie den ersten bekannten Buchstaben ein und Unterstriche für die übrigen, zum Beispiel P____. Ergänzen Sie dann im Lauf der Versuche die richtig platzierten, falsch platzierten und auszuschließenden Buchstaben."),
                 ("Kann ich ein Wort anderer Länge suchen?", "Ja. Die Länge ist die des Musters: sieben Zeichen für ein Wort mit sieben Buchstaben. Ohne Muster nutzen Sie „Beginnt mit“ und „Endet auf“."),
                 ("Was bedeutet „falscher Platz“?", "Das ist ein Buchstabe, der im Wort vorkommt, aber nicht dort, wo Sie ihn versucht haben. Tragen Sie ihn im Feld „Falscher Platz“ an dieser Stelle ein."),
                 ("Kennt das Tool alle Wörter von Wordle?", "Nein. Es nutzt eine Liste von rund 135.000 deutschen Wörtern samt Beugungsformen. Einige Wörter können fehlen, und das Spiel kann andere ablehnen. Auch bei Kreuzworträtseln und Wortspielen mit festen Wortlisten gilt: Die Liste dient als Hilfe, nicht als Schiedsrichter."),
                 ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser.")]),
    ),
    prog=dict(
        prefixe="/de/anagramme-von/", tool="/de/anagramm",
        titre="Anagramme von {MOT}: {n} Anagramme und Wörter aus diesen Buchstaben",
        desc="Anagramme des Wortes {mot}: {liste}. Dazu die kürzeren Wörter, die sich aus den Buchstaben {LETTRES} bilden lassen.",
        h1="Anagramme von {MOT}",
        intro="Das Wort „{mot}“ hat {k} Buchstaben. In unserer Liste hat es {n_autres} aus denselben Buchstaben: {liste}.",
        intro_un="Das Wort „{mot}“ hat {k} Buchstaben. In unserer Liste hat es ein Anagramm: {liste}.",
        tous="Alle Wörter aus denselben Buchstaben", courts="Kürzere Wörter aus den Buchstaben von {MOT}",
        courts_intro="Mit einem Teil der Buchstaben von „{mot}“ ({LETTRES}) lassen sich auch diese Wörter schreiben:",
        de_lettres="Wörter mit {k} Buchstaben ({n})", essayer="Mit anderen Buchstaben versuchen", autres="Weitere Anagramme",
        autres_intro="Wörter gleicher Länge, die Anagramme haben:", fil="Anagramm", tool_nom="Anagramm-Löser",
        marqueur="{n} Wörter mit {k} Buchstaben",
    ),
    pied="Kostenlose Werkzeuge für Wortspiele: Anagramme, Buchstaben und Wörter mit Lücken. Die Berechnung läuft auf Ihrem Gerät. Website von <a href=\"https://dig16.fr/\">DIG16</a>.",
    attrib='Wortliste: <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a> (CC BY-SA 4.0), gefiltert mit dem Hunspell-Wörterbuch de_DE (GPL). <a href="/mots/licence.txt">Einzelheiten</a>.',
    liens='<a href="/de">Wortwerkzeuge</a> · {compteurs}{mots}<a href="/de/impressum">Impressum und Datenschutz</a>',
)

COMPTEUR = dict(
    locale="de-DE", og="de_DE", os="Alle", sur="Kostenloses Tool · ohne Anmeldung", aria_nav="Werkzeuge",
    mots="/de/wortzaehler", car="/de/zeichenzaehler",
    zone="Ihr Text", attente="Schreiben oder fügen Sie Ihren Text hier ein …",
    mot=["Wort", "Wörter"], carac=["Zeichen", "Zeichen"], phrase=["Satz", "Sätze"], sans="ohne Leerzeichen",
    tuiles=[("mots", "Wörter"), ("car", "Zeichen"), ("sans", "Ohne Leerzeichen"), ("lettres", "Buchstaben"), ("phrases", "Sätze"),
            ("lignes", "Zeilen"), ("parag", "Absätze"), ("lecture", "Lesezeit"), ("parole", "Sprechzeit")],
    reperes="Längenrichtwerte", sms="SMS (eine einzelne Nachricht)", sms_special="SMS mit Sonderzeichen",
    limites=[("280", "Beitrag auf X"), ("60", "Seitentitel bei Google"), ("155", "Seitenbeschreibung bei Google"), ("150", "Instagram-Bio")],
    exemple_btn="Beispiel ausprobieren", copier="Text kopieren", effacer="Löschen", copie="Text kopiert.",
    selection="Text markiert: Bitte kopieren Sie ihn.", rien="Nichts zu kopieren.",
    exemple="Als Gregor Samsa eines Morgens aus unruhigen Träumen erwachte, fand er sich in seinem Bett zu einem ungeheueren Ungeziefer verwandelt. Er lag auf seinem panzerartig harten Rücken.",
    faq_titre="Häufige Fragen", autres="Weitere Werkzeuge",
    pied="Kostenlose Werkzeuge zum Zählen von Wörtern und Zeichen auf Deutsch. Die Berechnung läuft auf Ihrem Gerät. Website von <a href=\"https://dig16.fr/\">DIG16</a>.",
    liens='<a href="/de">Wortwerkzeuge</a> · {compteurs}<a href="/de/impressum">Impressum und Datenschutz</a>',
    cartes=[("/de/anagramm", "Anagramm", "Alle Anagramme eines Wortes finden."),
            ("/de/woerter-aus-buchstaben", "Wörter aus Buchstaben", "Alle Wörter, die sich aus Ihren Buchstaben bilden lassen."),
            ("/de/5-buchstaben-woerter", "5-Buchstaben-Wörter", "Für Wordle und Kreuzworträtsel: Wörter mit bekannten Buchstaben.")],
    carte_mots=("Wortzähler", "Wörter, Zeichen, Sätze und Lesezeit."),
    carte_car=("Zeichenzähler", "Zeichen mit und ohne Leerzeichen, Buchstaben und Längenrichtwerte."),
    pages=dict(
        mots=dict(
            titre="Wortzähler online, kostenlos: Wörter, Zeichen und Lesezeit",
            desc="Wörter eines Textes live zählen: Wörter, Zeichen, Sätze, Absätze und Lesezeit. Kostenlos, ohne Anmeldung, nichts wird gesendet.",
            h1="Wortzähler",
            chapo="Schreiben oder fügen Sie Ihren Text ein. Die Anzahl der Wörter erscheint sofort, dazu Zeichen, Sätze und Lesezeit.",
            contenu="""<section>
<h2>Wie die Wörter gezählt werden</h2>
<p>Ein Wort ist eine Folge von Zeichen ohne Leerzeichen, die mindestens einen Buchstaben oder eine Ziffer enthält. So zählen auch Textverarbeitungsprogramme.</p>
<table>
<tr><th>Beispiel</th><th>Zählung</th><th>Warum</th></tr>
<tr><td><em class="ex">Rock’n’Roll</em></td><td class="n">1 Wort</td><td>Der Apostroph trennt nicht.</td></tr>
<tr><td><em class="ex">E-Mail-Adresse</em></td><td class="n">1 Wort</td><td>Der Bindestrich trennt nicht.</td></tr>
<tr><td><em class="ex">Hallo!</em></td><td class="n">1 Wort</td><td>Ein Satzzeichen allein ist kein Wort.</td></tr>
<tr><td><em class="ex">12:30 Uhr</em></td><td class="n">2 Wörter</td><td>Jede durch ein Leerzeichen getrennte Gruppe zählt.</td></tr>
</table>
<p>Deutsche Zusammensetzungen wie „Donaudampfschifffahrt“ sind ein einziges Wort, auch wenn sie lang sind.</p>
<h2>Lesezeit und Sprechzeit</h2>
<p>Die Lesezeit wird mit 230 Wörtern pro Minute berechnet, dem Tempo beim normalen stillen Lesen. Die Sprechzeit wird mit 150 Wörtern pro Minute berechnet, dem Tempo einer ruhig gehaltenen Rede.</p>
<p class="note">Eine Rede von 5 Minuten hat also etwa 750 Wörter. Diese Zeiten sind Richtwerte: Jeder liest in seinem eigenen Tempo.</p>
</section>
""",
            faq=[("Wie viele Wörter passen auf eine Seite?", "Auf eine DIN-A4-Seite in Times New Roman 12 Punkt mit einfachem Zeilenabstand passen etwa 500 Wörter. Bei doppeltem Zeilenabstand sind es etwa 250."),
                 ("Zählt „Rock’n’Roll“ als ein Wort oder als mehrere?", "Als ein Wort. Der Zähler folgt der Regel der Textverarbeitung: Das Leerzeichen trennt die Wörter, nicht der Apostroph und nicht der Bindestrich."),
                 ("Zählen Zahlen als Wörter?", "Ja. „2026“ zählt als ein Wort und „12:30 Uhr“ als zwei."),
                 ("Wie wird die Lesezeit berechnet?", "Grundlage sind 230 Wörter pro Minute beim stillen Lesen und 150 Wörter pro Minute beim lauten Lesen."),
                 ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser. Ihr Text wird nirgendwohin gesendet.")]),
        car=dict(
            titre="Zeichenzähler online: Zeichen mit und ohne Leerzeichen zählen",
            desc="Zeichen eines Textes live zählen, mit und ohne Leerzeichen, dazu Buchstaben und Wörter. Richtwerte für SMS, Beiträge und Beschreibungen. Kostenlos.",
            h1="Zeichenzähler",
            chapo="Schreiben oder fügen Sie Ihren Text ein. Die Anzahl der Zeichen erscheint sofort, mit und ohne Leerzeichen, dazu die Anzahl der Buchstaben.",
            contenu="""<section>
<h2>Zeichen, Anschläge, Buchstaben: der Unterschied</h2>
<table>
<tr><th>Zählung</th><th>Was gezählt wird</th></tr>
<tr><td class="n">Zeichen</td><td>Alles, was geschrieben steht: Buchstaben, Ziffern, Satzzeichen und Leerzeichen. Im Verlagswesen spricht man auch von „Zeichen inklusive Leerzeichen“.</td></tr>
<tr><td class="n">Ohne Leerzeichen</td><td>Dasselbe, aber ohne die Leerzeichen.</td></tr>
<tr><td class="n">Buchstaben</td><td>Nur Buchstaben, mit oder ohne Umlaut oder ß. Keine Ziffern und keine Satzzeichen.</td></tr>
</table>
<p>Ein Umlaut zählt als ein Zeichen, ein ß ebenso, und ein Emoji auch. Zeilenumbrüche werden nicht gezählt.</p>
<h2>Die Längenrichtwerte</h2>
<p>Unter dem Zähler vergleichen Balken Ihren Text mit gängigen Längen: einer SMS, einem Beitrag auf X, dem Titel und der Beschreibung einer Seite, wie Google sie anzeigt, und einer Instagram-Bio.</p>
<p class="note">Eine SMS fasst 160 Zeichen. Enthält sie ein Zeichen außerhalb des SMS-Standardalphabets, etwa ein Emoji, einen typografischen Apostroph (’), ein „ê“ oder die deutschen Anführungszeichen („…“), sinkt das Limit auf 70. Umlaute, ß und é sind dagegen im Standardalphabet enthalten. Der Zähler zeigt es an.</p>
</section>
""",
            faq=[("Zählen Leerzeichen als Zeichen?", "Ja bei der Zählung „Zeichen“, nein bei „Ohne Leerzeichen“. Beide Zahlen werden angezeigt."),
                 ("Was ist der Unterschied zwischen Zeichen und Anschlägen?", "Im alltäglichen Gebrauch keinen. In Verlagen und Redaktionen misst man die Länge eines Textes in „Zeichen inklusive Leerzeichen“, früher auch „Anschläge“ genannt."),
                 ("Wie viele Zeichen hat eine SMS?", "160 Zeichen. Enthält die Nachricht ein Zeichen außerhalb des Standardalphabets, etwa ein Emoji, einen typografischen Apostroph (’) oder die Anführungszeichen „ und “, sind es nur noch 70 Zeichen. Umlaute und ß zählen zum Standardalphabet."),
                 ("Wie zähle ich nur die Buchstaben?", "Sehen Sie auf das Feld „Buchstaben“: Es zählt keine Ziffern, keine Satzzeichen und keine Leerzeichen."),
                 ("Wird mein Text gespeichert?", "Nein. Die Berechnung läuft in Ihrem Browser. Ihr Text wird nirgendwohin gesendet.")]),
    ),
)

ACCUEIL = dict(
    chemin="/de",
    titre="Silbentrennung, Reime, Anagramm: kostenlose Wortwerkzeuge",
    desc="Kostenlose Werkzeuge für deutsche Wörter: Silbentrennung und Silben zählen, Reimwörterbuch, Anagramm-Löser, Wordle-Hilfe, Wort- und Zeichenzähler.",
    h1="Wortwerkzeuge",
    chapo="Kostenlose Werkzeuge für deutsche Wörter und Texte: Silben trennen und zählen, Reime finden, Anagramme lösen, Wörter und Zeichen zählen.",
    contenu="""<section>
<p>Syllabeo bietet einfache Werkzeuge rund um deutsche Wörter. Alle sind kostenlos und ohne Anmeldung nutzbar. Die Berechnung läuft in Ihrem Browser: Was Sie eingeben, wird nirgendwohin gesendet.</p>
<div class="cartes">
<a href="/de/silbentrennung"><strong>Silbentrennung</strong><span>Wörter nach der amtlichen Rechtschreibung trennen und Silben zählen.</span></a>
<a href="/de/reime"><strong>Reimwörterbuch</strong><span>Reime für Gedichte und Lieder, nach Silbenzahl geordnet.</span></a>
<a href="/de/anagramm"><strong>Anagramm</strong><span>Alle Anagramme eines Wortes und die Wörter aus Ihren Buchstaben.</span></a>
<a href="/de/woerter-aus-buchstaben"><strong>Wörter aus Buchstaben</strong><span>Alle Wörter, die sich aus Ihren Buchstaben bilden lassen.</span></a>
<a href="/de/5-buchstaben-woerter"><strong>5-Buchstaben-Wörter</strong><span>Für Wordle und Kreuzworträtsel: Wörter mit bekannten Buchstaben.</span></a>
<a href="/de/wortzaehler"><strong>Wortzähler</strong><span>Wörter, Sätze, Absätze und Lesezeit.</span></a>
<a href="/de/zeichenzaehler"><strong>Zeichenzähler</strong><span>Zeichen mit und ohne Leerzeichen, Buchstaben und Längenrichtwerte.</span></a>
</div>
</section>
""",
)

# Impressum : éditeur, hébergeur, données, limites, sources, propriété intellectuelle.
LEGAL = dict(
    chemin="/de/impressum",
    titre="Impressum und Datenschutz",
    desc="Impressum und Datenschutzhinweise von Syllabeo: Anbieter, Hosting, Umgang mit Ihren Daten, Grenzen der Werkzeuge, Quellen und Lizenzen.",
    h1="Impressum und Datenschutz",
    chapo="Stand: 2. Dezember 2026. Anbieter dieser Website, Hosting, Umgang mit Ihren Daten, Quellen der Wortlisten und Wörterbücher.",
    contenu="""<section>
<h2>1. Anbieter</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, Einzelunternehmer (Frankreich)<br>13 rue Boitant, 16700 Ruffec, Frankreich<br>SIREN: 131 256 091, RCS Angoulême<br>Umsatzsteuer: Kleinunternehmerregelung nach französischem Recht (Art. 293 B CGI), keine USt-IdNr.<br>Telefon: +33 6 87 91 02 14<br>E-Mail: <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Verantwortlich für den Inhalt: Maximilien BOIREAU</p>
<h2>2. Hosting</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, USA<br><a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Ihre Daten</h2>
<p>Der Text, den Sie in die Werkzeuge eingeben, wird ausschließlich in Ihrem Browser verarbeitet. Er wird weder gesendet noch gespeichert, und niemand liest ihn.</p>
<p>Diese Website hat keine Benutzerkonten, keine Formulare, keine Werbung. Eine cookiefreie Reichweitenmessung (Cloudflare Web Analytics) zählt Besuche und Ladezeiten der Seiten; laut Cloudflare verfolgt sie Personen nicht über Websites hinweg und identifiziert sie nicht per Fingerprinting. Die Website setzt keine Cookies und greift nicht auf Informationen in Ihrem Endgerät zu.</p>
<p><strong>Server-Protokolle.</strong> Beim Aufruf der Seiten verarbeitet der Hosting-Anbieter Cloudflare technische Verbindungsdaten (IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browserangaben), um die Website auszuliefern und vor Missbrauch zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einem sicheren und stabilen Betrieb der Website). Verantwortlicher ist DIG16 (Angaben oben); Cloudflare handelt als Auftragsverarbeiter. DIG16 wertet diese Daten nicht aus, um Besucher zu identifizieren, und nutzt sie nicht zu Werbezwecken. Wie lange Cloudflare seine technischen Protokolle aufbewahrt, bestimmt Cloudflare nach seiner eigenen <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Datenschutzerklärung</a>.</p>
<p><strong>Übermittlung in die USA.</strong> Cloudflare, Inc. hat seinen Sitz in den USA. Nach den Angaben von Cloudflare stützt sich die Übermittlung auf die Zertifizierung unter dem EU-U.S. Data Privacy Framework und, falls diese entfällt, auf die EU-Standardvertragsklauseln.</p>
<p><strong>Ihre Rechte.</strong> Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Schreiben Sie dazu an <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. DIG16 speichert selbst keine Verbindungsdaten der Besucher; Auskünfte zu den Protokollen kann nur Cloudflare erteilen.</p>
<p><strong>Beschwerderecht.</strong> Sie können sich bei einer Datenschutz-Aufsichtsbehörde beschweren, insbesondere bei der französischen CNIL (<a href="https://www.cnil.fr/" rel="noopener">cnil.fr</a>), da DIG16 in Frankreich niedergelassen ist, oder bei der Aufsichtsbehörde Ihres Wohnorts.</p>
<h2>4. Grenzen der Werkzeuge</h2>
<p>Die Wortlisten sind keine offiziellen Listen eines bestimmten Spiels. Die Liste enthält rund 135.000 deutsche Wörter samt Beugungsformen; ein Wort, das ein Spiel akzeptiert, kann fehlen, und ein Wort der Liste kann von einem Spiel abgelehnt werden. Trotz Prüfung können einzelne Einträge fehlerhaft sein. Die Zählwerte der Zähler (Wörter, Zeichen, Lesezeit) sind Richtwerte.</p>
<p>Silbentrennung und Silbenzahl werden automatisch berechnet: aus einem Wörterbuch, aus Trennmustern und aus Silbenregeln. Bei seltenen Zusammensetzungen, Eigennamen und Fremdwörtern können sie falsch sein. Das Reimwörterbuch folgt der Standardaussprache nach dem Wiktionary; regionale Aussprachen werden nicht berücksichtigt. Alle Angaben sind ohne Gewähr.</p>
<h2>5. Quellen der Daten</h2>
<p>Die deutsche Wortliste beruht auf den Worthäufigkeiten von <a href="https://github.com/hermitdave/FrequencyWords" rel="nofollow">FrequencyWords</a> von Hermit Dave (OpenSubtitles 2018, Lizenz CC BY-SA 4.0). Welche Formen aufgenommen werden, entscheidet das Hunspell-Wörterbuch de_DE_frami (igerman98 von Björn Jacke, Erweiterung von Franz Michael Baumann, Lizenz GPL Version 2 oder 3), das hier nur zum Filtern dient. Die Wortliste wird unter CC BY-SA 4.0 weitergegeben: <a href="/mots/licence.txt">Lizenz und Liste der Änderungen lesen</a>.</p>
<p><strong>Silbentrennung und Reimwörterbuch.</strong> Worttrennung, Lautschrift (IPA) und Wortarten stammen aus dem deutschen <a href="https://de.wiktionary.org/" rel="nofollow">Wiktionary</a> (Autoren: die Mitwirkenden des Wiktionary; Lizenz CC BY-SA 4.0), über den maschinenlesbaren Auszug von <a href="https://kaikki.org/dewiktionary/Deutsch/" rel="nofollow">kaikki.org</a> (Stand 1. November 2026, erzeugt mit wiktextract von Tatu Ylonen). Die Häufigkeiten stammen ebenfalls aus FrequencyWords (CC BY-SA 4.0). Die Trennmuster hyph-de-1996 (Version 2024-02-28) sind ein Werk der Deutschsprachigen Trennmustermannschaft (Copyright 2013–2024 Stephan Hennig, Werner Lemberg, Günter Milde, Sander van Geloven, Georg Pfeiffer, Gisbert W. Selke, Tobias Wendorf, Keno Wehr) aus dem Projekt <a href="https://github.com/hyphenation/tex-hyphen" rel="nofollow">hyph-utf8</a>, Lizenz MIT. Die daraus abgeleiteten Daten-Dateien werden unter CC BY-SA 4.0 weitergegeben, die Trennmuster unter der MIT-Lizenz: <a href="/de/LIZENZ-DATEN.txt">Quellen, Lizenztexte und Änderungen lesen</a>. Die Erklärungen zur Worttrennung folgen dem Amtlichen Regelwerk des Rats für deutsche Rechtschreibung (Fassung 2024, §§ 84–90).</p>
<h2>6. Geistiges Eigentum</h2>
<p>Gestaltung, Texte und Programmcode dieser Website sind urheberrechtlich geschützt. Die Wortlisten stehen unter den oben genannten Lizenzen. Alle übrigen Rechte bleiben DIG16 vorbehalten.</p>
</section>""",
)

LICENCE = """DEUTSCH (/mots/de.js)
  Quellen: FrequencyWords von Hermit Dave (OpenSubtitles 2018), Datei content/2018/de/de_full.txt, CC BY-SA 4.0,
  https://github.com/hermitdave/FrequencyWords, Stand (Commit) 525f9b560de45753a5ea01069454e72e9aa541c6 ;
  Rechtschreibfilter: Hunspell-Wörterbuch de_DE_frami (igerman98, Version 20161207, mit der Erweiterung frami 20170109;
  Björn Jacke, Franz Michael Baumann), GPL Version 2 oder 3, aus https://github.com/LibreOffice/dictionaries (Ordner de/),
  Stand (Commit) 79195b017e6d70151337856c59e7d13d311d6630. Das Wörterbuch wurde nur benutzt, um zu entscheiden, welche Formen
  behalten werden (Wortstämme mit Beugungs- und Endungsregeln ausgeklappt, Komposita nicht regelbasiert gebildet).
  Änderungen: Wörter mit 2 bis 15 Buchstaben (a-z, ä, ö, ü, ß), ohne Bindestrich, Apostroph und Ziffern; wahrscheinliche Eigennamen,
  Fremd- und Kurzwörter aussortiert; grobe und beleidigende Wörter nach einer geschlossenen Liste entfernt; ein Eintrag je Schreibweise
  in Kleinbuchstaben; Reihenfolge vom häufigsten zum seltensten Wort nach FrequencyWords; auf die häufigsten 135.000 Wörter gekürzt.
  Die Schreibweise ist die des Wörterbuchs (Substantive mit Großbuchstaben). Diese Datei wird unter CC BY-SA 4.0 weitergegeben.

"""

LANGUE = dict(
    code="de", nom="Deutsch", etiquette="Sprache", faq_titre="Häufige Fragen", autres_titre="Weitere Werkzeuge",
    home_nom="Syllabeo: Wortwerkzeuge",
    borne="Die Wörter sind vom häufigsten zum seltensten geordnet.",
    liens_titre="Anagramme häufiger Wörter",
    liens_intro="Eine Seite pro Wort: alle seine Anagramme und die kürzeren Wörter aus denselben Buchstaben.",
    aide_joker=AIDE_JOKER,
    mots=MOTS, compteur=COMPTEUR,
    nav=[("/de/silbentrennung", "Silbentrennung"), ("/de/reime", "Reime"), ("/de/anagramm", "Anagramm"), ("/de/5-buchstaben-woerter", "5-Buchstaben"), ("/de/wortzaehler", "Wortzähler"), ("/de/zeichenzaehler", "Zeichenzähler")],
    pied_compteurs='<a href="/de/silbentrennung">Silbentrennung</a> · <a href="/de/reime">Reime</a> · <a href="/de/wortzaehler">Wortzähler</a> · <a href="/de/zeichenzaehler">Zeichenzähler</a> · <a href="/de/anagramm">Anagramm</a> · <a href="/de/woerter-aus-buchstaben">Wörter aus Buchstaben</a> · <a href="/de/5-buchstaben-woerter">5-Buchstaben-Wörter</a> · ',
    carte_compteur=("/de/wortzaehler", "Wortzähler", "Wörter, Zeichen, Sätze und Lesezeit."),
    carte_anagramme=("/de/anagramm", "Anagramm", "Alle Anagramme eines Wortes und die Wörter aus Ihren Buchstaben."),
    accueil=ACCUEIL, legal=LEGAL, licence=LICENCE,
)
