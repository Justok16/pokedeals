#!/usr/bin/env python3
"""Assemble le site : python3 build.py https://adresse-du-site"""
import sys, os, re, json, shutil, datetime
from html.parser import HTMLParser
import langues
BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://syllabeo.com").rstrip("/")
def lire(nom):
    return open(os.path.join("gabarit", nom), encoding="utf-8").read()

moteur = open("syllabes.js", encoding="utf-8").read()
css = lire("style.css")
outil = lire("outil.html")
script = lire("interface.js")
accueil_sans_faq = lire("accueil.html")
favicon = lire("favicon.html")

css += """
a{color:var(--accent)}
footer a{color:var(--doux)}
.cartes{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:12px}
.cartes a{display:block;text-decoration:none;color:var(--encre);background:var(--carte);border:1px solid var(--trait);border-radius:14px;padding:14px}
.cartes a strong{display:block;font-family:Georgia,serif;font-size:19px;margin-bottom:2px}
.cartes a span{color:var(--doux);font-size:15px}
.cartes a:hover{border-color:var(--accent)}
blockquote{margin:0 0 14px;padding:12px 14px;background:var(--carte);border-left:4px solid var(--accent2);border-radius:0 10px 10px 0;font-family:Georgia,serif;font-size:18px}
blockquote cite{display:block;font:14px system-ui,sans-serif;color:var(--doux);margin-top:6px;font-style:normal}
""" + langues.CSS_BARRE + langues.CSS_MENU
# Pages « syllabes d'un mot » : leurs mots sont choisis d'abord (moteurs exécutés par Node), pour que les pages de rimes et
# d'anagrammes puissent y renvoyer. Leur style est dans la feuille commune (les pages d'outil listent aussi ces mots).
sys.path.insert(0, "syllabes_mots")
import build_syllabes
css += build_syllabes.CSS
build_syllabes.preparer()

NAV = langues.NAVS["fr"]
CARTES = {
 "/": ("Compteur de syllabes", "Mot, vers ou texte entier, ligne par ligne."),
 "/haiku": ("Vérificateur de haïku", "Contrôle les trois lignes : 5, 7 et 5 syllabes."),
 "/alexandrin": ("Vérificateur d'alexandrin", "Contrôle les 12 syllabes de chaque vers."),
 "/compteur-de-pieds": ("Compteur de pieds", "Pour mesurer un poème, une chanson ou un rap."),
 "/dictionnaire-de-rimes": ("Dictionnaire de rimes", "Les mots qui riment, classés par qualité de rime."),
 langues.CARTE_COMPTEUR["fr"][0]: langues.CARTE_COMPTEUR["fr"][1:],
 langues.CARTE_ANAGRAMME["fr"][0]: langues.CARTE_ANAGRAMME["fr"][1:],
}

def faq(items):
    h = "<section>\n<h2>Questions fréquentes</h2>\n"
    for q, r in items: h += f"<details><summary>{q}</summary><p>{r}</p></details>\n"
    return h + "</section>\n"

class _Texte(HTMLParser):
    def __init__(self):
        super().__init__(); self.morceaux = []
    def handle_data(self, d):
        self.morceaux.append(d)

def texte_seul(t):
    p = _Texte(); p.feed(t); p.close()
    return "".join(p.morceaux)

def faq_ld(items):
    return [{"@type": "Question", "name": texte_seul(q), "acceptedAnswer": {"@type": "Answer", "text": texte_seul(r)}} for q, r in items]

FAQ_ACCUEIL = [('Le compteur est-il fiable ?', 'Il applique les règles de prononciation du français et il a été vérifié sur plusieurs centaines de mots et sur des vers connus de Hugo, Racine, Baudelaire et Verlaine. Aucun compteur automatique n\'est parfait : quelques mots se prononcent de deux façons (<em class="ex">hier</em>, <em class="ex">lion</em>) et certains mots en « -ent » sont tantôt un nom, tantôt un verbe (<em class="ex">un couvent</em>, <em class="ex">elles couvent</em>). Le détail mot par mot vous permet de contrôler le résultat.'),
 ('Combien de syllabes dans un haïku ?', 'Un haïku classique compte 17 syllabes, réparties en trois lignes de 5, 7 et 5 syllabes.'),
 ('Combien de syllabes dans un alexandrin ?', 'Un alexandrin compte 12 syllabes. Il se partage en général en deux moitiés de 6 syllabes, appelées hémistiches.'),
 ("Le « e » à la fin d'un mot compte-t-il ?", "À l'oral, non. À l'école, dans le découpage écrit, oui. En poésie classique, il compte devant une consonne, il s'efface devant une voyelle et il ne compte pas à la fin du vers."),
 ('Quelle différence entre un pied et une syllabe ?', 'En français, on dit souvent « pied » pour « syllabe » : un alexandrin de « douze pieds » compte douze syllabes. Le mot exact pour la poésie française reste « syllabe ».'),
 ('Mon texte est-il enregistré ?', "Non. Le calcul se fait dans votre navigateur. Votre texte n'est envoyé nulle part.")]
