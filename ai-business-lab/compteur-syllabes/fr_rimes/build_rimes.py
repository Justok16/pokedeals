"""Pages françaises du dictionnaire de rimes. Appelé par build.py :

    sys.path.insert(0, "fr_rimes"); import build_rimes
    urls += build_rimes.construire(BASE, css, favicon)

Écrit site/dictionnaire-de-rimes.html, site/rime-avec/<mot>.html, et copie rimes_dict.js (le lexique, chargé par
l'outil après l'affichage de la page) et sa licence à la racine de site/. Renvoie les adresses à indexer.
"""
import hashlib, json, os, shutil, sys, unicodedata
from html import escape
from urllib.parse import quote
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))
try:
    import langues
except ImportError:                      # utilisé seul, hors du dossier du site
    langues = None

OUTIL = "/dictionnaire-de-rimes"
NAV = langues.NAVS["fr"] if langues else [("/", "Syllabes"), ("/haiku", "Haïku"), ("/alexandrin", "Alexandrin"), ("/compteur-de-pieds", "Pieds"), (OUTIL, "Rimes")]
CARTES = {
 "/": ("Compteur de syllabes", "Mot, vers ou texte entier, ligne par ligne."),
 "/haiku": ("Vérificateur de haïku", "Contrôle les trois lignes : 5, 7 et 5 syllabes."),
 "/alexandrin": ("Vérificateur d'alexandrin", "Contrôle les 12 syllabes de chaque vers."),
 "/compteur-de-pieds": ("Compteur de pieds", "Pour mesurer un poème, une chanson ou un rap."),
}
# Mots les plus demandés en poésie, chanson et rap : une page « rime avec » chacun (si elle a assez de rimes).
MOTS = """amour coeur vie nuit jour toi moi temps mort rêve ciel mer soleil lune étoile fleur rose yeux larme peur
bonheur douleur espoir liberté monde âme feu vent terre enfant mère père frère soeur ami amitié femme homme
fille maison chemin voyage silence souvenir histoire musique chanson argent guerre paix rue ville passion
émotion pensée beauté vérité tristesse tendresse joie haine colère folie envie désir plaisir sourire visage main
corps sang voix mot noir blanc bleu rouge or hiver été printemps automne matin soir demain toujours jamais
encore ailleurs adieu noël famille oiseau arbre pluie neige montagne océan rivière lumière ombre flamme
espérance enfance absence chance danse destin chagrin ange rime poème poésie baiser heureux belle beau fou roi
reine""".split()
MIN_RIMES = 15            # une page n'existe qu'avec au moins 15 rimes suffisantes ou riches
PAR_GROUPE = {"riche": 40, "suffisante": 40, "pauvre": 24}
# Après les mots choisis à la main : les mots les plus courants de mots/listes/fr.txt, un seul par rime qui n'a pas encore
# de page (deux mots de même rime donneraient presque la même page), toujours avec au moins MIN_RIMES rimes.
MAX_PAGES = 300
RANG_AUTO = 12000
PAR_GROUPE_AUTO = {"riche": 30, "suffisante": 30, "pauvre": 16}
VOISINES = 24             # liens « autres rimes » sur une page (la liste complète est sur la page du dictionnaire)
POIDS_MAX = 24000         # octets : au-delà, les listes de la page sont raccourcies

CSS_RIMES = """
.saisie .ligne{display:flex;gap:8px}
input[type=search]{flex:1;min-width:0;border:1.5px solid var(--trait);border-radius:12px;padding:11px 14px;background:var(--fond);color:var(--encre);font:22px/1.3 Georgia,"Times New Roman",serif;-webkit-appearance:none;appearance:none}
input[type=search]:focus{outline:3px solid color-mix(in srgb,var(--accent) 45%,transparent);outline-offset:1px}
button.go{background:var(--accent2);border-color:var(--accent2);color:var(--fond);white-space:nowrap;padding:8px 18px}
button.go:hover{background:var(--accent);border-color:var(--accent);color:var(--fond)}
.etat{color:var(--doux);font-size:15px;margin:16px 0 0}
.etat[hidden]{display:none}
.etat.charge{display:flex;align-items:center;gap:10px}
.etat.charge::before{content:"";width:18px;height:18px;border-radius:50%;border:3px solid var(--trait);border-top-color:var(--accent);animation:tourne .8s linear infinite;flex:none}
@keyframes tourne{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.etat.charge::before{animation:none}}
#fiche:not(:empty){margin-top:16px;padding-top:14px;border-top:1px dashed var(--trait)}
.deux{font-size:14px;color:var(--doux);margin:0 0 8px}
.prononciation{display:block;width:100%;text-align:left;font:inherit;font-size:16px;font-weight:400;border-radius:12px;padding:0;border:0;margin:0 0 4px;color:var(--encre);line-height:1.5}
button.prononciation{border:1.5px solid var(--trait);padding:9px 12px;margin-bottom:8px}
button.prononciation:hover{color:var(--encre);border-color:var(--accent)}
button.prononciation.actif{border-color:var(--accent2);background:var(--puce)}
.prononciation strong{font-family:Georgia,serif;font-size:21px;margin-right:8px}
.prononciation .cat{display:inline-block;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--accent);margin-right:8px}
.prononciation .infos{display:block;color:var(--doux);font-size:15px}
.prononciation .infos b{color:var(--encre);font-family:Georgia,serif;font-size:17px}
.api{font-family:"Segoe UI","Noto Sans","DejaVu Sans",system-ui,sans-serif;white-space:nowrap}
.note.approx{margin:10px 0 0;font-size:15px}
.bilan{margin:14px 0 0;font-size:15px;color:var(--doux)}
.qual{margin-top:20px}
.qual h3{font-family:Georgia,"Times New Roman",serif;font-size:22px;margin:0;display:flex;align-items:baseline;gap:10px}
.qual .compte{font:700 13px system-ui,sans-serif;color:var(--fond);background:var(--accent2);border-radius:999px;padding:2px 9px;font-variant-numeric:tabular-nums}
.qual.suffisante .compte{background:var(--doux)}
.qual.pauvre .compte{background:var(--puce);color:var(--doux)}
.qual .def{color:var(--doux);font-size:14px;margin:2px 0 6px}
.gr{display:grid;grid-template-columns:88px 1fr;gap:10px;padding:10px 0;border-top:1px solid var(--trait)}
.gr .nb{font-size:13px;font-weight:700;color:var(--doux);padding-top:6px;white-space:nowrap}
.liste{display:flex;flex-wrap:wrap;gap:6px;min-width:0;margin:0;padding:0;list-style:none}
.liste a,.liste li{font-family:Georgia,"Times New Roman",serif;font-size:17px;line-height:1.35;text-decoration:none;color:var(--encre);background:var(--puce);border-radius:8px;padding:4px 10px;overflow-wrap:anywhere}
.liste a:hover{background:var(--accent2);color:var(--fond)}
.liste li a{background:none;padding:0;border-radius:0;text-decoration:underline;text-decoration-color:var(--accent);text-underline-offset:3px}
.liste li a:hover{background:none;color:var(--accent)}
.liste small{font:12px system-ui,sans-serif;color:var(--doux)}
.liste a:hover small{color:inherit}
button.plus{font-size:13px;padding:4px 11px}
.fil{font-size:14px;color:var(--doux);margin:0 0 14px}
.fil a{color:var(--doux)}
.carte-mot{background:var(--carte);border:1px solid var(--trait);border-radius:18px;padding:16px;box-shadow:0 10px 30px -22px rgba(20,25,40,.5)}
.carte-mot .prononciation{margin:0 0 12px}
.suite{font-size:15px;color:var(--doux);margin:8px 0 0}
.mots-cherches{display:flex;flex-wrap:wrap;gap:6px 14px;list-style:none;padding:0;margin:8px 0 0;font-size:16px}
blockquote .r{font:700 12px system-ui,sans-serif;color:var(--accent);margin-left:8px;letter-spacing:.04em}
.source{font-size:14px;color:var(--doux)}
.source{margin-top:18px}
@media (max-width:520px){.outil .reglages{grid-template-columns:1fr 1fr;gap:8px}.outil .reglages select{padding:10px 6px;text-overflow:ellipsis}.gr{grid-template-columns:1fr;gap:4px}.gr .nb{padding-top:0}.liste a,.liste li{padding:6px 11px}input[type=search]{font-size:20px}}
"""

