#!/usr/bin/env python3
"""Fabrique /mention-france-renov/index.html (01/01/2027) : en-tête et pied de page repris du site, questions écrites une seule fois.

    python3 construire.py [AAAA-MM-JJ de publication] [dossier de sortie]
"""
import html, json, os, re, shutil, sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = ICI
while not os.path.isdir(os.path.join(RACINE, 'site-dig')):
    RACINE = os.path.dirname(RACINE)
sys.path.insert(0, os.path.join(RACINE, 'outils'))
import typographie_fr  # noqa: E402

JOUR = sys.argv[1] if len(sys.argv) > 1 else '2027-01-02'
SORTIE = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ICI, 'mention-france-renov')
V = JOUR.replace('-', '')
MOIS = 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split()
a, m, j = (int(x) for x in JOUR.split('-'))
DATE = f"{'1er' if j == 1 else j} {MOIS[m - 1]} {a}"
ADRESSE = 'https://dig16.fr/mention-france-renov/'
TITRE = 'Mention France Rénov’ obligatoire : testez votre site'
RESUME = 'Depuis le 1er octobre 2026, un site qui propose isolation ou pompe à chaleur doit afficher le message France Rénov’. Test gratuit, code à coller, mesures.'
MESSAGE = 'Avant de vous engager, le service public vous informe gratuitement pour préparer et sécuriser votre projet : www.france-renov.gouv.fr'
LIEN = 'https://france-renov.gouv.fr/servicepublic'

QUESTIONS = [
    ('Un lien dans les mentions légales suffit-il ?',
     'Non. La DGCCRF répond que chaque page qui parle de ces travaux doit porter le lien. Mon conseil : placez la bannière juste avant le bas de page commun à tout le site, elle sera partout d’un coup.'),
    ('Je n’ai pas le label RGE, suis-je concerné ?',
     'Oui, si votre page ou votre flyer propose ces travaux. La DGCCRF regarde le contenu du support, pas la qualité de celui qui le diffuse. RGE veut dire « reconnu garant de l’environnement » : les textes ne font pas de ce label une condition.'),
    ('Je pose des fenêtres, suis-je concerné ?',
     'Cela dépend de votre page. Des fenêtres présentées comme de simples produits, non. Un remplacement de fenêtres proposé comme une rénovation énergétique, oui.'),
    ('Et mes devis ?',
     'Non. Un devis ou un contrat rédigé pour un client précis n’est pas une publicité. En revanche, une plaquette générale envoyée par e-mail en est une : elle doit porter le message.'),
    ('Puis-je mettre la bannière à mes couleurs ?',
     'Non. Aucune modification du message ni du dessin n’est acceptée, même pour l’accorder à votre logo. Utilisez les fichiers officiels tels quels.'),
    ('Mon flyer a été imprimé avant octobre 2026, puis-je finir le stock ?',
     'Mieux vaut non. L’arrêté ne prévoit pas de délai pour écouler un stock. La réponse de la DGCCRF est mal rédigée sur ce point, mais elle encourage à mettre les supports à jour « au plus vite ».'),
    ('La bannière doit-elle se voir sur téléphone ?',
     'Oui. Le message doit aussi apparaître sur la version mobile du site, en même temps que l’offre. Sur un petit écran, le texte de la bannière horizontale devient vite illisible : prenez la verticale.'),
]

LIGNES = [
    ('1 ligne', ['Avant de vous engager, le service public vous informe gratuitement pour préparer et sécuriser votre projet : <b>france-renov.gouv.fr</b>']),
    ('2 lignes', ['Avant de vous engager, le service public vous informe gratuitement', 'pour préparer et sécuriser votre projet : <b>france-renov.gouv.fr</b>']),
    ('3 lignes', ['Avant de vous engager, le service public', 'vous informe gratuitement pour préparer', 'et sécuriser votre projet : <b>france-renov.gouv.fr</b>']),
    ('4 lignes', ['Avant de vous engager, le service public', 'vous informe gratuitement pour', 'préparer et sécuriser votre projet :', '<b>france-renov.gouv.fr</b>']),
    ('5 lignes', ['Avant de vous engager,', 'le service public vous informe', 'gratuitement pour préparer', 'et sécuriser votre projet :', '<b>france-renov.gouv.fr</b>']),
]