FAQ_HAIKU = [
 ("Combien de syllabes dans un haïku ?", "Un haïku classique compte 17 syllabes, sur trois lignes de 5, 7 et 5 syllabes."),
 ("Faut-il compter le « e » muet dans un haïku ?", "Les deux usages existent. Beaucoup d'auteurs comptent comme en poésie classique : le <em class=\"ex\">e</em> compte devant une consonne et s'efface devant une voyelle ou en fin de ligne. D'autres comptent à l'oral. L'important est de garder la même règle dans tout le poème. Le vérificateur propose les deux."),
 ("Un haïku doit-il rimer ?", "Non. Le haïku ne rime pas. Il repose sur une image, un instant et une coupure entre deux idées."),
 ("Qu'est-ce qu'un tanka ?", "Un tanka est un poème japonais de cinq lignes : 5, 7, 5, 7 et 7 syllabes, soit 31 en tout. Ses trois premières lignes ont la forme d'un haïku."),
 ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur. Votre texte n'est envoyé nulle part."),
]
FAQ_ALEX = [
 ("Combien de syllabes dans un alexandrin ?", "Un alexandrin compte 12 syllabes. Il se partage le plus souvent en deux moitiés de 6 syllabes, les hémistiches."),
 ("Où se place la césure ?", "Dans l'alexandrin classique, la césure tombe après la sixième syllabe. Elle sépare les deux hémistiches et correspond à une légère pause."),
 ("Comment compter le « e » muet ?", "Il compte quand le mot suivant commence par une consonne. Il s'efface quand le mot suivant commence par une voyelle ou un h muet. Il ne compte jamais à la fin du vers."),
 ("Qu'est-ce qu'une diérèse ?", "C'est le fait de prononcer en deux syllabes deux voyelles qui se suivent : <em class=\"ex\">li-on</em>, <em class=\"ex\">pas-si-on</em>. Elle allonge le vers d'une syllabe. Cochez la case « diérèses » si votre vers en a besoin."),
 ("Mon vers fait 11 ou 13 syllabes, que faire ?", "Regardez le détail mot par mot. Cherchez un <em class=\"ex\">e</em> muet que vous pouvez faire compter ou élider en changeant le mot suivant, ou un mot où une diérèse est possible."),
]
FAQ_PIEDS = [
 ("Quelle différence entre un pied et une syllabe ?", "En français, on dit souvent « pied » pour « syllabe » : un vers de douze pieds compte douze syllabes. Le terme exact en poésie française est « syllabe ». Le mot « pied » vient de la poésie latine et grecque, où il désignait un groupe de syllabes."),
 ("Comment compter les pieds d'une chanson ou d'un rap ?", "Choisissez « Langage courant ». On compte alors ce que l'on prononce vraiment, sans les <em class=\"ex\">e</em> muets. Deux lignes qui se répondent doivent avoir à peu près le même nombre de syllabes pour tenir sur le même rythme."),
 ("Comment compter les pieds d'un poème classique ?", "Choisissez « Poésie classique ». Le <em class=\"ex\">e</em> final compte devant une consonne, s'efface devant une voyelle et ne compte pas à la fin du vers."),
 ("Combien de pieds dans les vers les plus courants ?", "L'alexandrin en compte 12, le décasyllabe 10, l'octosyllabe 8 et l'hexasyllabe 6."),
 ("Mon texte est-il enregistré ?", "Non. Le calcul se fait dans votre navigateur. Votre texte n'est envoyé nulle part."),
]