BLOC_OUTIL = """<section class="outil" aria-label="Dictionnaire de rimes">
  <form class="saisie" id="form" action="/dictionnaire-de-rimes" method="get" role="search">
    <label class="champ" for="mot">Votre mot</label>
    <div class="ligne">
      <input type="search" id="mot" name="mot" maxlength="60" spellcheck="false" autocomplete="off" autocapitalize="none" autocorrect="off" enterkeyhint="search" placeholder="amour, liberté, nuit…">
      <button type="submit" class="go">Chercher</button>
    </div>
  </form>
  <div class="reglages">
    <div>
      <label class="champ" for="genre">Genre de la rime</label>
      <select id="genre">
        <option value="">Toutes les rimes</option>
        <option value="m">Rimes masculines (sans e muet final)</option>
        <option value="f">Rimes féminines (e muet final)</option>
      </select>
    </div>
    <div>
      <label class="champ" for="cat">Type de mot</label>
      <select id="cat">
        <option value="0">Tous les mots</option>
        <option value="1">Noms</option>
        <option value="2">Verbes</option>
        <option value="4">Adjectifs</option>
      </select>
    </div>
  </div>
  <p class="etat" id="etat" role="status">Tapez un mot : ses rimes s'affichent ici, des plus riches aux plus pauvres.</p>
  <div id="fiche"></div>
  <div id="resultats"></div>
  <div class="boutons">
    <button type="button" data-ex="amour">amour</button>
    <button type="button" data-ex="liberté">liberté</button>
    <button type="button" data-ex="cœur">cœur</button>
    <button type="button" data-ex="couvent">couvent</button>
    <button type="button" id="effacer">Effacer</button>
  </div>
  <noscript><p class="vide">Cet outil a besoin de JavaScript. Les pages « rime avec » ci-dessous fonctionnent sans.</p></noscript>
</section>"""

