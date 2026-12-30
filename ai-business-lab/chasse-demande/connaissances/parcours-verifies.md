# Parcours vérifiés dans les applis (guidage pas à pas de l'utilisateur)

Créé le 11/10/2026 après la remarque de l'utilisateur : des indications de menus données de mémoire étaient
fausses (menus renommés, options disparues), ce qui lui a fait perdre du temps.

## Méthode obligatoire avant de guider l'utilisateur dans une appli ou un site

1. **Le faire soi-même d'abord** si un connecteur ou un outil le permet (Metricool, Gmail, Drive, Vercel, GitHub…).
   L'utilisateur n'agit que pour ce qui exige son compte ou son identité.
2. **Chercher ici** si le parcours a déjà été vérifié (tableau ci-dessous). Si oui, le donner tel quel.
3. Sinon, **lire la page d'aide officielle actuelle** de l'éditeur (recherche web, date de la page) avant d'écrire
   les étapes, et citer le lien. Ne jamais décrire un menu de mémoire.
4. **Un écran à la fois** quand le parcours n'est pas vérifié : demander une capture de l'écran de départ, donner
   seulement la ou les 2 prochaines touches, puis attendre la capture suivante. Dire clairement « je n'ai pas vu
   cet écran, envoie-moi une capture si ça ne correspond pas ».
5. **Prévoir l'alternative** dès le départ (ex. « si l'option n'existe pas, on passe par X »).
6. **Vérifier le résultat soi-même** quand c'est possible (API, page publique), sans conclure trop vite : une
   absence d'erreur n'est pas une preuve (leçon Threads/Metricool du 11/10).
7. **Consigner ici** chaque parcours confirmé par une capture de l'utilisateur, avec la date.

## Parcours confirmés (captures de l'utilisateur)