PAGES = [
 dict(chemin="/", fichier="index.html",
  titre="Compteur de syllabes en ligne, gratuit : poème, haïku, alexandrin, rap",
  desc="Comptez les syllabes d'un mot, d'un vers ou d'un texte en français. Compte par ligne, e muet, haïku (5-7-5) et alexandrin. Gratuit, sans inscription.",
  h1="Compteur de syllabes",
  chapo="Collez un mot, un vers ou tout un texte. Le nombre de syllabes s'affiche tout de suite, ligne par ligne et mot par mot.",
  mode="oral", cible="", contenu=accueil_sans_faq, faq=FAQ_ACCUEIL),
 dict(chemin="/haiku", fichier="haiku.html",
  titre="Vérificateur de haïku : compter les syllabes 5-7-5 en ligne",
  desc="Écrivez votre haïku : le vérificateur compte les syllabes de chaque ligne et indique si la forme 5-7-5 est respectée. Gratuit, en français, sans inscription.",
  h1="Vérificateur de haïku",
  chapo="Écrivez vos trois lignes. Chaque ligne passe au vert quand elle compte le bon nombre de syllabes : 5, puis 7, puis 5.",
  mode="poesie", cible="haiku", faq=FAQ_HAIKU, contenu="""<section>
<h2>Les règles du haïku</h2>
<p>Le haïku est un poème très court venu du Japon. En français, il s'écrit sur trois lignes de 5, 7 et 5 syllabes, soit 17 syllabes en tout. Il ne rime pas et n'a pas de titre.</p>
<table>
<thead><tr><th>Ligne</th><th>Syllabes</th><th>Exemple</th></tr></thead>
<tbody>
<tr><td>1</td><td class="n">5</td><td><em class="ex">Brume du matin</em></td></tr>
<tr><td>2</td><td class="n">7</td><td><em class="ex">le vieux pont de bois s'efface</em></td></tr>
<tr><td>3</td><td class="n">5</td><td><em class="ex">un héron attend</em></td></tr>
</tbody>
</table>
<h3>Ce qui fait un bon haïku</h3>
<p><strong>Un instant.</strong> Le haïku saisit une chose vue ou ressentie, au présent, sans l'expliquer.</p>
<p><strong>Un mot de saison.</strong> La tradition demande un mot qui situe le poème dans l'année : la neige, les cerisiers, les cigales, la brume. Les Japonais l'appellent le <em class="ex">kigo</em>.</p>
<p><strong>Une coupure.</strong> Le poème rapproche deux images, séparées par une pause. En français, on la marque souvent par un tiret ou un retour à la ligne.</p>
<h3>Syllabes françaises et mores japonaises</h3>
<p>En japonais, on ne compte pas des syllabes mais des unités de son plus courtes, les mores. Le 5-7-5 français est donc une adaptation. C'est pourquoi beaucoup d'auteurs acceptent un haïku un peu plus court que 17 syllabes.</p>
<p class="note">Le vérificateur compte par défaut comme en poésie classique. Pour compter à l'oral, choisissez « Langage courant » dans « Façon de compter ».</p>
</section>
"""),
 dict(chemin="/alexandrin", fichier="alexandrin.html",
  titre="Vérificateur d'alexandrin : compter les 12 syllabes d'un vers",
  desc="Vérifiez vos alexandrins : le compteur applique les règles du e muet, de l'élision et de la diérèse, et signale chaque vers qui ne fait pas 12 syllabes. Gratuit.",
  h1="Vérificateur d'alexandrin",
  chapo="Écrivez un vers par ligne. Chaque vers passe au vert quand il compte bien 12 syllabes, selon les règles de la poésie classique.",
  mode="poesie", cible="12", faq=FAQ_ALEX, contenu="""<section>
<h2>Qu'est-ce qu'un alexandrin ?</h2>
<p>L'alexandrin est un vers de 12 syllabes. C'est le grand vers de la poésie et du théâtre français, de Racine à Hugo. Il se coupe en deux moitiés de 6 syllabes, les hémistiches, séparées par la césure.</p>
<blockquote>Que toujours, dans vos vers, // le sens coupant les mots<br>Suspende l'hémistiche, // en marque le repos.<cite>Boileau, L'Art poétique (1674)</cite></blockquote>
<h3>Les trois règles pour bien compter</h3>
<p><strong>1. Le e muet devant une consonne compte.</strong> Dans <em class="ex">« une rose blanche »</em>, on compte <em class="ex">u-ne ro-se blanche</em> : 5 syllabes.</p>
<p><strong>2. Le e muet devant une voyelle s'efface.</strong> Dans <em class="ex">« comme Ulysse a fait »</em>, le <em class="ex">e</em> de <em class="ex">comme</em> et celui d'<em class="ex">Ulysse</em> ne comptent pas.</p>
<p><strong>3. Le e muet en fin de vers ne compte jamais.</strong> <em class="ex">« … où blanchit la campagne »</em> se termine sur <em class="ex">cam-pagne</em>, deux syllabes.</p>
<table>
<thead><tr><th>Vers</th><th>Syllabes</th></tr></thead>
<tbody>
<tr><td><em class="ex">Demain, dès l'aube, à l'heure où blanchit la campagne</em> (Hugo)</td><td class="n">12</td></tr>
<tr><td><em class="ex">Je fais souvent ce rêve étrange et pénétrant</em> (Verlaine)</td><td class="n">12</td></tr>
<tr><td><em class="ex">Pour qui sont ces serpents qui sifflent sur vos têtes</em> (Racine)</td><td class="n">12</td></tr>
</tbody>
</table>
<h3>Les autres vers</h3>
<p>Le <strong>décasyllabe</strong> compte 10 syllabes, souvent coupées en 4 + 6. L'<strong>octosyllabe</strong> en compte 8 : c'est le vers des fables et de beaucoup de chansons. Vous pouvez choisir ces deux formes dans « Vérifier une forme ».</p>
</section>
"""),
 dict(chemin="/compteur-de-pieds", fichier="compteur-de-pieds.html",
  titre="Compteur de pieds : poème, chanson, rap (gratuit, en français)",
  desc="Comptez les pieds de vos vers en français. Compte vers par vers et mot par mot, à l'oral pour une chanson ou un rap, ou selon les règles de la poésie classique.",
  h1="Compteur de pieds",
  chapo="Écrivez un vers par ligne. Le nombre de pieds s'affiche devant chaque vers, avec le détail mot par mot.",
  mode="poesie", cible="", faq=FAQ_PIEDS, contenu="""<section>
<h2>Compter les pieds d'un vers</h2>
<p>Dans la langue courante, « compter les pieds » veut dire compter les syllabes d'un vers. Des vers de même longueur donnent au texte un rythme régulier, que l'on écrive un poème, une chanson ou un couplet de rap.</p>
<h3>Poème, chanson ou rap : quel réglage ?</h3>
<table>
<thead><tr><th>Vous écrivez</th><th>Réglage conseillé</th><th>Pourquoi</th></tr></thead>
<tbody>
<tr><td>Un poème classique, un sonnet</td><td>Poésie classique</td><td>Le e muet compte devant une consonne</td></tr>
<tr><td>Une chanson</td><td>Langage courant</td><td>On compte ce que l'on chante vraiment</td></tr>
<tr><td>Un texte de rap, du slam</td><td>Langage courant</td><td>Les e muets sont presque toujours avalés</td></tr>
<tr><td>Un exercice d'école</td><td>Syllabes écrites</td><td>Chaque e final compte</td></tr>
</tbody>
</table>
<h3>Exemple</h3>
<p>Le vers <em class="ex">« Maître Corbeau, sur un arbre perché »</em> compte 10 pieds en poésie classique : <em class="ex">Maî-tre Cor-beau, sur un ar-bre per-ché</em>. Dit à l'oral, sans les e muets, il n'en compte plus que 8.</p>
<h3>Trois conseils pour un rythme régulier</h3>
<p><strong>Gardez la même règle du début à la fin.</strong> Ne mélangez pas le compte oral et le compte classique dans un même texte.</p>
<p><strong>Comparez les vers deux par deux.</strong> Deux vers qui riment ensemble doivent avoir la même longueur, ou presque.</p>
<p><strong>Lisez à voix haute.</strong> Le compteur donne le nombre, votre oreille donne le rythme.</p>
</section>
"""),
]

