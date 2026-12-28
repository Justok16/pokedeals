# 67 — Audit référencement complet du 18/10/2026 (site, réseaux, sites clients)

Demande de l'utilisateur (17/10 au soir) : « es-tu à ton maximum ? » puis « fais tout ça maintenant au maximum
de tes capacités ». Tout ce qui suit a été mesuré ou vérifié le 18/10/2026, outils cités à chaque ligne.

## 1. Ce qui a été mesuré

| Contrôle | Résultat | Outil |
|---|---|---|
| Note technique du site (5 pages) | **99,4 / 100**, 0 défaut grave ou moyen, 1 défaut léger : 6 images sans texte alternatif sur l'accueil | OpenRush `audit_site` |
| Titres (≤ 60 car.), descriptions (≤ 160), un seul H1, canonique, langue, Open Graph, données structurées valides | Tout conforme, sauf `le-projet` : titre 66 car., description 182 car. | script maison (lecture du HTML) |
| Redirections | `http` → `https` 301 ✅ ; `/prestige.html` → `/prestige` 308 ✅ ; **`www.dig16.fr` répondait en 200 sans redirection** (deux copies du site pour Google) ❌ | `curl` |
| Compression, en-têtes de sécurité, 404 | Brotli actif, en-têtes complets, page 404 en `noindex` ✅ | `curl` |
| robots.txt et robots des IA | Tout autorisé sauf `/m/` (maquettes privées) ; aucun robot d'IA bloqué (GPTBot, ClaudeBot, PerplexityBot, Google-Extended peuvent citer le site) ✅ | lecture du fichier |
| `llms.txt`, sitemap | Présents et à jour ✅ | lecture |
| Fiche Google | Validée, catégorie « Concepteur de sites Web », 8 photos, **0 avis**, **site indiqué `https://www.dig16.fr/`** (avec www) | OpenSEO `get_business_profile` |
| Recherches réelles en France (volumes mensuels) | « création site internet artisan » 140, « site internet artisan » 110, « creation site internet artisan » 110, « site internet pour artisan » 50 ; le reste < 30 | OpenRush `research_keywords` |
| Réseaux : YouTube | Présentation complète (sites internet, artisans, Charente, 49 €, 0 € de création, démo gratuite) ✅ | page publique lue |
| Réseaux : TikTok | Bio « Sites internet pour artisans et commerçants de Charente. Dès 49 €/mois. » ✅ ; **aucun lien** dans la bio (champ vide) | page publique lue |
| Réseaux : Instagram, Facebook, Threads, X | **Non lisibles depuis le conteneur** (Instagram 429, Facebook 400, Threads et X sans contenu sans connexion) → contrôle sur capture de l'utilisateur | `curl` |

## 2. Ce qui a été fait le 18/10 (mis en ligne, testé)

1. **Une seule adresse** : `site-dig/functions/_middleware.js` redirige `www.dig16.fr` vers `dig16.fr` (301). Le fichier
   `_redirects` de Cloudflare Pages ne sait pas rediriger un domaine entier (documentation Cloudflare lue le 18/10).
2. **6 textes alternatifs** ajoutés aux images de l'accueil (recherche d'images Google + accessibilité).
3. **`le-projet`** : titre ramené à 58 caractères, description à 156.
4. **Nouvelle page** `https://dig16.fr/site-internet-artisan/` : « Site internet pour artisan : le guide avant de
   choisir » (≈ 1 300 mots). Construite pour les recherches réelles (« site internet artisan », « création site
   internet artisan », « site internet pour artisan ») et pour les moteurs à IA : réponse en 40–60 mots en tête de
   chaque section, tableau comparatif, liste de vérification, 6 questions en données structurées `FAQPage`,
   `Article` daté, fil d'Ariane, sources citées en bas (documentation Google sur l'indexation mobile, règles Google
   sur les avis, lues le 18/10). Rien d'invérifié : les seuls chiffres sont ceux de DIG16.
   Contrôles : `test_pages.py` (ordinateur + téléphone) ✅, `audit_acces.py` 0 problème, `lisibilite.py` 0,
   `anti_generique.py` OK, orthographe (seules remarques : citation en anglais, balisée `lang="en"`), rendu relu sur
   capture à 320, 390 et 1 440 px (tableau en cartes sur téléphone), aucune erreur console.