CODE = f'''<a href="{LIEN}" target="_blank" rel="noopener" style="display:block;max-width:900px;margin:32px auto">
  <picture>
    <source media="(max-width: 600px)" srcset="ADRESSE-BANNIERE-VERTICALE.png">
    <img src="ADRESSE-BANNIERE-HORIZONTALE.png" style="display:block;width:100%;height:auto"
      alt="{MESSAGE}">
  </picture>
</a>'''

SUPPORTS = [  # l × h en millimètres
    ('Flyer A5', 148, 210), ('Carte de visite', 85, 55), ('Affiche A4', 210, 297), ('Affiche A3', 297, 420), ('Panneau de chantier 120 × 80 cm', 1200, 800),
]

SUPPORT_LIGNES = [
    ('Votre site', 'Une bannière cliquable vers le service public, sur chaque page qui parle de ces travaux.'),
    ('Promotion mise en avant sur une page', 'Le message accompagne aussi la promotion, même si la page porte déjà la bannière : il peut donc apparaître deux fois.'),
    ('Annonce en ligne, réseaux sociaux', 'Le message s’affiche en même temps que la publicité, et s’ouvre sur le service public quand on clique dessus.'),
    ('Annonces qui défilent', 'Le message peut venir après l’annonce, sur la même page, avec un astérisque dans le texte de l’annonce.'),
    ('Vidéo', 'Le message reste à l’écran pendant toute la vidéo.'),
    ('Flyer, plaquette, affiche, carte de visite', 'Un bandeau en bas du support, avec les mesures ci-dessous.'),
    ('Enseigne, véhicule, panneau de chantier, tenue, signature d’e-mail', 'Le message aussi, dès que le support parle de rénovation énergétique des logements.'),
    ('Radio', 'Le message est lu juste après la publicité.'),
]

e = html.escape
modele = open(os.path.join(RACINE, 'site-dig/contrat-site-internet-artisan/index.html'), encoding='utf-8').read()
presse = re.search(r'<aside aria-label="Dans la presse">.*?</aside>', modele, re.S).group(0)
haut = re.search(r'<header class="haut">.*?</header>', modele, re.S).group(0)
pied = re.search(r'<footer>.*?</footer>', modele, re.S).group(0)

nu = lambda t: re.sub(r'<[^>]+>', '', t)
donnees = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'Article', '@id': ADRESSE + '#article', 'headline': 'Mention France Rénov’ : votre site l’affiche-t-il ?', 'description': RESUME, 'inLanguage': 'fr-FR',
     'datePublished': JOUR, 'dateModified': JOUR, 'author': {'@id': 'https://dig16.fr/#organisation'}, 'publisher': {'@id': 'https://dig16.fr/#organisation'},
     'isPartOf': {'@id': 'https://dig16.fr/#site'}, 'mainEntityOfPage': ADRESSE, 'image': 'https://dig16.fr/img/mention-france-renov.jpg',
     'about': ['mention France Rénov’ obligatoire', 'article L. 122-26 du code de la consommation', 'arrêté du 7 juillet 2026', 'publicité pour la rénovation énergétique'],
     'citation': ['https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054569418', 'https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/faq-reglementation-sur-la-publicite-dans-le-secteur-de-la-renovation-energetique']},
    {'@type': 'WebApplication', '@id': ADRESSE + '#test', 'name': 'Test de la mention France Rénov’', 'url': ADRESSE, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Tous, dans un navigateur',
     'isAccessibleForFree': True, 'inLanguage': 'fr-FR', 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'EUR'}, 'provider': {'@id': 'https://dig16.fr/#organisation'}},
    {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Accueil', 'item': 'https://dig16.fr/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Mention France Rénov’', 'item': ADRESSE}]},
    {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': nu(r)}} for q, r in QUESTIONS]},
]}