LEGAL = """<section>
<h2>1. Éditeur du site</h2>
<p><strong>DIG16</strong>, Maximilien BOIREAU, entrepreneur individuel (EI)<br>13 rue Boitant, 16700 Ruffec<br>SIREN : 131 256 091, RCS Angoulême<br>TVA : non applicable, art. 293 B du CGI (franchise en base)<br>Téléphone : 06 87 91 02 14<br>Email : <a href="mailto:contact@dig16.fr">contact@dig16.fr</a><br>Directeur de la publication : Maximilien BOIREAU</p>
<h2>2. Hébergeur</h2>
<p><strong>Cloudflare, Inc.</strong><br>101 Townsend Street, San Francisco, CA 94107, États-Unis<br>Site : <a href="https://www.cloudflare.com" rel="nofollow">cloudflare.com</a></p>
<h2>3. Vos données</h2>
<p>Le texte que vous saisissez dans les outils est traité uniquement dans votre navigateur. Il n'est ni envoyé, ni enregistré, ni lu par qui que ce soit.</p>
<p>Ce site n'a ni compte utilisateur, ni formulaire, ni publicité. Il ne dépose aucun cookie. Une mesure d'audience sans cookie (Cloudflare Web Analytics) compte les visites et les temps de chargement des pages ; selon Cloudflare, elle ne suit pas les personnes d'un site à l'autre ni ne les identifie par empreinte.</p>
<p>Comme tout hébergeur, Cloudflare enregistre des données techniques de connexion (adresse IP, date, page demandée) pour faire fonctionner et protéger le service.</p>
<p>Base légale : l'intérêt légitime (article 6, 1., f du RGPD) à assurer la sécurité et le bon fonctionnement du site. Le responsable est DIG16 ; Cloudflare agit comme sous-traitant. DIG16 n'exploite pas ces données pour identifier les visiteurs ni pour de la publicité. Cloudflare, société américaine, indique s'appuyer pour ses transferts sur sa certification au Data Privacy Framework UE-États-Unis et, à défaut, sur les clauses contractuelles types ; la durée de conservation de ses journaux techniques est fixée par Cloudflare selon sa <a href="https://www.cloudflare.com/privacypolicy/" rel="nofollow noopener">politique de confidentialité</a>. Vous disposez des droits d'accès, de rectification, d'effacement, de limitation, de portabilité et d'opposition (articles 15 à 21 du RGPD).</p>
<p>Pour toute question ou pour exercer vos droits (accès, rectification, effacement), écrivez à <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr" rel="nofollow">www.cnil.fr</a>).</p>
<h2>4. Limites de l'outil</h2>
<p>Les comptes de syllabes sont calculés automatiquement à partir des règles de prononciation du français. Ils sont donnés à titre indicatif et peuvent comporter des erreurs sur certains mots.</p>
<h2>5. Propriété intellectuelle</h2>
<p>Les textes et le code de ce site appartiennent à DIG16. Les vers cités en exemple sont dans le domaine public.</p>
</section>"""

