"""Textes des outils de mots (anagrammes, mots avec des lettres, mots à trous) dans les quatre langues.

Chaque langue donne : les libellés de l'interface, les trois pages d'outil (contenu et questions fréquentes),
et les phrases des pages « anagrammes de … » fabriquées automatiquement.
Les mots entre {accolades} sont remplacés par build_mots.py.
"""

AIDE_JOKER = {
    "fr": "Un point d'interrogation remplace une lettre inconnue : A?C?E. Quatre jokers au plus. Les accents et les majuscules sont ignorés.",
    "es": "Un signo de interrogación (?) sustituye una letra desconocida: A?C?E. Hasta cuatro comodines. Se ignoran tildes y mayúsculas.",
    "it": "Un punto interrogativo (?) sostituisce una lettera sconosciuta: A?C?E. Al massimo quattro jolly. Accenti e maiuscole vengono ignorati.",
    "en": "A question mark (?) stands for an unknown letter: A?C?E. Up to four blanks. Capital letters are ignored.",
}

L = {}

# ======================================================================= FRANÇAIS
L["fr"] = dict(
    lang="fr", locale="fr-FR", og="fr_FR", os="Tous", sur="Outil gratuit · sans inscription", aria_nav="Outils",
    liste_nom="110 000 mots", nom_liste="la liste de mots",
    mot=["mot", "mots"], anagramme=["anagramme", "anagrammes"],
    ui=dict(
        chargement="Chargement de la liste de mots…", consigne="Tapez des lettres pour voir les résultats.",
        troisLettres="Tapez au moins deux lettres.", aucun="Aucun mot trouvé. Essayez avec un joker (?) ou moins de contraintes.",
        aucunExact="Aucun mot n'utilise exactement ces {k} lettres.", resume="{n} avec les lettres : {lettres}",
        exact="Anagrammes : mots de {k} lettres, toutes utilisées ({n})", deLettres="Mots de {k} lettres ({n})",
        voirTout="Voir les {n} mots", erreur="Impossible de charger la liste de mots. Vérifiez votre connexion.",
        reessayer="Réessayer", premiers="Mots trouvés", resumeMotif="{n} correspondent à votre recherche",
    ),
    champs=dict(
        lettres="Vos lettres", lettres_ph="chien, a?c?e, ordinateur…",
        modele="Mot connu (_ pour une lettre inconnue)", modele_ph="A_E__",
        mal="Lettres présentes mais mal placées (à leur place indiquée)", mal_ph="_R___",
        contient="Lettres que le mot contient", contient_ph="ET", exclut="Lettres à écarter", exclut_ph="SLOM",
        debut="Commence par", fin="Finit par", exemple="Essayer un exemple", effacer="Effacer",
    ),
    exemples=dict(anagramme="marie", lettres="aeilmnrst", motif=dict(modele="A_E__", mal="_R___", contient="", exclut="STL")),
    pages=dict(
        anagramme=dict(
            chemin="/anagramme", mode="anagramme",
            titre="Solveur d'anagramme : trouvez les anagrammes d'un mot",
            desc="Tapez un mot ou des lettres : les anagrammes s'affichent tout de suite, puis les mots plus courts. Joker ?, 110 000 mots. Gratuit.",
            h1="Anagramme", chapo="Tapez un mot ou des lettres. Les anagrammes s'affichent tout de suite, puis les mots plus courts que l'on peut former avec les mêmes lettres.",
            contenu="""<section>
<h2>Comment fonctionne le solveur d'anagrammes</h2>
<p>Tapez un mot ou une suite de lettres. L'outil cherche d'abord les mots qui utilisent <strong>toutes</strong> vos lettres : ce sont les anagrammes. Il affiche ensuite les mots plus courts que l'on peut former avec une partie des lettres, du plus long au plus court.</p>
<h3>Le joker</h3>
<p>Un point d'interrogation remplace n'importe quelle lettre. Avec <em class="ex">A?C?E</em>, vous obtenez les mots de cinq lettres qui contiennent A, C et E. On peut mettre jusqu'à quatre jokers.</p>
<h3>Accents et majuscules</h3>
<p>Ils sont ignorés : « écran » et « ECRAN » donnent le même résultat. Les mots s'affichent avec leurs accents.</p>
<h3>Quelques exemples</h3>
<table>
<tr><th>Vous tapez</th><th>Anagrammes</th></tr>
<tr><td><em class="ex">chien</em></td><td>niche, chine</td></tr>
<tr><td><em class="ex">marie</em></td><td>aimer, maire</td></tr>
<tr><td><em class="ex">sorcier</em></td><td>croiser</td></tr>
<tr><td><em class="ex">écran</em></td><td>ancre, nacre, rance, crâne</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("Qu'est-ce qu'une anagramme ?", "Une anagramme est un mot formé en changeant l'ordre des lettres d'un autre mot. « Niche » et « chine » sont des anagrammes de « chien »."),
                 ("Quelle liste de mots l'outil utilise-t-il ?", "Environ 110 000 mots du français courant et leurs formes (pluriels, féminins, conjugaisons), classés du plus courant au plus rare. Ce n'est pas la liste officielle du Scrabble : un mot très rare peut manquer."),
                 ("Comment chercher avec une lettre inconnue ?", "Tapez un point d'interrogation à la place de la lettre, par exemple A?C?E. Vous pouvez en mettre jusqu'à quatre."),
                 ("Les accents comptent-ils ?", "Non. L'outil ignore les accents, les majuscules et les espaces. Les résultats s'affichent avec leurs accents."),
                 ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur. Vos lettres ne sont envoyées nulle part.")]),
        lettres=dict(
            chemin="/mots-avec-ces-lettres", mode="lettres",
            titre="Mots avec ces lettres : trouvez tous les mots possibles",
            desc="Entrez vos lettres : tous les mots que l'on peut former s'affichent, du plus long au plus court. Jokers acceptés, 110 000 mots. Gratuit.",
            h1="Mots avec ces lettres", chapo="Entrez vos lettres, celles de votre jeu par exemple. Tous les mots que l'on peut former s'affichent, du plus long au plus court.",
            contenu="""<section>
<h2>Trouver les mots d'un jeu de lettres</h2>
<p>Tapez les lettres dont vous disposez, dans n'importe quel ordre. L'outil liste tous les mots que l'on peut écrire avec une partie ou la totalité de ces lettres, chacune ne servant qu'une fois.</p>
<p>Les mots les plus longs sont en haut. Dans chaque groupe, les mots courants viennent avant les mots rares.</p>
<h3>Avec une lettre en blanc</h3>
<p>Si l'une de vos lettres est inconnue ou si vous avez un joker, tapez un point d'interrogation (<em class="ex">?</em>). Il remplace n'importe quelle lettre, et vous pouvez en mettre jusqu'à quatre.</p>
<p class="note">Pour un anagramme précis d'un mot, utilisez plutôt le <a href="/anagramme">solveur d'anagrammes</a>.</p>
</section>
""",
            faq=[("Peut-on utiliser une lettre plusieurs fois ?", "Non. Chaque lettre ne sert qu'autant de fois que vous l'avez tapée : si vous n'avez tapé qu'un « a », les mots n'en contiennent qu'un."),
                 ("Comment chercher avec un joker ?", "Tapez un point d'interrogation. Il remplace n'importe quelle lettre. Vous pouvez en mettre jusqu'à quatre."),
                 ("D'où viennent les mots ?", "D'une liste d'environ 110 000 mots du français et de leurs formes, classés du plus courant au plus rare. Ce n'est pas la liste officielle du Scrabble."),
                 ("Les mots à une lettre existent-ils ?", "Les résultats commencent à deux lettres."),
                 ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur.")]),
        motif=dict(
            chemin="/mot-de-5-lettres", mode="motif",
            titre="Mot de 5 lettres : trouvez un mot avec les lettres connues",
            desc="Pour Motus, Wordle ou les mots croisés : indiquez les lettres connues, mal placées ou à écarter, et trouvez les mots possibles. Gratuit.",
            h1="Mot de 5 lettres", chapo="Pour Motus, Wordle ou les mots croisés : indiquez les lettres que vous connaissez, celles qui sont mal placées et celles à écarter.",
            contenu="""<section>
<h2>Comment remplir les cases</h2>
<table>
<tr><th>Case</th><th>Ce qu'il faut écrire</th></tr>
<tr><td class="n">Mot connu</td><td>Les lettres bien placées, avec un tiret bas pour une inconnue : <em class="ex">A_E__</em>. Le nombre de signes donne la longueur du mot : cinq pour un mot de 5 lettres.</td></tr>
<tr><td class="n">Mal placées</td><td>Une lettre à la place où elle est apparue en jaune : <em class="ex">_R___</em> veut dire « il y a un R, mais pas en deuxième position ».</td></tr>
<tr><td class="n">Contient</td><td>Les lettres qui sont dans le mot, sans savoir où.</td></tr>
<tr><td class="n">À écarter</td><td>Les lettres qui ne sont pas dans le mot.</td></tr>
</table>
<p>Les mots sont classés du plus courant au plus rare : les premiers sont les plus probables.</p>
<p class="note">Cette liste est large. Elle peut proposer des mots que Motus ou Wordle n'acceptent pas, et en refuser que ces jeux acceptent.</p>
</section>
""",
            faq=[("Comment trouver un mot de 5 lettres au Motus ?", "Écrivez la première lettre donnée et des tirets bas pour les autres, par exemple P____. Ajoutez ensuite les lettres bien placées, mal placées et à écarter au fil des essais."),
                 ("Peut-on chercher un mot d'une autre longueur ?", "Oui. La longueur est celle du modèle : sept signes pour un mot de sept lettres. Sans modèle, utilisez « Commence par » et « Finit par »."),
                 ("Que veut dire « lettre mal placée » ?", "C'est une lettre qui est dans le mot, mais pas à l'endroit où vous l'avez essayée. Écrivez-la à cet endroit dans la case « Mal placées »."),
                 ("L'outil connaît-il tous les mots de Wordle ou Motus ?", "Non. Il utilise une liste d'environ 110 000 mots du français courant et de leurs formes. Quelques mots peuvent manquer, d'autres peuvent être refusés par le jeu."),
                 ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur.")]),
    ),
    prog=dict(
        prefixe="/anagramme-de/", tool="/anagramme",
        titre="Anagramme de {MOT} : {n} anagrammes et mots avec ces lettres",
        desc="Anagrammes du mot {mot} : {liste}. Et les mots plus courts que l'on peut former avec les lettres {LETTRES}.",
        h1="Anagrammes de {MOT}",
        intro="Le mot « {mot} » compte {k} lettres. Dans notre liste, il a {n_autres} avec les mêmes lettres : {liste}.",
        intro_un="Le mot « {mot} » compte {k} lettres. Dans notre liste, il a une anagramme : {liste}.",
        tous="Tous les mots formés avec les mêmes lettres", courts="Mots plus courts avec les lettres de {MOT}",
        courts_intro="Avec une partie des lettres de « {mot} » ({LETTRES}), on peut aussi écrire :",
        de_lettres="Mots de {k} lettres ({n})", essayer="Essayer avec d'autres lettres", autres="D'autres anagrammes",
        autres_intro="Des mots de même longueur qui ont des anagrammes :", fil="Anagramme", tool_nom="Solveur d'anagramme",
        marqueur="{n} mots de {k} lettres",
    ),
    pied="Outils gratuits pour jouer avec les mots : anagrammes, lettres et mots à trous. Le calcul se fait sur votre appareil. Site créé par <a href=\"https://dig16.fr/\">DIG16</a>, sites internet pour artisans et commerçants.",
    attrib='Liste de mots : <a href="https://www.lexique.org/" rel="nofollow">Lexique 3.83</a>, licence CC BY-SA 4.0. <a href="/mots/licence.txt">Détails</a>.',
    liens='<a href="/">Compteur de syllabes</a> · <a href="/dictionnaire-de-rimes">Dictionnaire de rimes</a> · {compteurs}{mots}<a href="/mentions-legales">Mentions légales et confidentialité</a>',
)

# ======================================================================= ESPAÑOL
L["es"] = dict(
    lang="es", locale="es-ES", og="es_ES", os="Todos", sur="Herramienta gratuita · sin registro", aria_nav="Herramientas",
    mot=["palabra", "palabras"], anagramme=["anagrama", "anagramas"],
    ui=dict(
        chargement="Cargando la lista de palabras…", consigne="Escribe letras para ver los resultados.",
        troisLettres="Escribe al menos dos letras.", aucun="No se ha encontrado ninguna palabra. Prueba con un comodín (?) o con menos condiciones.",
        aucunExact="Ninguna palabra usa exactamente estas {k} letras.", resume="{n} con las letras: {lettres}",
        exact="Anagramas: palabras de {k} letras, usando todas ({n})", deLettres="Palabras de {k} letras ({n})",
        voirTout="Ver las {n} palabras", erreur="No se ha podido cargar la lista de palabras. Comprueba tu conexión.",
        reessayer="Reintentar", premiers="Palabras encontradas", resumeMotif="{n} coinciden con tu búsqueda",
    ),
    champs=dict(
        lettres="Tus letras", lettres_ph="amor, a?c?e, palabra…",
        modele="Palabra conocida (_ para una letra desconocida)", modele_ph="A_E__",
        mal="Letras presentes pero mal colocadas (en la casilla donde salieron)", mal_ph="_R___",
        contient="Letras que contiene la palabra", contient_ph="ET", exclut="Letras que descartar", exclut_ph="SLOM",
        debut="Empieza por", fin="Termina en", exemple="Probar un ejemplo", effacer="Borrar",
    ),
    exemples=dict(anagramme="amor", lettres="aeilmnrst", motif=dict(modele="A_E__", mal="_R___", contient="", exclut="STL")),
    pages=dict(
        anagramme=dict(
            chemin="/es/anagramas", mode="anagramme",
            titre="Anagramas: buscador de anagramas de una palabra",
            desc="Escribe una palabra o unas letras: los anagramas aparecen al instante, y después las palabras más cortas. Comodín ?, 82 000 palabras. Gratis.",
            h1="Anagramas", chapo="Escribe una palabra o unas letras. Los anagramas aparecen al instante, seguidos de las palabras más cortas que se pueden formar con las mismas letras.",
            contenu="""<section>
<h2>Cómo funciona el buscador de anagramas</h2>
<p>Escribe una palabra o una serie de letras. La herramienta busca primero las palabras que usan <strong>todas</strong> tus letras: son los anagramas. Después muestra las palabras más cortas que se pueden formar con una parte de las letras, de la más larga a la más corta.</p>
<h3>El comodín</h3>
<p>Un signo de interrogación sustituye cualquier letra. Con <em class="ex">A?C?E</em> obtienes las palabras de cinco letras que contienen A, C y E. Puedes poner hasta cuatro comodines.</p>
<h3>Tildes y mayúsculas</h3>
<p>Se ignoran: «canción» y «CANCION» dan el mismo resultado. Las palabras se muestran con sus tildes. La «ñ» se busca como «n».</p>
<h3>Algunos ejemplos</h3>
<table>
<tr><th>Escribes</th><th>Anagramas</th></tr>
<tr><td><em class="ex">amor</em></td><td>roma, ramo, mora</td></tr>
<tr><td><em class="ex">rosa</em></td><td>aros, raso, osar</td></tr>
<tr><td><em class="ex">cielo</em></td><td>liceo</td></tr>
<tr><td><em class="ex">sol</em></td><td>los</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("¿Qué es un anagrama?", "Un anagrama es una palabra formada al cambiar el orden de las letras de otra. «Roma» y «ramo» son anagramas de «amor»."),
                 ("¿Qué lista de palabras usa la herramienta?", "Unas 82 000 palabras del español, con sus formas (plurales, femeninos, conjugaciones), ordenadas de la más común a la más rara. No es la lista oficial del Scrabble: una palabra muy rara puede faltar."),
                 ("¿Cómo busco con una letra desconocida?", "Escribe un signo de interrogación en su lugar, por ejemplo A?C?E. Puedes poner hasta cuatro."),
                 ("¿Importan las tildes?", "No. La herramienta ignora las tildes, las mayúsculas y los espacios. Los resultados aparecen con sus tildes."),
                 ("¿Se guarda lo que escribo?", "No. Todo el cálculo se hace en tu navegador. Tus letras no se envían a ningún sitio.")]),
        lettres=dict(
            chemin="/es/palabras-con-estas-letras", mode="lettres",
            titre="Palabras con estas letras: encuentra todas las palabras posibles",
            desc="Escribe tus letras: aparecen todas las palabras que se pueden formar, de la más larga a la más corta. Comodines, 82 000 palabras. Gratis.",
            h1="Palabras con estas letras", chapo="Escribe tus letras, por ejemplo las de tu juego. Aparecen todas las palabras que se pueden formar, de la más larga a la más corta.",
            contenu="""<section>
<h2>Encontrar las palabras de un juego de letras</h2>
<p>Escribe las letras que tienes, en cualquier orden. La herramienta lista todas las palabras que se pueden escribir con una parte o con todas ellas, usando cada letra una sola vez.</p>
<p>Las palabras más largas van arriba. Dentro de cada grupo, las palabras comunes van antes que las raras.</p>
<h3>Con una letra en blanco</h3>
<p>Si no conoces una letra o tienes un comodín, escribe un signo de interrogación (<em class="ex">?</em>). Sustituye cualquier letra, y puedes poner hasta cuatro.</p>
<p class="note">Para el anagrama exacto de una palabra, usa mejor el <a href="/es/anagramas">buscador de anagramas</a>.</p>
</section>
""",
            faq=[("¿Se puede usar una letra más de una vez?", "No. Cada letra se usa tantas veces como la hayas escrito: si solo escribiste una «a», las palabras tendrán una sola «a»."),
                 ("¿Cómo busco con un comodín?", "Escribe un signo de interrogación. Sustituye cualquier letra. Puedes poner hasta cuatro."),
                 ("¿De dónde salen las palabras?", "De una lista de unas 82 000 palabras del español y sus formas, ordenadas de la más común a la más rara. No es la lista oficial del Scrabble."),
                 ("¿Hay palabras de una sola letra?", "Los resultados empiezan en dos letras."),
                 ("¿Se guarda lo que escribo?", "No. El cálculo se hace en tu navegador.")]),
        motif=dict(
            chemin="/es/palabras-de-5-letras", mode="motif",
            titre="Palabras de 5 letras: encuentra una palabra con las letras que conoces",
            desc="Para Wordle o crucigramas: indica las letras conocidas, mal colocadas o descartadas y encuentra las palabras posibles. Gratis.",
            h1="Palabras de 5 letras", chapo="Para Wordle o crucigramas: indica las letras que conoces, las que están mal colocadas y las que debes descartar.",
            contenu="""<section>
<h2>Cómo rellenar las casillas</h2>
<table>
<tr><th>Casilla</th><th>Qué escribir</th></tr>
<tr><td class="n">Palabra conocida</td><td>Las letras bien colocadas, con una raya baja para cada desconocida: <em class="ex">A_E__</em>. El número de signos da la longitud: cinco para una palabra de 5 letras.</td></tr>
<tr><td class="n">Mal colocadas</td><td>Una letra en el sitio donde salió en amarillo: <em class="ex">_R___</em> significa «hay una R, pero no en segunda posición».</td></tr>
<tr><td class="n">Contiene</td><td>Las letras que están en la palabra, sin saber dónde.</td></tr>
<tr><td class="n">Descartar</td><td>Las letras que no están en la palabra.</td></tr>
</table>
<p>Las palabras van ordenadas de la más común a la más rara: las primeras son las más probables.</p>
<p class="note">La lista es amplia. Puede proponer palabras que algunos juegos no aceptan, y dejar fuera otras que sí aceptan.</p>
</section>
""",
            faq=[("¿Cómo encuentro una palabra de 5 letras en Wordle?", "Escribe la primera letra y rayas bajas para las demás, por ejemplo P____. Añade luego las letras bien colocadas, mal colocadas y descartadas según avances."),
                 ("¿Puedo buscar una palabra de otra longitud?", "Sí. La longitud es la del modelo: siete signos para una palabra de siete letras. Sin modelo, usa «Empieza por» y «Termina en»."),
                 ("¿Qué es una letra mal colocada?", "Es una letra que está en la palabra, pero no donde la probaste. Escríbela en ese sitio en la casilla «Mal colocadas»."),
                 ("¿Conoce la herramienta todas las palabras del juego?", "No. Usa una lista de unas 82 000 palabras del español y sus formas. Puede faltar alguna, y el juego puede rechazar otras."),
                 ("¿Se guarda lo que escribo?", "No. El cálculo se hace en tu navegador.")]),
    ),
    prog=dict(
        prefixe="/es/anagramas-de/", tool="/es/anagramas",
        titre="Anagramas de {MOT}: {n} anagramas y palabras con estas letras",
        desc="Anagramas de la palabra {mot}: {liste}. Y las palabras más cortas que se pueden formar con las letras {LETTRES}.",
        h1="Anagramas de {MOT}",
        intro="La palabra «{mot}» tiene {k} letras. En nuestra lista tiene {n_autres} con las mismas letras: {liste}.",
        intro_un="La palabra «{mot}» tiene {k} letras. En nuestra lista tiene un anagrama: {liste}.",
        tous="Todas las palabras formadas con las mismas letras", courts="Palabras más cortas con las letras de {MOT}",
        courts_intro="Con una parte de las letras de «{mot}» ({LETTRES}) también se puede escribir:",
        de_lettres="Palabras de {k} letras ({n})", essayer="Probar con otras letras", autres="Otros anagramas",
        autres_intro="Palabras de la misma longitud que tienen anagramas:", fil="Anagramas", tool_nom="Buscador de anagramas",
        marqueur="{n} palabras de {k} letras",
    ),
    pied="Herramientas gratuitas para jugar con las palabras: anagramas, letras y palabras con huecos. El cálculo se hace en tu dispositivo. Sitio creado por <a href=\"https://dig16.fr/\">DIG16</a>.",
    attrib='Lista de palabras: FrequencyWords (Hermit Dave) y Hunspell es_ES, licencia CC BY-SA 4.0. <a href="/mots/licence.txt">Detalles</a>.',
    liens='<a href="/es">Separar en sílabas</a> · <a href="/es/diccionario-de-rimas">Diccionario de rimas</a> · {compteurs}{mots}<a href="/es/aviso-legal">Aviso legal y privacidad</a>',
)