tete = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" type="image/png" sizes="32x32" href="/img/marque/favicon-32.png">
<link rel="apple-touch-icon" href="/img/marque/apple-touch-icon.png">
<title>{TITRE}</title>
<link rel="canonical" href="{ADRESSE}">
<meta name="description" content="{e(RESUME)}">
<meta property="og:type" content="article">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="DIG16">
<meta property="og:title" content="{TITRE}">
<meta property="og:description" content="{e(RESUME)}">
<meta property="og:url" content="{ADRESSE}">
<meta property="og:image" content="https://dig16.fr/img/mention-france-renov.jpg">
<meta property="article:published_time" content="{JOUR}">
<meta property="article:modified_time" content="{JOUR}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f0e0c">
<link rel="preload" href="/moteur/polices/04ce1a617b.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/moteur/polices/d65c264453.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/moteur/polices/instrumentserif-geist-geistmono.css?v=20261210">
<link rel="stylesheet" href="/moteur/guide.css?v=20261229">
<link rel="stylesheet" href="/mention-france-renov/mention.css?v={V}">
<script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>
</head>
'''

corps = f'''<body><!--email_off-->
<a class="saut" href="#contenu">Aller au contenu</a>
{presse}
{haut}
<main id="contenu">
<article>
<div class="ouverture"><div class="cadre"><div class="deux centre mention"><div>
<h1>Mention France Rénov’&nbsp;: votre site l’affiche-t-il ?</h1>
<p class="chapo">Isolation, pompe à chaleur, panneaux solaires, poêle à bois : depuis le 1<sup>er</sup> octobre 2026, chaque page qui propose ces travaux doit porter un message officiel. Entrez l’adresse de votre site, je regarde s’il y est.</p>
<form class="test" id="test" novalidate>
<label>Adresse de votre site<input id="url" name="url" inputmode="url" autocomplete="url" autocapitalize="none" spellcheck="false" placeholder="ex. monentreprise.fr" required></label>
<div><button class="btn" id="go" type="submit">Lire ma page</button><span class="etiq">Gratuit, rien n’est enregistré</span></div>
</form>
<p id="etat" role="status" aria-live="polite"></p>
<noscript><p class="chapo">Le test a besoin de JavaScript. Tout le reste de la page se lit sans.</p></noscript>
</div>
<figure class="dessin">
<div class="ecran" aria-hidden="true"><span class="site">monentreprise.fr</span><span class="travaux">Pompe à chaleur, isolation</span><span class="lignes"><i></i><i></i><i></i></span><span class="bouton"></span>
<div class="banniere"><div class="logos"><span>logo République française</span><i></i><span>logo France Rénov’</span></div><p>Avant de vous engager,<br>le service public vous informe<br>gratuitement pour préparer<br>et sécuriser votre projet :<br><b>france-renov.gouv.fr</b></p></div></div>
<ul class="cotes"><li>Le message, mot pour mot</li><li>Fond blanc, deux filets noirs</li><li>Cliquable, vers le service public</li></ul>
<figcaption>Schéma. La vraie bannière, avec ses deux logos, se télécharge sur le site officiel.</figcaption>
</figure></div>
<section class="resultats" id="resultats" aria-label="Résultat du test"><div>
<p class="adresse-lue" id="adresse-lue"></p>
<h2 id="titre-res" tabindex="-1">Résultat</h2>
<p id="texte-res"></p>
<div class="liens" id="vers-code" hidden><a href="#site">Voir le code à coller</a><a href="#message">Voir le message officiel</a></div>
<div id="lignes"></div>
<div class="autres" id="autres"></div>
</div><div class="temoin" id="temoin" aria-hidden="true"></div></section>
</div></div>