| Appli | But | Parcours exact | Vu le |
|---|---|---|---|
| Metricool (appli Android) | Voir / changer la marque active | Rond du logo de la marque **en bas à droite** → liste « Marques » (⚙️ à droite de chaque marque) | 11/10/2026 |
| Metricool (appli Android) | Relier un réseau | Rond en bas à droite → ⚙️ de la marque → « Paramètres des marques » → **Connexions** → « Connecter » sur la ligne du réseau | 11/10/2026 |
| Metricool (appli Android) | Piège | L'appli peut être ouverte sur une **autre marque/compte** (« Marque vide ») : toujours vérifier le nom de la marque avant de connecter | 11/10/2026 |
| Metricool (API) | Piège | `getBrandSettings` n'affiche que Facebook/Instagram dans `networksData` ; une publication acceptée sur un réseau ne prouve pas qu'il est relié | 11/10/2026 |
| Instagram (Android) | Lien cliquable dans la bio | Modifier le profil → **Liens** → Ajouter un lien → Ajouter un lien externe (le texte de la bio n'est jamais cliquable) | 11/10/2026 |
| Instagram (Android) | Piège | « Nom » (affiché) ≠ « Nom d'utilisateur » (identifiant `dig16fr`, à ne jamais changer) ; ancien identifiant récupérable 14 jours | 11/10/2026 |
| Threads (Android) | Ajouter le profil DIG16 | S'ouvre sur le compte personnel ; profil DIG16 ajouté depuis le compte Instagram `dig16fr` ; Modifier le profil : Nom, Bio, Centres d'intérêt, Liens, Confidentialité | 11/10/2026 |
| TikTok (Android) | Changer le nom | Modifier le profil → Nom : **bloqué 7 jours** après la création du compte | 11/10/2026 |
| TikTok (Android) | Compte professionnel | **N'existe plus** dans Paramètres → Compte ; seul « Deviens un compte Entreprise vérifié » (documents exigés). Metricool accepte le **compte personnel** (1re ligne TikTok de Connexions) | 11/10/2026 |
| TikTok (Android) | Mot de passe | Paramètres et confidentialité → Compte → **Mot de passe** (code envoyé par e-mail) | 11/10/2026 |
| YouTube | Commentaire épinglé sur un Short | Ouvrir le Short → bulle 💬 à droite → écrire → ⋮ du commentaire → Épingler | 11/10/2026 |
| YouTube Studio | Avertissement règlement | Bandeau en haut : formulation « mise en garde » + formation de 7 questions (expire en 90 jours) | 11/10/2026 |
| Metricool (appli Android) | Relier la fiche Google | Connexions → ligne « Google Business Profile » → Connecter (fiche « Dig16 » reliée) | 12/10/2026 |
| Metricool (appli Android) | Relier YouTube | Connexions → ligne « YouTube, Connecter un canal » → chaîne « DIG16 » | 12/10/2026 |
| X (navigateur, inscription) | Piège | `dig16fr` déjà pris ; `dig16charente` disponible ; le **Nom refuse tout chiffre** à l'inscription (« Erreur lors de la validation du nom », trouvé par l'utilisateur) : s'inscrire avec un nom sans chiffre puis le changer dans Modifier le profil | 12/10/2026 |
| Google Search Console (navigateur) | Ajouter et valider le site | Accueil → « Ajouter un site Web » → « Préfixe d'URL » `https://dig16.fr/` → « Balise HTML » → Claude insère la balise dans `site-dig/index.html` et publie → « Valider » (propriété validée) | 12/10/2026 |
| Google Search Console (Brave, téléphone) | Ajouter un sous-domaine d'un site déjà validé | Balise de preuve du site principal posée d'avance sur l'accueil du sous-domaine → « Préfixe d'URL » → « Validation automatique de la propriété », méthode « Balise HTML » → boutons TERMINER ou ACCÉDER À LA PROPRIÉTÉ | 30/12/2026 (capture) |
| Google Search Console | Menu de gauche | Vue d'ensemble, Insights, Performances, Inspection de l'URL ; Indexation : Pages, **Sitemaps**, Suppressions | 12/10/2026 |
| Google Search Console | Sitemap et indexation | Sitemaps → saisir `sitemap.xml` → ENVOYER (1er état « Impossible de récupérer » sur propriété neuve, normal) ; barre « Inspecter n'importe quelle URL » → TEST EN LIGNE (« Google a accès à cette URL ») → DEMANDER UNE INDEXATION (« Indexation demandée ») | 12/10/2026 |
| Google Search Console | Demander l'indexation d'une page | Ouvrir le lien direct d'inspection fourni par Claude (`inspectionResultLink`) → « Demander une indexation ». Ne pas ajouter de propriété (aide support.google.com/webmasters/answer/9012289 lue le 30/12 : l'adresse doit appartenir à la propriété ouverte ; aucune garantie). Confirmé sur capture le 30/12 : fenêtre verte « Indexation demandée », bouton « Masquer » ; redemander ne change pas la priorité | 30/12/2026 |
| Google Search Console | Voir les actions manuelles | Lien direct `https://search.google.com/search-console/manual-actions?resource_id=sc-domain:<domaine>` avec le compte Google propriétaire ; coche verte en haut = aucune action (aide officielle 9044175 lue le 28/12) | 28/12/2026 (3 sites) |
| Bing Webmaster Tools (navigateur) | Ajouter le site | bing.com/webmasters → cadre gauche « Google Search Console » → **Importer** → compte Google → autoriser → arrive sur l'accueil `dig16.fr/` (« données en cours de traitement, jusqu'à 48 h ») ; menu gauche : Accueil, Performances, Inspection d'URL, **Plans de site**, IndexNow… | 12/10/2026 |
| Bing Webmaster Tools | Sitemap | Menu gauche « Plans de site » : `https://dig16.fr/sitemap.xml` déjà repris de Google par l'import, statut « Traitement » (rien à envoyer) | 12/10/2026 |
| Bing Places (navigateur Brave) | Piège | « Importer à partir de votre fiche d'établissement Google » **revient en boucle** sur « Configurez votre profil » : passer par « Créez votre profil Bing en trois étapes » | 12/10/2026 |
| Bing Places | Créer la fiche | Trouvez votre entreprise (recherche « Dig16 » → « Nous n'avons pas pu trouver ») → **Créer une liste** → nom + catégorie principale → … → fiche « Vérification en cours », **code par courrier** | 12/10/2026 |
| Bing Places | Piège | L'adresse saisie s'affiche en entier ; **Détails Essentiel non modifiables avant vérification** (« Vous pourrez … mettre à jour … une fois votre entreprise vérifiée ») ; masquer l'adresse ensuite (option + zones desservies obligatoires, aide officielle) | 12/10/2026 |
| PagesJaunes / Solocal Manager | Créer la fiche | pagesjaunes.fr/plusdeservices/gerer-ma-fiche-pagesjaunes → « C'est parti, je crée un compte » → « Continuer avec Google » → « Recherchez votre établissement » → fiche créée en « Accès limité » (mode public) | 12/10/2026 |
| Solocal Manager | Piège | Bouton « Valider mon établissement » sans effet (2 navigateurs) ; aide officielle : 3 voies (bandeau, notification « Je m'authentifie », « Mes fiches établissements ») ; le contact n'est **que par téléphone** : bas du menu « Mon compte, mes factures, contacter solocal » → Contacter solocal → « Afficher le numéro » | 12/10/2026 |
| Apple Business (ex-Business Connect, navigateur, sans iPhone) | Valider l'organisation | business.apple.com → bandeau « Valider › » → méthode 1 : document (Kbis) ; méthode 2 : « Validation d'un domaine » → dig16.fr → « Générer un enregistrement TXT » → Copier → « Envoyer pour validation » une fois le TXT en ligne (aide officielle support.apple.com/fr-fr/guide/business/axm402206497) | 12/10/2026 |
| Cloudflare (navigateur) | Ajouter un TXT | dash.cloudflare.com → dig16.fr → menu DNS → Records → « + Add record » → Type TXT, Name `@`, Content = code, TTL Auto → Save ; vérifié en ligne par Claude (dns.google) en moins d'une minute | 12/10/2026 |
| Apple Business | Piège | Validation de domaine : la liste ne proposait que `www.dig16.fr` (CNAME, aucun TXT possible) → « Envoyer pour validation » restait grisé ; solution : méthode 2 = document (attestation de contrat d'énergie au nom du titulaire, adresse du siège), puis envoi accepté | 12/10/2026 |
| Metricool (appli Android) | Piège | Connexions → « Web / Blog » → Connecter : « pas encore prise en charge depuis l'application mobile » → passer par le site metricool.com sur ordinateur. Le code de suivi a été installé par Claude sans attendre (format du code officiel tiré de l'extension WordPress Metricool, identifiant de marque lu dans getBrandSettings) | 12/10/2026 |
| Metricool (navigateur, app.metricool.com) | Relier le site web | Marque DIG16 → Analyses → menu « Gérer les connexions » → bloc **Web** : le domaine était resté « localhost » (cause des 0 visite) → icône crayon → « Nom du site web » : `https://dig16.fr` → Accepter (« Le nom du site a été mis à jour avec succès ») ; balise déjà en place (`site-dig/mesure.js`), visites de test du 13/10 acceptées (200) ; chiffres du jour visibles le lendemain, onglet « En temps réel » pour le direct | 13/10/2026 |
| Nouvel Outlook pour Windows | Ajouter contact@dig16.fr (OVH MX Plan) | « Ajouter un compte » → adresse → mot de passe → « Afficher plus » → IMAP ssl0.ovh.net 993 SSL/TLS, SMTP ssl0.ovh.net 465 SSL/TLS, utilisateur = adresse complète (guide OVH du 08/06/2026) ; compte ajouté par l'utilisateur | 13/10/2026 |
| Nouvel Outlook pour Windows | Signature HTML d'un compte | Roue dentée → « Signatures de comptes » → choisir le compte → + Ajoutez une signature → coller → cases nouveaux messages / réponses → Enregistrer. **Piège** : ouvrir le fichier .html dans le **navigateur** (clic droit → Ouvrir avec → Edge) et copier la signature affichée ; sinon Outlook reçoit le code | 13/10/2026 |
| Nouvel Outlook pour Windows | Remplacer une signature existante | Écran « Modifier la signature » (nom de la signature en haut, contenu dessous, cases « Définir les valeurs par défaut des nouveaux messages » et « … des réponses et des transferts ») ; **piège** : après un collage, « Enregistrer » peut rester grisé → taper un espace puis l'effacer pour l'activer ; source à copier : page Artifact privée (un .html envoyé par l'appli arrive en PNG) | 19/10/2026 |
| Outlook pour Android | Signature d'un compte | Menu (icône du compte en haut à gauche) → roue dentée en bas à gauche → Paramètres → « Paramètres rapides » → **Signatures** → interrupteur « Signature par compte » activé → toucher la ligne du compte → remplacer « Envoyé à partir de Outlook pour Android » par la signature en texte simple (captures de l'utilisateur) ; aide officielle relue le 28/12 (support.microsoft.com, page mise à jour le 08/10/2026) : « Paramètres » → sous « E-mail », « Signature » → « signature par compte » ; réglage à refaire sans doute après réinstallation de l'appli (non écrit par Microsoft) | 18/10/2026, aide relue le 28/12/2026 |
| OpenSEO (navigateur) | Relier Search Console | Projet DIG16 créé par Claude (app.openseo.so/p/9d8e84cb-…) → l'utilisateur ouvre le projet et autorise Google → `get_search_console_performance` renvoie `siteUrl: https://dig16.fr/` (lecture seule, « uses no credits ») | 12/10/2026 |
| Instagram (appli, compte pro dig16fr) | Lien de la bio | Jusqu'à **5 liens** cliquables : « Modifier le profil » → **Liens** → ajouter une adresse ; réordonner par « Options » → « Réorganiser les liens » (aide officielle <https://help.instagram.com/362497417173378/>, lue le 19/10 : « You can add up to five websites… by going to Edit Profile and selecting Links »). **Piège** : une adresse écrite dans le texte de la bio n'est **pas** cliquable (capture du 19/10 : `https://dig16.fr/ig` dans le texte, seul `dig16.fr/guide` du champ Liens est cliquable) | 19/10/2026 |
| TikTok (appli, compte @dig16fr) | Qui peut m'écrire (messages directs) | **Profil** → **Menu ☰** → **Paramètres et confidentialité** → **Confidentialité** → **Messages directs** → **Paramètres d'autorisation** → « Contacts potentiels » et « Autres sur TikTok » sur **Demandes** (jamais « Ne pas recevoir »). Même écran « Messages directs » : **Mode sécurisé** (les messages jugés douteux vont dans « Demandes filtrées » **sans notification**), Statut de lecture, Mots-clés filtrés. Relever : **Boîte de réception** → **Demandes de message** (+ **Demandes filtrées**) → Accepter. Aide officielle <https://www.tiktok.com/support/faq_detail?id=7543897461052529158> ; **libellés confirmés par les captures de l'utilisateur du 19/10 à 1 h 16** (les deux lignes déjà sur « Demandes ») | 19/10/2026 |
| Google Maps (appli Android, compte qui gère la fiche) | Gérer la fiche Dig16 | Onglet du bas à droite **« Entreprise »** (l'aide Google dit « Établissement ») → écran « Votre établissement » : Dig16, badge bleu validé, efficacité 91 % ; boutons **Éditer la fiche**, Publicité, Ajouter photo, Horaires d'ouverture ; « Plus » déplie Éditer services, Questions, Ajouter une offre, Ajouter un événement, Votre actualité, Logo, Photo de couverture ; plus bas Performances (16 vues en octobre) et carte « Finalisez l'annonce » | 19/10/2026 |
| Google Maps (appli Android) | Publier une actualité sur la fiche | « Entreprise » → « Plus » → **« Votre actualité »** → écran « Votre actualité » : encadré règles Google, zone photo « Mettez votre post en valeur grâce à une photo », champ « Rédigez votre post », « Ajouter un bouton (facultatif) » (liste, « Aucun » par défaut), boutons **Aperçu** et **Publier** | 21/10/2026 (capture 0 h 49) |
| Google Maps (appli Android) | Ajouter des services | « Entreprise » → « Plus » → **Éditer services** → ajout des 4 noms de services personnalisés : **confirmé par l'utilisateur** ; l'écran n'a **pas proposé de description** au moment de l'ajout (aide Google 9455399 lue le 05/11 : description et prix s'ajoutent en touchant ensuite le service dans « Éditer services ») ; écran de description encore à confirmer sur capture | 05/11/2026 |
| Google Maps (appli Android) | Date d'ouverture de la fiche | « Entreprise » → **Éditer la fiche** → écran « Informations sur l'établissement », onglets À propos / Contact / Emplacement / Horaires ; dans **À propos** : Nom, Catégorie, Description, puis **« Date de création »** (l'aide Google dit « Date d'ouverture ») avec un crayon ; valeur au 19/10 : « octobre 2026 » ; puis Coordonnées (téléphone, chat) | 19/10/2026 |
| Google Recherche (ordinateur, compte qui gère la fiche) | Modifier la fiche | Chercher « Dig16 » → encadré « Votre établissement » → **Éditer la fiche** → fenêtre « Informations sur l'établissement », onglets À propos / Contact / Emplacement / Horaires / Plus ; **Contact** : téléphone, chat, **Site Web**, **Profils sur les réseaux sociaux** (5 adresses acceptées le 19/10 : X, TikTok, YouTube, Instagram, Facebook ; **Threads n'est pas proposé** par Google, confirmé par l'utilisateur) | 19/10/2026 |
| npm (navigateur Brave, téléphone Android) | Publication de confiance (sans jeton) | npmjs.com/login → npmjs.com/package/`<paquet>` → sous le nom, lignes Readme, Code, Dependencies, Dependents, Versions, puis **Settings** (rouge, roue dentée) → « Trusted Publisher » → GitHub Actions → Organization or user, Repository, Workflow filename, cocher « Allow npm publish » → **Set up connection** → bandeau vert « Successfully added new Trusted Publisher connection. » (aide docs.npmjs.com/trusted-publishers, modifiée le 06/10/2026). Première publication à réussir dans les 2 jours | 29/12/2026 |
| npm | Pièges | **Deux « Settings »** : photo de profil → Account = le compte ; la ligne rouge de la page du paquet = le paquet (le bon). « {"message":"Not Found"} » sur `/access` la première fois, parti après être repassé par la connexion puis la page du paquet (cause non prouvée). npm annonce la version « en cours de traitement » : visible environ 4 minutes après | 29/12/2026 |
| npm | Double authentification | Photo de profil → **Account** → « Enable 2FA » → mot de passe → clé de sécurité → codes de secours à ranger ; preuve : mail « Two-factor authentication enabled » de support@npmjs.com. À la connexion, code envoyé à contact@dig16.fr | 29/12/2026 (mails de npm) |

### Buffer : relier Facebook, Instagram et TikTok (confirmé par captures le 19/10/2026)

Source : aide Buffer « Connecting your channels », « Connecting your Instagram account », « Using TikTok with Buffer » (lues le 19/10).
1. Se connecter au réseau voulu dans un autre onglet (pour TikTok : le compte DIG16 ouvert, Buffer prend celui-là sans choix).
2. publish.buffer.com, à gauche « Connect more channels » → icône du réseau.
3. Facebook : tout autoriser, choisir la page DIG16. Instagram : « Connect Instagram through Facebook » en bas de la fenêtre.
4. Après chaque réseau, fenêtre « How many times a week would you like to post? » → 5 times/week → Next → « Got It » (heures indicatives seulement).
5. Autorisation perdue (« lost authorization », 18/11) : aide Buffer « Refreshing a channel in Buffer » et « Facebook error library » (lues le 18/11) : sur ordinateur, « Manage Channels » → rafraîchir le canal, en étant connecté au profil Facebook qui administre la page, toutes les pages et autorisations cochées. **Confirmé sur captures le 19/11/2026 (ordinateur)** : publish.buffer.com/settings/channels → ligne du réseau → ⋮ (trois points, pas la roue crantée qui ouvre les horaires) → « Refresh Connection » (jamais « Disconnect Channel ») → fenêtre Meta → message « Great! Channel refreshed » ; fermer avec ✕, sans « Create a Post ». Fait pour Instagram dig16fr et la page Facebook DIG16.
6. **Reconfirmé sur captures le 13/12/2026** : Buffer affiche une fenêtre « trouble connecting » → bouton « Refresh » sur la ligne « DIG16 - Sites internet en Charente — Page » (pas Instagram, en pause) → connexion Facebook → « Continuer en tant que Dig » → « Great! Channel refreshed ». Publication Facebook réussie juste après.
Résultat le 19/10 : « 3/3 channels connected » (DIG16 Facebook, dig16fr Instagram, dig16fr TikTok), offre gratuite.

## Google : supprimer une fiche d'établissement en double (confirmé sur captures le 21/10/2026, téléphone, navigateur)
- Lien direct : https://business.google.com/locations (connexion Google, puis liste « Établissements » avec « Tous (N) »).
- Chaque fiche montre un numéro, le nom, la zone et son état (« Validation requise » ou « Validé »). Garder la fiche « Validé » ; les doublons non validés sont invisibles du public.
- Cocher les fiches à supprimer → « Actions » → « Supprimer les établissements » → « Supprimer » (aide Google 4669092, lue le 21/10). Ne pas cocher « définitivement fermé ».
- Résultat vérifié : la liste passe à « Tous (1) » ; la fiche publique garde ses actualités.
- Variante (fiche ouverte depuis la recherche Google « mon entreprise », 21/10) : ⋮ en haut à droite → « Paramètres de la fiche d'établissement » → « Supprimer la fiche d'établissement » → « Supprimer les administrateurs et le contenu de la fiche » → « Continuer » → « Supprimer » → « OK » (aide 4669092 ; suppression faite par l'utilisateur, écrans non vus sur capture).

## Outils gratuits choisis le 21/10 (annuaire « There's An AI For That »)

**Postnify** (documentation officielle docs.postnify.com, lue le 21/10)
- Créer le compte sur https://platform.postnify.com/ (offre « Free Forever » : 2 réseaux, 15 publications par mois).
- Relier les réseaux : Settings → Channels → « Add Channel », puis X, puis Facebook. Chaque réseau demande la connexion de son titulaire.
- Clé pour Claude : Settings → Developers → Public API. La clé ne se colle **jamais** dans la conversation : elle va dans les réglages de l'environnement cloud (menu de l'environnement dans la barre de titre de la session → Edit → « Network secrets », ou variable d'environnement `POSTNIFY_API_KEY`). Elle sera lue par une nouvelle session.
- Limite de l'API : 30 appels par heure ; plusieurs publications peuvent partir dans un seul appel.
- **Constaté sur captures le 30/10/2026 (compte gratuit)** : Settings n'a que « Global Settings » et « Approved Apps » ; aucun onglet « Developers / Public API », rien non plus dans « Integrations » (HeyGen, Reel.Farm). La clé n'est donc pas accessible en offre gratuite malgré la page des prix : ne plus reproposer Postnify pour X automatique, sauf si l'onglet apparaît. **Confirmé par la page Facturation du compte (capture du 30/10)** : FREE = 2 réseaux, 15 publications, éditeur d'images, **sans** « Public API access » (réservé à Standard, 5 $/mois et plus). La page publique des prix (tableau « API ✓ ») est donc fausse : toujours vérifier la page Facturation dans le compte.

**WebAnatomy** (écrans vus par Claude le 21/10)
- https://www.webanatomy.ai/landing-page-analyzer → coller `https://dig16.fr/` → « Analyze for free ».
- L'écran suivant est « Create an account » : email, mot de passe (12 caractères ou plus, avec majuscule, minuscule, chiffre et symbole), une vérification anti-robot, une case « Receive CRO & growth insights by email » (facultative, à décocher), puis « Sign up ». « Continue with Google » existe aussi.
- La vérification anti-robot bloque Claude : seul l'utilisateur peut créer ce compte.

**TrustGrowth** (écrans vus par Claude le 21/10)
- https://trustgrowth.ai/ → champ « Your site URL » : `dig16.fr` → « Get my score → ». Le site annonce : « Read-only Google Search Console · about 60 seconds · no card, ever ».
- La suite (connexion Google, autorisation de lecture de la Search Console) n'est pas visible sans compte : procéder **un écran à la fois, sur capture**.
- **Confirmé sur captures le 30/10/2026** : connexion Google → « Select Properties » (dig16.fr coché, « Continue with 1 site → ») → « Record Baselines & Continue → » (≈ 30 s) → « You're All Set! » (étapes Connected… Published, puis Scored et Live) → « Open Dashboard ». En bas : offre Starter à 9 $/mois et liste d'attente Growth (adresse pré-remplie) : ne rien cocher.
- Search Console de dig16.fr validée depuis le 12/10.

**ProspectFlow** : le lien d'inscription mène à une **liste d'attente** (« ProspectFlow is launching soon. Join the waitlist », lu le 21/10). Il n'y a pas de compte possible pour l'instant, donc l'outil est écarté.

### YouTube : supprimer une de ses vidéos (page d'aide officielle support.google.com/youtube/answer/55770, lue le 22/10/2026)
- **Application YouTube sur Android** : « Connectez-vous à YouTube » → touchez votre photo de profil, puis « Vos vidéos » → à côté de la vidéo, « Plus » (⋮) puis « Supprimer » → « Supprimer » pour confirmer.
- **YouTube Studio (ordinateur)** : menu de gauche « Contenu » → survoler la vidéo → options → suppression définitive → cocher la case de confirmation → valider. La suppression est définitive.

### TikTok : supprimer une de ses vidéos (aide officielle support.tiktok.com « Editing, posting, and deleting », lue le 22/10/2026, page sans date)
1. Ouvrir la vidéo à supprimer. 2. Toucher le bouton « Plus d'options » (…) sur le côté de la vidéo. 3. Toucher « Supprimer ».
La vidéo reste 30 jours dans « supprimés récemment » avant d'être effacée pour de bon. 22/10 : l'utilisateur n'y arrive pas → capture de l'écran après « … » pour guider (ne pas improviser).
- **22/10 (capture de 18 h 39)** : la vidéo était ouverte depuis le **compte personnel** de l'utilisateur (« Te suit », « Écrire à DIG16 Sites in… ») : seul le compte dig16fr peut la supprimer. Changer de compte (aide officielle support.tiktok.com « Creating an account », lue le 22/10) : onglet **Profil** en bas → toucher son **nom** en haut → choisir le compte déjà ajouté (ou « Ajouter un compte »). Puis Profil dig16fr → la vidéo → « … » → « Supprimer ».
- **✅ Confirmé par capture le 22/10 (18 h 45, Android, compte dig16fr)** : sur sa propre vidéo, il n'y a pas de « … » visible ; c'est la **flèche « Partager »** (côté droit) qui ouvre le panneau du bas, dont la dernière ligne contient « **Supprimer** » (à côté de « Gérer plusieurs commentaires », « Copier », « Répondre en vidéo »). Toucher « Supprimer » puis confirmer.

### TikTok : épingler un commentaire sur une vidéo → n'existe plus (vérifié le 22/10/2026)
L'aide officielle TikTok « Comments » et « Manage comments » (lues le 22/10) ne parle plus d'épingler ; wikiHow « How to Pin a Comment on TikTok » (lu le 22/10) indique que l'épinglage n'existe plus que pendant un LIVE ; l'utilisateur ne trouve pas l'option (22/10). Ne plus le proposer : écrire un simple commentaire (marqué « Créateur ») et garder le lien dans la bio.

## Facebook : partager une publication de la page DIG16 sur le profil personnel (Android)
- Source : aide officielle Facebook « Switch between your profile and Page » (facebook.com/business/help/571062040244333, lue le 24/10/2026) ; **✅ confirmé par capture le 24/10 (17 h 23)**.
- Piège vu le 24/10 : si l'appli est restée sur la page, le partage part **au nom de la page** (auteur « DIG16 - Sites intern… », bouton « Créer une publicité »). Avant de partager : Menu ou photo de profil → petite flèche → choisir le profil personnel. Après le partage, l'auteur affiché doit être le nom du profil, avec l'icône « amis » à côté de l'heure.
- Le texte d'accompagnement se colle dans la zone au-dessus de la publication **avant** de publier (le 24/10 il a été oublié : partage sans texte, acceptable).

## Claude (application ordinateur) : mettre la session en mode « Auto »
- Source : documentation de l'environnement (`read_documentation` session.permissions, 24/10/2026) ; **✅ confirmé par capture le 24/10 (PC)**.
- En bas, sous la zone de saisie, à gauche : bouton du mode (affichait « Accepter les modifications »). Clic → menu « Mode » : **Auto** (Recommandé, « Claude gère les décisions d'autorisation »), Accepter les modifications, Plan. Choisir **Auto**. Jamais « Plan » (bloque les rappels).
- Sur téléphone (Android, 24/10) : pas trouvé ; « Default » dans l'en-tête n'ouvre rien.

## URSSAF auto-entrepreneur : question écrite sur la situation du compte (vérifié le 27/10/2026)

Source : page officielle « L'essentiel du statut » (autoentrepreneur.urssaf.fr), lue le 27/10/2026 : « autoentrepreneur.urssaf.fr > Rubrique « Ma messagerie » > Nouveau Message > Une question concernant la situation administrative de votre compte ». Utilisé le 27/10 pour demander la catégorie BIC ou BNC : aucun écran de l'espace ne l'affiche clairement ; la déclaration de chiffre d'affaires (lignes « BIC Prestations » ou « Activités libérales BNC », fiche « Déterminer mon chiffre d'affaires ») la montre à l'ouverture de la déclaration.

## PagesJaunes (Solocal Manager) : horaires d'ouverture (aide officielle lue le 27/10/2026, article 360016527599 mis à jour le 27/10/2026)

Solocal reprend la règle de Google : indiquer les horaires où l'on reçoit les clients ; les établissements qui reçoivent seulement sur rendez-vous « n'ont pas intérêt à mentionner des horaires ». Parcours : solocal manager → « Mes fiches établissements » → « Voir mon établissement » → section « Horaire d'ouverture » → crayon → fenêtre de modification (jours ouverts et créneaux). L'aide ne dit pas s'il existe une option « aucun horaire » : capture de la fenêtre avant d'enregistrer ; ne jamais enregistrer un réglage qui afficherait « Fermé ». Les horaires Solocal sont aussi envoyés vers Google si la fiche Google est reliée à Solocal Manager.

Constat sur capture du 27/10/2026 : la fenêtre « Horaires d'ouverture » de Solocal Manager propose seulement, pour chaque jour, « Ouvert » (désactivé = Fermé) et « Ouvert 24h/24 », puis Annuler/Enregistrer : pas d'option « aucun horaire ».

## YouTube : description de la chaîne (aide officielle support.google.com/youtube/answer/3027950, lue le 27/10/2026)

Ordinateur : se connecter à YouTube Studio (studio.youtube.com) → menu de gauche « Personnalisation » → onglet « Profil » (nom, identifiant, description, liens) → modifier → « Publier ». Sur téléphone : appli YouTube ou YouTube Studio, photo de profil → modifier (aide answer/2657964).

- **28/10, autoriser un outil de connecteur une fois pour toutes (ex. Vercel « Upload file »)** : https://claude.ai/customize/connectors → ouvrir le connecteur (Vercel) → réglages des outils → mettre l'outil sur « toujours autoriser ». Source : documentation de l'environnement lue le 28/10. La règle `mcp__Vercel__*` est déjà dans `.claude/settings.json` ; la fenêtre vient du réglage du connecteur côté claude.ai. Libellés exacts de l'écran : à confirmer sur capture.

## GoCardless : créer les modèles de paiement (confirmé sur captures le 29/10/2026)

- Accueil manage.gocardless.com → cadre « Démarrer avec les paiements » → **Poursuivre** → page « Créer des paiements » (cartes Plan d'abonnement, Frais de provision, Service ou produit unique…).
- Accès direct au formulaire : https://manage.gocardless.com/setup-payments/create → onglets « Client final uniquement », « Unique », « Abonnement », « Échéances ».
- **Abonnement** : Nom du produit, Montant, Fréquence (Mensuel), Référence (facultatif, visible sur le relevé du client), 3 interrupteurs (nombre fixe de paiements, date du prélèvement, redirection) laissés éteints. **Unique** : Nom, Montant, interrupteurs « Rediriger » et « Utiliser Pay by Bank » (paiement instantané par l'appli bancaire ; inclus dans l'offre Standard au même tarif, page tarifs lue le 29/10).
- « Créer » → page « Invitez des clients finaux » avec le lien pay.gocardless.com à partager (et code QR). Ne pas suivre le conseil « partagez le lien avec vous-même » (vrai prélèvement).
- Modèles créés le 29/10 : Essentiel 49 €/mois (réf. DIG16 ESSENTIEL), Visibilité 79 €/mois (DIG16 VISIBILITE), Prestige au mois 199 €/mois (DIG16 PRESTIGE), option Achat 15 €/mois (DIG16 SUIVI), Achat 690 € et Prestige 1 990 € en paiement unique avec Pay by Bank.
- Logo : bouton « + Ajoutez votre logo » (en haut à droite de l'aperçu) → « Télécharger un logo » (JPG ou PNG jusqu'à 5 Mo), taille S/M/L, couleurs « Arrière-plan du logo » et « Bouton », aperçu « Page de paiement » / « E-mail » → « Enregistrer les modifications ». Fait le 29/10 avec site-dig/img/marque/icone-512.png, taille L.
- Bandeau « jours restants sans frais » + « Prolonger » : ne pas cliquer avant d'avoir lu ce que propose « Prolonger » (conditions de l'offre de bienvenue : aucun frais de transaction pendant la période).

### Modifier la légende d'une publication déjà parue
- **Instagram** (aide officielle help.instagram.com/1490745927855762, lue le 29/10/2026) : « … » (Options) en haut à droite de la publication → **Modifier** → corriger la légende → **OK / Terminé**.
- **Facebook** (aide officielle facebook.com/help/462476073850410, lue le 29/10/2026) : sur la publication, « … » (Options) en haut à droite → **Modifier la publication** → corriger → **Enregistrer**.

### Instagram : archiver une publication (la masquer sans la supprimer)
- Aide officielle help.instagram.com/136706673552668 (« Archive a post you've shared on Instagram », lue le 29/10/2026) : fonction disponible dans l'appli (Android, iPhone), pas sur ordinateur ; réversible (« Show an archived post again in your Instagram profile », help.instagram.com). Dans l'appli : sur la publication, « … » en haut à droite → **Archiver**. Si le mot n'apparaît pas : capture de l'écran.

### YouTube : rendre une vidéo privée (sans la supprimer)
- Aide officielle support.google.com/youtube/answer/157177 (Android, lue le 29/10/2026) : **appli YouTube** → photo de profil → **Vos vidéos** → « ⋮ » (Plus) à côté de la vidéo → **Corriger** → **Visibilité** → **Privé** → Retour → **ENREGISTRER**. Appli YouTube Studio : **Contenu** → « ⋮ » → **Corriger** → **Visibilité** → **Privé**. Réversible.

## vidIQ : ajouter un compte Instagram (page d'aide officielle lue le 29/10/2026)

Source : support.vidiq.com, article « vidIQ for Instagram ». Inclus dans l'offre gratuite (150 crédits par mois, partagés avec YouTube ; une analyse Instagram coûte environ 10 crédits).
- Sur ordinateur : app.vidiq.com/ai-coach → clic sur la photo de profil ou l'adresse en **bas à gauche** → **Accounts** → **Add** → **Instagram** → taper le nom du compte (`@...`) → le sélectionner dans **Accounts**.
- Ce n'est pas une vraie connexion : vidIQ lit seulement les données publiques (aucun mot de passe Instagram ni autorisation Meta).
- Inutile pour Claude : l'outil vidIQ lit déjà un compte public à partir de son nom (`vidiq_ig_profile`, 5 crédits ; `vidiq_ig_profile_reels`).
- Statistiques privées et publication de Reels : une connexion Meta distincte, par l'outil « Clipping » de vidIQ. Non nécessaire, car Metricool publie déjà sur Instagram.

## PagesJaunes (Solocal Manager) : publier une actualité (aide officielle lue le 30/10/2026)

Source : help.solocal.com, article 360017586359 « Publier une actualité » (mis à jour le 26/10/2026) et article 13625331212188 « Les règles de paramétrages de votre publication » (26/10/2026), lus par l'API publique du centre d'aide.
- Menu **Communication** → **« Créer une publication »** (ou bouton « Créer une publication » en haut à droite dans « Mes publications »).
- Plateformes de diffusion : celles qui sont connectées sont **pré-cochées** ; ne garder que **pagesjaunes** (la fiche Google reçoit ses publications par Metricool).
- Type de publication : **Standard** ; texte obligatoire (1 500 caractères au plus pour pagesjaunes) ; jusqu'à 10 photos ; « Ajouter un bouton » → **En savoir plus** + adresse (lien de mesure `https://dig16.fr/pj`).
- « Début de la diffusion » : **maintenant** par défaut ; « Fin de diffusion » facultative (la publication disparaît alors du fil pagesjaunes) → **Publier**.
- Libellés exacts sur téléphone : à confirmer sur capture.

## X : profil (aide officielle lue le 30/10/2026)

Sources : help.x.com « How to customize your profile » et « About profile visibility settings » (lues le 30/10/2026, en anglais ; libellés français à confirmer sur capture).
- Profil → **Edit profile / Éditer le profil** : bio (160 caractères), site web, lieu, date de naissance.
- Date de naissance : section **Birth date** → réglages de visibilité séparés pour le jour et le mois, et pour l'année → **Only you / Uniquement vous** ; ces réglages ne peuvent être changés que « quelques fois ». Retrait possible aussi (« Remove birth date » sur l'appli), mais la date sert à X pour vérifier l'âge : préférer la visibilité.
- Épingler : sur le profil, la publication → icône « … » → **Pin to your profile / Épingler à votre profil**.
- **Contrôle par Claude sans connexion (30/10/2026)** : `curl -s https://api.fxtwitter.com/dig16charente` renvoie la bio, le site web et le lieu publics du profil (la date de naissance et la publication épinglée n'y figurent pas : capture si besoin).

| YouTube (appli Android) | Mettre en ligne un Short depuis le téléphone | Appli YouTube → **Créer** → **Vidéo** → choisir le fichier → **SUIVANT** (vertical et 3 min ou moins = Short) → titre (100 caractères max), description, visibilité. Variante appli YouTube Studio : **Créer** en haut → fichier → infos → **Suivant**. Source : aide officielle support.google.com/youtube/answer/57407 (Android), lue le 02/11/2026 | 02/11/2026 |

## Fiche d'établissement Google : modifier le nom ou une information (aide officielle support.google.com/business/answer/3039617, lue le 11/11/2026)

- Dans la recherche Google : ouvrir https://business.google.com/ (connecté au compte de la fiche) → **Éditer la fiche** → modifier → **Enregistrer**.
- Dans l'application Google Maps : en bas à droite **Établissement** → **Modifier le profil** → modifier → **Enregistrer**.
- Nom : « tel qu'il apparaît sur votre signalétique, sur vos documents et sur vos autres éléments de branding ». Attention (même page) : « Si vous modifiez le nom de votre établissement après l'avoir validé, vous devrez peut-être le valider à nouveau. » Google examine chaque modification avant de l'appliquer.

## Cloudflare : couper l'ajout automatique du script « Web Analytics » sur dig16.fr (aide officielle lue le 11/11/2026 ; voie 1 CONFIRMÉE le 11/11/2026 sur capture de l'utilisateur)

Sources : developers.cloudflare.com/web-analytics/get-started/ (mise à jour le 17/04/2026), developers.cloudflare.com/pages/how-to/web-analytics/
(mise à jour le 21/04/2026) et developers.cloudflare.com/web-analytics/faq/ (mise à jour le 14/07/2026). Constat du 11/11 avec un vrai
navigateur : Cloudflare ajoute `beacon.min.js` sur dig16.fr ; la règle de sécurité du site le bloque (erreur dans la console, aucune donnée ne part).

- **Voie 1 (écrite dans l'aide, sites servis par Cloudflare)** : https://dash.cloudflare.com/?to=/:account/web-analytics → carte « dig16.fr » →
  **Manage site** → choisir **Disable** (« The JS Snippet will not be injected and has been disabled ») → enregistrer.
- **Voie 2 (projet Pages)** : https://dash.cloudflare.com/?to=/:account/workers-and-pages → le projet du site → onglet **Metrics** → bloc
  **Web Analytics**. L'aide ne décrit que le bouton **Enable** à cet endroit (le script est alors ajouté « au prochain déploiement ») ; le bouton
  pour désactiver n'est pas décrit : à confirmer sur capture. Après désactivation ici, prévoir un nouveau déploiement pour que le script disparaisse.
- **Écran réel (11/11/2026)** : « Manage site » → boutons radio « Enable », « Enable, excluding visitor data in the EU »,
  « Enable with JS Snippet installation », « Disable » → bouton « Update ». Fait par l'utilisateur le 11/11 au soir (réglage
  précédent : « Enable, excluding visitor data in the EU ») ; contrôle Playwright ensuite : plus de balise ni d'erreur.
- Les menus du tableau de bord sont en anglais. Si l'écran diffère : une capture, un écran à la fois.
- **Contrôle par Claude après coup** : ouvrir https://dig16.fr/ avec un vrai navigateur (Playwright) : plus de balise `cloudflareinsights` ni
  d'erreur « Content Security Policy » dans la console (`curl` ne voit pas ce script).
| Fiche d'établissement Google | Ajouter une catégorie supplémentaire | Accéder à la fiche → **Modifier la fiche** → à côté de « Catégorie d'activité », **Modifier** → **Ajouter une autre catégorie** → saisir, choisir dans la liste → **Enregistrer**. Attention (aide officielle) : Google peut demander de refaire valider l'établissement après un changement de catégorie | aide officielle support.google.com/business/answer/7249669, lue le 15/11/2026 (pas encore confirmée sur capture) |
| Compte Google | Voir les appareils connectés | myaccount.google.com → **Sécurité et connexion** → panneau « Vos appareils » → **Gérer tous les appareils** → toucher un appareil → **Se déconnecter** | aide officielle lue le 28/12/2026 (answer/3067630), pas encore confirmé à l'écran |

## vidIQ : reconnecter Instagram (confirmé sur captures le 18/11/2026, téléphone, navigateur)
- Lien donné par l'outil `vidiq_social_account_connect` (usage unique). Le navigateur doit être connecté à Instagram avec le compte dig16fr : sinon page vidIQ « The Instagram account was not connected / No changes were made ».
- Bonne fin : page vidIQ « Instagram account connected ». La liste des comptes affichait « canPublish » même avant : seule une publication réussie prouve la connexion.
- vidIQ et la page Facebook (captures du 18/11) : la page DIG16 apparaît et se coche dans la fenêtre Facebook, mais vidIQ conclut « You selected 1 Facebook Page, but Facebook didn't share it with vidIQ » (limite annoncée par l'outil : pages accessibles seulement par un portefeuille Meta Business non reliées). Ne plus essayer vidIQ pour Facebook : passer par Metricool (Connexions).

## impots.gouv.fr : ajouter le SIREN de DIG16 à l'espace professionnel (confirmé sur captures le 19/11/2026, ordinateur)
- Connexion à « Mon espace professionnel » → page « Mes services » → rubrique « Adhérer aux services », premier bouton (bleu foncé) → page « Gérer mon espace » → cadre SERVICES → « Adhérer aux services » → étape « Choix du SIREN » : saisir 131256091 → « Continuer ».
- Le 19/11 au soir : message « Ce SIREN (ou équivalent) est inconnu de notre système d'information », alors que le SIE écrivait le jour même que l'entreprise venait d'être créée dans ses services. Hypothèse (non officielle, blog de micro-entrepreneurs) : la mise à jour n'est pas immédiate. Réessayer les jours suivants avant de recontacter le SIE.
- Ensuite (aide officielle impots.gouv.fr lue le 19/11) : choix des services, récapitulatif, enregistrement ; code d'activation envoyé par courrier (valable 60 jours), à saisir via « Activer » sur la page d'accueil de l'espace professionnel.


## Cloudflare : ajouter un secret à un Worker (lu dans la documentation officielle le 05/12/2026, developers.cloudflare.com/workers/configuration/secrets)
1. Tableau de bord Cloudflare → **Workers & Pages**.
2. Dans « Overview », cliquer sur le Worker (ici **dig16-courrier**) → **Settings**.
3. Sous **Variables and Secrets** → **Add**.
4. Type **Secret**, nom de la variable (ici `OVH_MOT_DE_PASSE`), valeur (le mot de passe) → **Deploy**.
Supprimer : même endroit, **Edit**, X à côté du secret, **Deploy**.

## OVH : changer le mot de passe d'une adresse MX Plan à webmail Roundcube (doc OVH « Modifier le mot de passe d'une adresse e-mail », lue le 05/12/2026 ; captures de l'utilisateur du 05/12)
- Roundcube : changement depuis la console uniquement (pas depuis le webmail). Règle : 9 à 30 caractères, sans caractère accentué.
- Console (interface vue par l'utilisateur le 05/12) : menu Web Cloud → EMAILS → MX Plan → dig16.fr → onglet « Emails » → bouton rond « ⋯ » au bout de la ligne du compte → « Changer le mot de passe » (doc : pour Roundcube, « Changer le mot de passe », champ « Nouveau mot de passe », bouton « Changer » ; effet après quelques instants).

## Nouvel Outlook pour Windows : voir le type d'un compte (IMAP/POP) et retaper son mot de passe (confirmé sur captures le 06/12/2026)
- Aide officielle lue le 06/12 (support.microsoft.com, « Ajouter un compte de courrier dans Outlook pour Windows ») : « Affichage > Afficher les paramètres > Comptes > Gérer ». **À l'écran le 06/12 : onglet « Afficher » puis bouton « Paramètres d'affichage » (roue dentée)**, colonne gauche « Comptes » → « Vos comptes » : sous chaque adresse, le type (IMAP, Gmail, Outlook.com).
- « Connexion requise » après un changement de mot de passe : bouton « Se connecter » → fenêtre « Vous devez vous connecter » (Afficher plus : serveur entrant ssl0.ovh.net 993 SSL/TLS ; SMTP ssl0.ovh.net 465 SSL/TLS) → retaper le mot de passe en haut ET dans « Mot de passe SMTP » → Continuer. Résultat confirmé : plus d'alerte rouge.
- Outlook Android : Paramètres → Général → Comptes : le compte contact@ apparaît « IMAP / Pro ».

## Ahrefs Webmaster Tools (compte gratuit) : relier ses sites par la Search Console (confirmé sur captures le 06/12/2026, téléphone, navigateur Brave)
- Aide officielle lue le 06/12 (help.ahrefs.com, « What can I use for free in Ahrefs? » et « Verifying ownership of your project or website », mises à jour le 03/09/2026) : compte gratuit sur ahrefs.com/free ; vérification recommandée = Google Search Console (même forme d'adresse que dans la Search Console).
- Écrans vus : app.ahrefs.com/new-project « Import or add your project » → bloc « Import from GSC » → bouton « Import » → choix du compte Google et autorisation → « Select projects to import » (12 sites cochés ; colonnes « Start first audit now », « Schedule weekly audits » allumées, « Crawl external links » éteinte ; « Folder : None ») → bouton orange « Import » → app.ahrefs.com/dashboard, onglet « Projects » : chaque site avec un badge orange (vérifié) et l'étiquette « Basic ».
- Le branchement d'Ahrefs à Claude (MCP) demande l'offre payante « Lite » ou plus (aide officielle « Getting started with Ahrefs MCP », lue le 06/12) : l'outil s'utilise à part.

## data.gouv.fr : créer un compte utilisateur (guide officiel lu le 07/12/2026, guides.data.gouv.fr « Créer un compte utilisateur »)
- Bouton en haut à droite du menu → prénom, nom, adresse e-mail → mot de passe (deux fois) → accepter les conditions générales d'utilisation → « S'enregistrer » → ouvrir le mail de no-reply@data.gouv.fr → « Confirmer maintenant ». Compte nominatif recommandé. Autre voie : ProConnect.
- Le conteneur de Claude ne peut pas joindre www.data.gouv.fr (connexion coupée, 07/12) : tout se fait depuis le téléphone de l'utilisateur. Écrans du formulaire « réutilisation » non décrits par écrit dans le guide (vidéo) : guider sur captures, un écran à la fois.
- **Confirmé sur captures le 07/12/2026 (ordinateur, Brave)** : connecté → « + Publier sur data.gouv.fr » (en haut à droite) → formulaire /admin/reuses/new, « Étape 1 sur 3 » : Producteur (liste « Rechercher… » : son nom ; bloc « Vous n'appartenez à aucune organisation » à ignorer), Nom, Lien, Type (liste, « Visualisation »), Thématique (liste), Description (éditeur), Mots clés (« Chercher un mot clé… »), Image de couverture (« Parcourir », JPG/PNG ≤ 4 Mo) → « Suivant » → « Étape 2 sur 3 » : « Rechercher un jeu de données… » (ou lien + bouton +) → « Suivant » → « Étape 3 sur 3 » : aperçu « Brouillon » → « Publier la réutilisation ». Résultat : https://www.data.gouv.fr/reuses/sites-internet-des-entreprises-rge-de-charente-combien-souvrent-depuis-lannuaire-officiel-decembre-2026

- **08/12, changer le compte Google du connecteur Gmail de Claude** (aide officielle lue le 08/12 : support.claude.com/en/articles/10166901 « Use Google Workspace connectors », section Troubleshooting, et 11176164) : https://claude.ai/customize/connectors → cliquer sur le connecteur Gmail → **Disconnect** → confirmer **Disconnect** → puis **Connect** et, à la fenêtre Google, choisir le bon compte (l'aide conseille une fenêtre de navigation privée, autres onglets Claude fermés, si la connexion échoue). Si Google reprend tout seul le mauvais compte : myaccount.google.com/connections du mauvais compte → connexion Claude → « Delete all connections » (sans toucher à l'entrée qui sert à se connecter à Claude). **Confirmé sur captures le 08/12 (navigateur du téléphone)** : le lien mène à claude.ai/plugins/yours, page « Vos plug-ins » ; ligne Gmail → **⋯** → menu « Actualiser la liste d'outils / Déconnecter / Supprimer » → **Déconnecter** → fenêtre « Déconnecter Gmail ? » → **Déconnecter** ; la ligne affiche alors **Connecter** → page Google « Sélectionnez un compte » (« Utiliser un autre compte » si le bon compte n'y est pas) → « Vous vous reconnectez à Claude for Gmail » → **Continuer** → éventuellement 2e page → **Continuer**. Le changement est visible aussitôt dans la conversation en cours. **Boîte DIG16 = le compte « digger… »** (où sont les envois de contact@dig16.fr), pas le compte principal.

## URSSAF auto-entrepreneur : poser une question écrite SANS se connecter (lu le 12/12/2026)

Page officielle « Par mail – Posez votre question » : https://www.autoentrepreneur.urssaf.fr/portail/accueil/une-question/nous-contacter/courriel.html
(lue le 12/12/2026 par Firecrawl ; la page ne s'ouvre pas depuis le conteneur). Champs : n° de Sécurité sociale (13 chiffres) *, nom *, prénom *,
code postal du lieu d'activité *, téléphone mobile, courriel *, objet * (liste : « J'ai une question concernant mon activité d'auto-entrepreneur »,
« … mes cotisations », « … l'Aide à la création d'entreprise », « impossibilité d'inscription / de connexion aux services en ligne »,
« Je suis travailleur indépendant et je souhaite devenir auto-entrepreneur »), message *, jusqu'à 4 pièces jointes (2 Mo, pdf, jpeg ou tiff), bouton « Valider », contrôle anti-robot.
Claude ne peut pas le remplir : numéro de Sécurité sociale (identité) et contrôle anti-robot (jamais contourné). L'utilisateur le fait en 2 minutes, sur téléphone, avec le texte préparé.
Téléphone : 3698 (page « Nous contacter par téléphone », lue le 12/12/2026).

## Sortlist — profil gratuit de prestataire (parcours confirmé sur les captures de l'utilisateur, 15/12/2026)
- Tableau de bord `app.sortlist.com/dig16/dashboard` → « Publier un profil → » ouvre « Activez votre profil » (liste de ce qui manque) → chaque ligne mène à Paramètres → Entreprise → Profil → **Général** (`/profile/about`).
- Général : Logo (Remplacer), Couverture (Uploader), Nom, Chiffre d'affaires (non public), Équipe, Langues, Fondée en, Numéro d'identification (non public, sert à vérifier), Slogan, Description (onglet FR ; onglets IA à ne pas activer), Zone dangereuse « Slug » (ne pas toucher) → « Sauver les changements » (en haut à droite).
- Fait le 15/12 : logo `icone-512.png`, couverture `apercu-dig16-v3.jpg`, slogan, 2026, description longue (garanties CGV v5). Ne jamais cliquer « En savoir plus » du bandeau noir (Sortlist+, payant).
- Aide officielle (intercom.help, lue le 15/12) : profil « en ligne » = logo, couverture, description claire, au moins une réalisation, réseaux sociaux reliés, téléphone vérifié (SMS ou appel, Tableau de bord → Contact → « Verify phone number »).
- Après chaque modification : relire la page publique `sortlist.fr/agency/dig16` (prix et unités comparés au site).
- **Réalisations (confirmé le 17/12/2026 sur captures)** : Paramètres → Profil → **Réalisations** → « + Ajouter une réalisation » (`/profile/works/new`). Obligatoires : Titre (70 car.), Expertise, Nom de l'entreprise, Localisation, Secteur ; images 1200 × 900 (4:3), 2 Mo au plus ; « Sauver les changements » en haut à droite → message « La réalisation a été créée avec succès ». Textes et images : `supports/sortlist/`. Jamais d'adresse dans « Demander une évaluation » (faux avis).
- **Prix d'un service (constaté le 17/12/2026)** : Services → le service → « Prix de départ » n'offre que 1000 / 3000 / 5000 / 10000 € ou un montant libre, **sans choix d'unité** (Sortlist enregistre toujours « par projet »). Pour la formule Visibilité, garder 79 et laisser la description dire « 79 € par mois » ; ne rien chercher de plus.

## Cloudflare : prolonger un jeton API (aide officielle lue le 17/12/2026 ; CONFIRMÉ le 17/12/2026 sur 5 captures de l'utilisateur)

Sources : developers.cloudflare.com « Create API token » (« You can also edit a token after creation ») et « Restrict tokens » (mise à jour le 20/04/2026 : dates de début et de fin du jeton ; sans date de fin, le jeton n'expire pas).
1. dash.cloudflare.com → icône de profil → **My Profile** → **API credentials** → **API tokens** (adresse : dash.cloudflare.com/profile/api-tokens).
2. Ligne du jeton (ex. « Claude sites ») → bouton **« ··· »** à droite → menu View summary / **Edit** / Roll / Delete → **Edit**. Jamais **Roll** (nouveau code secret : coupe l'accès) ni **Delete**.
3. Page « Update token » : ne rien changer aux permissions (Account policy, Zone policy) ni à « Client IP address filtering ». En bas, bloc **Token expiration** : boutons No expiration / 7 days / 30 days / 90 days / **1 year** / Custom → **1 year**.
4. Bouton bleu **Continue to summary** → page « Token Summary » : vérifier NAME et **EXPIRATION** (le 17/12/2026, elle affichait December 17, 2027).
5. Bouton bleu **Update token** → message « Token has been updated », retour à la liste ; la pastille reste verte et la valeur (cfut…) ne change pas.
Rappel suivant programmé le 01/12/2027.

## Fiche d'entreprise dans ChatGPT (Business Hub) — lu le 21/12/2026
Source : aide officielle OpenAI « Configurer votre entreprise sur ChatGPT » (help.openai.com/fr-fr/articles/20001635, mise à jour la veille de la lecture), lue avec Firecrawl le 21/12/2026.
- Gratuit : ni compte publicitaire ni contrat Enterprise. Être le propriétaire ou autorisé à représenter l'entreprise.
- 1. Se connecter à ChatGPT **sur le Web**, choisir **Business Hub** dans la barre latérale (ou chatgpt.com/business-hub), chercher l'entreprise par son nom.
- 2. Comparer l'adresse du site et, pour un établissement local, l'adresse et la ville ; choisir le bon profil, confirmer le compte ChatGPT qui le gérera.
- 3. Choisir une des méthodes de vérification affichées (téléphone, email professionnel, **domaine du site web**, Shopify ; elles varient selon la fiche). Hors États-Unis, « certaines fiches peuvent être revendiquées à l'aide du numéro de téléphone de l'entreprise ou du domaine de son site web ».
- Entreprise introuvable : si Business Hub propose de la **créer**, suivre ses instructions (elle n'est pas publique avant l'approbation) ; ne pas l'ajouter comme « entreprise en ligne » juste pour continuer.
- La demande est examinée ; la décision arrive par email. Une vérification d'identité (Persona) peut être demandée ensuite : étape séparée, que l'assistance ne fait pas à la place du dirigeant.
- Pour DIG16 : DNS de dig16.fr chez Cloudflare (lu le 18/12) : si « Domaine du site web » est proposé, Claude ajoute l'enregistrement TXT affiché.

## Claude : changer le niveau d'effort (aide officielle lue le 29/12/2026, support.claude.com, article 8664678 ; pas encore confirmé sur capture)
- Ordinateur : nom du modèle, à côté du bouton d'envoi → « Effort » → choisir le niveau. Téléphone : dans la liste des modèles, toucher « Effort » → choisir le niveau.

## GitHub Marketplace : publier une action depuis une version existante (aide officielle docs.github.com « Publishing actions in GitHub Marketplace » lue le 30/12/2026 ; CONFIRMÉ le 30/12/2026 sur captures de l'utilisateur, ordinateur)
- Une seule fois : sur la page « New release » (`/releases/new?marketplace=true`), la case est grisée → lien « accept the GitHub Marketplace Developer Agreement » → accepter (l'utilisateur seul ; accord du 27/05/2025 : pas de frais pour une action gratuite, assistance à sa charge, préavis de 30 jours).
- Ensuite, sans créer de version en double : `/releases/edit/<version>` → cocher **Publish this Action to the GitHub Marketplace** → cadre vert « Everything looks good! » → **Primary Category** → **Another Category** (facultatif) → bouton vert **Update release** tout en bas.
- Preuve : étiquette bleue « Marketplace » à côté du titre de la version.
- Les catégories n'apparaissent qu'une fois la case cochée. Retrait : même page, décocher, **Update release**.