# ======================================================================= ITALIANO
L["it"] = dict(
    lang="it", locale="it-IT", og="it_IT", os="Tutti", sur="Strumento gratuito · senza registrazione", aria_nav="Strumenti",
    mot=["parola", "parole"], anagramme=["anagramma", "anagrammi"],
    ui=dict(
        chargement="Caricamento della lista di parole…", consigne="Scrivi delle lettere per vedere i risultati.",
        troisLettres="Scrivi almeno due lettere.", aucun="Nessuna parola trovata. Prova con un jolly (?) o con meno condizioni.",
        aucunExact="Nessuna parola usa esattamente queste {k} lettere.", resume="{n} con le lettere: {lettres}",
        exact="Anagrammi: parole di {k} lettere, tutte usate ({n})", deLettres="Parole di {k} lettere ({n})",
        voirTout="Vedi tutte le {n} parole", erreur="Impossibile caricare la lista di parole. Controlla la connessione.",
        reessayer="Riprova", premiers="Parole trovate", resumeMotif="{n} corrispondono alla tua ricerca",
    ),
    champs=dict(
        lettres="Le tue lettere", lettres_ph="amore, a?c?e, parola…",
        modele="Parola nota (_ per una lettera sconosciuta)", modele_ph="A_E__",
        mal="Lettere presenti ma fuori posto (nella posizione in cui sono comparse)", mal_ph="_R___",
        contient="Lettere contenute nella parola", contient_ph="ET", exclut="Lettere da escludere", exclut_ph="SLOM",
        debut="Inizia con", fin="Finisce con", exemple="Prova un esempio", effacer="Cancella",
    ),
    exemples=dict(anagramme="roma", lettres="aeilmnrst", motif=dict(modele="A_E__", mal="_R___", contient="", exclut="STL")),
    pages=dict(
        anagramme=dict(
            chemin="/it/anagramma", mode="anagramme",
            titre="Anagramma: trova tutti gli anagrammi di una parola",
            desc="Scrivi una parola o delle lettere: gli anagrammi compaiono subito, poi le parole più corte. Jolly ?, 97 000 parole. Gratis.",
            h1="Anagramma", chapo="Scrivi una parola o delle lettere. Gli anagrammi compaiono subito, seguiti dalle parole più corte che si possono formare con le stesse lettere.",
            contenu="""<section>
<h2>Come funziona il risolutore di anagrammi</h2>
<p>Scrivi una parola o una serie di lettere. Lo strumento cerca prima le parole che usano <strong>tutte</strong> le tue lettere: sono gli anagrammi. Poi mostra le parole più corte che si possono formare con una parte delle lettere, dalla più lunga alla più corta.</p>
<h3>Il jolly</h3>
<p>Un punto interrogativo sostituisce qualsiasi lettera. Con <em class="ex">A?C?E</em> ottieni le parole di cinque lettere che contengono A, C ed E. Puoi usare fino a quattro jolly.</p>
<h3>Accenti e maiuscole</h3>
<p>Vengono ignorati: «città» e «CITTA» danno lo stesso risultato. Le parole compaiono con i loro accenti.</p>
<h3>Qualche esempio</h3>
<table>
<tr><th>Scrivi</th><th>Anagrammi</th></tr>
<tr><td><em class="ex">roma</em></td><td>amor, ramo, mora, orma</td></tr>
<tr><td><em class="ex">stella</em></td><td>stalle</td></tr>
<tr><td><em class="ex">regalo</em></td><td>regola</td></tr>
<tr><td><em class="ex">amore</em></td><td>amerò</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("Che cos'è un anagramma?", "Un anagramma è una parola formata cambiando l'ordine delle lettere di un'altra. «Ramo» e «mora» sono anagrammi di «roma»."),
                 ("Quale lista di parole usa lo strumento?", "Circa 97 000 parole italiane, con le loro forme (plurali, femminili, coniugazioni), dalla più comune alla più rara. Non è la lista ufficiale dello Scarabeo: una parola molto rara può mancare."),
                 ("Come cerco con una lettera sconosciuta?", "Scrivi un punto interrogativo al suo posto, per esempio A?C?E. Puoi usarne fino a quattro."),
                 ("Gli accenti contano?", "No. Lo strumento ignora accenti, maiuscole e spazi. I risultati compaiono con i loro accenti."),
                 ("Il mio testo viene salvato?", "No. Il calcolo avviene nel tuo browser. Le tue lettere non vengono inviate da nessuna parte.")]),
        lettres=dict(
            chemin="/it/parole-con-queste-lettere", mode="lettres",
            titre="Parole con queste lettere: trova tutte le parole possibili",
            desc="Scrivi le tue lettere: compaiono tutte le parole che si possono formare, dalla più lunga alla più corta. Jolly, 97 000 parole. Gratis.",
            h1="Parole con queste lettere", chapo="Scrivi le tue lettere, per esempio quelle del tuo gioco. Compaiono tutte le parole che si possono formare, dalla più lunga alla più corta.",
            contenu="""<section>
<h2>Trovare le parole di un gruppo di lettere</h2>
<p>Scrivi le lettere che hai, in qualsiasi ordine. Lo strumento elenca tutte le parole che si possono scrivere con una parte o con tutte, usando ogni lettera una sola volta.</p>
<p>Le parole più lunghe sono in alto. In ogni gruppo, le parole comuni vengono prima di quelle rare.</p>
<h3>Con una lettera in bianco</h3>
<p>Se non conosci una lettera o hai un jolly, scrivi un punto interrogativo (<em class="ex">?</em>). Sostituisce qualsiasi lettera e puoi usarne fino a quattro.</p>
<p class="note">Per l'anagramma esatto di una parola, usa meglio il <a href="/it/anagramma">risolutore di anagrammi</a>.</p>
</section>
""",
            faq=[("Si può usare una lettera più volte?", "No. Ogni lettera si usa tante volte quante l'hai scritta: se hai scritto una sola «a», le parole ne conterranno una sola."),
                 ("Come cerco con un jolly?", "Scrivi un punto interrogativo. Sostituisce qualsiasi lettera. Puoi usarne fino a quattro."),
                 ("Da dove vengono le parole?", "Da una lista di circa 97 000 parole italiane e delle loro forme, dalla più comune alla più rara. Non è la lista ufficiale dello Scarabeo."),
                 ("Esistono parole di una lettera?", "I risultati cominciano da due lettere."),
                 ("Il mio testo viene salvato?", "No. Il calcolo avviene nel tuo browser.")]),
        motif=dict(
            chemin="/it/parole-di-5-lettere", mode="motif",
            titre="Parole di 5 lettere: trova una parola con le lettere che conosci",
            desc="Per Wordle e cruciverba: indica le lettere note, fuori posto o da escludere e trova le parole possibili. Gratis.",
            h1="Parole di 5 lettere", chapo="Per Wordle e cruciverba: indica le lettere che conosci, quelle fuori posto e quelle da escludere.",
            contenu="""<section>
<h2>Come compilare le caselle</h2>
<table>
<tr><th>Casella</th><th>Cosa scrivere</th></tr>
<tr><td class="n">Parola nota</td><td>Le lettere al posto giusto, con un trattino basso per ogni incognita: <em class="ex">A_E__</em>. Il numero di segni dà la lunghezza: cinque per una parola di 5 lettere.</td></tr>
<tr><td class="n">Fuori posto</td><td>Una lettera nella posizione in cui è comparsa in giallo: <em class="ex">_R___</em> significa «c'è una R, ma non in seconda posizione».</td></tr>
<tr><td class="n">Contiene</td><td>Le lettere che sono nella parola, senza sapere dove.</td></tr>
<tr><td class="n">Da escludere</td><td>Le lettere che non sono nella parola.</td></tr>
</table>
<p>Le parole sono ordinate dalla più comune alla più rara: le prime sono le più probabili.</p>
<p class="note">La lista è ampia. Può proporre parole che alcuni giochi non accettano e lasciarne fuori altre che accettano.</p>
</section>
""",
            faq=[("Come trovo una parola di 5 lettere a Wordle?", "Scrivi la prima lettera e dei trattini bassi per le altre, per esempio P____. Aggiungi poi le lettere al posto giusto, fuori posto ed escluse man mano che procedi."),
                 ("Posso cercare una parola di un'altra lunghezza?", "Sì. La lunghezza è quella del modello: sette segni per una parola di sette lettere. Senza modello, usa «Inizia con» e «Finisce con»."),
                 ("Cos'è una lettera fuori posto?", "È una lettera che è nella parola, ma non dove l'hai provata. Scrivila in quella posizione nella casella «Fuori posto»."),
                 ("Lo strumento conosce tutte le parole del gioco?", "No. Usa una lista di circa 97 000 parole italiane e delle loro forme. Qualcuna può mancare e il gioco può rifiutarne altre."),
                 ("Il mio testo viene salvato?", "No. Il calcolo avviene nel tuo browser.")]),
    ),
    prog=dict(
        prefixe="/it/anagrammi-di/", tool="/it/anagramma",
        titre="Anagrammi di {MOT}: {n} anagrammi e parole con queste lettere",
        desc="Anagrammi della parola {mot}: {liste}. E le parole più corte che si possono formare con le lettere {LETTRES}.",
        h1="Anagrammi di {MOT}",
        intro="La parola «{mot}» ha {k} lettere. Nella nostra lista ha {n_autres} con le stesse lettere: {liste}.",
        intro_un="La parola «{mot}» ha {k} lettere. Nella nostra lista ha un anagramma: {liste}.",
        tous="Tutte le parole formate con le stesse lettere", courts="Parole più corte con le lettere di {MOT}",
        courts_intro="Con una parte delle lettere di «{mot}» ({LETTRES}) si può scrivere anche:",
        de_lettres="Parole di {k} lettere ({n})", essayer="Prova con altre lettere", autres="Altri anagrammi",
        autres_intro="Parole della stessa lunghezza che hanno anagrammi:", fil="Anagramma", tool_nom="Risolutore di anagrammi",
        marqueur="{n} parole di {k} lettere",
    ),
    pied="Strumenti gratuiti per giocare con le parole: anagrammi, lettere e parole con le caselle vuote. Il calcolo avviene sul tuo dispositivo. Sito creato da <a href=\"https://dig16.fr/\">DIG16</a>.",
    attrib='Lista di parole: Wiktionary e FrequencyWords, licenza CC BY-SA 4.0. <a href="/mots/licence.txt">Dettagli</a>.',
    liens='<a href="/it">Divisione in sillabe</a> · <a href="/it/rimario">Rimario</a> · {compteurs}{mots}<a href="/it/note-legali">Note legali e privacy</a>',
)

# ======================================================================= ENGLISH
L["en"] = dict(
    lang="en", locale="en-US", og="en_US", os="Any", sur="Free tool · no sign-up", aria_nav="Tools",
    mot=["word", "words"], anagramme=["anagram", "anagrams"],
    ui=dict(
        chargement="Loading the word list…", consigne="Type some letters to see the results.",
        troisLettres="Type at least two letters.", aucun="No words found. Try a blank (?) or fewer conditions.",
        aucunExact="No word uses exactly these {k} letters.", resume="{n} from the letters: {lettres}",
        exact="Anagrams: {k}-letter words using every letter ({n})", deLettres="{k}-letter words ({n})",
        voirTout="Show all {n} words", erreur="Could not load the word list. Check your connection.",
        reessayer="Try again", premiers="Words found", resumeMotif="{n} match your search",
    ),
    champs=dict(
        lettres="Your letters", lettres_ph="listen, a?c?e, dormitory…",
        modele="Known word (_ for an unknown letter)", modele_ph="A_E__",
        mal="Letters in the word but in the wrong place (in the spot where they showed up)", mal_ph="_R___",
        contient="Letters the word contains", contient_ph="ET", exclut="Letters to rule out", exclut_ph="SLOM",
        debut="Starts with", fin="Ends with", exemple="Try an example", effacer="Clear",
    ),
    exemples=dict(anagramme="listen", lettres="aeilmnrst", motif=dict(modele="A_E__", mal="_R___", contient="", exclut="STL")),
    pages=dict(
        anagramme=dict(
            chemin="/en/anagram-solver", mode="anagramme",
            titre="Anagram Solver: find every anagram of a word or letters",
            desc="Type a word or some letters: anagrams show up instantly, then shorter words. Blank tile (?), 168,000 words. Free, no sign-up.",
            h1="Anagram Solver", chapo="Type a word or some letters. The anagrams appear right away, followed by the shorter words you can make with the same letters.",
            contenu="""<section>
<h2>How the anagram solver works</h2>
<p>Type a word or a string of letters. The tool first looks for words that use <strong>all</strong> of your letters: those are the anagrams. Then it lists the shorter words you can make from some of the letters, longest first.</p>
<h3>The blank tile</h3>
<p>A question mark stands for any letter. With <em class="ex">A?C?E</em> you get the five-letter words that contain A, C and E. You can use up to four blanks.</p>
<h3>Capitals and spaces</h3>
<p>They are ignored: “Listen” and “LISTEN” give the same result.</p>
<h3>A few examples</h3>
<table>
<tr><th>You type</th><th>Anagrams</th></tr>
<tr><td><em class="ex">listen</em></td><td>silent, enlist, tinsel, inlets</td></tr>
<tr><td><em class="ex">stone</em></td><td>notes, tones, onset</td></tr>
<tr><td><em class="ex">earth</em></td><td>heart, hater, rathe</td></tr>
<tr><td><em class="ex">night</em></td><td>thing</td></tr>
</table>
</section>
{liens_prog}""",
            faq=[("What is an anagram?", "An anagram is a word made by rearranging the letters of another word. “Silent” and “enlist” are anagrams of “listen”."),
                 ("Which word list does the tool use?", "The ENABLE word list: about 168,000 words, the kind used for word games, ranked from the most common to the rarest. It is not the official list of any particular game, so a word may be accepted by one game and not by another."),
                 ("How do I search with an unknown letter?", "Type a question mark in its place, for example A?C?E. You can use up to four."),
                 ("Do capital letters matter?", "No. The tool ignores capitals and spaces."),
                 ("Is my text stored?", "No. The work is done in your browser. Your letters are never sent anywhere.")]),
        lettres=dict(
            chemin="/en/word-unscrambler", mode="lettres",
            titre="Word Unscrambler: find every word you can make with your letters",
            desc="Enter your letters: every word you can make shows up, longest first. Blank tiles allowed, 168,000 words. Free, no sign-up.",
            h1="Word Unscrambler", chapo="Enter your letters, for example the ones in your game. Every word you can make appears, longest first.",
            contenu="""<section>
<h2>Find the words hidden in a set of letters</h2>
<p>Type the letters you have, in any order. The tool lists every word you can spell with some or all of them, using each letter only once.</p>
<p>The longest words come first. Inside each group, common words come before rare ones.</p>
<h3>With a blank tile</h3>
<p>If you do not know a letter, or you hold a blank tile, type a question mark (<em class="ex">?</em>). It stands for any letter, and you can use up to four.</p>
<p class="note">For the exact anagram of a word, use the <a href="/en/anagram-solver">anagram solver</a> instead.</p>
</section>
""",
            faq=[("Can I use a letter more than once?", "No. Each letter is used as many times as you typed it: if you typed a single A, the words contain only one A."),
                 ("How do I search with a blank tile?", "Type a question mark. It stands for any letter. You can use up to four."),
                 ("Where do the words come from?", "From the ENABLE word list: about 168,000 words used in word games, ranked from the most common to the rarest."),
                 ("Are there one-letter words?", "Results start at two letters."),
                 ("Is my text stored?", "No. The work is done in your browser.")]),
        motif=dict(
            chemin="/en/wordle-solver", mode="motif",
            titre="Wordle Solver: find the word from the letters you know",
            desc="Enter the green, yellow and grey letters from your Wordle game and see the words that still fit. Any word length. Free, no sign-up.",
            h1="Wordle Solver", chapo="Enter what you know: letters in the right place, letters in the wrong place and letters to rule out. The words that still fit appear below.",
            contenu="""<section>
<h2>How to fill in the boxes</h2>
<table>
<tr><th>Box</th><th>What to type</th></tr>
<tr><td class="n">Known word</td><td>The green letters, with an underscore for each unknown one: <em class="ex">A_E__</em>. The number of characters sets the word length: five for a five-letter word.</td></tr>
<tr><td class="n">Wrong place</td><td>A yellow letter in the spot where it showed up: <em class="ex">_R___</em> means “there is an R, but not in second place”.</td></tr>
<tr><td class="n">Contains</td><td>Letters that are in the word, without knowing where.</td></tr>
<tr><td class="n">Rule out</td><td>The grey letters, which are not in the word.</td></tr>
</table>
<p>Words are ranked from the most common to the rarest, so the first ones are the most likely.</p>
<p class="note">The list is large. It can suggest words Wordle does not accept, and leave out a few it does.</p>
</section>
""",
            faq=[("How do I find a five-letter word for Wordle?", "Type the first letter you know and underscores for the others, for example P____. Then add the green, yellow and grey letters as you play."),
                 ("Can I search for another word length?", "Yes. The length is the length of your pattern: seven characters for a seven-letter word. With no pattern, use “Starts with” and “Ends with”."),
                 ("What does “wrong place” mean?", "It is a yellow letter: it is in the word, but not where you tried it. Type it in that position in the “Wrong place” box."),
                 ("Does the tool know every Wordle word?", "No. It uses the ENABLE list of about 168,000 words, which is larger than Wordle's. It may suggest words the game refuses."),
                 ("Is my text stored?", "No. The work is done in your browser.")]),
    ),
    prog=dict(
        prefixe="/en/anagrams-of/", tool="/en/anagram-solver",
        titre="Anagrams of {MOT}: {n} anagrams and words made from these letters",
        desc="Anagrams of the word {mot}: {liste}. Plus the shorter words you can make with the letters {LETTRES}.",
        h1="Anagrams of {MOT}",
        intro="The word “{mot}” has {k} letters. In our list it has {n_autres} made from the same letters: {liste}.",
        intro_un="The word “{mot}” has {k} letters. In our list it has one anagram: {liste}.",
        tous="Every word made from the same letters", courts="Shorter words from the letters of {MOT}",
        courts_intro="With some of the letters of “{mot}” ({LETTRES}) you can also spell:",
        de_lettres="{k}-letter words ({n})", essayer="Try other letters", autres="More anagrams",
        autres_intro="Words of the same length that have anagrams:", fil="Anagrams", tool_nom="Anagram Solver",
        marqueur="{n} words of {k} letters",
    ),
    pied="Free tools to play with words: anagrams, letters and word patterns. The work is done on your device. Site made by <a href=\"https://dig16.fr/\">DIG16</a>.",
    attrib='Word list: ENABLE (public domain), ranked with FrequencyWords (CC BY-SA 4.0). <a href="/mots/licence.txt">Details</a>.',
    liens='<a href="/en">Syllable Counter</a> · <a href="/en/haiku-checker">Haiku Checker</a> · {compteurs}{mots}<a href="/en/legal">Legal notice and privacy</a>',
)

LICENCE = """Listes de mots du solveur d'anagrammes, des mots avec des lettres et des mots à trous (syllabeo.com)

Chaque liste est un fichier de données dérivé. Les quatre fichiers sont diffusés sous la licence Creative Commons
Attribution - Partage dans les mêmes conditions 4.0 International (CC BY-SA 4.0) : https://creativecommons.org/licenses/by-sa/4.0/deed.fr
Vous pouvez les copier et les adapter, à condition de citer les sources ci-dessous, d'indiquer les modifications
et de diffuser le résultat sous la même licence. Le code du site et ses textes ne sont pas concernés.

FRANÇAIS (/mots/fr.js)
  Source : Lexique 3.83, Boris New, Christophe Pallier, Marc Brysbaert, Ludovic Ferrand, http://www.lexique.org, CC BY-SA 4.0.
  Modifications : nettoyage (noms propres, mots étrangers, abréviations, mots injurieux écartés), un seul exemplaire de chaque
  écriture, classement du plus courant au plus rare d'après la tranche de fréquence de Lexique, mots de 2 à 15 lettres sans
  trait d'union ni apostrophe. Voir fr_rimes/LICENCE-DONNEES.txt pour le détail du nettoyage.

ESPAÑOL (/mots/es.js)
  Fuentes : FrequencyWords, de Hermit Dave (OpenSubtitles 2018), CC BY-SA 4.0, https://github.com/hermitdave/FrequencyWords ;
  filtro ortográfico : diccionario Hunspell es_ES del proyecto RLA-ES (GPL 3+ / LGPL 3+ / MPL 1.1+), usado solo para decidir
  qué formas se conservan. Modificaciones : limpieza (nombres propios, palabras extranjeras, abreviaturas, palabras groseras),
  palabras de 2 a 15 letras. Ver es_rimas/LICENCIA-DATOS.txt.

ITALIANO (/mots/it.js)
  Fonti : Wiktionary (en.wiktionary.org), estratto da kaikki.org con wiktextract, CC BY-SA 4.0 ; frequenze : FrequencyWords di
  Hermit Dave (OpenSubtitles 2018), CC BY-SA 4.0. Modifiche : pulizia (nomi propri, parole straniere, sigle, forme volgari),
  parole di 2-15 lettere. Vedi it_rime/LICENZA-DATI.txt.

ENGLISH (/mots/en.js)
  Sources: the ENABLE word list (public domain), https://github.com/dolph/dictionary ; ranking: FrequencyWords by Hermit Dave
  (OpenSubtitles 2018), CC BY-SA 4.0. Changes: words of 2 to 15 letters, ordered from the most common to the rarest.
"""


# Allemand et portugais : textes écrits dans langue_de.py / langue_pt.py
import langues as _lg
for _c, _L in _lg.PLUS.items():
    L[_c] = _L["mots"]
    AIDE_JOKER[_c] = _L["aide_joker"]
LICENCE = LICENCE.replace("Les quatre fichiers", "Les six fichiers") + "\n" + "\n".join(_L["licence"].strip("\n") + "\n" for _L in _lg.PLUS.values())