<div class="feuille"><div class="cadre grille">
<div class="resume"><p><b>En résumé :</b> un site, un flyer ou un véhicule qui propose des travaux de rénovation énergétique de logements doit afficher le message France Rénov’, <b>sans y changer un mot</b>. Sur un site, c’est une bannière cliquable, sur <b>chaque page</b> qui parle de ces travaux. L’amende peut atteindre 15 000 € pour une entreprise individuelle et 75 000 € pour une société.</p></div>
<nav class="sommaire" aria-label="Sommaire"><ol>
<li><a href="#concerne">Êtes-vous concerné ?</a></li>
<li><a href="#message">Le message officiel</a></li>
<li><a href="#site">Le poser sur votre site</a></li>
<li><a href="#supports">La règle selon le support</a></li>
<li><a href="#mesures">Les mesures sur un imprimé</a></li>
<li><a href="#amende">Amende et calendrier</a></li>
<li><a href="#questions">Questions fréquentes</a></li>
</ol></nav>
<div class="texte">

<h2 id="concerne">Êtes-vous concerné ?</h2>
<div class="reponse"><p>C’est le contenu qui compte, pas votre label. Dès qu’un support propose des travaux qui <b>réduisent la consommation d’énergie d’un logement</b> ou qui <b>produisent de l’énergie renouvelable</b>, il doit porter le message. Les textes ne font aucune différence selon que ces travaux sont aidés ou non.</p></div>
<div class="partage">
<div><h3>Oui</h3><ul><li>isolation, pompe à chaleur, panneaux solaires, chauffe-eau solaire, chauffage au bois ;</li><li>le remplacement de fenêtres proposé comme une rénovation énergétique ;</li><li>une offre qui mélange embellissement et économies d’énergie ;</li><li>l’audit énergétique d’un logement ;</li><li>les entreprises de travaux, mais aussi les fabricants, les distributeurs et Mon Accompagnateur Rénov’.</li></ul></div>
<div><h3>Non</h3><ul><li>un devis ou un contrat rédigé pour un client précis ;</li><li>des fenêtres présentées comme de simples produits, sans travaux de rénovation énergétique ;</li><li>une fiche d’information dans un annuaire ;</li><li>des travaux sans effet sur l’énergie, comme la peinture, s’ils sont proposés seuls.</li></ul></div>
</div>
<p class="maj">Exemples choisis par DIG16 d’après la définition et les réponses de la DGCCRF. Ce n’est pas une liste officielle.</p>

<h2 id="message">Le message officiel</h2>
<p>C’est la « mention » dont tout le monde parle : une <b>bannière</b> sur un site, un <b>bandeau</b> sur un imprimé, et toujours le même texte. Il est fixé par l’annexe I de l’arrêté du 7 juillet 2026. La répression des fraudes (DGCCRF) prévient : <q>Aucune modification du message d’information et de la charte graphique prévue à l’annexe III ne peut être acceptée.</q></p>
<div class="copie"><blockquote id="phrase">{MESSAGE}</blockquote><button class="btn second" type="button" data-copier="phrase" hidden>Copier le message</button><span role="status"></span></div>
<p>L’annexe I écrit l’adresse avec « www », le dessin officiel sans. Les deux viennent de l’arrêté.</p>

<h2 id="site">Le poser sur votre site</h2>
<ol>
<li><b>Téléchargez les fichiers officiels</b> sur la <a href="https://france-renov.gouv.fr/professionnels" rel="noopener">page de France Rénov’ destinée aux professionnels</a>, ou dans <a href="https://anah.keepeek.com/p?t=bshTp52Iy#/share" rel="noopener">l’espace de partage de l’Anah</a>, l’Agence nationale de l’habitat. Le plus sûr est de ne rien redessiner.</li>
<li><b>Ajoutez deux images à votre site :</b> la bannière horizontale, et la verticale pour les téléphones. L’arrêté admet les deux formes.</li>
<li><b>Collez ce code</b> dans un bloc « HTML » ou « code » de votre site, en remplaçant les deux adresses en majuscules par celles de vos images.</li>
</ol>
<div class="copie"><pre id="code">{e(CODE, quote=False)}</pre><button class="btn second" type="button" data-copier="code" hidden>Copier le code</button><span role="status"></span></div>
<p><b>Où la mettre ?</b> Mon conseil : sur une bande à elle, juste avant le bas de page commun à tout le site. Ainsi, aucune page n’est oubliée. Les textes ne fixent pas l’endroit. L’arrêté demande qu’elle soit facile à lire, qu’elle se distingue de votre publicité, et que rien ne la cache ni ne la coupe.</p>
<p><b>Une promotion en avant ?</b> Dans un encart ou une fenêtre qui s’ouvre, ajoutez aussi le message avec elle, même si le bas de page le porte déjà.</p>
<p><b>Votre site n’accepte pas la bannière ?</b> L’arrêté permet de la remplacer par un encart, une simple image à télécharger sur <a href="{LIEN}" rel="noopener">france-renov.gouv.fr/servicepublic</a>. Gardez un lien vers cette même adresse.</p>
<p><b>Quelqu’un d’autre s’occupe de votre site ?</b> Envoyez-lui l’adresse de cette page : tout y est.</p>