CONTENU = """<section>
<h2>Comment lire les résultats</h2>
<p>Tapez un mot : le dictionnaire cherche, parmi {N} mots et formes du français, tous ceux qui se terminent par les mêmes sons. Il compare les prononciations, pas les lettres. Les rimes sont rangées de la plus riche à la plus pauvre, puis par nombre de syllabes, les mots les plus courants en premier.</p>
<p>Pour le mot tapé, l'outil indique ses sons de fin, son nombre de syllabes et le genre de sa rime, masculine ou féminine. Deux menus permettent de ne garder que les rimes d'un genre, ou seulement les noms, les verbes ou les adjectifs.</p>
</section>
<section>
<h2>Rime pauvre, rime suffisante, rime riche</h2>
<p>La qualité d'une rime dépend du nombre de sons que deux mots ont en commun à la fin. On compte les sons que l'on entend, pas les lettres : <em class="ex">eau</em> s'écrit avec trois lettres mais ne fait qu'un son.</p>
<table>
<thead><tr><th>Rime</th><th>Sons communs</th><th>Exemples</th></tr></thead>
<tbody>
<tr><td><strong>Pauvre</strong></td><td class="n">1</td><td><em class="ex">vie</em> et <em class="ex">nuit</em> (le son <em class="ex">i</em>), <em class="ex">feu</em> et <em class="ex">bleu</em> (le son <em class="ex">eu</em>)</td></tr>
<tr><td><strong>Suffisante</strong></td><td class="n">2</td><td><em class="ex">amour</em> et <em class="ex">toujours</em> (<em class="ex">ou</em> + <em class="ex">r</em>), <em class="ex">mer</em> et <em class="ex">fer</em> (<em class="ex">è</em> + <em class="ex">r</em>)</td></tr>
<tr><td><strong>Riche</strong></td><td class="n">3 ou plus</td><td><em class="ex">maison</em> et <em class="ex">raison</em> (<em class="ex">è</em> + <em class="ex">z</em> + <em class="ex">on</em>), <em class="ex">cheval</em> et <em class="ex">rival</em> (<em class="ex">v</em> + <em class="ex">a</em> + <em class="ex">l</em>)</td></tr>
</tbody>
</table>
<p>Une rime pauvre ne repose que sur la voyelle finale. Elle n'est donc possible qu'entre des mots qui finissent par un son de voyelle. Deux mots terminés par une consonne prononcée, comme <em class="ex">mer</em> et <em class="ex">fer</em>, partagent déjà deux sons : leur rime est au moins suffisante.</p>
<p class="note">Ce décompte en sons est celui que l'on enseigne aujourd'hui à l'école. Des traités plus anciens définissent la rime riche autrement, par la consonne qui précède la voyelle. Les deux façons de compter donnent le plus souvent le même classement.</p>
</section>
<section>
<h2>Rimes masculines et rimes féminines</h2>
<p>Une rime est <strong>féminine</strong> quand le mot se termine par un <em class="ex">e</em> muet : <em class="ex">rose</em>, <em class="ex">étoiles</em>, <em class="ex">ils chantent</em>. Toutes les autres rimes sont <strong>masculines</strong> : <em class="ex">amour</em>, <em class="ex">liberté</em>, <em class="ex">nuit</em>.</p>
<p>Ce genre n'a rien à voir avec le genre grammatical du mot. <em class="ex">La mer</em> est un nom féminin qui donne une rime masculine. <em class="ex">Un arbre</em> est un nom masculin qui donne une rime féminine.</p>
<h3>La règle de l'alternance</h3>
<p>Depuis le XVI<sup>e</sup> siècle, les poètes français font alterner les rimes masculines et les rimes féminines. La règle s'est imposée à l'époque classique. Baudelaire la respecte encore dans <em class="ex">L'Albatros</em> :</p>
<blockquote>Souvent, pour s'amuser, les hommes d'équipage<span class="r">féminine</span><br>Prennent des albatros, vastes oiseaux des mers,<span class="r">masculine</span><br>Qui suivent, indolents compagnons de voyage,<span class="r">féminine</span><br>Le navire glissant sur les gouffres amers.<span class="r">masculine</span><cite>Charles Baudelaire, L'Albatros, Les Fleurs du mal (1861)</cite></blockquote>
<p>Dans la poésie classique, une rime masculine ne répond jamais à une rime féminine. <em class="ex">Mer</em> et <em class="ex">mère</em> se prononcent de la même façon, mais un poète classique ne les fait pas rimer ensemble. Le menu « Genre de la rime » sert à cela.</p>
<p class="note">Les verbes en <em class="ex">-aient</em> (<em class="ex">ils chantaient</em>) comptent pour des rimes masculines, comme le veut l'usage classique. Les autres verbes en <em class="ex">-ent</em> (<em class="ex">ils chantent</em>) donnent des rimes féminines.</p>
</section>
<section>
<h2>Rimes plates, croisées, embrassées</h2>
<p>La disposition des rimes dans la strophe porte un nom. On la note avec des lettres : les vers qui riment ensemble reçoivent la même lettre.</p>
<h3>Rimes plates (ou suivies) : AABB</h3>
<p>Les vers riment deux par deux. C'est la disposition du théâtre classique et de beaucoup de fables.</p>
<blockquote>La Cigale, ayant chanté<span class="r">A</span><br>Tout l'été,<span class="r">A</span><br>Se trouva fort dépourvue<span class="r">B</span><br>Quand la bise fut venue.<span class="r">B</span><cite>Jean de La Fontaine, La Cigale et la Fourmi, Fables (1668)</cite></blockquote>
<h3>Rimes croisées (ou alternées) : ABAB</h3>
<p>Le premier vers rime avec le troisième, le deuxième avec le quatrième.</p>
<blockquote>Demain, dès l'aube, à l'heure où blanchit la campagne,<span class="r">A</span><br>Je partirai. Vois-tu, je sais que tu m'attends.<span class="r">B</span><br>J'irai par la forêt, j'irai par la montagne.<span class="r">A</span><br>Je ne puis demeurer loin de toi plus longtemps.<span class="r">B</span><cite>Victor Hugo, Demain, dès l'aube…, Les Contemplations (1856)</cite></blockquote>
<h3>Rimes embrassées : ABBA</h3>
<p>Deux vers qui riment sont encadrés par deux autres vers qui riment entre eux. C'est la disposition des quatrains du sonnet.</p>
<blockquote>Je fais souvent ce rêve étrange et pénétrant<span class="r">A</span><br>D'une femme inconnue, et que j'aime, et qui m'aime,<span class="r">B</span><br>Et qui n'est, chaque fois, ni tout à fait la même<span class="r">B</span><br>Ni tout à fait une autre, et m'aime et me comprend.<span class="r">A</span><cite>Paul Verlaine, Mon rêve familier, Poèmes saturniens (1866)</cite></blockquote>
</section>
<section>
<h2>Rime pour l'oreille, rime pour l'œil</h2>
<p>La rime est une affaire de sons. <em class="ex">Vert</em>, <em class="ex">verre</em>, <em class="ex">ver</em> et <em class="ex">vers</em> s'écrivent de quatre façons et riment parfaitement. À l'inverse, <em class="ex">un couvent</em> et <em class="ex">elles couvent</em> s'écrivent de la même façon et ne riment pas : le premier se termine par le son <em class="ex">an</em>, le second par le son <em class="ex">ouv</em>. Pour ces mots à deux prononciations, le dictionnaire affiche les deux et vous laisse choisir.</p>
<p>On appelle <strong>rime pour l'œil</strong> une rime qui ne tient que par l'écriture. La plus connue est la « rime normande », fréquente au XVII<sup>e</sup> siècle : elle associe un verbe en <em class="ex">-er</em>, comme <em class="ex">aimer</em>, à un mot où le <em class="ex">r</em> s'entend, comme <em class="ex">mer</em> ou <em class="ex">enfer</em>.</p>
<p>Les poètes classiques s'imposaient aussi une contrainte d'écriture : un mot terminé par <em class="ex">s</em>, <em class="ex">x</em> ou <em class="ex">z</em> ne rimait qu'avec un autre mot terminé par l'une de ces lettres. <em class="ex">Amour</em> et <em class="ex">toujours</em> riment très bien à l'oreille, mais un poète classique évitait cette rime. La chanson et le rap ne suivent plus cette règle : seule l'oreille compte.</p>
</section>
<section>
<h2>D'où viennent les prononciations</h2>
<p>Chaque mot est rangé d'après sa prononciation dans Lexique 3.83, une base de données du français construite par des chercheurs en psycholinguistique. Elle donne aussi la fréquence des mots dans les livres et les sous-titres de films, qui sert ici à placer les mots courants en tête.</p>
<p>Le dictionnaire suit la prononciation de référence. Il distingue donc <em class="ex">é</em> et <em class="ex">è</em> (<em class="ex">aimé</em> et <em class="ex">aimait</em>), <em class="ex">o</em> fermé et <em class="ex">o</em> ouvert (<em class="ex">paume</em> et <em class="ex">pomme</em>), <em class="ex">in</em> et <em class="ex">un</em> (<em class="ex">brin</em> et <em class="ex">brun</em>). Dans beaucoup de régions, ces sons se confondent : votre oreille a le dernier mot.</p>
<p class="source">Données de prononciation : <a href="http://www.lexique.org" rel="nofollow">Lexique 3.83</a> (Boris New, Christophe Pallier, Marc Brysbaert, Ludovic Ferrand), licence <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="nofollow license">CC BY-SA 4.0</a>. Le fichier de données dérivé est diffusé sous la même licence : <a href="/rimes-licence.txt">attribution et liste des modifications</a>.</p>
</section>
"""