def page(p, corps, ld, index=True):
    canon = BASE + (p["chemin"] if p["chemin"] != "/" else "/")
    nav = langues.menu("fr", p["chemin"])
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p["titre"]}</title>
<meta name="description" content="{p["desc"]}">
{'' if index else '<meta name="robots" content="noindex,follow">'}
<link rel="canonical" href="{canon}">
{langues.hreflang(BASE, p["chemin"])}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{p["titre"]}">
<meta property="og:description" content="{p["desc"]}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#f6f1e7">
{favicon}
<style>{css}</style>
</head>
<body>
<div class="page">
{langues.selecteur("fr", p["chemin"])}
<header>
  <p class="sur">Outil gratuit · sans inscription</p>
  <h1>{p["h1"]}</h1>
  <p class="chapo">{p["chapo"]}</p>
</header>
{nav}
<main>
{corps}
</main>
<footer>
  <p>Outils gratuits pour compter les syllabes en français. Le calcul se fait sur votre appareil. Site créé par <a href="https://dig16.fr/">DIG16</a>, sites internet pour artisans et commerçants. Du même éditeur : <a href="https://feriado.app/">Feriado</a>, jours fériés et vacances scolaires.</p>
  <p><a href="/">Compteur de syllabes</a> · <a href="/haiku">Haïku</a> · <a href="/alexandrin">Alexandrin</a> · <a href="/compteur-de-pieds">Compteur de pieds</a> · <a href="/dictionnaire-de-rimes">Dictionnaire de rimes</a> · {langues.PIED_COMPTEURS["fr"]}<a href="/mentions-legales">Mentions légales et confidentialité</a> · <a href="/es" hreflang="es" lang="es">Español</a> · <a href="/it" hreflang="it" lang="it">Italiano</a> · <a href="/en" hreflang="en" lang="en">English</a></p>