<h2 id="supports">La règle selon le support</h2>
<div class="long"><table><thead><tr><th scope="col">Support</th><th scope="col">Ce qu’il faut faire</th></tr></thead><tbody>
{''.join(f'<tr><th scope="row">{s}</th><td>{t}</td></tr>' for s, t in SUPPORT_LIGNES)}
</tbody></table></div>

<h2 id="mesures">Les mesures sur un imprimé</h2>
<p>Le bandeau se place en bas. Sa hauteur est d’au moins <b>7 %</b> de celle du support, et il reste au moins <b>2 %</b> de marge sous lui. Choisissez votre support :</p>
<div class="mesures"><div>
<label>Support<select id="support">{''.join(f'<option data-l="{l}" data-h="{h}">{n}</option>' for n, l, h in SUPPORTS)}<option value="libre" data-l="0" data-h="0">Une autre hauteur</option></select></label>
<label id="libre" hidden>Hauteur du support, en centimètres<input id="hauteur" inputmode="decimal" autocomplete="off" value="100"></label>
<dl aria-live="polite"><div><dt>Hauteur du bandeau, au moins</dt><dd id="bandeau-mm">14,7&nbsp;mm</dd></div><div><dt>Marge sous le bandeau, au moins</dt><dd id="marge-mm">4,2&nbsp;mm</dd></div></dl>
</div><div class="planche" aria-hidden="true"><div class="support"><div class="bande"></div></div></div></div>
<p>C’est un minimum : si le message ne se lit pas, agrandissez le bandeau. Et <b>ces mesures ne suffisent pas</b>&nbsp;: le modèle officiel fixe aussi la police, la place des logos, les marges et les filets. Partez du fichier officiel, et donnez-le à votre imprimeur. Le texte ne se coupe pas n’importe où :</p>
<ul class="coupes">{''.join(f'<li><span>{n}</span><span class="t">{"".join(f"<span>{x}</span>" for x in l)}</span></li>' for n, l in LIGNES)}</ul>

<h2 id="amende">Amende et calendrier</h2>
<p>L’obligation vient de la loi du 30 juin 2025 contre les fraudes aux aides publiques (article L. 122-26 du code de la consommation). L’arrêté qui fixe le message s’applique depuis le <b>1<sup>er</sup> octobre 2026</b>.</p>
<p>L’amende administrative peut aller jusqu’à <b>15 000 €</b> pour une personne physique (entreprise individuelle, micro-entreprise) et <b>75 000 €</b> pour une société. La DGCCRF écrit, le 10 novembre 2026, que <q>dans les tout premiers mois</q> ses contrôles ne donneront lieu qu’à des <q>mesures pédagogiques</q>. Elle ne dit pas quand cette période s’arrête.</p>

<h2 id="questions">Questions fréquentes</h2>
{''.join(f'<details><summary><span>{q}</span></summary><div><p>{r}</p></div></details>' for q, r in QUESTIONS)}