FAQ_RIMES = [
 ("Qu'est-ce qu'une rime riche ?", "Une rime est riche quand deux mots ont au moins trois sons en commun à la fin : <em class=\"ex\">maison</em> et <em class=\"ex\">raison</em>, <em class=\"ex\">cheval</em> et <em class=\"ex\">rival</em>. Avec deux sons communs, la rime est suffisante. Avec un seul, elle est pauvre."),
 ("Quelle différence entre une rime masculine et une rime féminine ?", "Une rime féminine se termine par un <em class=\"ex\">e</em> muet : <em class=\"ex\">rose</em>, <em class=\"ex\">lune</em>, <em class=\"ex\">ils chantent</em>. Toutes les autres sont masculines : <em class=\"ex\">amour</em>, <em class=\"ex\">matin</em>, <em class=\"ex\">beauté</em>. Le genre grammatical du mot ne compte pas."),
 ("« Vert » et « verre » riment-ils ?", "Oui. La rime se juge à l'oreille. <em class=\"ex\">Vert</em>, <em class=\"ex\">verre</em>, <em class=\"ex\">ver</em> et <em class=\"ex\">vers</em> se prononcent de la même façon : ils riment, même si leur écriture diffère."),
 ("Quelle différence entre une rime et une assonance ?", "Dans une rime, la dernière voyelle prononcée et tous les sons qui la suivent sont les mêmes : <em class=\"ex\">belle</em> et <em class=\"ex\">elle</em>. Dans une assonance, seule cette voyelle est la même et les consonnes qui suivent changent : <em class=\"ex\">belle</em> et <em class=\"ex\">rêve</em>. Les chansons et le rap utilisent souvent des assonances."),
 ("Que se passe-t-il si mon mot n'est pas dans le dictionnaire ?", "L'outil propose des rimes approchées. Il devine la prononciation d'après les mots connus qui ont les mêmes dernières lettres, et il vous le signale clairement. Ce cas concerne surtout les noms propres, les mots très récents et les fautes de frappe."),
 ("Comment trouver une bonne rime pour une chanson ou un rap ?", "Regardez d'abord les rimes riches et suffisantes : elles s'entendent mieux. Choisissez ensuite un mot qui a le même nombre de syllabes que celui auquel il répond, pour garder le rythme. Les mots sont classés par nombre de syllabes pour cela."),
 ("Mes recherches sont-elles enregistrées ?", "Non. Le dictionnaire est téléchargé une fois, puis la recherche se fait dans votre navigateur. Les mots que vous tapez ne sont envoyés nulle part."),
]

VOY = "aiyuoOeE3295146"
B36 = "0123456789abcdefghijklmnopqrstuvwxyz"
LIS = {"a": "a", "i": "i", "y": "u", "u": "ou", "o": "o", "O": "o", "e": "é", "E": "è", "3": "e", "2": "eu", "9": "eu", "5": "in", "1": "un",
       "4": "an", "6": "on", "j": "y", "8": "u", "w": "ou", "S": "ch", "Z": "j", "N": "gn", "R": "r", "G": "ng"}
API = {"O": "ɔ", "E": "ɛ", "3": "ə", "2": "ø", "9": "œ", "5": "ɛ̃", "1": "œ̃", "4": "ɑ̃", "6": "ɔ̃", "8": "ɥ", "g": "ɡ", "S": "ʃ", "Z": "ʒ",
       "N": "ɲ", "R": "ʁ", "G": "ŋ"}
NOMS_QUALITE = {"riche": ("Rimes riches", "3 sons communs ou plus"), "suffisante": ("Rimes suffisantes", "2 sons communs"),
                "pauvre": ("Rimes pauvres", "1 son commun : la voyelle finale")}