5. **Maillage** : lien vers le guide dans le pied de page de l'accueil, de Prestige, du test du pouce, du projet ;
   lien dans le texte de « Le projet » ; sitemap et `llms.txt` mis à jour ; IndexNow envoyé après la mise en ligne.
6. **Kit « avis Google »** (`outils/kit_avis.py`) : carte A6 à 300 ppp avec QR code vers la page « Laisser un
   avis » de la fiche (lien direct `search.google.com/local/writereview?placeid=…`, testé 200), QR décodé sur
   l'image finale (OpenCV), polices du site incorporées ; messages SMS et email prêts ; réponses types aux avis.
   Fait pour DIG16 (`supports/avis/`) ; le même outil servira à chaque client de l'offre Visibilité
   (`65-seo-sites-clients.md`). Règles Google sur les avis rappelées dans l'outil : jamais payés, jamais
   inventés, jamais de tri des clients contents.

7. **Vérifié en ligne après mise en ligne (00:30 UTC)** : `www.dig16.fr/le-projet/` → 301 vers `dig16.fr/le-projet/` ;
   nouvelle page en 200 ; plus aucune image sans `alt` sur l'accueil ; IndexNow : 6 adresses signalées (200).
   **Lighthouse (téléphone simulé)** : guide 100 / 100 / 100 / 100 (performance, accessibilité, bonnes pratiques,
   SEO), LCP 1,1 s, CLS 0 ; accueil 94 / 100 / 100 / 100, LCP 1,8 s, CLS 0.

## 3. Ce qui reste, et pourquoi

| Levier | État | Pourquoi ce n'est pas fait par Claude |
|---|---|---|
| **Avis Google** (1er critère local) | 0 avis | Ils viennent des clients réels. Kit prêt ; à remettre à chaque client satisfait |
| **Liens entrants** | Quasi aucun | Ils viennent des organismes (25 contactés le 13/10, relance le 27/10), d'Atout Ruffec, de la presse (Charente Libre le 27/10), des sites clients (« Site réalisé par DIG16 ») |
| **Bios Instagram, Facebook, Threads, X** | Non vérifiables d'ici | Captures de l'utilisateur ; textes proposés au § 4 |
| **Lien dans la bio TikTok** | Vide | À ajouter par l'utilisateur si TikTok le permet sur ce compte (à vérifier sur l'écran, pas de parcours de mémoire) |
| **Site de la fiche Google** | `https://www.dig16.fr/` | La redirection règle le problème ; par propreté, l'utilisateur peut mettre `https://dig16.fr/` (facultatif) |
| **Statistiques réelles** (Search Console, Bing) | Site trop récent (ouvert le 09/10) | Premier point statistiques lundi 19/10 à 8 h 47, puis chaque lundi ; revue mensuelle le 1er |
| **Pages « par ville »** | Volontairement non faites | 10 à 20 recherches par mois par ville : pages minces pénalisées ; à revoir dans 3 mois avec les données réelles |

## 4. Présentations des réseaux : textes proposés (à coller si la capture montre autre chose)