<div class="appel">
<p><b>Votre site date un peu ? Voyez-le refait, avant de décider.</b> Je refais gratuitement votre page d’accueil, pour que vous compariez sur votre téléphone. Et sur votre site, je pose la mention France Rénov’ partout où elle est demandée.</p>
<a class="btn" href="/#contact">Demander ma démo gratuite</a>
<div class="liens"><a href="/test-du-pouce/">Le test du pouce</a><a href="/#offres">Les offres</a><a href="/contrat-site-internet-artisan/">4 questions avant de signer</a><a href="/etude-sites-artisans-rge-france/">Étude : les professionnels RGE sans site</a><a href="/facturation-electronique-artisans/">L’autre obligation : la facture électronique</a></div>
</div>

<h2>Sources</h2>
<ul class="sources">
<li><a href="https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054569418" rel="noopener">Arrêté du 7 juillet 2026</a>, Journal officiel du 31 juillet 2026, texte 29, avec ses trois annexes. Lu en entier le 1<sup>er</sup> janvier 2027.</li>
<li>DGCCRF, <a href="https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/faq-reglementation-sur-la-publicite-dans-le-secteur-de-la-renovation-energetique" rel="noopener">questions et réponses sur la publicité dans la rénovation énergétique</a>, page écrite le 10 novembre 2026. Lue en entier le 1<sup>er</sup> janvier 2027.</li>
<li>France Rénov’, <a href="https://france-renov.gouv.fr/actualites/publicite-pour-la-renovation-energetique-obligation-desormais-de-faire-reference-au" rel="noopener">obligation de faire référence au service public</a>, 31 juillet 2026.</li>
<li>Fédération française du bâtiment, <a href="https://www.ffbatiment.fr/actualites-batiment/actualite/renovation-energetique-nouvelle-obligation-de-reference-au-service-public-france-renov" rel="noopener">nouvelle obligation de référence à France Rénov’</a>, 1<sup>er</sup> septembre 2026.</li>
</ul>
<p class="maj">Page publiée le {DATE.replace('1er', '1<sup>er</sup>')}. DIG16 est une entreprise privée, sans lien avec France Rénov’, l’Anah ni l’État. Ce guide et ce test ne remplacent pas un avis juridique. Le test lit la seule page indiquée, au moment où vous le lancez ; ni l’adresse ni le résultat ne sont enregistrés.</p>
</div></div></div>
</article>
</main>
{pied}
<script src="/mention-france-renov/regles.js?v={V}" defer></script>
<script src="/mention-france-renov/mention.js?v={V}" defer></script>
<script src="/moteur/guide.js?v=20261229" defer></script>
<script src="/mesure.js" defer></script>
<!--/email_off--><script src="/moteur/barre.js?v=20261230" defer></script>
</body>
</html>
'''
page, _ = typographie_fr.passer(tete + corps, True)
debut, suite = page.split('</head>', 1)  # rien ne se coupe en fin de ligne : « 15 000 € », « 1er octobre », « suffit-il »
suite = re.sub(r'(?<=\d) (?=000\b)', '&nbsp;', suite)
suite = re.sub(r'(1<sup>er</sup>|\b\d{1,2}) (?=(?:%s) \d{4})' % '|'.join(MOIS), r'\1&nbsp;', suite)
morceaux = re.split(r'(<script.*?</script>|<pre.*?</pre>|<nav.*?</nav>|<[^>]+>)', suite, flags=re.S)
suite = ''.join(x if i % 2 else re.sub(r'\b(\w+(?:-t)?-(?:il|vous|le|je|mail))\b', r'<span class="mot">\1</span>', x) for i, x in enumerate(morceaux))
page = debut + '</head>' + suite
os.makedirs(SORTIE, exist_ok=True)
shutil.copyfile(os.path.join(RACINE, 'outils/mention_renov/regles.js'), os.path.join(SORTIE, 'regles.js'))
open(os.path.join(SORTIE, 'index.html'), 'w', encoding='utf-8').write(page)
print('écrit', SORTIE, len(page) // 1024, 'Ko', '| titre', len(TITRE), '| description', len(RESUME))