class _Texte(HTMLParser):
    def __init__(self):
        super().__init__(); self.morceaux = []
    def handle_data(self, d):
        self.morceaux.append(d)


def texte_seul(t):
    p = _Texte(); p.feed(t); p.close()
    return "".join(p.morceaux)


def typo(t):
    """Espaces insécables de la typographie française (texte éditorial uniquement)."""
    return (t.replace("« ", "« ").replace(" »", " »").replace(" :", " :")
             .replace(" ;", " ;").replace(" ?", " ?").replace(" !", " !"))


def nombre(n):
    return f"{n:,}".replace(",", " ")


def pluriel(n, s, p):
    return nombre(n) + " " + (p if n > 1 else s)


def ligature(m):
    """« coeur » → « cœur » pour l'affichage (même règle que dans rimes.js)."""
    for a, b in (("oeu", "œu"), ("oeil", "œil"), ("foet", "fœt")):
        m = m.replace(a, b)
    if m.startswith("oe") and len(m) > 2 and m[2] in "sdcnt":
        m = "œ" + m[2:]
    return m


def adresse(mot):
    """« étoile » → « etoile » : nom de la page, sans accent."""
    s = unicodedata.normalize("NFD", mot)
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


# ---------------------------------------------------------------- moteur (même calcul que rimes.js)
def debut_rime(q):
    schwa = -1
    for i in range(len(q) - 1, -1, -1):
        if q[i] == "3":
            if schwa < 0:
                schwa = i
        elif q[i] in VOY:
            return i
    return max(schwa, 0)


def fin_affichee(q):
    """La rime, précédée de sa semi-voyelle s'il y en a une (« oi » de roi, « ui » de nuit)."""
    d = debut_rime(q)
    s = q[d - 1] if d > 0 else ""
    semi = s in ("w", "8") or (s == "j" and (d == 1 or q[d - 2] not in VOY))      # pas le y de « voyage »
    return q[d - 1 if semi else d:]


def sons_communs(a, b):
    n = 0
    while n < len(a) and n < len(b) and a[-1 - n] == b[-1 - n]:
        n += 1
    return n


def lisible(r):
    s, i = "", 0
    while i < len(r):
        c = r[i]; suiv = r[i + 1] if i + 1 < len(r) else ""
        if c == "w" and suiv == "a": s += "oi"; i += 1
        elif c == "w" and suiv == "5": s += "oin"; i += 1
        elif c == "8" and suiv == "i": s += "ui"; i += 1
        elif c == "j" and suiv and suiv in VOY: s += "i"
        elif c == "j": s += "lle" if i > 0 and r[i - 1] == "i" else "il"
        elif c == "g" and suiv and suiv in "ieE": s += "gu"
        elif c == "k" and suiv and suiv in "ieE": s += "qu"
        elif c in "nm" and i > 0 and r[i - 1] in "aiyuoOeE29" and not suiv: s += c + "e"
        else: s += LIS.get(c, c)
        i += 1
    return s


def phonetique(r):
    return "".join(API.get(c, c) for c in r)


class Lexique:
    def __init__(self, chemin):
        js = open(chemin, encoding="utf-8").read()
        a = js.index("var d=") + 6
        b = js.index(";if(typeof module")
        d = json.loads(js[a:b])
        self.total = d["mots"]
        self.mots, prec = [], ""
        for x in d["o"].split(";"):
            m = prec[:B36.index(x[0])] + x[1:]
            self.mots.append(m); prec = m
        self.q = d["q"].split(";")
        self.n = [int(c) for c in d["n"]]
        self.c = [B36.index(c) for c in d["c"]]
        self.f = [B36.index(c) for c in d["f"]]
        self.par_mot, self.par_rime = {}, {}
        for i, m in enumerate(self.mots):
            self.par_mot.setdefault(m, []).append(i)
            self.par_rime.setdefault(self.q[i][debut_rime(self.q[i]):], []).append(i)

    def variantes(self, mot):
        l = sorted(self.par_mot.get(mot, []), key=lambda i: self.f[i])
        return [dict(mot=mot, q=self.q[i], rime=self.q[i][debut_rime(self.q[i]):], n=self.n[i], cat=self.c[i] & 15, fem=bool(self.c[i] & 16)) for i in l]

    def rimes(self, v):
        out, vu = {"riche": [], "suffisante": [], "pauvre": []}, {}
        for i in self.par_rime.get(v["rime"], []):
            m = self.mots[i]
            if m == v["mot"]:
                continue
            s = sons_communs(v["q"], self.q[i])
            if m in vu and vu[m]["sons"] >= s:
                continue
            vu[m] = dict(mot=m, n=self.n[i], tr=self.f[i], sons=s, fem=bool(self.c[i] & 16), cat=self.c[i] & 15)
        for e in vu.values():
            out["riche" if e["sons"] >= 3 else "suffisante" if e["sons"] == 2 else "pauvre"].append(e)
        for l in out.values():
            l.sort(key=lambda e: (e["n"], e["tr"], e["mot"]))
        return out