**Version du 24/10 (demande de l'utilisateur : insister sur « il suffit de faire défiler avec le pouce »)**, à coller
à la place des textes du tableau ci-dessous. Limites vérifiées le 24/10 : Instagram 150, Threads 150, X 160, TikTok 80
caractères ; Facebook ne publie pas de limite pour la bio de page, d'où une version courte.

| Réseau | Bio (nombre de caractères) |
|---|---|
| Instagram | Sites internet pour artisans de Charente 📱 Vos clients n'ont qu'à faire défiler avec le pouce. Dès 49 €/mois, à votre nom. Démo gratuite 👇 (138) |
| Threads | Sites internet pour artisans de Charente. Vos clients n'ont qu'à faire défiler avec le pouce. Dès 49 €/mois, à votre nom. Démo gratuite sur dig16.fr (148) |
| X | Sites internet pour artisans et commerçants de Charente. Sur téléphone, on fait défiler avec le pouce et tout y est. Dès 49 €/mois, à votre nom. (144) |
| TikTok | Sites pour artisans de Charente : tout au bout du pouce. Dès 49 €/mois. (71) |
| Facebook (bio courte) | Sites internet pour artisans de Charente. Vos clients n'ont qu'à faire défiler avec le pouce. |


Tous citent le métier, la cible, le département et le site ; aucune donnée personnelle, aucun parcours.

| Réseau | Texte court (bio) | Lien |
|---|---|---|
| Instagram `dig16fr` | Sites internet pour artisans et commerçants de Charente. 0 € de création, dès 49 €/mois, à votre nom. Votre page d'accueil refaite gratuitement 👇 | https://dig16.fr/ |
| Threads `dig16fr` | Sites internet pour artisans et commerçants de Charente. Dès 49 €/mois, à votre nom. Démo gratuite sur dig16.fr | https://dig16.fr/ |
| Facebook (présentation courte) | DIG16 crée des sites internet pour les artisans, commerçants et indépendants de Charente : modernes, rapides, pensés pour le téléphone, à votre nom. 0 € de création, dès 49 €/mois. Votre page d'accueil refaite gratuitement avant de décider. | https://dig16.fr/ |
| X `@dig16charente` | Sites internet pour artisans et commerçants de Charente. 0 € de création, dès 49 €/mois, à votre nom. Démo gratuite. | https://dig16.fr/ |
| TikTok `dig16fr` | Sites internet pour artisans et commerçants de Charente. Dès 49 €/mois. (déjà en place) | à ajouter si possible |
| YouTube `@dig16fr` | Présentation déjà complète (vérifiée le 18/10) | déjà en place |

Catégorie à vérifier sur chaque profil professionnel : « Concepteur de sites Web » / « Conception de sites web »,
la même que sur la fiche Google.

**Ajout du 18/10 (grille de profil d'instagram-agent-skill, MIT, lue en entier)** : sur Instagram, le champ « Nom »
(ligne en gras, différent du @) est lu par la recherche Instagram. Il est **déjà bon** : « DIG16 · Sites internet
Charente », posé le 11/10 (`64` § 0) : métier cherché + département ; on le garde. À la capture,
noter le profil sur la grille de 100 points (nom, 1re ligne de bio, épingles, lien unique, couvertures lisibles) et
corriger dans l'ordre des points perdus. **Trois publications épinglées**, trois rôles : l'offre (vidéo de présentation
DIG16), un conseil utile (conseil 1, « Votre site est-il vraiment à vous ? »), puis la preuve (remplacée par le premier
avis ou le premier site client dès qu'il existe).

## 5. Pour les sites des clients (ajouté à `65-seo-sites-clients.md`)

- À la livraison : `python3 outils/kit_avis.py "<Nom>" <place_id> <dossier privé>` → carte à imprimer (A6) et
  messages ; le `place_id` se lit avec OpenSEO `get_business_profile` (nom ou cid de la fiche du client).
- Une seule adresse par site (www → sans www ou l'inverse, jamais les deux en 200) : même middleware.
- Texte alternatif sur chaque image, titre ≤ 60, description ≤ 160, une page par service, FAQ en données
  structurées quand il y a de vraies questions de clients.

## 6. Profil Instagram noté sur capture (18/10/2026, 04:48 heure du téléphone) — 61 / 100

Grille `ig-profile` (12 critères). Constat : nom « DIG16 · Sites internet Charente », catégorie « Web Designer », bio de
131 caractères finissant par « → dig16.fr », lien « dig16.fr et 1 autre », 6 publications, 6 abonnés, 370 vues sur 30 jours.

| Critère | Note | Constat → correction |
|---|---|---|
| Nom (recherche) | 12/12 | Conforme |
| 1re ligne de bio | 11/12 | Conforme (pour qui, quoi, où) |
| Suite de la bio | 6/8 | « → dig16.fr » répète le lien → remplacer par « Démo gratuite 👇 » (136 car., offre déjà sur le site) |
| 3 publications épinglées | 0/10 | Aucune → épingler l'offre (« Un site avec DIG16, comment ça se passe ? »), le conseil (« Votre fiche Google : 3 choses à vérifier »), le lancement (« DIG16 est lancé ») ; plus tard la preuve (1er avis ou site client) |
| Lien | 5/8 | Deux liens : n'en garder qu'un (dig16.fr) sauf si le 2e est utile → **2e lien à identifier** |
| Stories à la une | 0/8 | Aucune ; en pause avec les réseaux (à reprendre après le 1er client : Tarifs, Comment ça marche, Réalisations, Qui je suis) |
| Grille lisible | 5/8 | Un reel à couverture noire (41 vues) et le 1er visuel coupé sur les côtés ; couverture **non modifiable après publication** (aide Instagram « Reel size & aspect ratios », lue le 18/10) → les vidéos « Le conseil » ont une 1re image lisible (contrôle de `fabriquer.py`) ; visuels futurs en 4:5 avec marges latérales |
| Photo | 5/6 | Logo, adapté à une marque |
| Identifiant | 5/6 | `dig16fr` partout sauf X (`@dig16charente`) ; on ne change rien (risque de perdre l'ancien nom) |
| Catégorie, contact | 4/6 | Catégorie cohérente ; boutons de contact visibles seulement des visiteurs → à vérifier depuis un autre compte |
| Activité récente | 8/10 | Publication dans les 7 jours (15/10) ; réponses aux commentaires à suivre |
| Story du jour | 0/6 | En pause (décision du 05/10) |

Après les 3 corrections faciles (bio, épingles, lien unique) : ≈ 76 / 100 ; le reste dépend des stories et de la preuve
client. Épingler : publication → « ⋯ » en haut à droite → « Épingler à la grille principale » (3 au maximum ; aide
Instagram « Pin a post to the top of your profile », lue le 18/10 ; libellé français exact à confirmer sur l'écran).

## 7. Objectif « premier sur “création site web Charente” » (demande de l'utilisateur du 05/11/2026)

Mesuré le 05/11/2026 :
- dig16.fr est **indexé** (accueil, guide, projet, Prestige : « Submitted and indexed », Search Console) mais n'apparaît presque jamais : **1 seule impression en 28 jours** (Search Console, 06/10 → 02/11). Site ouvert le 09/10 : pas encore d'ancienneté ni de liens.
- Page de résultats « création site web Charente » (France, 05/11) : **carte locale en tête** (6 fiches, dont WEBCREATION16 avec 19 avis, Forgit Web 99 avis, Tassita Création 22 avis), puis des pages dédiées « création de site internet en Charente » et des agences d'Angoulême, Cognac, Charente-Maritime.
- Demande réelle (index de mots-clés, France) : « création site internet charente » ≈ 10 recherches/mois ; « … charente-maritime » ≈ 110/mois. Le volume « site web Charente » est trop faible pour être mesuré.
- Fiche Google DIG16 : catégorie « Concepteur de sites Web », revendiquée, 8 photos, **0 avis**, sans horaires.

Fait le 05/11 : page dédiée `/creation-site-internet-charente/` (une seule page départementale, pas de pages « par ville » : règle du § 3), données structurées Service + FAQ + fil d'Ariane, liens depuis tous les pieds de page, sitemap, llms.txt, version Markdown, IndexNow.

Ce qui fera monter DIG16 (par ordre d'effet) :
1. **Avis Google réels** (1er critère de la carte locale) : le premier client et le site offert en cours ; jamais d'avis payé, inventé ou demandé à des proches qui ne sont pas clients.
2. **Liens et citations locales** : Atout Ruffec (page des membres), CCI, communauté de communes, presse (Charente Libre), « Site réalisé par DIG16 » sur chaque site client.
3. **Fiche Google active** : publications réactivées après la réponse de Google, doublons supprimés, horaires « toujours joignable ».
4. **Temps** : un site neuf met en général plusieurs mois à gagner des places ; mesure mensuelle (rappel du 07/12).

**Mesure mensuelle du 07/12/2026** (Search Console via OpenSEO, 07/11 → 04/12, 28 jours) :
- dig16.fr : **77 impressions** (1 le 05/11), **3 clics**, tous sur la requête « dig16 » (position 4,2).
- Page `/creation-site-internet-charente/` : **17 impressions** (« creation site internet charente » 9, position 91 ; « sites internet en charente » 3, position 52 ; « dig16 » 3 ; 2 autres requêtes à 1). Toujours hors des 5 premières pages de Google.
- Page `/site-internet-artisan/` : **30 impressions**, dont « site internet artisan » 20 (position 76) et « quel site internet pour artisan » 5 (position 96).
- « création d'entreprise ruffec » : 11 impressions sur `/le-projet/` (position 73), sans intérêt commercial.
- Résultats web (Firecrawl, France, 30 premiers, 07/12) pour « création site web Charente », « création site internet Charente » et « site web Charente » : **dig16.fr absent** des 3. En tête : annuaires (PagesJaunes, Sortlist, LocalBiz) et pages « création site internet Charente » d'agences (Subdelirium, Digital Unicorn, 16h33, Agence42, Agence Centaure, Mon Alliée Digitale).
- Carte locale et avis de la fiche Google : **non mesurés** (outils payants d'OpenSEO : 1 crédit restant, budget 0 €). Dernier relevé : 0 avis.
- **07/12 (soir)** : étude référencée sur data.gouv.fr (réutilisation du jeu ADEME « Liste des entreprises RGE », lien vers la page de l'étude) : https://www.data.gouv.fr/reuses/sites-internet-des-entreprises-rge-de-charente-combien-souvrent-depuis-lannuaire-officiel-decembre-2026
- **07/12 (après-midi), actions de la « carte blanche »** : étude locale publiée pour gagner des liens (`/etude-sites-artisans-rge-charente/`) ; annuaires gratuits tentés (66 § 7) ; France Num (annuaire des « Activateurs », lien officiel) à demander dès le 09/04/2027.
- **11/12** : indexation relue (Search Console) : 8 pages sur 10 indexées ; `/etude-sites-artisans-rge-charente/` et `/facturation-electronique-artisans/` « explorées, actuellement non indexées » (pages des 07 et 09/12, à relire le 04/01). Lighthouse mobile en local : accueil 99/100/100/100 (LCP 1,7 s), `/site-internet-artisan/` et `/creation-site-internet-charente/` 100/100/100/100. 28 jours (11/11 → 08/12) : « creation site internet charente » 16 impressions, position 85,6 ; « site internet artisan » 12 impressions, position 62,3.
- Bilan : la visibilité a été multipliée par 77 en un mois mais reste très loin (positions 50 à 96). Les requêtes proches ne demandent pas de nouvelle page ; les leviers restent les avis réels, les liens locaux et le temps. Prochaine mesure : lundi 04/01/2027.
- **18/12 (ajout)** : à chaque mesure mensuelle, lire aussi le rapport « IA générative » de Search Console (Performances : clics et taux de clics venus des aperçus IA et d'AI Mode, compté depuis le 01/12/2026 ; source : reel DhDr_1ESSoa, vérifié par recherche web le 18/12).
- **28/12, analyse « gains rapides » et IA de Google** (Search Console, 25/09 → 25/12) : aucune requête commerciale entre les positions 4 et 20 (seule « dig16 », 9 affichages, position 6,8, page Prestige) : rien à optimiser de ce côté. **Réponses de l'IA de Google : 42 affichages et 3 clics** (accueil 20 et 2 ; mentions légales 15 et 1 ; le projet 3 ; page Charente 2 ; Prestige 2). Sur les 28 derniers jours, 0 clic Google au total. L'IA montre surtout DIG16 par son accueil et ses mentions légales, sans doute sur son nom (les requêtes ne sont pas données par Google) ; petit échantillon.

## 8. Exécution du prompt de référencement (05/11/2026, après-midi)

| Constat | Impact | Source | Date |
|---|---|---|---|
| 0 domaine référent connu vers dig16.fr | Fort : premier frein des résultats classiques | index de liens (OpenRush, inspect_backlinks) | 05/11/2026 |
| « site web Charente » : carte locale de 3 fiches (19, 17 et 96 avis), pages dédiées « création de site internet en Charente » en tête | Fort : avis + page dédiée attendus | page de résultats France | 05/11/2026 |
| « site internet artisan Charente » : le compte Instagram @dig16fr est déjà 8e | Encourageant : la marque commence à exister | page de résultats France | 05/11/2026 |
| « création site internet Ruffec » : pas de carte locale, DIG16 absent ; résultats d'agences d'Angoulême et d'annuaires | Moyen : la fiche Google (zone desservie, centre vers Angoulême) ne ressort pas sur Ruffec | page de résultats France | 05/11/2026 |
| Fiche Google : 0 avis, pas de liste de services, pas d'horaires | Fort pour la carte | fiche (cid 6460190242230506490) | 05/11/2026 |
| Vitesse mobile : non remesurée (quota du jour de PageSpeed atteint) ; contrôles internes sans alerte | — | PageSpeed / test_pages.py | 05/11/2026 |

Fait : page Charente (§ 7), lien dans le texte de l'accueil, liens Threads retirés, tests sans alerte, IndexNow.
À l'utilisateur (gestes impossibles par les outils) : services et zone de la fiche Google, lien Atout Ruffec, code Bing Places.
05/11 (soir) : services de la fiche Google ajoutés (« C'est bon ») ; lien Atout Ruffec sans objet (pas de site, l'association communique par WhatsApp) ; reste le code Bing Places. Liens entrants à chercher ailleurs : CCI, communauté de communes, presse, annuaires gratuits sérieux, sites clients.
Écartés : sites « comparateurs » qui revendent des demandes de devis (prix-creation-site-internet.fr, digital-charente.fr : pas d'inscription d'entreprise, pas de lien utile).

**15/11/2026 : comparaison de la fiche Google de DIG16 avec les 15 fiches « Concepteur de sites Web » de Charente qui ont le plus d'avis** (OpenSEO, lu le 15/11 ; idée du reel Derv3qlu8Jx). DIG16 : catégorie principale « Concepteur de sites Web », aucune catégorie supplémentaire réelle (seulement la mention de zone de service), aucun avis, 8 photos, pas d'horaires (voulu). Concurrents : de 1 à 8 catégories supplémentaires (les plus fréquentes : service de marketing Internet, agence de publicité ou de marketing, graphiste, hébergement de sites, consultant en marketing) et de 13 à 288 avis, notes de 4,1 à 5. Deux écarts : 1) les **avis**, de loin le plus important : rien à faire avant le premier client (jamais d'avis payé, inventé ou trié) ; le kit avis part avec chaque site livré ; 2) les **catégories** : une seule catégorie supplémentaire est réelle chez nous, « Service de marketing Internet » (aide à la fiche Google et à la présence locale, déjà dans la description) ; « hébergement », « graphiste » et « agence de publicité » ne le sont pas. Geste à faire par l'utilisateur (parcours officiel dans `connaissances/parcours-verifies.md`) ; Google peut redemander une validation de la fiche : décision laissée à l'utilisateur. **Décision de l'utilisateur du 16/11 : non, ne plus la proposer.**



## Test des 30 secondes (ajout du 06/12/2026, vidéo 49hGK1f7BKI)

Avant d'écrire ou de faire écrire une page (dig16.fr ou site client) : « n'importe qui obtiendrait-il la même page en 30 secondes avec une IA ? » Si oui, ne pas la publier telle quelle : y mettre des faits propres et vérifiables (prix réels, garanties, photos de vrais chantiers, réponses aux vraies questions des clients). Peu de pages, chacune utile.