</footer>
</div>
{ld}
</body>
</html>
"""

shutil.rmtree("site", ignore_errors=True); os.makedirs("site")
sys.path.insert(0, "mots")
import build_mots
# /commun.css : la feuille de style des pages « par mot » (syllabes, rimes, anagrammes d'un mot), servie une fois et mise en cache.
langues.ecrire_css_commun(css + build_mots.CSS_MOT)
urls = []
for p in PAGES:
    autres = '<section>\n<h2>Les autres outils</h2>\n<div class="cartes">' + "".join(
        f'<a href="{c}"><strong>{t}</strong><span>{d}</span></a>' for c, (t, d) in CARTES.items() if c != p["chemin"]) + "</div>\n</section>\n"
    js = script.replace("  maj();\n})();", f'  mode.value="{p["mode"]}";cible.value="{p["cible"]}";\n  maj();\n}})();')
    assert js != script
    graph = [{"@type": "WebApplication", "name": p["h1"], "url": BASE + p["chemin"], "inLanguage": "fr",
              "applicationCategory": "UtilitiesApplication", "operatingSystem": "Tous",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "description": p["desc"]},
             {"@type": "FAQPage", "mainEntity": faq_ld(p["faq"])}]
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>\n<script>\n" + moteur + "\n</script>\n<script>" + js + "</script>"
    corps = outil + "\n" + p["contenu"] + faq(p["faq"]) + autres
    open("site/" + p["fichier"], "w", encoding="utf-8").write(page(p, corps, ld))
    urls.append(BASE + p["chemin"])
pl = dict(chemin="/mentions-legales", titre="Mentions légales et confidentialité – Compteur de syllabes",
          desc="Mentions légales, hébergeur et protection des données du site Compteur de syllabes.",
          h1="Mentions légales et confidentialité", chapo="Dernière mise à jour : 30 novembre 2026.")
open("site/mentions-legales.html", "w", encoding="utf-8").write(page(pl, LEGAL, "", index=False))
sys.path.insert(0, "es")
import build_es
urls += build_es.construire(BASE, css, favicon)
sys.path.insert(0, "it")
import build_it
urls += build_it.construire(BASE, css, favicon)
sys.path.insert(0, "en")
import build_en
urls += build_en.construire(BASE, css, favicon)
sys.path.insert(0, "fr_rimes")
import build_rimes
urls += build_rimes.construire(BASE, css, favicon)
sys.path.insert(0, "es_rimas")
import build_rimas
urls += build_rimas.construire(BASE, css, favicon)
sys.path.insert(0, "it_rime")
import build_rime
urls += build_rime.construire(BASE, css, favicon)
sys.path.insert(0, "de")
import build_silben
urls += build_silben.construire(BASE, css, favicon)
sys.path.insert(0, "de_reime")
import build_reime
urls += build_reime.construire(BASE, css, favicon)
sys.path.insert(0, "compteur")
import build_compte
urls += build_compte.construire(BASE, css, favicon)
urls += build_mots.construire(BASE, css, favicon)
import build_plus
urls += build_plus.construire(BASE, css, favicon)
sys.path.insert(0, "generateurs")
import build_gen
urls += build_gen.construire(BASE, css, favicon)
urls += build_syllabes.construire(BASE, favicon)
langues.injecter_vitrines()   # section « Tous nos outils gratuits » sur l'accueil de chaque langue
# 22/12/2026 : les pages « une par mot » (8 163 sur 8 282) sortent de Google. Les affichages sont passés de 4 160 à 22
# en un jour (13/12), après la mise à jour anti-spam de Google des 8 et 9/12 ; sa règle « scaled content abuse » demande
# d'exclure de la recherche les pages produites en grand nombre. Elles restent en ligne et explorables (Google doit pouvoir
# lire le noindex), mais quittent le plan du site. Retour en arrière : vider HORS_GOOGLE et reconstruire.
HORS_GOOGLE = ("/syllabes/", "/rime-avec/", "/anagramme-de/",
    "/it/divisione-in-sillabe/", "/it/rime-con/", "/it/anagrammi-di/",
    "/es/separar-en-silabas/", "/es/rimas-con/", "/es/anagramas-de/",
    "/en/syllables-in/", "/en/anagrams-of/",
    "/de/silbentrennung/", "/de/reime-auf/", "/de/anagramme-von/", "/pt/anagramas-de/")
urls_plan = [u for u in urls if not u[len(BASE):].startswith(HORS_GOOGLE)]
jour = datetime.date.today().isoformat()
open("site/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{u}</loc><lastmod>{jour}</lastmod></url>\n" for u in urls_plan) + "</urlset>\n")
# Aperçu de partage (réseaux sociaux, messageries) : une image par langue, posée dans la balise <head> de chaque page.
os.makedirs("site/og", exist_ok=True)
for _l in ("fr", "es", "it", "en", "de", "pt"):
    shutil.copyfile(os.path.join("assets", "og", _l + ".jpg"), os.path.join("site", "og", _l + ".jpg"))
_ALT = {"fr": "Syllabeo : syllabes, rimes, anagrammes et calculs, outils gratuits", "es": "Syllabeo: sílabas, rimas, anagramas y cálculos, herramientas gratis",
        "it": "Syllabeo: sillabe, rime, anagrammi e calcoli, strumenti gratuiti", "en": "Syllabeo: syllables, rhymes, anagrams and calculators, free tools",
        "de": "Syllabeo: Anagramme, Wörter, Zähler und Rechner, kostenlose Werkzeuge", "pt": "Syllabeo: anagramas, palavras, contadores e calculadoras, ferramentas grátis"}
for _rac, _dirs, _fics in os.walk("site"):
    for _n in _fics:
        if not _n.endswith(".html") or _n == "404.html":
            continue
        _p = os.path.join(_rac, _n)
        _t = open(_p, encoding="utf-8").read()
        _m = re.search(r'<html lang="([a-z]{2})"', _t)
        if not _m or "og:image" in _t or _m.group(1) not in _ALT:
            continue
        _l = _m.group(1)
        _meta = ('<meta property="og:image" content="%s/og/%s.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
                 '<meta property="og:image:alt" content="%s">\n<meta name="twitter:card" content="summary_large_image">\n' % (BASE, _l, _ALT[_l]))
        open(_p, "w", encoding="utf-8").write(_t.replace("</head>", _meta + "</head>", 1))
# Typographie française (10/12/2026) : guillemets « » avec espace insécable dans les pages fr (pas de « » isolé en fin de
# ligne). Hors <script> et <style> (le code JavaScript, ses expressions régulières et le JSON-LD restent tels quels).
_GUIL = [(re.compile("\u00ab[ \t]+"), "\u00ab\u00a0"), (re.compile("[ \t]+\u00bb"), "\u00a0\u00bb"),
         (re.compile("\u00ab(?=[^\\s\u00a0\u202f])"), "\u00ab\u00a0"), (re.compile("(?<=[^\\s\u00a0\u202f])\u00bb"), "\u00a0\u00bb")]
_BLOCS = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<[^>]*>)", re.S | re.I)
for _rac, _dirs, _fics in os.walk("site"):
    for _n in _fics:
        if not _n.endswith(".html"):
            continue
        _p = os.path.join(_rac, _n)
        _t = open(_p, encoding="utf-8").read()
        if '<html lang="fr"' not in _t[:400] or "\u00ab" not in _t and "\u00bb" not in _t:
            continue
        _morceaux = _BLOCS.split(_t)
        for _i in range(0, len(_morceaux), 2):  # morceaux pairs = texte affiché, impairs = balises, scripts, styles
            for _rx, _rep in _GUIL:
                _morceaux[_i] = _rx.sub(_rep, _morceaux[_i])
        _n2 = "".join(_morceaux)
        if _n2 != _t:
            open(_p, "w", encoding="utf-8").write(_n2)
open("site/26864d673b324d16903115f47bb984b0.txt", "w").write("26864d673b324d16903115f47bb984b0")  # clé IndexNow (Bing, Yandex…)
open("site/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
open("site/vercel.json", "w").write(json.dumps({"cleanUrls": True, "trailingSlash": False,
    "headers": [{"source": "/(.*)", "headers": [{"key": "X-Content-Type-Options", "value": "nosniff"},
    {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}, {"key": "X-Frame-Options", "value": "SAMEORIGIN"}]}]}, indent=1))
# Cloudflare Pages : en-têtes de sécurité, et /es.html plutôt que /es/index.html pour que /es réponde sans redirection.
open("site/_headers", "w").write("/*\n  X-Content-Type-Options: nosniff\n  Strict-Transport-Security: max-age=31536000; includeSubDomains\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
    "\nhttps://syllabeo.pages.dev/*\n  X-Robots-Tag: noindex\n"
    "\n/mots/*\n  Cache-Control: public, max-age=31536000, immutable\n"
    "\n/commun.css\n  Cache-Control: public, max-age=31536000, immutable\n"
    + "".join("\n%s*\n  X-Robots-Tag: noindex, follow\n" % _d for _d in HORS_GOOGLE))
open("site/404.html", "w", encoding="utf-8").write('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<meta name="robots" content="noindex">\n<title>Page introuvable</title>\n<style>body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f1e7;color:#1d2b4f;display:flex;min-height:100vh;align-items:center;justify-content:center;text-align:center;padding:24px;box-sizing:border-box}main{max-width:34rem}h1{font-family:Georgia,serif;font-size:2rem;margin:0 0 .6em}p{font-size:1.1rem;line-height:1.6;margin:.4em 0}a{color:#1d2b4f;font-weight:700}</style>\n</head>\n<body>\n<main>\n<h1>Page introuvable</h1>\n<p>Cette page n\'existe pas ou a changé d\'adresse.</p>\n<p><a href="/">Compteur de syllabes</a></p>\n<p><a href="/en" lang="en">Syllable counter</a> · <a href="/es" lang="es">Separar en sílabas</a> · <a href="/it" lang="it">Dividere in sillabe</a></p>\n</main>\n</body>\n</html>\n')
for nom in sorted(os.listdir("site")):
    accueil = os.path.join("site", nom, "index.html")
    if os.path.isfile(accueil):
        os.replace(accueil, os.path.join("site", nom + ".html"))

# ---------------------------------------------------------------------------
# Contrôles : le build échoue (code 1) si un titre dépasse 70 signes, si une description dépasse 165, si un titre est en
# double, si un lien interne est cassé, si une page « par mot » dépasse 25 Ko ou si le site sort de son budget.
import html as _html, subprocess, collections
PAR_MOT = ["syllabes", "es/separar-en-silabas", "it/divisione-in-sillabe", "en/syllables-in", "de/silbentrennung", "rime-avec", "es/rimas-con",
           "it/rime-con", "de/reime-auf"] + [L["mots"]["prog"]["prefixe"].strip("/") for L in langues.PLUS.values()] + [
           "anagramme-de", "es/anagramas-de", "it/anagrammi-di", "en/anagrams-of"]
MAX_FICHIERS, MAX_MO, MAX_PAGE_MOT = 9000, 110, 25000
fichiers, pages, erreurs = set(), {}, []
for _rac, _dirs, _fics in os.walk("site"):
    for _n in _fics:
        _rel = os.path.relpath(os.path.join(_rac, _n), "site").replace(os.sep, "/")
        fichiers.add(_rel)
        if _n.endswith(".html"):
            pages[_rel] = open(os.path.join(_rac, _n), encoding="utf-8").read()


def _existe(chemin):
    c = chemin.split("#")[0].split("?")[0]
    if c in ("", "/"):
        return True
    c = c.strip("/")
    return c in fichiers or c + ".html" in fichiers or c + "/index.html" in fichiers


titres = collections.defaultdict(list)
compte_mot = collections.Counter()
for _rel, _t in sorted(pages.items()):
    _m = re.search(r"<title>(.*?)</title>", _t, re.S)
    _titre = _html.unescape(_m.group(1)) if _m else ""
    _d = re.search(r'<meta name="description" content="(.*?)"', _t, re.S)
    _desc = _html.unescape(_d.group(1)) if _d else ""
    if not _titre:
        erreurs.append("%s : pas de titre" % _rel)
    if len(_titre) > 70:
        erreurs.append("%s : titre de %d signes (%s)" % (_rel, len(_titre), _titre))
    if len(_desc) > 165:
        erreurs.append("%s : description de %d signes" % (_rel, len(_desc)))
    if _rel != "404.html":
        titres[_titre].append(_rel)
        if len(re.findall(r"<h1[ >]", _t)) != 1:
            erreurs.append("%s : %d balises h1" % (_rel, len(re.findall(r"<h1[ >]", _t))))
    for _lien in set(re.findall(r'(?:href|src)="(/[^"]*)"', _t)):
        if not _lien.startswith("//") and not _existe(_lien):
            erreurs.append("%s : lien interne cassé %s" % (_rel, _lien))
    _dossier = os.path.dirname(_rel)
    if _dossier in PAR_MOT:
        compte_mot[_dossier] += 1
        _poids = len(_t.encode("utf-8"))
        if _poids > MAX_PAGE_MOT:
            erreurs.append("%s : page par mot de %d octets (plafond %d)" % (_rel, _poids, MAX_PAGE_MOT))
        if "<script>" in _t or "<script src" in _t:
            erreurs.append("%s : page par mot avec un script" % _rel)
# Profondeur : chaque page « par mot » doit être à 3 clics au plus de l'accueil de sa langue.
def _fichier(lien):
    c = lien.split("#")[0].split("?")[0].strip("/")
    return "index.html" if not c else c + ".html" if c + ".html" in pages else c + "/index.html" if c + "/index.html" in pages else None


_liens = {r: {_fichier(x) for x in re.findall(r'href="(/[^"]*)"', t)} - {None} for r, t in pages.items()}
profondeur_max = {}
for _l in langues.LANGUES_PUBLIEES:
    _depart = _fichier(langues.ACCUEILS[_l])
    _prof, _file = {_depart: 0}, [_depart]
    while _file:
        _x = _file.pop(0)
        if _prof[_x] == 3:
            continue
        for _y in _liens[_x]:
            if _y not in _prof:
                _prof[_y] = _prof[_x] + 1; _file.append(_y)
    _mots = [r for r in pages if os.path.dirname(r) in PAR_MOT and re.search(r'<html lang="%s"' % _l, pages[r])]
    _loin = [r for r in _mots if r not in _prof]
    profondeur_max[_l] = max([_prof[r] for r in _mots if r in _prof] or [0])
    if _loin:
        erreurs.append("%s : %d pages par mot à plus de 3 clics de l'accueil (%s…)" % (_l, len(_loin), ", ".join(_loin[:3])))
for _titre, _l in titres.items():
    if len(_l) > 1:
        erreurs.append("titre en double (%s) : %s" % (_titre, ", ".join(_l[:4])))
for _u in urls:
    if not _existe(_u[len(BASE):]):
        erreurs.append("adresse du sitemap sans page : " + _u)
if len(set(urls)) != len(urls):
    erreurs.append("adresses en double dans le sitemap")
if len(urls) > 50000:
    erreurs.append("plus de 50 000 adresses dans le sitemap")
if len(fichiers) > MAX_FICHIERS:
    erreurs.append("%d fichiers dans site/ (plafond %d)" % (len(fichiers), MAX_FICHIERS))
_mo = int(subprocess.run(["du", "-sm", "site"], capture_output=True, text=True).stdout.split()[0])
if _mo > MAX_MO:
    erreurs.append("site/ pèse %d Mo (plafond %d)" % (_mo, MAX_MO))
print("site construit pour", BASE, ":", len(fichiers), "fichiers,", _mo, "Mo,", len(urls_plan), "adresses dans le sitemap (", len(urls) - len(urls_plan), "pages par mot hors de Google )")
print("clics depuis l'accueil de la langue jusqu'à la page par mot la plus lointaine :", profondeur_max)
print("pages par mot :", ", ".join("%s %d" % (k, v) for k, v in sorted(compte_mot.items())), "| total", sum(compte_mot.values()))
if erreurs:
    print("\n%d ERREUR(S) :" % len(erreurs))
    for _e in erreurs[:60]:
        print("  -", _e)
    sys.exit(1)