# ---------------------------------------------------------------- pages
def construire(BASE, css, favicon, dossier="site"):
    BASE = BASE.rstrip("/")
    lex = Lexique(os.path.join(ICI, "rimes_dict.js"))
    moteur_syllabes = open(os.path.join(ICI, "..", "syllabes.js"), encoding="utf-8").read()
    moteur = open(os.path.join(ICI, "rimes.js"), encoding="utf-8").read()
    interface = open(os.path.join(ICI, "interface_rimes.js"), encoding="utf-8").read()
    os.makedirs(os.path.join(dossier, "rime-avec"), exist_ok=True)
    shutil.copyfile(os.path.join(ICI, "rimes_dict.js"), os.path.join(dossier, "rimes_dict.js"))
    shutil.copyfile(os.path.join(ICI, "LICENCE-DONNEES.txt"), os.path.join(dossier, "rimes-licence.txt"))
    # l'adresse change quand le lexique change : le navigateur ne garde jamais une ancienne copie
    version = hashlib.sha256(open(os.path.join(ICI, "rimes_dict.js"), "rb").read()).hexdigest()[:10]
    dict_url = "/rimes_dict.js?v=" + version

    def page(p, corps, ld, donnees="", par_mot=False):
        # par_mot : page « rime avec … ». Le style du site vient de /commun.css (en cache) et le menu est le menu léger.
        canon = BASE + p["chemin"]
        style = langues.style_mot(CSS_RIMES) if par_mot and langues else "<style>%s%s</style>" % (css, CSS_RIMES)
        nav = langues.menu_leger("fr", p["chemin"]) if par_mot and langues else langues.menu("fr", p["chemin"]) if langues else '<nav class="outils" aria-label="Outils">' + "".join(
            f'<a href="{c}"' + (' aria-current="page"' if c == p["chemin"] else "") + f">{n}</a>" for c, n in NAV) + "</nav>"
        titre, desc = escape(typo(p["titre"])), escape(typo(p["desc"]))
        return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["chemin"]) if langues else ""}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Syllabeo">
<meta property="og:title" content="{titre}">
{"" if par_mot else '<meta property="og:description" content="%s">' % desc}
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
{style}
</head>
<body{donnees}>
<div class="page">
{langues.selecteur("fr", p["chemin"]) if langues else ""}
<header>
  <p class="sur">Outil gratuit · sans inscription</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{typo(p["chapo"])}</p>
