# Outils pour renforcer Claude Code sur ce projet

Tenu à jour par la routine (point 3 : une recherche d'outils par jour).
Règle : gratuit et sans compte → installé par Claude ; compte ou clé
nécessaire → préparé puis proposé à l'utilisateur ; payant → seulement
quand un revenu le justifie (budget 0 €).

| Outil | Usage pour nous | Coût | État |
|---|---|---|---|
| Gmail (connecteur, boîte du pseudonyme) | Contacter et suivre les éditeurs | gratuit | **actif** |
| OpenRush (connecteur) | Mesurer la demande (volumes de recherche Google) | gratuit (déjà connecté) | **actif** |
| Jev — TypeSafe AI (skill `.claude/skills/typesafe-ai`) | Classement rapide (catégories fermées) ; ancien aiguilleur des réponses Atlassian supprimé le 08/10 | 5 $/mois offerts via Vercel AI Gateway | skill installé ; **clé à ajouter** (inscription TypeSafe fermée → Vercel) |
| Similarweb, Crunchbase | Trafic des sites, fermetures de startups | payants (Similarweb 338 €/mois) | écartés tant que rien ne rapporte |
| Stripe | Encaisser un produit vendu en direct | commission | inutile pour Atlassian (Atlassian encaisse) |
| Plugin « Small Business » (Anthropic, 44 skills) | Contrats, propositions, factures, trésorerie, impôts | gratuit | **installé** dans le projet (.claude/settings.json) le 24/09 |
| Higgsfield | Vidéos IA de démonstration d'un produit | freemium | **à activer quand on aura un produit à promouvoir** |
| Outils de développement Shopify pour Claude Code (vidéo AI LABS, 24/09) | Créer apps/thèmes Shopify | gratuit (à vérifier) | en réserve : seulement si une piste Shopify se confirme (aucune à ce jour, voir 07 et 19) |

## Sources envoyées par l'utilisateur (24/09, nuit) et suite donnée

| Vidéo (auteur) | Suite |
|---|---|
| Claude pour les petites entreprises, 44 skills (Tony Lotis) | plugin officiel « Small Business » proposé à l'installation |
| Jev will 10x your Claude Code ; résumés NotebookLM sur Jev | skill installé + aiguilleur ; clé via Vercel à ajouter |
| 12 New Rules for Prompting Opus 5.5 (RoboNuggets) | `.claude/CLAUDE.md` créé (contexte permanent) |
| 7 Free GitHub Repos That Make Claude So Good… (AI Edge) | **noms des dépôts à obtenir** (description de la vidéo), puis vérifier/installer |
| Shopify Claude Code workflow (AI LABS) | en réserve |
| JARVIS avec Claude Code (Thomas Berton) | écarté : déjà couvert (session cloud + routine) |
| Trading bots Jev/MCP (Miles Deutscher, Saleh) | écartés : secteur à risque (point 19) |
| 1 Person Business (Nate Herk), 9-5 en 90 jours (Shane Hummus), Opus 5.5 (Alex Finn), gagner de l'argent (Amadou Fall) | pas d'outil ; confirme l'organisation actuelle |
| Formation Claude Code gratuite (Ben BK, playlist) ; vidéo wEEi2bCuZGQ (inaccessible) | rien à installer |

## Vidéos : ce qui a pu être lu (24/09, nuit)

YouTube bloque la lecture des sous-titres depuis les serveurs cloud
(« RequestBlocked ») ; protection anti-robots respectée, pas de
contournement. Contenu retrouvé par recherche web quand c'est possible.

- « 7 Free GitHub Repos… » (AI Edge / Miles Deutscher) : liste partielle
  retrouvée (skool.com, recherche) : Last30Days, Playwright MCP, gstack,
  Agency Agents, Buzz ; souvent cités à côté : Superpowers,
  awesome-claude-code, Repomix.
  - **Superpowers** (obra) : **installé** pour le projet (méthode : plan,
    tests, relecture) — servira au portage Forge.
  - Playwright : déjà utilisé via nos outils (Chromium dans l'environnement).
  - Autres : non installés (pas d'usage pour nous à ce jour).
- Pour les autres vidéos : obtenir leur contenu via NotebookLM
  (l'utilisateur) → export dans Google Drive → lecture par le connecteur
  Google Drive.

## Relais Vercel « relais-dig » (25/09, 22:30 UTC)

Petit programme déployé sur le compte Vercel de l'utilisateur
(`outils/relais-vercel/`) : `/api/video?id=…` (résumé d'une vidéo YouTube
par Gemini) et `/api/jev?q=…` (Jev). Aucune clé : authentification par le
jeton OIDC du déploiement. Accès uniquement par l'adresse protégée
`relais-dig-justok1.vercel.app` via le connecteur Vercel ; l'adresse
publique renvoie 403.

État : l'appel atteint bien l'AI Gateway, qui répond « a valid credit card
on file is required to unlock your free credits ». **Bloqué tant qu'aucune
carte n'est enregistrée** (décision de l'utilisateur ; ne jamais acheter de
crédits). YouTube bloque par ailleurs toute lecture directe depuis le cloud
(miroirs Invidious/Piped et youtubetranscript testés : bloqués).
Depuis le 26/09 au soir : **clé Gemini gratuite** créée par l'utilisateur et
enregistrée dans Vercel (`GEMINI_API_KEY`, jamais dans le dépôt). `/api/video`
l'utilise en priorité (offre gratuite : 8 h de vidéo YouTube par jour, et une
limite de débit : espacer les vidéos d'environ 75 s).
Correction du 27/09 : la vraie limite gratuite est d'environ **20 requêtes par jour
et par modèle** ; 7 modèles savent lire une vidéo (gemini-3.8/3.7/3.6/3.5-flash,
3-flash-preview, 3.5-flash-lite, 3.1-flash-lite) — `/api/video?modeles=…` choisit le
modèle, `/api/video?liste=1` liste les modèles de la clé, `/api/chaine?chaine=@nom`
liste toutes les vidéos d'une chaîne.
**Déploiement du relais depuis GitHub** (27/09) : `create_deployment` avec
`gitSource` (Justok16/pokedeals, branche de travail) et `rootDirectory`
`ai-business-lab/chasse-demande/outils/relais-vercel` — plus besoin de coller
les fichiers : committer, pousser, puis redéployer.

**Mise à jour 25/09, 22:40 UTC : fonctionne.** Carte enregistrée par
l'utilisateur ; Gemini résume les vidéos YouTube, Jev répond (coût facturé
0 $ au test). Accès : lien temporaire (23 h) créé à chaque passage avec
l'outil Vercel `get_access_to_vercel_url`, jamais écrit dans le dépôt.

## vidIQ (connecteur, ajouté le 28/09/2026)
- Compte gratuit de l'utilisateur : **150 crédits par mois** (renouvelés le 28 de chaque mois).
- `vidiq_video_transcript` (5 crédits) donne la transcription d'une vidéo YouTube, même quand
  YouTube bloque nos serveurs. Usage retenu : **secours** pour les vidéos que Gemini n'arrive pas
  à lire (≈ 30 par mois au maximum) ; la fiche est alors rédigée à partir de la transcription.
- Testé le 28/09 : les sous-titres YouTube sont bloqués depuis le conteneur, Vercel,
  youtubetranscript.com, Invidious et Piped ; seul vidIQ passe.

## Inventaire des connecteurs (28/09/2026, demande de l'utilisateur)
Branchés et utilisés : Gmail, Google Drive, Google Agenda, Vercel (relais), Canva, OpenRush,
vidIQ, Cloudflare, Supabase, Notion, Airtable, Make, Zapier, Resend, DocuSeal (signature),
PDF.net, Figma, Excalidraw, Webflow, TinyPages, B12, Slack.
Inutiles pour le projet (laissés tels quels) : AccuWeather, Trivago, Uber, Uber Eats,
Health Data Avatar, Zacks, Anthropic Economic Index, Perspective AI, AdWhispr (pas de publicité
avant l'immatriculation).

À connecter par l'utilisateur (claude.ai → Réglages → Connecteurs), avec son accord :
- **Firecrawl : branché le 28/09.** Testé : lit les pages qui bloquent nos serveurs (ex. recherche
  Unsplash, 1 crédit la page). À utiliser pour les photos, les annuaires et la vérification des prospects.
- **Similarweb : branché le 28/09 mais inutilisable gratuitement** (« plan has reached its credit
  limit » dès le premier appel). Ne pas prendre d'abonnement (budget 0 €).
  **Équivalents gratuits trouvés (28/09)** :
  - trafic estimé, mots-clés, pages et concurrents d'un site → **OpenRush** `inspect_domain`
    (testé sur pagesjaunes.fr : ~84,6 M visites Google/mois estimées, concurrents mappy.com, 118712.fr…) ;
  - fiche d'entreprise (SIREN, état, adresse) → annuaire officiel via le relais `/api/entreprise` + BODACC ;
  - téléphone, activité, présence en ligne → Firecrawl (pages des annuaires) et recherche web.
Seulement le jour où c'est utile :
- **Atlassian Rovo** (connexion inachevée) : si un éditeur accepte la reprise (portage Forge).
- **Stripe : branché le 28/09**, en **mode test** (« environnement de test Dig ») : sert à préparer
  et tester l'encaissement et le prélèvement SEPA sans argent réel ; mode réel seulement après la
  création de l'entreprise (accord de l'utilisateur). **Qonto** reste une option pour la banque.
- **Brevo** (emails B2B conformes CNIL) : pour une campagne, une fois la structure légale créée.
**Branchés aussi le 28/09** (testés en lecture seule, rien créé) : **PayPal** (factures, liens de
paiement ; 0 facture), **Wix** (0 site ; utile pour reprendre un client déjà sur Wix),
**Docusign** (signature électronique ; DocuSeal reste l'outil gratuit par défaut). **Offre gratuite DocuSeal vérifiée le 01/10/2026** (docuseal.com/pricing) : 0 $, « Legally-binding eSignature », « Unlimited signature requests », mais « 10 request emails per month » (au-delà, envoyer soi-même le lien de signature), API incluse.
**HubSpot et Trello : connexion impossible (28/09)** → pas nécessaires. Équivalents déjà branchés et
gratuits : suivi des prospects et clients (CRM) → **Airtable** ou **Notion** (données privées :
jamais dans ce dépôt) ; tableau de tâches → **Notion** (vue tableau) ou la liste « À faire » du dépôt.
Les connecteurs « small-business » qui demandent encore une autorisation (HubSpot, Trello,
Zoho, Xero…) sont des doublons du module complémentaire : à ignorer.
Je ne peux pas connecter moi-même : chaque connexion demande l'identifiant de l'utilisateur.

## Skill « motion-broll » (installé le 01/10/2026)

Source : github.com/Barty-Bart/motion-graphics (MIT ; polices Geist, licence OFL), lu en entier avant
installation : moteur d'animation en JavaScript pur, rendu local par Playwright et ffmpeg, aucun appel
réseau. Rangé dans `.claude/skills/motion-broll`. Produit des animations « une forme qui se transforme »
(pastille → carte → curseur), calées sur les mots d'une voix. Prérequis en place dans le conteneur :
Chromium (/opt/pw-browsers), module Node `playwright` (NODE_PATH=/opt/node22/lib/node_modules),
ffmpeg 6.1.1 (paquet Ubuntu). Rendu testé le 01/10 : 6,2 s en 53 s. À utiliser pour de courtes
animations de démo ; jamais de chiffre inventé (règle du skill, identique à la nôtre).

## Skill « diagram-design » (installé le 02/10/2026, texte seul)

Source : `cathrynlavery/diagram-design` (MIT, 43 k étoiles le 02/10), trouvé via une page Notion envoyée par
l'utilisateur (`videos-resumes/x-notion-5-repos-agents-ia.md`). 42 types de schémas éditoriaux (architecture,
flux, frise, parcours client, organigramme, entonnoir, Gantt…) en HTML + SVG autonomes, sans dépendance, avec
règles de lisibilité (pas d'ombres, un seul accent, budget de complexité). Installé dans
`.claude/skills/diagram-design/` : `SKILL.md` + `references/` seulement ; exemples HTML et scripts Python
(imports draw.io/Mermaid/Excalidraw, export PNG) non repris (voir `NOTE-INSTALLATION.md`). Première utilisation :
personnaliser `references/style-guide.md` aux couleurs Dig et enregistrer le profil. Usage prévu : schémas
« comment ça marche » des supports et du site Dig ; polices Google Fonts à remplacer pour un PDF hors ligne.

## Skill « humanizer » (installé le 01/10/2026)

Source : github.com/blader/humanizer, version 3.1.0, licence MIT, lu en entier avant installation :
un seul fichier texte (SKILL.md) ; le script joint ne fait que contrôler ses propres fichiers, sans
réseau, et n'est pas copié. Rangé dans `.claude/skills/humanizer`. Il relit un texte et retire les
26 signes d'écriture « IA » répertoriés par Wikipédia (« Signs of AI writing ») sans changer le fond
ni rien inventer. À passer sur chaque texte de démo, de site client et d'e-mail de prospection avant
envoi, après `orthographe.py` et avant le contrôle `44`.

## Skill « vibe-security » (installé le 28/09/2026, accord de l'utilisateur)

Source : github.com/raroque/vibe-security-skill (licence MIT), lu en entier avant installation :
uniquement du texte, aucun programme. Rangé dans `.claude/skills/vibe-security`.
Premier audit (28/09) :
- **Relais Vercel** : bon. L'adresse publique est refusée (403) et les adresses protégées
  demandent la connexion Vercel (302), même avec un en-tête d'hôte falsifié. Les paramètres
  sont filtrés, et le crédit de la passerelle IA est protégé par un garde-fou de solde.
- **Secrets** : aucune clé ni jeton dans tout l'historique Git (recherche des formats connus :
  Stripe, AWS, GitHub, Google, clés privées, liens de partage Vercel). Règle `.env` ajoutée au
  `.gitignore` pour tout le dépôt.
- **Site** : pas de dossier `.git` exposé ; `innerHTML` seulement avec des textes fixes ;
  formulaires sans envoi pour l'instant. Ajouté : `site-dig/_headers` (CSP, HSTS, anti-iframe,
  permissions), testé sur les 5 pages : 0 blocage.
- À faire au lancement : anti-spam et limite d'envois sur le vrai formulaire ; paiement
  uniquement par un prestataire (prix fixés côté serveur, jamais dans la page).

## Diagnostic « visibilité Google » d'un prospect (gratuit, trouvé le 28/09/2026)

Besoin : montrer à un artisan, preuve à l'appui, s'il apparaît ou non quand un client cherche
« son métier + sa commune ». Outil payant du marché : **Local Falcon** (100 crédits offerts une
fois, soit 4 scans de 25 points ; page tarifs lue le 28/09 : « +100 Free Credits on sign up »,
« No credit card needed »). **Équivalent gratuit déjà branché : OpenRush `inspect_serp`**
(requête « plombier <commune> », langue French, lieu « <Commune>,<Région>,France ») : renvoie
en direct le **trio Google Maps** (nom, note, nombre d'avis) et les **10 premiers résultats**.
Test du 28/09 sur « plombier Bordeaux » : le trio Maps est pris par 3 artisans (4,9★/180 avis,
5★/518 avis, 4,9★/31 avis) ; dans les 10 résultats, **8 sont des annuaires ou plateformes**
(travaux.com, bilik, allovoisins, depanneo, mappy, PagesJaunes…) et 1 seul artisan a son propre site.
Leçons pour Dig :
- l'artisan se bat surtout pour le **trio Maps** : fiche Google soignée + avis = cœur de la
  formule Visibilité ; son site sert à confirmer et à convertir ;
- avant une visite, lancer la recherche sur son métier et sa commune et noter sa position
  (dans la fiche privée du prospect, Drive « Dig », jamais ici) : argument concret et vérifiable.
Connecteurs vus et **non retenus** (28/09) : Local Falcon (doublon payant d'OpenRush),
Jotform (5 formulaires, 100 envois/mois gratuits, mais données stockées chez un tiers américain ;
le formulaire du site sera fait avec Cloudflare + Resend, déjà branchés), Vibe Prospecting
(200 crédits/mois gratuits, « 1 credit Find a business », « 5 credits » un téléphone ; couverture
des petits artisans français à vérifier ; l'annuaire officiel reste la source principale).

## Annuaires et sites envoyés par l'utilisateur le 28/09/2026 (soir)

Ce sont des **sites web**, pas des connecteurs : on s'en sert dans le navigateur, on ne peut pas
les « brancher ». Aucun n'a de connecteur dans le catalogue de Claude (recherche du 28/09).

- **nosignups.net** (ex-FckSignups) : 268 outils libres, sans compte, qui tournent dans le
  navigateur ; liste complète lue à la source (`tools.json` du dépôt GitHub BraveOPotato/FckSignups).
  Retenus pour Dig : Squoosh et Tiny Image (alléger les photos des sites), Screenshot Studio
  (présenter une démo dans un cadre de téléphone), BentoPDF et PaperKnife (PDF sans envoi à un
  tiers), ShadeStudio (palette de couleurs), Metadata Remover (idée reprise en local :
  `outils/verif_metadonnees.py`), free-for.dev (liste des offres gratuites des services en ligne :
  première source pour trouver un équivalent gratuit).
- **theresanaiforthat.com** (« There's An AI For That ») : annuaire d'IA classé par besoin, qui indique si chaque outil est gratuit ou payant (reel Facebook de Gabzer, 21/10). Le site bloque nos outils de lecture (403 le 21/10) : à ouvrir à la main au besoin. La gratuité d'un outil trouvé là se vérifie toujours sur la page officielle de l'outil.
- **futuretools.io** : annuaire de plus de 4 500 outils d'IA, filtrable par prix (Free,
  Freemium, Paid, Open Source) ; lettre d'information gratuite qui donne accès à une « AI Income
  Database » (idées de revenus, à passer à la grille `00` comme toute piste).
- **mrfreetools.com** (vu dans un reel) : annuaire de logiciels gratuits par catégorie.
- **gratos.app** (Loucash, envoyé par l'utilisateur le 16/12, à garder en mémoire) : annuaire français de logiciels libres qui remplacent un logiciel payant, avec le prix économisé et la façon de l'installer ; surveillé chaque jour par `outils/veille_sources.py`. Méthode pour choisir un outil : `connaissances/boite-a-outils.md`, ligne « Trouver un logiciel gratuit pour un besoin précis ».
- **fingerprint.to** et **discoverprofile.com** : recherche de comptes publics à partir d'un
  pseudo, d'un email ou d'un téléphone (OSINT). **Usage limité** : vérifier si une *entreprise*
  a une page Facebook ou Instagram, ou ce qu'Internet montre du pseudonyme « Dig ». Jamais pour
  profiler un particulier (RGPD : pas de base légale, pas d'information de la personne).
- **topview.ai** (vidéos, avatars), **atoms.dev** (création d'applis par agents IA),
  **buzzy.now** (vidéo IA, connecteur MCP `https://mcp.buzzy.now/mcp`) : **non retenus**,
  fonctionnement à crédits payants (Topview dès 16 $/mois en annuel ; Atoms : « 15 per day / 25
  per month » gratuits ; Buzzy : 2 crédits puis 10 à l'inscription), pages lues le 28/09/2026.
  Équivalents gratuits déjà en place : Canva, Gemini, skill `motion-graphics` (à tester).
- **DeepL** : connecteur disponible dans le catalogue. Utile seulement si un éditeur répond dans
  une autre langue que l'anglais ; à brancher par l'utilisateur le moment venu.

## Second avis gratuit : `/api/avis` du relais (ajouté le 28/09/2026)
Idée des vidéos ucer2chlfM8 et _9ZGlLWr6UE (faire chercher les failles par une autre IA, sans
rien réécrire), refaite gratuitement avec la clé Gemini. Appel POST JSON `{texte, consigne?,
media_base64?, media_type?, modeles?}` avec le cookie de partage. Sert à : relire un document
avant envoi (en plus du contrôle `44`), et lire une courte vidéo ou un audio (reels Facebook :
télécharger la vidéo depuis m.facebook.com, puis l'envoyer en base64, 4,5 Mo maximum).
**Déploiement** : toujours préciser `projectSettings.rootDirectory` =
`ai-business-lab/chasse-demande/outils/relais-vercel`, sinon tout le relais répond 404
(erreur du 28/09, corrigée en 10 minutes). Chaque déploiement invalide le cookie : le renouveler.
**Renouveler le cookie après un déploiement (leçon du 30/09)** : le lien de partage demandé sur
l'adresse fixe (`relais-dig-justok1.vercel.app`) peut être « régénéré » mais périmé (renvoi vers la
connexion Vercel). Demander le lien avec `get_access_to_vercel_url` sur l'**adresse du nouveau
déploiement** (`relais-xxxx-justok1.vercel.app`), puis utiliser son jeton sur l'adresse fixe :
`curl -s -o /dev/null -c /tmp/cj.txt "https://relais-dig-justok1.vercel.app/api/video?_vercel_share=<jeton>"`
(sans `-L`). Tester avec `/api/video?liste=1`. **Cookie valable 23 h, pas 7 jours** (constaté le 02/10 : posé le 01/10 à 18:56, refusé le 02/10 vers 18:00 ; le lien de partage Vercel expire en 23 h et le cookie avec lui). Le renouveler chaque jour avant l'heure d'expiration ; `verif_entreprises.py` et `resumer_chaine.py` s'arrêtent désormais avec un message clair (« cookie du relais Vercel expiré ») au lieu de tourner à vide.
**Vidéos de plus de 3 h** (30/09) : `/api/video?…&debut=<s>&fin=<s>` ne lit qu'un extrait ;
`outils/resumer_video_longue.py <id> <h:mm:ss> /tmp/cj.txt <sortie.md> [titre]` découpe en
morceaux de 20 min, **un par minute** (l'offre gratuite limite aussi les jetons par minute :
5 morceaux en parallèle → refus 429 sur tous les modèles), garde les morceaux réussis en cache
et termine par une synthèse via `/api/avis`.
**Accélération n° 2 (01/10, soir) : trois files en parallèle.** Les quotas gratuits de Gemini sont comptés
par modèle (requêtes par jour et par minute). `resumer_chaine.py` accepte donc la variable `MODELES=a,b,c`,
et `chaines_ia.sh` (dossier de travail) lance trois files simultanées aux modèles disjoints : A (IA :
Melvynx puis Matt Wolfe) = 3.8-flash, 3.7-flash, 3.6-flash ; B (finances : Finary) = 3.5-flash,
3-flash-preview, 3.5-flash-lite, flash-latest ; C (Fintales puis Gabzer) = 3.1-flash-lite, 3.1-flash-lite-preview,
flash-lite-latest. Les lots passent à 8 vidéos de 10 min au plus (20 min cumulées ; 15 min = 68 s au relais,
limite 295 s). Testés et écartés le 01/10 : gemini-2.5-flash et 2.5-flash-lite (« no longer available to new
users ») ; la passerelle Vercel (crédit gratuit à −0,20 $, garde-fou 1 $) est inutilisable ce mois-ci.

**Accélération : plusieurs vidéos par requête** (01/10, demande de l'utilisateur). Le quota gratuit
Gemini se compte en **requêtes** (≈ 20 par jour et par modèle), pas en vidéos ; la documentation officielle
(ai.google.dev, « Video understanding », lue le 01/10/2026) indique : « For Gemini 2.5 and later models, you
can upload a maximum of 10 videos per request ». Le relais accepte donc `/api/video?ids=a,b,c…` (10 au plus) et
demande un résumé séparé par vidéo, chacun ouvert par `=== VIDEO <id> ===`. `outils/resumer_chaine.py` groupe
les vidéos de 7 min au plus par **lots de 8** (15 min cumulées au plus), découpe la réponse, refait plus tard
toute vidéo absente du lot, relance 2 fois après une coupure réseau et passe au modèle suivant si l'un est
surchargé (503). Test du 01/10 : 8 vidéos résumées en 68 s par une seule requête, résumés conformes aux titres.
Il reste 1 714 vidéos de moins de 3 min sur 3 126 : leur traitement passe d'environ 1 714 requêtes à ~215.

**Toutes les vidéos (07/10, demande de l'utilisateur : « les 40 467 vidéos »)**. `outils/toutes_videos.py`
répartit les 33 chaînes YouTube (hors comptes TikTok) en 3 groupes équilibrés (~13 500 vidéos chacun), un
groupe par famille de modèles Gemini (quotas gratuits séparés). Pour chaque chaîne : vidéos prioritaires puis
toute la liste, sans celles déjà résumées ; tour par tour (240 min de vidéo par chaîne et par tour) ; arrêt
propre quand le quota du jour est épuisé ou le cookie expiré. Réglages passés à `resumer_chaine.py` :
`FPS=0.1` (paramètre `fps` du relais : 0,1 image/s, son complet ; essai du 07/10 : 3 vidéos de ~38 min en une
requête, 216 559 jetons, 120 s), `LOT_DUREE=110`, `COURTE=60`, `LOT_MAX=10`, `PAUSE=70` (limite gratuite
d'environ 250 000 jetons par minute). Les vidéos de plus de 2 h (307) sont mises de côté (`.longues.json`)
pour `resumer_video_longue.py`. Consigne anti-mélange ajoutée au relais (un résumé ne contient que sa vidéo).
Recherche de modèles gratuits supplémentaires (07/10 soir, liste complète de l'API testée sur une vidéo de 3 min) :
**`gemini-robotics-er-2-preview` lit les vidéos YouTube** (résumé conforme, 5 827 jetons), quota gratuit séparé →
4e groupe (`NB_GROUPES=4`), lots de 2 vidéos courtes au plus (un lot de 3 vidéos dont une de 56 min a dépassé
le délai de 295 s). Sans quota gratuit (429) : modèles d'images (`*-image*`), `gemini-2.5-computer-use-preview`,
`gemini-3.1-pro-preview-customtools`. Fermés aux nouveaux comptes (404) : `gemini-2.5-flash`, `gemini-2.5-flash-lite`.
Refusent la vidéo : `antigravity-preview-*` (« Image input modality is not enabled »), `gemini-3.5-transcribe`
(« MediaResolution is not supported »). Écarté : ouvrir d'autres projets Google pour multiplier les quotas
(contournement des limites, contraire aux conditions de l'API).
Pistes écartées le même jour : sous-titres YouTube (refusés depuis Vercel et depuis le conteneur :
« LOGIN_REQUIRED », adresses de centres de données bloquées) ; modèles `gemini-3.5-transcribe` (ignore la
vidéo par adresse YouTube), `gemma-4-31b-it` (refuse l'audio), `gemini-omni-*` et `gemini-3.1-pro-preview`
(quota gratuit nul ou épuisé) ; plusieurs clés Google pour multiplier le quota (contournement des limites,
contraire aux conditions d'utilisation : non).
**Vidéos et reels Facebook** (01/10) : `outils/resumer_reel_facebook.py <lien> videos-resumes /tmp/cj.txt`.
Sans compte : le lien de partage redirige (robot `facebookexternalhit`) vers `/reel/<id>`, et le lecteur
intégrable public `facebook.com/plugins/video.php?href=…` contient l'adresse du fichier (`sd_src`, domaine
`fbcdn.net` vérifié). Même chaîne que les reels Instagram ; les vidéos sont écrites dans `/tmp` puis
effacées (jamais dans le dépôt public).
**Skills de design** (01/10) : `taste-design`, `taste-redesign`, `impeccable` (texte seul) en plus de
`ui-ux-pro-max` : à passer sur chaque démo et site client avant le contrôle `44`.

**CodeRabbit** (relecture automatique du code, proposé le 01/10) : gratuit sans limite de durée
pour les dépôts publics (« receive free reviews forever for public repositories », coderabbit.ai/pricing,
lu le 01/10/2026). S'installe comme application GitHub sur le dépôt : **action de l'utilisateur**
(son compte GitHub). Relirait chaque modification de la PR #118 (sécurité, bugs). Non installé.

**Tâches de fond qui « meurent » (constat du 01/10)** : le conteneur de la session est **éteint
quand la conversation est inactive** et redémarré au réveil suivant (`uptime -s` = heure du
réveil) ; `/tmp` est conservé, mais tous les programmes en cours sont arrêtés. Une attente en
arrière-plan (`attendre_et_lancer.sh`) ne peut donc pas tenir jusqu'au lendemain. Solution : le
**point automatique** (routine) passe à 01 h 34, 04 h 34, **07 h 34** (juste après le retour du
quota Gemini, 07 h 00 UTC)… et lance lui-même le lot du jour en tâche de fond suivie
(`run_in_background`), avant toute autre tâche ; les rappels ponctuels passent par `send_later`.

## Recherche web Tavily et registre « infosociétés » (connecteurs ajoutés, 29/09/2026)
- **Tavily** (`tavily_search`) : moteur de recherche pour agents. Offre gratuite lue sur
  tavily.com/pricing le 29/09/2026 : « 1,000 API credits / month », « No credit card required »,
  crédits remis à zéro le 1er de chaque mois ; les requêtes s'arrêtent une fois le quota épuisé
  (pas de facturation automatique). Utilisé pour vérifier les prospects (site propre ? numéro
  publié ?) quand Firecrawl répond 429. Limite constatée : un numéro seul entre guillemets
  n'est pas cherché tel quel ; chercher plutôt le nom de l'entreprise et la commune.
- **infosociétés by Contract-Factory** (`search_company`, `get_company`) : registre national
  des entreprises (RNE/INPI et Sirene), présenté sur contract-factory.com/infosocietes le
  29/09/2026 comme « un service gratuit ». Sert à confirmer qu'une entreprise est active et à
  retrouver le SIREN d'un exploitant (utile quand recherche-entreprises.api.gouv.fr sature).

## Connecteurs ajoutés par l'utilisateur le 29/09/2026 (tri)
- **Unsplash** (`search_photos`) : photos jusqu'à 5 472 px pour les démos. Licence lue sur
  unsplash.com/license le 29/09/2026 : « download, copy, modify, distribute, perform, and use
  images from Unsplash for free, including for commercial purposes, without permission from or
  attributing the photographer or Unsplash » ; interdit de compiler les images pour refaire un
  service concurrent. Ne prendre que les résultats `premium: false` (les images Unsplash+ sont
  payantes). Noter l'identifiant de chaque photo utilisée dans `supports/sources-photos-wikimedia.md`.
- **OpenSEO** : fiches Google Business (note, avis, site, téléphone) et recherche d'entreprises
  locales, utiles pour la prospection, mais le compte affiche 0 crédit (`whoami`, 29/09/2026) :
  inutilisable sans achat, donc non utilisé (budget 0 €).
- Autres connecteurs (Gamma, WordPress.com, Webflow, Wix, Metricool, beehiiv, Supermetrics…) :
  pas utiles tant qu'aucun client n'a signé ; à réexaminer pour l'hébergement ou la
  présentation des sites clients.

## Liste « public-apis » (envoyée le 30/09/2026) : ce qui sert à Dig

Source : github.com/public-apis/public-apis (1 970 API ; ajoutée à la veille quotidienne `veille_sources.py`).
Tri : l'essentiel vise les États-Unis ou n'a pas de rapport. Retenu, vérifié le 30/09/2026 :

| API | Usage pour Dig | Vérifié |
|---|---|---|
| **BOAMP** (annonces officielles des marchés publics, via data.gouv / opendatasoft, sans clé) | Preuve de demande payante : 86 marchés « site internet / site web » publiés en France du 01/06 au 30/09/2026, dont Ville de Poitiers (refonte, 23/08) et STGA Grand Angoulême (refonte stga.fr, 16/06). **Gardé de côté** : il faut une entreprise déclarée, des références et une assurance ; à reprendre après la création (surveiller aussi les petites communes) | Requête faite le 30/09 |
| **PVGIS** (Commission européenne, estimation de production solaire) | Idée de « plus » pour les sites d'installateurs photovoltaïques (ex. n° 347 Atout Étage) : simulateur de production sur leur site. Test : 3 kWc à Angoulême ≈ 3 170 kWh/an. Page officielle lue le 30/09 : pas de clé, 30 appels/seconde, **appels depuis le navigateur interdits** → passer par notre relais. **Ne rien construire avant qu'un client le demande** (règle n° 1) | Oui |
| **adresse.data.gouv.fr / geo.api.gouv.fr** (État, sans clé) | Normaliser les communes, calculer des distances pour organiser des tournées de visite de prospects | À utiliser au besoin |
| Email Spam Tester, AGPC Domain Check (sans clé, services privés) | Tester la délivrabilité avant tout envoi d'email et vérifier SPF/DKIM/DMARC du futur domaine de Dig | À vérifier avant usage |
| Neotimo (miroir de l'annuaire DGFiP des plateformes de facturation électronique) | Rappel : la **facturation électronique** concernera Dig à la création de l'entreprise → vérifier les obligations et dates sur impots.gouv.fr **avant** de facturer (à vérifier, non affirmé ici) | Non |

## Recherche de skills : annuaire skills.sh (30/09/2026)
`python3 outils/chercher_skills.py "seo local" "cold email"` interroge la recherche publique de skills.sh (lecture seule,
sans compte ni installation ; équivalent du skill « Find Skills » de Vercel Labs). Présélection pour Dig : voir
`46-apprentissage-continu.md` (envois du 30/09). Aucune installation sans lecture complète et accord de l'utilisateur.

## OmniRoute (demandé par l'utilisateur le 30/09/2026)
- Dépôt officiel vérifié : github.com/diegosouzapw/OmniRoute (MIT). **Copie au nom proche à éviter** : brwarashidpour/omniroute.
- Paquet npm `omniroute` : même auteur et même dépôt (vérifié par `npm view`) ; **3.8.51 installé** le 30/09 (`npm install -g`).
  Contrôles : script d'installation = recompilation d'un composant natif seulement ; télémétrie désactivée par défaut (README).
- **Démarrage du serveur refusé par la sécurité de Claude Code** (« redirection de trafic ») → l'utilisateur doit l'autoriser
  lui-même (/permissions). Même démarré, Claude Code de cette session reste sur Claude ; l'installation disparaît à chaque
  redémarrage du conteneur. Ne jamais y faire passer de données privées (prospects). Mot de passe admin par défaut faible :
  en définir un fort dans /root/.omniroute/.env et n'écouter que 127.0.0.1.

## Audit de sécurité des sites (30/09/2026)
`python3 outils/audit_securite.py https://site` (passif, légal sur tout site) ; `--proprietaire` sur nos sites et
ceux des clients (avec accord écrit) ; `--json` pour les rapports. Règles : `44-controle-qualite.md`.
Premiers résultats : site de Dig 100/100 (après ajout de security.txt) ; concurrent Artizo 74/100 (CSP, anti-clickjacking,
nosniff, Referrer-Policy, Permissions-Policy absents).

## Blocages et solutions de rechange (tenir à jour à chaque blocage)

- **Sous-titres YouTube (16/12)** : youtube.com est refusé par le réseau de la session, et le relais Vercel aussi. Ce qui marche : Firecrawl `alexandria_library_read`, fournisseur `youtube`, capacité `read`, options `{url, transcript: true, formats: ["markdown"]}`. Jusqu'à 3 vidéos par appel ; le résultat est enregistré dans un fichier, et le texte se lit dans `data.alexandria[i].data.transcript.full_text`.

Premier réflexe pour tout outil payant ou bloqué : chercher l'équivalent gratuit sur **AlternativeTo** (alternativeto.net), puis la liste triée `connaissances/technologybrief-sites.md` (11/10).
| Blocage | Solution gratuite qui marche |
|---|---|
| Sous-titres YouTube bloqués (conteneur, Vercel, Invidious, Piped ; revérifié le 04/10 avec youtube-transcript-api : « IpBlocked », adresse de serveur) | Gemini lit la vidéo ; secours vidIQ (transcription, 5 crédits ; rien pour un film sans paroles) |
| Recherche Unsplash bloquée (défi anti-robots) | Connecteur Unsplash `search_photos` (29/09) ; sinon Firecrawl `firecrawl_scrape` (1 crédit la page) |
| Similarweb sans crédit | OpenRush `inspect_domain` |
| Annuaire officiel bloqué depuis le conteneur | Relais Vercel `/api/entreprise` |
| Crédit Vercel AI Gateway épuisé | 9 modèles de la clé Gemini gratuite |
| Firecrawl : crédits gratuits du mois épuisés (1 000 par cycle ; courriel de Firecrawl du 18/11, retour le 28/11) | Ne jamais payer. Ordre à suivre désormais pour ménager chaque quota : 1) WebSearch et WebFetch (sans quota) ; 2) Tavily `tavily_search` / `tavily_extract` (1 000 crédits par mois, à ménager aussi) ; 3) Playwright installé ici pour une page qui exige un navigateur ; 4) Firecrawl seulement pour une page que les trois autres ne lisent pas |
| Firecrawl en 429 (trop de recherches rapprochées) (29/09) | Tavily `tavily_search` (1 000 crédits gratuits par mois) |
| Annuaire officiel saturé (29/09) | infosociétés `search_company` (gratuit) |
| Firecrawl en erreur (« Invalid content from server », 28/09) | Outil WebFetch, ou curl direct sur la page |
| Vidéos X/Twitter (connexion demandée, ffmpeg plante sur le flux distant) (30/09) | `outils/resumer_video_x.py` : api.fxtwitter.com donne le flux, piste son seule (32 kb/s) téléchargée par morceaux, puis Gemini `/api/avis` |
| Lien X tronqué (identifiant incomplet) (30/09) | Lire le profil avec Firecrawl `firecrawl_scrape` (x.com/<compte>) : les derniers messages et leurs identifiants complets |
| Tavily non connecté (30/09) | Recherche web intégrée (WebSearch), une à la fois |
| Reels Facebook (connexion demandée) | Version mobile m.facebook.com : fichier vidéo lisible, puis images (imageio-ffmpeg) ou Gemini `/api/avis` |
| Outil payant sans équivalent connu | Chercher dans free-for.dev, nosignups.net, futuretools.io (filtre Free / Open Source) |
| Site « hors ligne » d'après curl (code 000) alors que le DNS répond (28/09) | Faux négatif possible : le relais réseau du conteneur refuse certaines connexions. Confirmer avec Firecrawl `firecrawl_scrape` (ou WebFetch) avant de conclure ; seul un domaine NXDOMAIN (cloudflare-dns.com) ou une vraie page 404/500 prouve qu'un site est mort |
| Photos HD libres pour les démos (Openverse ne donne que 960 px, Unsplash demande une clé) | API Wikimedia Commons sans clé : recherche `filetype:bitmap <mot>`, ne garder que CC0 / domaine public, vignettes de taille standard (1920 px), une requête à la fois avec pauses (sinon erreur 429) ; sources notées dans `supports/sources-photos-wikimedia.md` |
| Wikimedia Commons répond 429 (trop de requêtes) depuis le conteneur (29/09) | Attendre au moins 1 h, puis une requête toutes les 10-20 s ; vignettes de taille standard seulement (1920 ou 3840 px) ; ne pas contourner la limite par d’autres serveurs. En attendant : rawpixel et StockSnap via Openverse (CC0, mais environ 1 000 px, donc seulement pour les petites vignettes) |
| Reels Instagram (connexion demandée ; Firecrawl refuse le site) (29/09) | **yt-dlp** (libre et gratuit) lit le reel et sa légende, **imageio-ffmpeg** le réduit en 360p (< 1 Mo), puis Gemini le regarde via `/api/avis` : `outils/lire_reel.py`. Si Instagram répond 429, attendre et réessayer plus tard, sans contourner |
| Pages Facebook de créateurs (liste des vidéos illisible sans connexion) (29/09) | Chercher le même créateur sur TikTok ou YouTube. yt-dlp liste toutes les vidéos TikTok (`--flat-playlist`) et récupère légende et sous-titres (option `--impersonate chrome`, avec `curl_cffi`) ; résumé par lots de 15 en texte, qui coûte très peu de quota : `outils/resumer_lots_tiktok.py` |
| Téléchargements GitHub Releases bloqués depuis le conteneur (gitleaks, 03/10) | Paquet PyPI équivalent : **detect-secrets** (Yelp, Apache 2.0) pour la recherche de secrets |
| Wayback Machine (web.archive.org) bloquée depuis le conteneur (05/10) | Index par le relais (`/api/cc?chemin=wayback`) et images par wsrv.nl, proxy d'images gratuit : `outils/prospects/photos_archives.py` |
| Adresse email d'un organisme ou d'un média introuvable (13/10) | Dans l'ordre : `outils/trouver_contact.py` (vrai navigateur, pages contact/presse) ; page « Nous contacter » du journal (correspondants par secteur) ; éditeur ou agence qui gère le média ; page contact officielle trouvée par le moteur de recherche ; registre officiel (relais `/api/cc?chemin=entreprises`) ; index archive.org via le relais (`chemin=wayback`) ; liste du Réseau A pour les radios associatives. Formulaire avec nom réel ou anti-robot → à l'utilisateur |

## Playwright (MCP) et Perplexity — demande de l'utilisateur du 30/09/2026

- **Playwright MCP** (serveur officiel de Microsoft, `@playwright/mcp`, licence Apache-2.0,
  version figée 0.0.83) : ajouté dans `.mcp.json` à la racine du dépôt, en mode sans
  fenêtre et sans profil conservé, avec le Chromium déjà installé. Testé le 30/09 :
  25 outils (ouvrir une page, cliquer, remplir, capture d'écran…). Actif à partir de la
  session suivante. Gratuit (logiciel libre, tourne dans le conteneur).
- **Perplexity** : **non ajouté**. Son MCP officiel demande une clé d'API payante
  (page officielle lue le 30/09/2026 : « Search API $5.00 » pour 1 000 requêtes, pas
  d'offre gratuite indiquée). Équivalents gratuits déjà en place : Tavily (1 000 crédits
  par mois), Firecrawl, recherche web intégrée.

## Guide « 5 skills Claude autonome » (Loucash, évalué le 02/10/2026)

Superpowers et Impeccable : déjà en place. Skills CLI (`npx skills`), Claude Mem et Task Observer : non installés,
raisons et conditions de réexamen dans `videos-resumes/x-loucash-5-skills-claude.md` (Task Observer = méta-skill
d'amélioration continue, CC BY 4.0, lu en entier ; trop lourd pour un passage automatique toutes les 3 h tant que
la bibliothèque de skills reste petite).


## Contrôles automatiques de Claude Code (hooks, installés le 03/10/2026)

Après lecture des listes d'outils envoyées par l'utilisateur le 03/10 (MCP, skills, hooks, dépôts GitHub gratuits) : on garde ce qui comble un vrai manque, sans encombrer le contexte.

- **Recherche de secrets avant chaque commit** (`.claude/hooks/secrets_avant_commit.sh`, hook PreToolUse sur Bash) : `detect-secrets` (Yelp) examine les fichiers préparés ; un secret nouveau bloque le commit et le message revient à Claude. Base de référence `.secrets.baseline` : 11 fichiers déjà signalés relus le 03/10, tous factices (valeurs de tests « sk-ant-xxx », « SG.xxx ») ou faux positifs. Testé : un faux jeton GitHub bloque bien le commit.
- **Erreurs Python graves après chaque écriture** (`.claude/hooks/python_syntaxe.sh`, hook PostToolUse sur Write|Edit) : `ruff check --select E9,F63,F7,F82` (syntaxe, nom inconnu) ; l'erreur revient à Claude pour correction immédiate. Testé.
- **Démarrage de session** : installe `detect-secrets` s'il manque (conteneur neuf).
- Déjà en place : Superpowers (plugin), Playwright (Python et MCP), GitHub (connecteur), skills de design et de sécurité.
- Non retenus pour l'instant : Context7 (peu de code de bibliothèque chez nous), Serena et LSP (petits scripts), Task Master, gros paquets type ECC (≈ 40 000 jetons de contexte en permanence), formatage automatique (diffs énormes sur les scripts existants).

## Contrôle de santé et audit du site (06/10/2026)

- `outils/controle_global.py` : 14 contrôles en moins d'une minute, sans secret (pages et en-têtes de dig16.fr, adresse officielle, www, DNSSEC et AD, messagerie MX/SPF/DMARC, certificat, cookie du relais Vercel, file des résumés). Code de sortie = nombre d'alertes. Lancé à chaque point automatique.
- `outils/audit_site.py` : audit de dig16.fr avec Chromium (téléphone et ordinateur) : titres, description, h1, langue, images sans texte alternatif, défilement horizontal, champs sans nom, cibles tactiles, erreurs console, liens internes et externes. Résultat du 06/10 : tout conforme ; seule erreur console = le script de statistiques que Cloudflare tente d'ajouter, bloqué par notre politique de sécurité (aucune statistique collectée, ce qui convient). Les « contrastes insuffisants » détectés par un script naïf sont des faux positifs (fonds en dégradé) : vérifier à l'œil avant de corriger.

- **Sous-titres YouTube (essai du 06/10)** : le relais Vercel (`soustitres`) répond « LOGIN_REQUIRED » et le conteneur est bloqué par YouTube (bibliothèque `youtube-transcript-api` : « IP de fournisseur cloud bloquée »). Impossible donc d'économiser le quota Gemini avec le texte des sous-titres ; seul secours : vidIQ (crédits limités). Le débit reste ~20 vidéos/jour/modèle, repris à chaque point automatique.

- **Gemma (modèle texte gratuit) pour les synthèses (essai du 07/10)** : via `/api/avis`, refus « quota » dès ~15 000 mots en entrée
  (limite par minute), et à 12 000 caractères la réponse commence par son raisonnement en anglais. Inutilisable tel quel pour
  synthétiser 10 fiches d'un coup ; les synthèses finance seront rédigées par Claude à partir des fiches, une fois la phase 1 finie.

## Kit « design » pour les sites (tri du 07/10/2026, trois listes envoyées par l'utilisateur)

**Déjà en place, utilisés le 07/10 :**
- skills `frontend-design`, `impeccable` (critique, accessibilité), `taste-design`, `ui-ux-pro-max` ;
- Playwright (MCP et Python, captures à 390 × 844 et 1440 × 900) ;
- connecteur Figma ;
- Lighthouse en local et gratuit : `CHROME_PATH=/opt/pw-browsers/chromium-1194/chrome-linux/chrome npx -y lighthouse@12 <url>`
  (démo immersive : accessibilité 100, bonnes pratiques 100, performance 86 à 98 sur téléphone) ;
- moteur scroll-craft (MIT, `59-site-immersif.md`).

**Non retenus pour l'instant :**
- shadcn, Magic UI, React Bits, Aceternity, Motion, Tailwind, Context7 : ils servent aux applications React.
  Nos sites d'artisans sont des pages HTML statiques sans étape de construction, plus légères et à 0 € ;
  scroll-craft couvre déjà les effets ;
- Better Design (thèmes inspirés de Linear, Stripe, Apple…) : hors sujet pour des artisans, et risque de
  ressemblance avec des marques ;
- 21st.dev (2 utilisations par jour) et Figma Starter (20 appels par mois) : gratuité trop limitée ;
- Google Stitch : demande une clé API (à créer par l'utilisateur ; jamais collée dans la conversation) ;
- 8B : service non vérifié.
- À reconsidérer seulement si un client demande une application.

**Reste à faire côté utilisateur (facultatif) :** désactiver Cloudflare Web Analytics, ce qui permettrait de
retirer `no-transform` et de compresser le HTML (Lighthouse : environ 36 Ko économisés par page).
