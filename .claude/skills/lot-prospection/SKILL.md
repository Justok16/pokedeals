---
name: lot-prospection
description: Préparer, contrôler, montrer puis envoyer un lot de mails de prospection B2B DIG16 (artisans et commerçants, Charente puis toute la France depuis le « oui France » du 09/12), et suivre les réponses. À utiliser dès qu'il faut un nouveau lot, que l'utilisateur répond « envoie » à un lot montré, ou que le rappel de prospection se déclenche, pour que les 4 contrôles obligatoires ne soient jamais oubliés.
---

# Lot de prospection DIG16 : du tri au suivi, sans rien oublier

Créé le 09/12/2026 (vidéo Melvynx 7oG2Dr-2Edk : « skillifier » un flux qui marche). Règles de fond :
`.claude/CLAUDE.md` (section Prospects), `35` (cadre CNIL du démarchage B2B), `connaissances/lecons.md`.
Toutes les données de prospects sont **privées** : scratchpad `mails/` et `prive/mails/`, jamais dans le dépôt
(dans le dépôt : seulement des nombres, sans nom d'entreprise ni adresse).

## 0. Depuis le 29/12/2026 : autorisation permanente et moteur
- **Autorisation permanente de l'utilisateur (29/12)** : « J'aimerais que tu t'occupes d'envoyer les mails de prospection à toutes les entreprises françaises que tu juges éligibles à la prospection de DIG16 stp. Je te laisse t'organiser le mieux possible ». Claude prépare et envoie sans « envoie » lot par lot. **Restent soumis à son accord** : un changement du texte ou des prix du modèle, une relance, une source d'adresses nouvelle, un secteur exclu. « stop prospection » arrête tout.
- **Tout passe par le moteur** : `python3 -I outils/prospects/moteur.py` puis `jour` (lot du jour), `controler --lot N` (API officielle, opposition, BODACC, listes privées, texte, signature, noms de domaine), `attester --lot N --lettres ACD --page --gmail` (ce que Claude a relu à la main le jour même) ou `--retirer "motif"`, `envoyer --lot N` (essai à blanc) puis `--pour-de-vrai` (en arrière-plan : 10 mails ≈ 7 minutes), `reporter --lot N` (lot manqué : premier jour libre), `bilan`, `carnet --sortie <fichier hors dépôt>`. Il refuse d'envoyer un mail non contrôlé le jour même, un week-end, un jour férié, avant 8 h ou après 18 h, au-delà de 10 par jour, ou si un message reçu n'a pas été lu (STOP, erreur, réponse, expéditeur inconnu). Tests, dans `outils/prospects` : `python3 -m unittest test_moteur test_briques`, puis `python3 mutations_moteur.py` après toute modification (il retire chaque protection une par une et vérifie qu'un test s'en aperçoit).
- **Relecture indépendante du 29/12, 14 défauts corrigés avant tout envoi** : deux commandes en même temps se bloquent (verrou) ; un mail modifié après son contrôle ne part pas (empreinte) ; les listes, le journal du relais et le nombre du jour sont relus avant CHAQUE mail. `arreter "motif"` stoppe même un envoi en cours, `reprendre` lève l'arrêt (« stop prospection » = `arreter` aussitôt). Un mail resté « en cours » : lire `/journal`, puis `attester --lot N --lettres X --parti` ou `--pas-parti`, jamais de renvoi avant. Message sans rapport avec la prospection : le lire, puis `envoyer --lot N --vu <repère affiché>` ; expéditeur automatique habituel : l'ajouter à `prospection/expediteurs-connus.txt`.
- **Codes d'activité au 01/01/2027 (NAF 2025, insee.fr)** : tous changent. L'API donne `activite_principale` et `activite_principale_naf25` ; `briques.secteur_exclu` lit les deux. Une recherche par code qui ne rend plus rien : code 2025 dans `briques.NAF_2025` (`briques.py url` affiche aussi la seconde adresse).
- **Palier de réflexion (01/01/2027)** : si `jour` affiche « PALIER ATTEINT » (40 mails du nouveau texte, aucune réponse intéressée), ne pas envoyer le lot du jour tel quel : le reporter, montrer à l'utilisateur un autre texte ou une autre cible avec les chiffres (`objectifs-90-jours.md`).
- **Ajouter un lot** : `envoiN/*.json`, `mails/lotN-prepare-JJ-MM.md` (« - A | SIREN | nom | ville (dépt) | adresse | page »), `prospection/consignes/N.md` (ce qui doit encore être vrai le jour J), une date dans `prospection/calendrier.json`, puis `importer` et `controler --lot N`. Archive au Drive « Dig » aussitôt, et **après chaque envoi** (sinon une session neuve croirait les mails encore à envoyer) : « Moteur de prospection (PRIVÉ) <date>.tar.xz ».
- **« oui annuaire » (29/12)** : l'adresse peut venir du seul annuaire officiel RGE si elle est générale (contact, info, accueil, secretariat, bureau, entreprise) ET au nom de domaine de l'entreprise ; jamais prenom.nom@, compta@ ni une messagerie grand public. Dans la fiche, écrire « annuaire RGE seul » comme page : le moteur bloque le reste. Le mail dit « trouvée dans l'annuaire officiel des artisans RGE ». Réserve : `prospection/reserve-annuaire.json`. Avant d'écrire, chercher « nom + ville » (batch Firecrawl, 2 crédits chacune, export csv avec description puis `lot31/tri_recherche.py`) : le 29/12, 8 entreprises sur 28 avaient en fait un vrai site ou une page complète.
- **Poste de pilotage (31/12)** : à CHAQUE passage du rappel du matin, même sans envoi, et après tout nouveau lot : relire `pilotage/agenda.json` (dates, rendez-vous de l'utilisateur, ce qui attend un tiers ; privé) face aux rappels programmés, puis `DIG16_PRIVE=<dossier> python3 outils/pilotage/pilotage.py <dossier>/pilotage/index.html`, traiter les ALERTE, et republier avec `publish_files` (slug et version dans `pilotage/page.json`, à mettre à jour). Un document remplacé : changer son lien dans `pilotage/liens.json` ET dans le dossier Drive « ★ DOCUMENTS DIG16 À UTILISER », l'ancien renommé « ANCIEN, ne plus utiliser ». Carnet : `carnet --sortie <fichier>.pdf` après chaque nouveau lot (un fichier de page web s'ouvre en code sur Drive).
- **Montée progressive** : 3 petits lots la première semaine (16 mails), puis 3 ou 4 par semaine du mardi au vendredi. Des envois massifs feraient classer dig16.fr en indésirable et bloqueraient aussi les réponses aux clients.

## 1. Trouver des candidats (lecture seule)
- **D'abord l'API officielle (brique 1 du 11/12, « oui 3 briques », fiche `77` § 13)** : `python3 outils/prospects/briques.py url --naf <code> --dep <département>` donne l'adresse à lire avec Firecrawl (`formats ["rawHtml"]`, maxAge 0, domainTools false ; 1 crédit = 25 entreprises, opposition comprise ; curl est coupé) ; enregistrer le résultat dans le scratchpad puis `briques.py trier <fichiers> --deja … --stop … --sortie lotN/candidats-api.json` (écarte : fermées, opposées, entreprises individuelles, secteurs exclus, déjà contactées). Reste à vérifier pour chaque gardée : aucun site à son nom et email visible à l'écran. Essai du 11/12 (boulangeries, Charente) : 25 lues sur 202, 15 gardées.
- Sous-agent en lecture seule, méthode inversée : mini-pages eatbu (mentions légales), pages-modèles de réseaux
  (Motrio, Proximeca, AD…), sites cassés. Sociétés seulement (SARL, SAS…), siège en Charente, puis Nouvelle-Aquitaine et toute la France (« oui France », 09/12), secteurs exclus
  respectés (bars, tabac, jeux, armurerie, alcool, santé, professions réglementées, immobilier, assurance, crédit, CBD).
- **Méthode par nom de domaine (29/12, lot 30 ; la meilleure à ce jour)** : jeu de données RGE de l'ADEME (`liste-des-entreprises-rge-2`, filtre `NOT _exists_:site_internet`, 10 000 lignes pour 1 crédit Firecrawl), puis `python3 outils/prospects/domaines_sans_site.py <export.json> --sortie <scratchpad>/tri.json` (DNS gratuit) : garder « SANS SITE », ouvrir les « ATTENTE ». Email publié : WebSearch avec `allowed_domains: ["site-solocal.com"]` puis `["facebook.com"]`. Avant d'écrire « aucun site », tester aussi les noms probables de l'entreprise (7 candidats sur 17 avaient un vrai site).
- SIREN : Contract-Factory `search_company` puis `get_company` (gratuit).
- Email : **visible à l'écran** sur une page publiée par l'entreprise (texte affiché ou lien mailto, contrôle Playwright) ; une adresse présente seulement dans le code ou les données cachées d'une page-modèle (AD, Top Garage…) ne compte pas (leçon du 09/12, lot 10).
- « Aucun site à son nom » : chercher aussi le domaine de l'email, le nom exact suivi de .fr/.com et les liens de la page-modèle ; un domaine « en construction » se signale à l'utilisateur.
- Exclure tout ce qui figure dans `prive/mails/DEJA-CONTACTES.txt`, `prive/mails/NE-PLUS-CONTACTER.txt` et les
  fichiers `mails/candidats-lot*.md`.

## 2. Contrôle d'opposition DÈS le tri (leçon du 09/12 : 5 candidats sur 9 étaient opposés)
- Lire `https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>` : Firecrawl `firecrawl_scrape` (markdown,
  includeTags ["main"], excludeTags ["table","section","h2","a"], maxAge 0, domainTools false, 1 crédit par page) ;
  sinon Tavily `tavily_extract` (advanced, text, SANS query). curl, Playwright et WebFetch ne marchent pas (403 ou vide).
- D'abord le témoin opposé connu (SIREN 988717096) : la phrase « s’est opposé à l’utilisation de ses données à des fins
  de prospection commerciale » doit être détectée, sinon ne rien conclure.
- **Secours si l'annuaire bloque les robots** (Incapsula, constaté le 10/12 au soir) : lire l'API officielle
  `https://recherche-entreprises.api.gouv.fr/search?q=<SIREN>` avec Firecrawl `firecrawl_scrape` (formats ["rawHtml"],
  maxAge 0, domainTools false, 1 crédit) et lire le champ `opposition_diffusion_commerciale` du résultat dont le `siren`
  correspond (2e secours, vérifié le 15/12 quand les crédits Firecrawl étaient épuisés : l'agent `web-fetch` lit la même URL
  de l'API ; même double témoin obligatoire). C'est la donnée même qu'affiche l'annuaire (code source ouvert annuaire-entreprises-data-gouv-fr/site :
  `oppositionDiffusionCommerciale` → phrase « s’est opposé… prospection commerciale »). Double témoin obligatoire :
  988717096 → `true` ET 812629426 → `false` (vérifiés le 10/12), sinon ne rien conclure. Depuis le 22/12, lecture directe par Python possible, sans crédit (hôte autorisé ; 5 à 8 essais avec pauses), de même pour BODACC (`bodacc-datadila.opendatasoft.com`, filtre `familleavis="collective"`, témoin 949537351), à faire dès le tri.
- Opposé = jamais : l'inscrire dans `NE-PLUS-CONTACTER.txt` avec la date.

## 3. Montrer le lot à l'utilisateur
- **Constat « sur téléphone » : prouvé sur la vraie version téléphone** (leçon du 29/12 : 6 mails faux corrigés avant envoi). Firecrawl `mobile: true` reçoit la version ordinateur de Wix et des anciens Jimdo : pour Wix, lire l'adresse avec `?showMobileView=true` (le code contient alors `wixMobileViewport`) ; pour Jimdo, comparer identité téléphone et ordinateur. Dans le doute, choisir un autre constat (titre, adresse, date, texte affiché).
- **Constat « site en http »** (29/12) : depuis le 21/10/2026, Chrome demande l'accord du visiteur avant d'ouvrir un site sans https (blog.google, Chrome Security). Vérifier que l'adresse en https échoue vraiment (2 essais), et dire que l'alerte ne revient pas chez qui visite souvent son site.
- Fichier privé `mails/lotN-prepare-JJ-MM.md` ; message court : tableau (entreprise, ville, point observé), texte =
  `mails/modele-valide-29-12-presentation.md` (validé le 29/12, « oui présentation » : l'utilisateur se présente en trois phrases, lien https://dig16.fr/le-projet/, page du journal jointe en 2e image avec l'accord du journal ; si une maquette est jointe, l'article reste en lien ; depuis le 30/12, « oui mails » : phrase du pouce, exigée par `moteur.py`, la maquette doit donc toujours s'animer au défilement) ; base : `modele-valide-10-12-court.md` (texte court validé le 10/12, « oui nouveau texte », après analyse par 4 relecteurs : objet sans « gratuit », constat d'abord, prix écrit, réponse « oui » ; avant : `modele-valide-09-12-france.md`), écartés et pourquoi.
- **PDF du lot (29/12)** : `python3 outils/prospects/lot_pdf.py <dossier envoiN> --lot N --depart "jeudi 4 février 2027 à 9 h 12" --noms <noms.json> --sortie <scratchpad>/…pdf` : tableau d'une page, un mail entier avec ses pièces jointes, puis seulement ce qui change ; refuse un lot dont le texte commun diffère, une adresse en double ou une mention STOP absente.
- Dès l'« envoie », si l'envoi n'est pas le jour même : fabriquer les fichiers `envoiN/*.json`, puis copier au Drive « Dig » une archive (fichiers d'envoi + `lotN-prepare` + `candidats-lotN`) : le dossier temporaire peut disparaître avant le jour de l'envoi (leçon du 11/12).
- Depuis l'autorisation permanente du 29/12 (§ 0), le lot est montré pour information, sans attendre de réponse. Jamais de relance sans son accord (une seule au plus).

## 4. Le jour de l’envoi (jour ouvré, 10 mails au plus) : refaire les 5 contrôles
1. Opposition (étape 2, témoin compris).
2. Jamais deux fois la même personne ni la même entreprise : `DEJA-CONTACTES.txt` (test positif sur un nom connu)
   ET Gmail (boîte « digger… »), une requête à la fois (`to:<adresse>`, `to:<domaine>` hors messageries grand public,
   nom de l'entreprise), avec un test positif (ex. « Outils Tice »). Un seul résultat = ne pas envoyer.
3. `NE-PLUS-CONTACTER.txt`.
4. Email relu le jour même sur la page publiée par l'entreprise ; aucun site à son nom (recherche nom + ville, gare
   aux homonymes d'autres départements) ; email nominatif comparé aux dirigeants.
5. Procédure collective (17/12, 2 liquidations trouvées le jour de l'envoi alors que l'API disait « actif ») : BODACC par Alexandria `bodacc-fr` / `official-company-announcements/search_announcements`, options `{"siren": "…"}` (5 crédits par SIREN, jusqu'à 20 par appel) ; toute annonce de famille « Procédures collectives » (redressement, liquidation) = ne pas envoyer, inscrire dans `NE-PLUS-CONTACTER.txt`. À faire aussi dès le tri.

## 5. Envoyer
- **Verrou (leçon du 18/12)** : ne lancer l'envoi que si la fiche privée du lot porte, pour CHAQUE ligne, « BODACC lu le JJ/MM : aucune annonce » (contrôle 5) en plus des 4 autres ; sinon, rien ne part. Requête groupée à 1 crédit : `https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records?select=registre,familleavis_lib,dateparution&where=familleavis="collective" and (search(registre,"<SIREN1>") or …)` lue avec Firecrawl rawHtml ; témoin : sans filtre SIREN, des millions de résultats.
- **Avant chaque envoi (brique 2 du 11/12)** : `python3 outils/prospects/briques.py adresse --json <fichier d'envoi>` ; une ALERTE (forme, faute de frappe, domaine sans courrier) = ne pas envoyer ; INCONNU = refaire. Limite : une boîte inexistante sur un domaine valide ne se voit qu'au retour d'erreur.
- **Pied de mail RGPD obligatoire** (accepté le 22/12 pour le lot 21, texte exact à la fin du modèle privé) : origine réelle de l'adresse, usage, durée de 3 ans, droits, STOP, CNIL ; le montrer avec chaque lot ; `briques.py adresse --json` donne une ALERTE s'il manque.
- Signature : la ligne SIREN se termine par « RCS Angoulême » (mention obligatoire sur toute correspondance, code de commerce R123-237 ; oubliée jusqu'au 10/12).
- Depuis le 29/12, deux pièces jointes : `Signature-DIG16.png` puis `Charente-Libre-10-novembre-2026.jpg` (`scratchpad/presentation/article.jpg`) ; vérifier les deux dans la copie envoyée.
- JSON par destinataire comme `scratchpad/envoi30/*.json` (signature texte de `prive/identite.json`, image
  `prive/Signature-DIG16.png` en pièce jointe) ; `curl --data-binary` vers le Worker `/envoyer` avec la clé de
  `prive/courrier-api-cle.txt` (jamais affichée) ; attendre « 250 Ok ».
- **Image de signature à jour (29/12)** : juste avant l'envoi, et toujours après la restauration d'une archive, `python3 outils/prospects/briques.py signature <fichiers d'envoi> --image prive/Signature-DIG16.png` ; il ne change que la pièce « Signature-DIG16.png » et dit combien étaient anciennes. Image valable : Drive « Dig », fichier `Signature-DIG16.png` déposé le 29/12/2026 (1280 × 432, « RCS Angoulême ») ; mails des lots 21 à 27 avec cette image : `lots21-27-29-12-nouvelle-signature.tar.gz`.
- Vérifier la copie dans Gmail (`newer_than:1d from:contact@dig16.fr`, `get_message` : image/png présente, adresse
  exacte), puis l'archiver (retirer INBOX et UNREAD).
- Mettre à jour `DEJA-CONTACTES.txt`, `appels/ETAT.md`, l'en-tête du fichier du lot, une ligne sans nom dans `64` § 0.

## 6. Suivi
- **Un « oui » d'une boulangerie ou d'une pâtisserie (12/12)** : partir du socle validé par l'utilisateur le 12/12 (archive Drive « Dig » `socle-boulangerie-valide-12-12.tar.gz`, à restaurer dans le scratchpad si besoin ; `LISEZMOI.md` : 6 étapes, 45 à 60 min) ; demander logo d'origine, photos, horaires exacts et accord écrit pour le nom et les photos ; `controle_site.js` sans alerte, puis regard dans le vrai visualiseur à 390 px avant de montrer à l'utilisateur. 
- **Un « oui » d'un artisan du bâtiment (29/12)** : atelier `outils/maquettes/` (`LISEZMOI.md` : 5 étapes ; plâtrerie, chauffage, électricité, peinture, maçonnerie, toiture, menuiserie). Autre métier : `outils/prospects/demo_perso.py`.
- **Réponses types** (privé, `mails/reponses-types.md`, « oui réponses » du 29/12, « oui textes 2 et 3 » du 30/12) : le statut de chacune est en tête du fichier.
  - Validées, envoyées par Claude le jour même, mot pour mot : « oui » (n° 1), prix (2), « j'ai déjà un site » (3), origine de l'adresse (4), « pas maintenant » (5), refus écrit (6). Le dire ensuite à l'utilisateur en une ligne.
  - Après la réponse 3, si l'artisan donne l'adresse de son site : avis gratuit de quelques lignes, montré à l'utilisateur avant l'envoi. « Appelez-moi » (7) et tout le reste : toujours montrés.
  - Avant d'envoyer : relire les prix sur dig16.fr et vérifier que l'expéditeur est bien l'entreprise contactée.
- **Promesse « sous 3 jours ouvrés »** : dès la réponse 1 partie, noter l'échéance dans `64` § 0 (sans nom) et programmer un rappel la veille. La maquette est montrée à l'utilisateur sous 1 jour ouvré, et ne part qu'après son accord.
- **Date de purge (11/12)** : au premier lot de chaque mois, `python3 outils/prospects/briques.py purge prive/mails/DEJA-CONTACTES.txt` ; la CNIL (référentiel « gestion des activités commerciales », lu le 11/12/2026) admet 3 ans à compter de la collecte ou du dernier contact venu du prospect ; une ligne « à purger » est retirée de la liste des contacts (la liste d'opposition, elle, est gardée). Première échéance : 04/12/2029.
- **Tableau par texte, secteur et lot (brique 3 du 11/12)** : `python3 outils/prospects/briques.py suivi prive/mails/DEJA-CONTACTES.txt --stop prive/mails/NE-PLUS-CONTACTER.txt --reponses prive/mails/REPONSES.txt` ; chaque réponse reçue s'ajoute à `REPONSES.txt` (privé : `SIREN | date | interesse / question / refus`) ; montrer le tableau au point du lundi et à chaque nouveau lot.
- Depuis le 10/12, tout mail dont le texte contient « STOP » part avec l'en-tête `List-Unsubscribe` (bouton « Se désabonner » des messageries) : un clic envoie un mail d'objet « STOP » à contact@dig16.fr. Avant chaque lot, relever `/lire` et chercher les objets « STOP » ; l'expéditeur va aussitôt dans `NE-PLUS-CONTACTER.txt`.
- Réponses : Worker `/lire?depuis=<JJ-Mmm-AAAA>` (dossiers INBOX et INBOX.INBOX.Junk), Gmail (erreurs de distribution).
- « STOP » ou refus : `NE-PLUS-CONTACTER.txt`. Réponse intéressée : l'annoncer tout de suite à l'utilisateur ; réponse type si
  elle est validée, sinon brouillon (remise, rendez-vous, devis : toujours validé par lui) ; jamais de signature le jour du premier contact.