</header>
{nav}
<main>
{corps}
</main>
<footer>
  <p>Outils gratuits pour compter les syllabes en français. Le calcul se fait sur votre appareil. Site créé par <a href="https://dig16.fr/">DIG16</a>, sites internet pour artisans et commerçants.</p>
  <p><a href="/">Compteur de syllabes</a> · <a href="/haiku">Haïku</a> · <a href="/alexandrin">Alexandrin</a> · <a href="/compteur-de-pieds">Compteur de pieds</a> · <a href="/dictionnaire-de-rimes">Dictionnaire de rimes</a> · {langues.PIED_COMPTEURS["fr"] if langues else ""}<a href="/mentions-legales">Mentions légales et confidentialité</a> · <a href="/es" hreflang="es" lang="es">Español</a> · <a href="/it" hreflang="it" lang="it">Italiano</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""

    def json_ld(graph):
        return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/") + "</script>"

    # ---- pages « rime avec » : on calcule d'abord toutes les fiches pour pouvoir lier les pages entre elles
    fiches = []
    for mot in MOTS:
        vs = lex.variantes(mot)
        if not vs:
            continue
        r = lex.rimes(vs[0])
        if len(r["riche"]) + len(r["suffisante"]) < MIN_RIMES:
            continue
        fiches.append(dict(mot=mot, aff=ligature(mot), chemin="/rime-avec/" + adresse(mot), v=vs[0], autres=vs[1:], r=r, auto=False))
    racine = os.path.dirname(ICI)
    exclus = set(json.load(open(os.path.join(racine, "syllabes_mots", "exclus.json"), encoding="utf-8"))["fr"])
    rimes_vues, adresses = {f["v"]["rime"] for f in fiches}, {adresse(f["mot"]) for f in fiches}
    for mot in open(os.path.join(racine, "mots", "listes", "fr.txt"), encoding="utf-8").read().split()[:RANG_AUTO]:
        if len(fiches) >= MAX_PAGES:
            break
        if len(mot) < 3 or not mot.isalpha() or mot in exclus or adresse(mot) in adresses:
            continue
        vs = lex.variantes(mot)
        if len(vs) != 1 or vs[0]["rime"] in rimes_vues:          # pas de mot à deux prononciations
            continue
        r = lex.rimes(vs[0])
        if len(r["riche"]) + len(r["suffisante"]) < MIN_RIMES:
            continue
        rimes_vues.add(vs[0]["rime"]); adresses.add(adresse(mot))
        fiches.append(dict(mot=mot, aff=ligature(mot), chemin="/rime-avec/" + adresse(mot), v=vs[0], autres=[], r=r, auto=True))
    avec_page = {f["mot"]: f["chemin"] for f in fiches}
    if langues:
        langues.RIMES["fr"] = dict(avec_page)
    tri_fiches = sorted(fiches, key=lambda f: adresse(f["mot"]))
    cherches = '<ul class="mots-cherches">' + "".join(f'<li><a href="{f["chemin"]}">{f["aff"]}</a></li>' for f in tri_fiches) + "</ul>"

    def puce(e, courant):
        m = ligature(e["mot"])
        if e["mot"] in avec_page and e["mot"] != courant:
            return f'<li><a href="{avec_page[e["mot"]]}">{m}</a></li>'
        return f"<li>{m}</li>"

    def bloc_qualite(f, q, echelle=1.0):
        liste = f["r"][q]
        if not liste:
            return ""
        nom, definition = NOMS_QUALITE[q]
        h = f'<section class="qual {q}">\n<h3>{nom} avec {f["aff"]} <span class="compte">{nombre(len(liste))}</span></h3>\n<p class="def">{typo(definition)}</p>\n'
        groupes = {}
        for e in liste:
            groupes.setdefault(min(e["n"], 5), []).append(e)
        for n in sorted(groupes):
            es = groupes[n]
            titre = "5 syllabes et plus" if n == 5 else pluriel(n, "syllabe", "syllabes")
            montres = es[:max(6, int((PAR_GROUPE_AUTO if f["auto"] else PAR_GROUPE)[q] * echelle))]
            reste = len(es) - len(montres)
            h += f'<div class="gr"><div class="nb">{titre}</div><ul class="liste">' + "".join(puce(e, f["mot"]) for e in montres) + "</ul></div>\n"
            if reste:
                h += f'<p class="suite">… et {pluriel(reste, "autre rime", "autres rimes")} de {titre} dans le <a href="{OUTIL}?mot={quote(f["mot"])}">dictionnaire de rimes</a>.</p>\n'
        return h + "</section>\n"

    def page_mot(f, echelle=1.0):
        v, r, mot, aff = f["v"], f["r"], f["mot"], f["aff"]
        son, api = lisible(fin_affichee(v["q"])), phonetique(fin_affichee(v["q"]))
        n_r, n_s, n_p = len(r["riche"]), len(r["suffisante"]), len(r["pauvre"])
        meilleurs = sorted(r["riche"] + r["suffisante"], key=lambda e: (e["tr"], -e["sons"], e["mot"]))
        exemples = [ligature(e["mot"]) for e in meilleurs if "-" not in e["mot"]][:4]
        genre = "féminine" if v["fem"] else "masculine"
        p = dict(chemin=f["chemin"],
                 titre=f"Rime avec {aff} : {nombre(n_r + n_s)} rimes en « {son} » (riches et suffisantes)",
                 desc=f"Quel mot rime avec « {aff} » ? {', '.join(exemples)}… {pluriel(n_r, 'rime riche', 'rimes riches')} et {pluriel(n_s, 'suffisante', 'suffisantes')}, classées par qualité et par nombre de syllabes.",
                 h1=f"Rime avec {aff}",
                 chapo=f"« {aff.capitalize()} » finit par le son « {son} ». Voici les mots qui riment avec lui, des rimes les plus riches aux plus pauvres, classés par nombre de syllabes.")
        if len(typo(p["titre"])) > 70:
            p["titre"] = f"Rime avec {aff} : {nombre(n_r + n_s)} rimes en « {son} »"
        if len(typo(p["desc"])) > 160:
            p["desc"] = f"Quel mot rime avec « {aff} » ? {', '.join(exemples[:3])}… {pluriel(n_r, 'rime riche', 'rimes riches')} et {pluriel(n_s, 'suffisante', 'suffisantes')}, par nombre de syllabes."
        fil = f'<p class="fil"><a href="/">Compteur de syllabes</a> › <a href="{OUTIL}">Dictionnaire de rimes</a> › Rime avec {aff}</p>'
        carte = f"""<section class="carte-mot" aria-label="Le mot {aff}">
  <div class="prononciation"><strong>« {aff} »</strong><span class="infos">finit par le son « <b>{son}</b> » <span class="api">[{api}]</span> · {pluriel(v["n"], "syllabe", "syllabes")} · rime {genre}{" (e muet final)" if v["fem"] else ""}</span></div>
  <form class="saisie" action="{OUTIL}" method="get" role="search">
    <label class="champ" for="mot">Chercher les rimes d'un autre mot</label>
    <div class="ligne">
      <input type="search" id="mot" name="mot" maxlength="60" spellcheck="false" autocomplete="off" autocapitalize="none" placeholder="Votre mot…">
      <button type="submit" class="go">Chercher</button>
    </div>
  </form>
</section>"""
        intro = f"<section>\n<h2>Les rimes avec {aff}</h2>\n<p>" + typo(
            f"Le dictionnaire connaît {pluriel(n_r + n_s + n_p, 'mot qui rime', 'mots qui riment')} avec « {aff} » : {pluriel(n_r, 'rime riche', 'rimes riches')}, {pluriel(n_s, 'rime suffisante', 'rimes suffisantes')}"
            + (f" et {pluriel(n_p, 'rime pauvre', 'rimes pauvres')}" if n_p else "") + ". Dans chaque liste, les mots les plus courants viennent en premier.") + "</p>\n"
        corps_rimes = "".join(bloc_qualite(f, q, echelle) for q in ("riche", "suffisante", "pauvre"))
        # conseils propres au mot : genre de la rime et mots de l'autre genre qui sonnent pareil
        tous = r["riche"] + r["suffisante"]
        autre_genre = [ligature(e["mot"]) for e in sorted((e for e in tous if e["fem"] != v["fem"] and "-" not in e["mot"]), key=lambda e: (e["tr"], e["mot"]))][:3]
        meme_genre = [ligature(e["mot"]) for e in sorted((e for e in tous if e["fem"] == v["fem"] and "-" not in e["mot"]), key=lambda e: (e["tr"], e["mot"]))][:3]
        cite = lambda l: ", ".join(f'<em class="ex">{m}</em>' for m in l)
        conseils = f"<section>\n<h2>Bien choisir sa rime avec {aff}</h2>\n"
        if v["fem"]:
            conseils += "<p>" + typo(f"« {aff.capitalize()} » se termine par un e muet : c'est une <strong>rime féminine</strong>.") + (f" Les mots {cite(meme_genre)} sont dans le même cas." if meme_genre else "")
        else:
            conseils += "<p>" + typo(f"« {aff.capitalize()} » ne se termine pas par un e muet : c'est une <strong>rime masculine</strong>.") + (f" Les mots {cite(meme_genre)} sont dans le même cas." if meme_genre else "")
        if autre_genre:
            conseils += typo(f" À l'oreille, {cite(autre_genre)} riment aussi avec « {aff} », mais ce sont des rimes {'masculines' if v['fem'] else 'féminines'} : la poésie classique ne mélange pas les deux genres. La chanson et le rap le font sans gêne.")
        conseils += "</p>\n"
        conseils += "<p>" + typo(f"Pour garder le rythme, choisissez de préférence un mot qui a le même nombre de syllabes que « {aff} » ({pluriel(v['n'], 'syllabe', 'syllabes')}), ou comptez vos vers avec le <a href=\"/compteur-de-pieds\">compteur de pieds</a>.") + "</p>\n"
        if f["autres"]:
            a = f["autres"][0]
            conseils += '<p class="note">' + typo(f"« {aff.capitalize()} » a une seconde prononciation, qui finit par le son « {lisible(fin_affichee(a['q']))} ». Le <a href=\"{OUTIL}?mot={quote(mot)}\">dictionnaire de rimes</a> donne les rimes des deux.") + "</p>\n"
        conseils += f'<p><a href="{OUTIL}?mot={quote(mot)}">' + typo(f"Voir toutes les rimes avec « {aff} » dans le dictionnaire de rimes") + "</a>, " + typo("avec les filtres par genre de rime et par type de mot.") + "</p>\n</section>\n"
        pos = tri_fiches.index(f)
        proches = [tri_fiches[(pos + d) % len(tri_fiches)] for d in range(-(VOISINES // 2), VOISINES // 2 + 1) if d]
        liens = ('<section>\n<h2>Autres rimes cherchées</h2>\n<ul class="mots-cherches">' + "".join(f'<li><a href="{g["chemin"]}">{g["aff"]}</a></li>' for g in proches)
                 + f'</ul>\n<p><a href="{OUTIL}#rimes-cherchees">' + typo(f"Voir les {len(tri_fiches)} mots qui ont une page de rimes") + '</a></p>\n</section>\n')
        source = '<p class="source">' + typo('Prononciations : <a href="http://www.lexique.org" rel="nofollow">Lexique 3.83</a>, licence <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fr" rel="nofollow license">CC BY-SA 4.0</a> (<a href="/rimes-licence.txt">attribution et modifications</a>).') + "</p>\n"
        ld = json_ld([{"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Compteur de syllabes", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Dictionnaire de rimes", "item": BASE + OUTIL},
            {"@type": "ListItem", "position": 3, "name": f"Rime avec {aff}", "item": BASE + f["chemin"]}]},
            {"@type": "WebPage", "name": typo(p["titre"]), "url": BASE + f["chemin"], "inLanguage": "fr", "description": typo(p["desc"]),
             "isPartOf": {"@type": "WebSite", "name": "Syllabeo", "url": BASE + "/"}}])
        syl = langues.lien_syllabes("fr", mot) if langues else ""
        return page(p, fil + "\n" + carte + "\n" + syl + intro + corps_rimes + "</section>\n" + conseils + liens + source, ld, par_mot=True)

    urls = []
    for f in fiches:
        html = page_mot(f)
        for echelle in (0.75, 0.55, 0.4, 0.25):                 # page trop lourde : listes plus courtes (le reste est dans l'outil)
            if len(html.encode("utf-8")) <= POIDS_MAX:
                break
            html = page_mot(f, echelle)
        with open(os.path.join(dossier, "rime-avec", adresse(f["mot"]) + ".html"), "w", encoding="utf-8") as fh:
            fh.write(html)
        urls.append(BASE + f["chemin"])

    # ---- l'outil
    p = dict(chemin=OUTIL,
             titre="Dictionnaire de rimes : trouver une rime avec n'importe quel mot",
             desc=f"Dictionnaire de rimes gratuit : tapez un mot et trouvez ses rimes riches, suffisantes et pauvres parmi {nombre(lex.total)} mots, classées par nombre de syllabes.",
             h1="Dictionnaire de rimes",
             chapo="Tapez un mot. Ses rimes s'affichent tout de suite, des plus riches aux plus pauvres, classées par nombre de syllabes.")
    faq_html = "<section>\n<h2>Questions fréquentes</h2>\n" + "".join(f"<details><summary>{typo(q)}</summary><p>{typo(r)}</p></details>\n" for q, r in FAQ_RIMES) + "</section>\n"
    populaires = ("<section id=\"rimes-cherchees\">\n<h2>Les rimes les plus cherchées</h2>\n<p>" + typo("Ces pages donnent directement les rimes des mots les plus demandés en poésie, en chanson et en rap :")
                  + f"</p>\n{cherches}\n</section>\n")
    autres = '<section>\n<h2>Les autres outils</h2>\n<div class="cartes">' + "".join(
        f'<a href="{c}"><strong>{t}</strong><span>{typo(d)}</span></a>' for c, (t, d) in CARTES.items()) + "</div>\n</section>\n"
    graph = [{"@type": "WebApplication", "name": p["h1"], "url": BASE + OUTIL, "inLanguage": "fr",
              "applicationCategory": "UtilitiesApplication", "operatingSystem": "Tous",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": typo(p["desc"])},
             {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": texte_seul(typo(q)), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(typo(r))}} for q, r in FAQ_RIMES]}]
    ld = json_ld(graph) + "\n<script>\n" + moteur_syllabes + "\n</script>\n<script>\n" + moteur + "\n</script>\n<script>" + interface + "</script>"
    corps = typo(BLOC_OUTIL) + "\n" + typo(CONTENU.replace("{N}", nombre(lex.total))) + populaires + faq_html + autres
    with open(os.path.join(dossier, "dictionnaire-de-rimes.html"), "w", encoding="utf-8") as fh:
        fh.write(page(p, corps, ld, f' data-dict="{dict_url}"'))
    return [BASE + OUTIL] + urls


def css_du_site():
    """Feuille de style des pages françaises, telle que build.py la compose (pour un aperçu hors de build.py)."""
    racine = os.path.dirname(ICI)
    css = open(os.path.join(racine, "gabarit", "style.css"), encoding="utf-8").read()
    src = open(os.path.join(racine, "build.py"), encoding="utf-8").read()
    a = src.index('css += """') + len('css += """')
    return css + src[a:src.index('"""', a)], open(os.path.join(racine, "gabarit", "favicon.html"), encoding="utf-8").read()


if __name__ == "__main__":
    # aperçu : python3 fr_rimes/build_rimes.py https://syllabeo.com /chemin/vers/un/dossier
    if len(sys.argv) < 3:
        sys.exit("usage : python3 build_rimes.py <adresse du site> <dossier de sortie (jamais ../site)>")
    css, favicon = css_du_site()
    urls = construire(sys.argv[1], css, favicon, sys.argv[2])
    print(len(urls), "pages écrites dans", sys.argv[2])
