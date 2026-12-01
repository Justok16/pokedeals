#!/usr/bin/env python3
"""Compteur de mots et compteur de caractères, en quatre langues.

Appelé par build.py : construire(BASE, css, favicon) écrit huit pages dans site/ et renvoie leurs adresses.
Le même outil sert aux deux pages de chaque langue ; seul le grand chiffre mis en avant change.
"""
import os, sys, json
from html import escape

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
import langues

CSS = """
.tuiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:8px;margin:14px 0 0}
.tuiles div{background:var(--puce);border-radius:12px;padding:10px 12px}
.tuiles dt{font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--doux)}
.tuiles dd{margin:2px 0 0;font:700 24px/1.2 Georgia,"Times New Roman",serif;font-variant-numeric:tabular-nums;color:var(--accent2)}
.limites{margin-top:18px}
.limites h2{font:700 13px system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--doux);margin:0 0 4px}
.lim{display:grid;grid-template-columns:1fr auto;gap:4px 10px;padding:9px 0;border-top:1px solid var(--trait);font-size:15px}
.lim .val{font-variant-numeric:tabular-nums;color:var(--doux)}
.lim .jauge{grid-column:1/-1;height:6px;border-radius:99px;background:var(--puce);overflow:hidden}
.lim .jauge i{display:block;height:100%;width:0;background:var(--ok);transition:width .15s}
.lim.ko .jauge i{background:var(--accent)}
.lim.ko .val{color:var(--accent);font-weight:700}
.info{margin:10px 0 0;font-size:15px;color:var(--ok);font-weight:600}
.info[hidden]{display:none}
"""

# ---------------------------------------------------------------------------
# Textes par langue
L = {
 "fr": dict(
  locale="fr-FR", og="fr_FR", os="Tous", sur="Outil gratuit · sans inscription", aria_nav="Outils",
  mots="/compteur-de-mots", car="/compteur-de-caracteres",
  zone="Votre texte", attente="Écrivez ou collez votre texte ici…",
  mot=["mot", "mots"], carac=["caractère", "caractères"], phrase=["phrase", "phrases"], sans="sans espaces",
  tuiles=[("mots", "Mots"), ("car", "Caractères"), ("sans", "Sans espaces"), ("lettres", "Lettres"), ("phrases", "Phrases"),
          ("lignes", "Lignes"), ("parag", "Paragraphes"), ("lecture", "Lecture"), ("parole", "À voix haute")],
  reperes="Repères de longueur", sms="SMS (un seul message)", sms_special="SMS avec caractères spéciaux",
  limites=[("280", "Publication sur X"), ("60", "Titre d'une page pour Google"), ("155", "Description d'une page pour Google"), ("150", "Bio Instagram")],
  exemple_btn="Essayer un exemple", copier="Copier le texte", effacer="Effacer",
  copie="Texte copié.", selection="Texte sélectionné : copiez-le.", rien="Rien à copier.",
  exemple="Longtemps, je me suis couché de bonne heure. Parfois, à peine ma bougie éteinte, mes yeux se fermaient si vite que je n'avais pas le temps de me dire : « Je m'endors. »",
  faq_titre="Questions fréquentes", autres="Les autres outils",
  pied="Outils gratuits pour compter les syllabes, les mots et les caractères en français. Le calcul se fait sur votre appareil. Site créé par <a href=\"https://dig16.fr/\">DIG16</a>, sites internet pour artisans et commerçants.",
  liens='<a href="/">Compteur de syllabes</a> · <a href="/haiku">Haïku</a> · <a href="/alexandrin">Alexandrin</a> · <a href="/compteur-de-pieds">Compteur de pieds</a> · <a href="/dictionnaire-de-rimes">Dictionnaire de rimes</a> · {compteurs}<a href="/mentions-legales">Mentions légales et confidentialité</a>',
  cartes=[("/", "Compteur de syllabes", "Mot, vers ou texte entier, ligne par ligne."),
          ("/dictionnaire-de-rimes", "Dictionnaire de rimes", "Les mots qui riment, classés par qualité de rime."),
          ("/haiku", "Vérificateur de haïku", "Contrôle les trois lignes : 5, 7 et 5 syllabes.")],
  carte_mots=("Compteur de mots", "Mots, phrases, paragraphes et temps de lecture."),
  carte_car=("Compteur de caractères", "Caractères avec et sans espaces, lettres, repères de longueur."),
  pages=dict(
   mots=dict(
    titre="Compteur de mots en ligne, gratuit : mots, caractères, temps de lecture",
    desc="Comptez les mots d'un texte en direct : mots, caractères, phrases, paragraphes et temps de lecture. Gratuit, sans inscription, rien n'est envoyé.",
    h1="Compteur de mots", chapo="Écrivez ou collez votre texte. Le nombre de mots s'affiche tout de suite, avec les caractères, les phrases et le temps de lecture.",
    contenu="""<section>
<h2>Comment les mots sont comptés</h2>
<p>Un mot est une suite de caractères sans espace qui contient au moins une lettre ou un chiffre. C'est la règle des traitements de texte.</p>
<table>
<tr><th>Exemple</th><th>Compte</th><th>Pourquoi</th></tr>
<tr><td><em class="ex">l'arbre</em></td><td class="n">1 mot</td><td>L'apostrophe ne sépare pas.</td></tr>
<tr><td><em class="ex">peut-être</em></td><td class="n">1 mot</td><td>Le trait d'union ne sépare pas.</td></tr>
<tr><td><em class="ex">Bonjour !</em></td><td class="n">1 mot</td><td>Un signe de ponctuation seul n'est pas un mot.</td></tr>
<tr><td><em class="ex">12 h 30</em></td><td class="n">3 mots</td><td>Chaque groupe séparé par une espace compte.</td></tr>
</table>
<h2>Temps de lecture et temps de parole</h2>
<p>Le temps de lecture est calculé à 230 mots par minute, la vitesse d'une lecture silencieuse ordinaire. Le temps à voix haute est calculé à 150 mots par minute, le rythme d'un discours posé.</p>
<p class="note">Un discours de 5 minutes fait donc environ 750 mots. Ces durées sont des repères : chacun lit à son rythme.</p>
</section>
""",
    faq=[("Combien de mots tiennent sur une page ?", "Une page A4 en Times 12 avec un interligne simple contient environ 500 mots. Avec un interligne double, environ 250."),
         ("« L'arbre » compte pour un mot ou pour deux ?", "Pour un mot. Le compteur suit la règle des traitements de texte : c'est l'espace qui sépare les mots, pas l'apostrophe ni le trait d'union."),
         ("Les chiffres comptent-ils comme des mots ?", "Oui. « 2026 » compte pour un mot, et « 12 h 30 » pour trois."),
         ("Comment est calculé le temps de lecture ?", "Sur la base de 230 mots par minute pour une lecture silencieuse, et de 150 mots par minute pour une lecture à voix haute."),
         ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur. Votre texte n'est envoyé nulle part.")]),
   car=dict(
    titre="Compteur de caractères en ligne : lettres, signes, espaces compris ou non",
    desc="Comptez les caractères d'un texte en direct, avec et sans espaces, les lettres et les mots. Repères pour un SMS, une publication ou une description. Gratuit.",
    h1="Compteur de caractères", chapo="Écrivez ou collez votre texte. Le nombre de caractères s'affiche tout de suite, avec et sans espaces, ainsi que le nombre de lettres.",
    contenu="""<section>
<h2>Caractères, signes, lettres : la différence</h2>
<table>
<tr><th>Compte</th><th>Ce qui est compté</th></tr>
<tr><td class="n">Caractères</td><td>Tout ce qui est écrit : lettres, chiffres, ponctuation et espaces. On dit aussi « signes espaces compris ».</td></tr>
<tr><td class="n">Sans espaces</td><td>La même chose, sans les espaces.</td></tr>
<tr><td class="n">Lettres</td><td>Les lettres seulement, accentuées ou non. Ni chiffres, ni ponctuation.</td></tr>
</table>
<p>Une lettre accentuée compte pour un caractère, un émoji aussi. Les retours à la ligne ne sont pas comptés.</p>
<h2>Les repères de longueur</h2>
<p>Sous le compteur, des jauges comparent votre texte à des longueurs courantes : un SMS, une publication sur X, le titre et la description d'une page tels que Google les affiche, une bio Instagram.</p>
<p class="note">Un SMS contient 160 caractères. S'il comporte un caractère hors de l'alphabet de base des SMS, par exemple « ê », « ç » ou un émoji, la limite tombe à 70. Le compteur le signale.</p>
</section>
""",
    faq=[("Les espaces comptent-ils comme des caractères ?", "Oui dans le compte « caractères », non dans le compte « sans espaces ». Les deux chiffres sont affichés."),
         ("Quelle différence entre un caractère et un signe ?", "Aucune dans l'usage courant. Dans l'édition et la presse, on parle de « signes espaces compris » pour mesurer un texte."),
         ("Combien de caractères dans un SMS ?", "160 caractères. Si le message contient un caractère hors de l'alphabet de base, comme « ê », « ç » ou un émoji, la limite passe à 70 caractères."),
         ("Comment compter seulement les lettres ?", "Regardez la case « Lettres » : elle ne compte ni les chiffres, ni la ponctuation, ni les espaces."),
         ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur. Votre texte n'est envoyé nulle part.")]))),

 "es": dict(
  locale="es-ES", og="es_ES", os="Todos", sur="Herramienta gratuita · sin registro", aria_nav="Herramientas",
  mots="/es/contador-de-palabras", car="/es/contador-de-caracteres",
  zone="Tu texto", attente="Escribe o pega tu texto aquí…",
  mot=["palabra", "palabras"], carac=["carácter", "caracteres"], phrase=["frase", "frases"], sans="sin espacios",
  tuiles=[("mots", "Palabras"), ("car", "Caracteres"), ("sans", "Sin espacios"), ("lettres", "Letras"), ("phrases", "Frases"),
          ("lignes", "Líneas"), ("parag", "Párrafos"), ("lecture", "Lectura"), ("parole", "En voz alta")],
  reperes="Referencias de longitud", sms="SMS (un solo mensaje)", sms_special="SMS con caracteres especiales",
  limites=[("280", "Publicación en X"), ("60", "Título de una página para Google"), ("155", "Descripción de una página para Google"), ("150", "Biografía de Instagram")],
  exemple_btn="Probar un ejemplo", copier="Copiar el texto", effacer="Borrar",
  copie="Texto copiado.", selection="Texto seleccionado: cópialo.", rien="No hay nada que copiar.",
  exemple="En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivía un hidalgo de los de lanza en astillero, adarga antigua, rocín flaco y galgo corredor.",
  faq_titre="Preguntas frecuentes", autres="Otras herramientas",
  pied="Herramientas gratuitas para contar sílabas, palabras y caracteres en español. El cálculo se hace en tu dispositivo. Sitio creado por <a href=\"https://dig16.fr/\">DIG16</a>.",
  liens='<a href="/es">Separar en sílabas</a> · <a href="/es/contador-de-silabas">Contador de sílabas</a> · <a href="/es/silabas-metricas">Sílabas métricas</a> · <a href="/es/diccionario-de-rimas">Diccionario de rimas</a> · {compteurs}<a href="/es/aviso-legal">Aviso legal y privacidad</a>',
  cartes=[("/es", "Separar en sílabas", "Divide cualquier palabra y muestra su sílaba tónica."),
          ("/es/diccionario-de-rimas", "Diccionario de rimas", "Palabras que riman, en consonante y en asonante."),
          ("/es/contador-de-silabas", "Contador de sílabas", "Cuenta las sílabas de un texto, línea por línea.")],
  carte_mots=("Contador de palabras", "Palabras, frases, párrafos y tiempo de lectura."),
  carte_car=("Contador de caracteres", "Caracteres con y sin espacios, letras y referencias de longitud."),
  pages=dict(
   mots=dict(
    titre="Contador de palabras online y gratis: palabras, caracteres y tiempo de lectura",
    desc="Cuenta las palabras de un texto al instante: palabras, caracteres, frases, párrafos y tiempo de lectura. Gratis, sin registro y sin enviar tu texto.",
    h1="Contador de palabras", chapo="Escribe o pega tu texto. El número de palabras aparece al instante, junto con los caracteres, las frases y el tiempo de lectura.",
    contenu="""<section>
<h2>Cómo se cuentan las palabras</h2>
<p>Una palabra es un grupo de caracteres sin espacios que contiene al menos una letra o una cifra. Es la regla de los procesadores de texto.</p>
<table>
<tr><th>Ejemplo</th><th>Cuenta</th><th>Por qué</th></tr>
<tr><td><em class="ex">físico-químico</em></td><td class="n">1 palabra</td><td>El guion no separa.</td></tr>
<tr><td><em class="ex">¡Hola!</em></td><td class="n">1 palabra</td><td>Los signos pegados a la palabra no cuentan aparte.</td></tr>
<tr><td><em class="ex">2026</em></td><td class="n">1 palabra</td><td>Un número cuenta como una palabra.</td></tr>
<tr><td><em class="ex">a las 12 h</em></td><td class="n">4 palabras</td><td>Cada grupo separado por un espacio cuenta.</td></tr>
</table>
<h2>Tiempo de lectura y tiempo en voz alta</h2>
<p>El tiempo de lectura se calcula a 230 palabras por minuto, el ritmo de una lectura silenciosa normal. El tiempo en voz alta se calcula a 150 palabras por minuto, el ritmo de un discurso pausado.</p>
<p class="note">Un discurso de 5 minutos tiene, por tanto, unas 750 palabras. Son referencias: cada persona lee a su ritmo.</p>
</section>
""",
    faq=[("¿Cuántas palabras caben en una página?", "Una página A4 en Times 12 con interlineado sencillo contiene unas 500 palabras. Con interlineado doble, unas 250."),
         ("¿Los números cuentan como palabras?", "Sí. «2026» cuenta como una palabra."),
         ("¿Una palabra con guion cuenta como una o como dos?", "Como una. El contador sigue la regla de los procesadores de texto: lo que separa las palabras es el espacio."),
         ("¿Cómo se calcula el tiempo de lectura?", "A 230 palabras por minuto para la lectura silenciosa y a 150 palabras por minuto para la lectura en voz alta."),
         ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tu texto no se envía a ningún sitio.")]),
   car=dict(
    titre="Contador de caracteres online: con y sin espacios, letras y palabras",
    desc="Cuenta los caracteres de un texto al instante, con y sin espacios, además de las letras y las palabras. Referencias para un SMS o una publicación. Gratis.",
    h1="Contador de caracteres", chapo="Escribe o pega tu texto. El número de caracteres aparece al instante, con y sin espacios, junto con el número de letras.",
    contenu="""<section>
<h2>Caracteres, espacios y letras</h2>
<table>
<tr><th>Cuenta</th><th>Qué incluye</th></tr>
<tr><td class="n">Caracteres</td><td>Todo lo escrito: letras, cifras, signos de puntuación y espacios.</td></tr>
<tr><td class="n">Sin espacios</td><td>Lo mismo, sin los espacios.</td></tr>
<tr><td class="n">Letras</td><td>Solo las letras, con o sin tilde. Ni cifras ni signos de puntuación.</td></tr>
</table>
<p>Una letra con tilde cuenta como un carácter, y un emoji también. Los saltos de línea no se cuentan.</p>
<h2>Las referencias de longitud</h2>
<p>Debajo del contador, unas barras comparan tu texto con longitudes habituales: un SMS, una publicación en X, el título y la descripción de una página tal como los muestra Google, y una biografía de Instagram.</p>
<p class="note">Un SMS admite 160 caracteres. Si contiene un carácter que no está en el alfabeto básico de los SMS, por ejemplo «á», «í», «ó», «ú» o un emoji, el límite baja a 70. El contador lo indica.</p>
</section>
""",
    faq=[("¿Los espacios cuentan como caracteres?", "Sí en el recuento de «caracteres» y no en el recuento «sin espacios». Se muestran las dos cifras."),
         ("¿Cuántos caracteres tiene un SMS?", "160 caracteres. Si el mensaje contiene un carácter fuera del alfabeto básico, como «á», «í», «ó», «ú» o un emoji, el límite pasa a 70 caracteres."),
         ("¿Cómo cuento solo las letras?", "Mira la casilla «Letras»: no cuenta las cifras, ni los signos de puntuación, ni los espacios."),
         ("¿Una letra con tilde cuenta doble?", "No. Una letra con tilde cuenta como un solo carácter."),
         ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tu texto no se envía a ningún sitio.")]))),

 "it": dict(
  locale="it-IT", og="it_IT", os="Tutti", sur="Strumento gratuito · senza registrazione", aria_nav="Strumenti",
  mots="/it/conta-parole", car="/it/conta-caratteri",
  zone="Il tuo testo", attente="Scrivi o incolla qui il tuo testo…",
  mot=["parola", "parole"], carac=["carattere", "caratteri"], phrase=["frase", "frasi"], sans="senza spazi",
  tuiles=[("mots", "Parole"), ("car", "Caratteri"), ("sans", "Senza spazi"), ("lettres", "Lettere"), ("phrases", "Frasi"),
          ("lignes", "Righe"), ("parag", "Paragrafi"), ("lecture", "Lettura"), ("parole", "Ad alta voce")],
  reperes="Riferimenti di lunghezza", sms="SMS (un solo messaggio)", sms_special="SMS con caratteri speciali",
  limites=[("280", "Post su X"), ("60", "Titolo di una pagina per Google"), ("155", "Descrizione di una pagina per Google"), ("150", "Biografia di Instagram")],
  exemple_btn="Prova un esempio", copier="Copia il testo", effacer="Cancella",
  copie="Testo copiato.", selection="Testo selezionato: copialo.", rien="Niente da copiare.",
  exemple="Quel ramo del lago di Como, che volge a mezzogiorno, tra due catene non interrotte di monti, tutto a seni e a golfi, a seconda dello sporgere e del rientrare di quelli, vien, quasi a un tratto, a ristringersi.",
  faq_titre="Domande frequenti", autres="Gli altri strumenti",
  pied="Strumenti gratuiti per contare sillabe, parole e caratteri in italiano. Il calcolo avviene sul tuo dispositivo. Sito creato da <a href=\"https://dig16.fr/\">DIG16</a>.",
  liens='<a href="/it">Divisione in sillabe</a> · <a href="/it/contatore-di-sillabe">Contatore di sillabe</a> · <a href="/it/rimario">Rimario</a> · {compteurs}<a href="/it/note-legali">Note legali e privacy</a>',
  cartes=[("/it", "Divisione in sillabe", "Divide ogni parola e dice quante sillabe ha."),
          ("/it/rimario", "Rimario", "Trova le parole che fanno rima, con l'accento giusto."),
          ("/it/contatore-di-sillabe", "Contatore di sillabe", "Conta le sillabe di un testo, riga per riga.")],
  carte_mots=("Conta parole", "Parole, frasi, paragrafi e tempo di lettura."),
  carte_car=("Conta caratteri", "Caratteri con e senza spazi, lettere e riferimenti di lunghezza."),
  pages=dict(
   mots=dict(
    titre="Conta parole online gratis: parole, caratteri e tempo di lettura",
    desc="Conta le parole di un testo in tempo reale: parole, caratteri, frasi, paragrafi e tempo di lettura. Gratis, senza registrazione, il testo non viene inviato.",
    h1="Conta parole", chapo="Scrivi o incolla il tuo testo. Il numero di parole compare subito, insieme ai caratteri, alle frasi e al tempo di lettura.",
    contenu="""<section>
<h2>Come vengono contate le parole</h2>
<p>Una parola è un gruppo di caratteri senza spazi che contiene almeno una lettera o una cifra. È la regola dei programmi di videoscrittura.</p>
<table>
<tr><th>Esempio</th><th>Conteggio</th><th>Perché</th></tr>
<tr><td><em class="ex">l'albero</em></td><td class="n">1 parola</td><td>L'apostrofo non separa.</td></tr>
<tr><td><em class="ex">italo-francese</em></td><td class="n">1 parola</td><td>Il trattino non separa.</td></tr>
<tr><td><em class="ex">Ciao!</em></td><td class="n">1 parola</td><td>La punteggiatura attaccata non conta a parte.</td></tr>
<tr><td><em class="ex">alle ore 12</em></td><td class="n">3 parole</td><td>Ogni gruppo separato da uno spazio conta.</td></tr>
</table>
<h2>Tempo di lettura e tempo ad alta voce</h2>
<p>Il tempo di lettura è calcolato a 230 parole al minuto, il ritmo di una normale lettura silenziosa. Il tempo ad alta voce è calcolato a 150 parole al minuto, il ritmo di un discorso pacato.</p>
<p class="note">Un discorso di 5 minuti è quindi di circa 750 parole. Sono riferimenti: ognuno legge al proprio ritmo.</p>
</section>
""",
    faq=[("Quante parole ci sono in una pagina?", "Una pagina A4 in Times 12 con interlinea singola contiene circa 500 parole. Con interlinea doppia, circa 250."),
         ("«L'albero» conta come una parola o come due?", "Come una. Il contatore segue la regola dei programmi di videoscrittura: a separare le parole è lo spazio, non l'apostrofo né il trattino."),
         ("I numeri contano come parole?", "Sì. «2026» conta come una parola."),
         ("Come si calcola il tempo di lettura?", "A 230 parole al minuto per la lettura silenziosa e a 150 parole al minuto per la lettura ad alta voce."),
         ("Il mio testo viene salvato?", "No. Il calcolo avviene nel tuo browser. Il tuo testo non viene inviato da nessuna parte.")]),
   car=dict(
    titre="Conta caratteri online: spazi inclusi o esclusi, lettere e parole",
    desc="Conta i caratteri di un testo in tempo reale, con e senza spazi, oltre alle lettere e alle parole. Riferimenti per un SMS o un post. Gratis.",
    h1="Conta caratteri", chapo="Scrivi o incolla il tuo testo. Il numero di caratteri compare subito, spazi inclusi ed esclusi, insieme al numero di lettere.",
    contenu="""<section>
<h2>Caratteri, battute e lettere</h2>
<table>
<tr><th>Conteggio</th><th>Che cosa comprende</th></tr>
<tr><td class="n">Caratteri</td><td>Tutto ciò che è scritto: lettere, cifre, punteggiatura e spazi. Si dice anche «battute spazi inclusi».</td></tr>
<tr><td class="n">Senza spazi</td><td>Lo stesso, senza gli spazi.</td></tr>
<tr><td class="n">Lettere</td><td>Solo le lettere, con o senza accento. Né cifre né punteggiatura.</td></tr>
</table>
<p>Una lettera accentata conta come un carattere, e anche un'emoji. Gli a capo non vengono contati.</p>
<h2>I riferimenti di lunghezza</h2>
<p>Sotto il contatore, alcune barre confrontano il tuo testo con lunghezze comuni: un SMS, un post su X, il titolo e la descrizione di una pagina come li mostra Google, una biografia di Instagram.</p>
<p class="note">Un SMS contiene 160 caratteri. Se include un carattere che non fa parte dell'alfabeto di base degli SMS, per esempio «á», «ê» o un'emoji, il limite scende a 70. Il contatore lo segnala.</p>
</section>
""",
    faq=[("Gli spazi contano come caratteri?", "Sì nel conteggio «caratteri», no nel conteggio «senza spazi». Vengono mostrati tutti e due i numeri."),
         ("Che differenza c'è tra caratteri e battute?", "Nessuna nell'uso comune. Nell'editoria si parla di «battute spazi inclusi» per misurare un testo."),
         ("Quanti caratteri ha un SMS?", "160 caratteri. Se il messaggio contiene un carattere fuori dall'alfabeto di base, come un'emoji, il limite passa a 70 caratteri."),
         ("Come conto solo le lettere?", "Guarda la casella «Lettere»: non conta le cifre, né la punteggiatura, né gli spazi."),
         ("Il mio testo viene salvato?", "No. Il calcolo avviene nel tuo browser. Il tuo testo non viene inviato da nessuna parte.")]))),

 "en": dict(
  locale="en-US", og="en_US", os="Any", sur="Free tool · no sign-up", aria_nav="Tools",
  mots="/en/word-counter", car="/en/character-counter",
  zone="Your text", attente="Type or paste your text here…",
  mot=["word", "words"], carac=["character", "characters"], phrase=["sentence", "sentences"], sans="without spaces",
  tuiles=[("mots", "Words"), ("car", "Characters"), ("sans", "No spaces"), ("lettres", "Letters"), ("phrases", "Sentences"),
          ("lignes", "Lines"), ("parag", "Paragraphs"), ("lecture", "Reading"), ("parole", "Speaking")],
  reperes="Length guides", sms="Text message (one SMS)", sms_special="Text message with special characters",
  limites=[("280", "Post on X"), ("60", "Page title in Google"), ("155", "Page description in Google"), ("150", "Instagram bio")],
  exemple_btn="Try an example", copier="Copy the text", effacer="Clear",
  copie="Text copied.", selection="Text selected: copy it.", rien="Nothing to copy.",
  exemple="It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity.",
  faq_titre="Frequently asked questions", autres="Other tools",
  pied="Free tools to count syllables, words and characters in English. The counting is done on your device. Site made by <a href=\"https://dig16.fr/\">DIG16</a>.",
  liens='<a href="/en">Syllable Counter</a> · <a href="/en/haiku-checker">Haiku Checker</a> · {compteurs}<a href="/en/legal">Legal notice and privacy</a>',
  cartes=[("/en", "Syllable Counter", "Count the syllables of a word, a line or a whole text."),
          ("/en/haiku-checker", "Haiku Checker", "Check your three lines: 5, 7 and 5 syllables.")],
  carte_mots=("Word Counter", "Words, sentences, paragraphs and reading time."),
  carte_car=("Character Counter", "Characters with and without spaces, letters and length guides."),
  pages=dict(
   mots=dict(
    titre="Word Counter: free online word count, characters and reading time",
    desc="Count the words in your text as you type: words, characters, sentences, paragraphs and reading time. Free, no sign-up, and your text is never sent anywhere.",
    h1="Word Counter", chapo="Type or paste your text. The word count shows up straight away, with characters, sentences and reading time.",
    contenu="""<section>
<h2>How words are counted</h2>
<p>A word is a group of characters with no space in it that contains at least one letter or digit. It is the rule word processors use.</p>
<table>
<tr><th>Example</th><th>Count</th><th>Why</th></tr>
<tr><td><em class="ex">don't</em></td><td class="n">1 word</td><td>An apostrophe does not split a word.</td></tr>
<tr><td><em class="ex">well-known</em></td><td class="n">1 word</td><td>A hyphen does not split a word.</td></tr>
<tr><td><em class="ex">Hello!</em></td><td class="n">1 word</td><td>Punctuation attached to a word is not counted on its own.</td></tr>
<tr><td><em class="ex">at 12 pm</em></td><td class="n">3 words</td><td>Each group separated by a space counts.</td></tr>
</table>
<h2>Reading time and speaking time</h2>
<p>Reading time is worked out at 230 words a minute, an ordinary silent reading pace. Speaking time is worked out at 150 words a minute, the pace of an unhurried speech.</p>
<p class="note">A 5-minute speech is therefore about 750 words. These times are guides: everyone reads at their own pace.</p>
</section>
""",
    faq=[("How many words fit on a page?", "An A4 or letter page in 12-point Times with single spacing holds about 500 words. With double spacing, about 250."),
         ("Does “don't” count as one word or two?", "One. The counter follows the rule word processors use: a space separates words, an apostrophe or a hyphen does not."),
         ("Do numbers count as words?", "Yes. “2026” counts as one word."),
         ("How is reading time worked out?", "At 230 words a minute for silent reading, and 150 words a minute for reading aloud."),
         ("Is my text stored?", "No. The counting is done in your browser. Your text is never sent anywhere.")]),
   car=dict(
    titre="Character Counter: free online character count with and without spaces",
    desc="Count the characters in your text as you type, with and without spaces, plus letters and words. Length guides for a text message, a post or a description. Free.",
    h1="Character Counter", chapo="Type or paste your text. The character count shows up straight away, with and without spaces, along with the letter count.",
    contenu="""<section>
<h2>Characters, spaces and letters</h2>
<table>
<tr><th>Count</th><th>What it includes</th></tr>
<tr><td class="n">Characters</td><td>Everything you typed: letters, digits, punctuation and spaces.</td></tr>
<tr><td class="n">No spaces</td><td>The same, without the spaces.</td></tr>
<tr><td class="n">Letters</td><td>Letters only. No digits and no punctuation.</td></tr>
</table>
<p>An accented letter counts as one character, and so does an emoji. Line breaks are not counted.</p>
<h2>The length guides</h2>
<p>Under the counter, bars compare your text with common lengths: a text message, a post on X, a page title and a page description as Google shows them, and an Instagram bio.</p>
<p class="note">A text message holds 160 characters. If it contains a character outside the basic SMS alphabet, such as an emoji or a curly quote, the limit drops to 70. The counter tells you when that happens.</p>
</section>
""",
    faq=[("Do spaces count as characters?", "Yes in the “characters” count, no in the “no spaces” count. Both numbers are shown."),
         ("How many characters are in a text message?", "160 characters. If the message contains a character outside the basic alphabet, such as an emoji, the limit becomes 70 characters."),
         ("How do I count letters only?", "Look at the “Letters” box: it leaves out digits, punctuation and spaces."),
         ("Does an emoji count as one character?", "Yes, here it counts as one, because that is what a reader sees. Some platforms count an emoji as two."),
         ("Is my text stored?", "No. The counting is done in your browser. Your text is never sent anywhere.")]))),
}


def outil(t):
    tuiles = "".join('<div><dt>%s</dt><dd id="v-%s">0</dd></div>' % (escape(nom), cle) for cle, nom in t["tuiles"])
    def ligne(lim, nom):
        return ('<div class="lim" data-lim="%s"><span class="nom">%s</span><span class="val">0 / %s</span><span class="jauge"><i></i></span></div>'
                % (lim, escape(nom), "160" if lim == "sms" else lim))
    limites = ligne("sms", t["sms"]) + "".join(ligne(l, n) for l, n in t["limites"])
    return f"""<section class="outil" aria-label="{escape(t['zone'])}">
  <label class="champ" for="texte">{escape(t['zone'])}</label>
  <textarea id="texte" autocomplete="off" placeholder="{escape(t['attente'])}"></textarea>
  <div class="total" aria-live="polite">
    <span class="grand" id="grand">0</span><span id="libelle"></span>
    <span class="menus" id="menus"></span>
  </div>
  <dl class="tuiles">{tuiles}</dl>
  <div class="limites">
    <h2>{escape(t['reperes'])}</h2>
    {limites}
  </div>
  <div class="boutons">
    <button type="button" id="exemple">{escape(t['exemple_btn'])}</button>
    <button type="button" id="copier">{escape(t['copier'])}</button>
    <button type="button" id="effacer">{escape(t['effacer'])}</button>
  </div>
  <p class="info" id="info" role="status" hidden></p>
</section>
"""


for _c, _L in langues.PLUS.items():
    L[_c] = _L["compteur"]


def construire(BASE, css, favicon, dossier="site"):
    moteur = open(os.path.join(ICI, "compte.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_compte.js"), encoding="utf-8").read()
    urls = []
    for lang in langues.LANGUES_PUBLIEES:
        t = L[lang]
        for mode in ("mots", "car"):
            p = t["pages"][mode]
            chemin = t[mode]
            canon = BASE + chemin
            nav = f'<nav class="outils" aria-label="{t["aria_nav"]}">' + "".join(
                f'<a href="{c}"' + (' aria-current="page"' if c == chemin else "") + f">{n}</a>" for c, n in langues.NAVS[lang]) + "</nav>"
            autre = "car" if mode == "mots" else "mots"
            cartes = [(t[autre],) + t["carte_" + autre]] + t["cartes"]
            autres = f'<section>\n<h2>{t["autres"]}</h2>\n<div class="cartes">' + "".join(
                f'<a href="{c}"><strong>{ti}</strong><span>{d}</span></a>' for c, ti, d in cartes) + "</div>\n</section>\n"
            faq = f"<section>\n<h2>{t['faq_titre']}</h2>\n" + "".join(
                f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q, r in p["faq"]) + "</section>\n"
            graph = [{"@type": "WebApplication", "name": p["h1"], "url": canon, "inLanguage": lang,
                      "applicationCategory": "UtilitiesApplication", "operatingSystem": t["os"],
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
                     {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in p["faq"]]}]
            txt = dict(locale=t["locale"], mode=mode, mot=t["mot"], car=t["carac"], phrase=t["phrase"], sans=t["sans"], sms=t["sms"],
                       smsSpecial=t["sms_special"], exemple=t["exemple"], copie=t["copie"], selection=t["selection"], rienACopier=t["rien"])
            html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(p["titre"])}</title>
<meta name="description" content="{escape(p["desc"])}">
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, chemin)}
<meta property="og:type" content="website">
<meta property="og:locale" content="{t["og"]}">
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
  <p class="sur">{t["sur"]}</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["chapo"]}</p>
</header>
{nav}
<main>
{outil(t)}
{p["contenu"]}{faq}{autres}</main>
<footer>
  <p>{t["pied"]}</p>
  <p>{t["liens"].format(compteurs=langues.PIED_COMPTEURS[lang])}</p>
</footer>
</div>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>
<script>
{moteur}
</script>
<script>window.COMPTE_TXT = {json.dumps(txt, ensure_ascii=False).replace("</", "<\\/")};</script>
<script>
{interface}
</script>
</body>
</html>
"""
            fichier = os.path.join(dossier, chemin.lstrip("/") + ".html")
            os.makedirs(os.path.dirname(fichier), exist_ok=True)
            open(fichier, "w", encoding="utf-8").write(html)
            urls.append(canon)
    return urls


if __name__ == "__main__":
    print(construire("https://syllabeo.com", "", "", sys.argv[1] if len(sys.argv) > 1 else "site"))
