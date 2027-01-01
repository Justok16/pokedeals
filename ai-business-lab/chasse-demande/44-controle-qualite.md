# Contrôle qualité obligatoire avant tout envoi (règle du 26/09)

Exigence de l'utilisateur : « tous les documents que tu fabriques et que tu
me présentes [doivent être] irréprochables, aussi bien sur le fond que sur la
forme ». Rien n'est envoyé tant que chaque case applicable n'est pas cochée.

## Fond
- [ ] Chaque fait, chiffre, prix, délai est vérifié à la source (ou marqué « à vérifier »).
- [ ] Cohérence entre documents : prix (49/79 €, Achat 690 € + 15 €/mois, 12 mois d'avance 539/869 €, Prestige 1 990 € ou 199 €/mois), aucun délai de création (retiré le 24/10, voir « Affirmations périmées »),
      « 6 mois puis sans engagement », « modifications sous 3 jours ouvrés », nom de domaine
      à la charge du client, adresse du site (https://dig16.fr/).
- [ ] Aucun faux avis, aucune promesse de résultat Google, aucune donnée privée
      dans un document public.
- [ ] Orthographe, accents, typographie française (espaces avant « : ; ? ! »).
- [ ] Le contenu correspond au métier / au destinataire (pas de texte d'artisan
      sur un restaurant, pas de paragraphe répété).

## Forme
- [ ] Rendu regardé en image, en entier, à la bonne taille (pas seulement un aperçu).
- [ ] Alignements mesurés au pixel : texte centré dans ses boutons et pastilles,
      éléments centrés dans leurs cadres (écart ≤ 1 px à l'export haute définition).
- [ ] Aucun chevauchement (boutons, barres fixes, textes) à toutes les tailles
      d'écran : 320, 360, 390, 414, 768, 1024, 1440 px, et à plusieurs hauteurs de défilement.
- [ ] Contraste et lisibilité : texte lisible sur photo, taille suffisante sur téléphone.
- [ ] Liens et QR codes testés (QR décodé sur l'export, lien qui répond 200).
- [ ] Polices chargées, images affichées, pas de débordement horizontal.
- [ ] PDF : chaque page regardée en entier (planche de toutes les pages) ; aucun
      titre seul en bas de page, aucune page presque vide, aucun numéro de
      téléphone ou mot composé coupé en fin de ligne, pas de mot seul sur la
      dernière ligne d'un grand titre.
- [ ] Pas de texte en dégradé (« background-clip:text ») dans un PDF : Chromium
      peut dessiner un cadre parasite autour ; utiliser une couleur pleine.
- [ ] Pas deux démos avec la même photo principale dans un même livret.
- [ ] Photos nettes, mesurées avec `outils/nettete.py` : taille au moins égale à la
      surface affichée × densité de l'écran (jusqu'à ×3 sur téléphone) ; photo de fond en version haute pour téléphone et large pour
      ordinateur ; vérifiées en gros plan, pas seulement en miniature.
- [ ] Animations : vérifiées à 0, 25, 50, 75 et 100 % de leur durée.
- [ ] Lisibilité mesurée (`outils/lisibilite.py`) : aucun texte sous 13 px ni en
      graisse fine (< 400) ; contraste ≥ 4,5 (≥ 3 au-delà de 24 px) ; ombre portée
      sous tout texte posé sur une photo. Menu vérifié sur une seule ligne de
      320 à 1 440 px.
- [ ] Pas de look « fait par IA » (`outils/anti_generique.py`, règles tirées de Taste Skill) :
      pas de numéros de section décoratifs, d'étapes « Étape 1 », d'invitation à défiler, de verbes
      creux, de noms bidon, d'images de remplissage ; « attention » à examiner (3 colonnes égales,
      chiffres trop ronds, noir pur).
- [ ] Présentations et diapositives (Reel Dew_fYLN3re du 21/10) : pas de puces « **Mot-clé** : explication »
      (écrire des phrases), pas de « ce n'est pas X, c'est Y » ni de « pas ceci, pas cela », pas de titres
      creux ni de titres avec deux-points ou Majuscules À Chaque Mot, pas de calques de l'anglais
      (« Pourquoi c'est important », « Points clés à retenir »), pas d'émojis ni d'images générées à
      lumière dorée, pas le même gabarit ni le même nombre de puces sur chaque écran, chiffres et mise en
      page cohérents d'un écran à l'autre.

## Outils
- Accessibilité et ergonomie (depuis le 28/09) : `outils/audit_acces.py page.html …` doit afficher « problèmes : 0 » (boutons et liens d'au moins 44 px sur téléphone, champs de formulaire avec étiquette, titres dans l'ordre, variante « réduire les animations », attribut lang, images avec alt).
- PDF à effets visuels (dégradés, transparences, texte en dégradé) — leçon du 28/09 : la visionneuse du téléphone de l'utilisateur affichait des rectangles sombres et masquait « Ils vous trouvent ? » sur le flyer. Règle : ces PDF (flyer, visuels) sont produits à partir d'une image à 300 ppp (format exact, QR décodé depuis le PDF), et tout PDF est contrôlé avec DEUX moteurs d'affichage (pdfium et MuPDF) avant envoi.
- Photos (depuis le 28/09) : `python3 outils/verif_metadonnees.py <dossier>` sur toute photo avant mise en ligne ; aucune position GPS ni donnée d'appareil ne doit rester (`--nettoyer` les retire).
- Second avis (depuis le 28/09) : document important relu aussi par Gemini en lecture seule (`/api/avis`, voir `33-outils.md`) ; chaque remarque est vérifiée avant d'être appliquée.
- Sécurité (depuis le 28/09) : skill `vibe-security` (`.claude/skills/vibe-security`) passé sur tout code nouveau (relais, formulaires, paiement) ; aucune clé, jeton ou adresse personnelle dans le dépôt ; en-têtes de sécurité du site dans `site-dig/_headers` (tester qu'aucune page n'est bloquée). Le jour où un formulaire envoie vraiment des données : limite d'envois (anti-spam) et vérification côté serveur.
- Démos : `outils/prospects/verif_maquettes.py`, `qa_maquettes.py`, captures d'écran relues une par une.
- Flyer A5 : `outils/marque/flyer.py` contrôle lui-même marges de coupe (5 mm), taille des textes (10 pt au moins),
  contrastes, chevauchements et QR relu dans chaque PDF ; aucune ALERTE avant de le montrer.

- Démos personnalisées de prospects (depuis le 28/09, audit externe n° 1) : **jamais publiées en ligne** sans accord écrit du prospect ; montrées sur écran ou en PDF privé, supprimées en cas de refus. Les démos publiques du site utilisent uniquement des entreprises fictives.

## Couleurs : règle 60/30/10 (ajoutée le 27/10/2026, reel De7K4bwIeR3 envoyé par l'utilisateur)
Pour dig16.fr et pour **chaque site client** (démo comprise), avant envoi ou mise en ligne :
1. `python3 outils/palette_60_30_10.py --dossier <site> --accent "<couleur d'accent tirée du logo>" --pages / …` →
   aucune ALERTE. Repère des designers : ~60 % couleur dominante, ~30 % secondaire, ~10 % accent ; l'outil mesure
   le dessin du site (photos masquées) et alerte si l'accent dépasse 15 %, s'il n'apparaît nulle part ou si une
   deuxième couleur vive dépasse 1,5 %. Illustrations volontaires : `--exclure <sélecteur>`.
2. L'accent (une seule couleur, tirée du logo) est **réservé** aux boutons d'appel, aux titres courts et aux filets ;
   jamais en grands aplats ni pour du texte courant.
3. Contraste des textes lisible sur téléphone : déjà contrôlé par `audit_acces.py` (≥ 4,5).
4. Petits formats : `python3 outils/palette_60_30_10.py --planche <logo ou icône.png>` → regarder à l'œil le logo à
   16, 32, 48 et 180 px sur fonds clair, gris et sombre ; ce qui devient illisible n'est pas utilisé à cette taille.
5. Constance : la palette choisie va dans la fiche du client (couleurs, rôle de chacune) et ne change plus ; la même
   sert au site, à la fiche Google, aux réseaux et aux documents.
Pour dig16.fr, le contrôle tourne dans `outils/test_pages.py` (mesure du 27/10 : accent laiton 0,4 à 4 % selon
la page, aucune autre couleur vive ; planche des icônes lisible dès 32 px, le « 16 » ne se lit plus à 16 px).

## Doublons entre listes de prospects (leçon du 30/09/2026)

Erreur constatée : les ajouts n°12 et 13 reprenaient 23 artisans déjà présents dans les ajouts
n°4 et 5, car le registre anti-doublons avait été construit sans ces deux listes. Règles depuis :
1. Le registre des prospects est **reconstruit à partir de toutes les listes publiées** (fichiers
   HTML) avant chaque nouvel ajout, jamais tenu à la main.
2. Contrôle sur **chaque** numéro d'une fiche (une fiche peut en avoir deux) **et** sur le nom
   normalisé (sans points, accents, « SARL », « SAS »…) : « E.E.C.E » = « SARL E.E.C.E ».
3. Un doublon garde son **premier** numéro ; il est retiré de la liste récente, avec une note
   « n° X = n° Y », et les copies Drive périmées sont renommées « ANCIENNE VERSION ».

## « Sans site » : jamais sur la seule détection automatique (leçon du 01/10/2026)

La détection automatique (recherche du nom légal) rate les sites dont le nom de domaine diffère du
nom de l'entreprise (ex. un nom commercial abrégé, un numéro de département ou le métier dans l'adresse) : sur 12
artisans avec salariés marqués « sans site », 9 en avaient un. Règle : chaque prospect est vérifié
par une recherche web « nom + commune » AVANT d'entrer dans une liste ; un domaine trouvé est testé
(il répond ? page réelle et non « domaine à vendre » ?) ; un site mort ou abandonné depuis des années
reste un bon prospect (à noter sur la fiche : « site abandonné »).

Compléments du réaudit du 01/10 (56 fiches contrôlées, 1 retirée) :
- Chercher aussi **l'adresse e-mail** de l'entreprise : un e-mail sur un domaine propre
  révèle un domaine à tester, même si aucune recherche ne montre de site.
- Une **grosse structure** (hébergement, plus de 10 salariés, lieu de réception) a presque toujours
  un site : la tester avec plusieurs noms de domaine probables (nom court, avec ou sans article, .com et .fr).
- Un **domaine en maintenance ou « en construction »** (page d'attente d'hébergeur) n'est pas un
  site : la fiche le précise, c'est même un argument d'appel.
- Avant les recherches web, lancer `outils/prospects/sonder_domaines.py` (noms de domaine probables :
  avec ou sans tiret, .fr/.com, suffixe 16) ; vérifier ensuite l'identité de tout site trouvé
  (adresse, téléphone, mentions légales) : un homonyme d'une autre région n'est pas « son » site.
- Un site sur un outil de création (Wix, Hostinger, WordPress…) compte comme un site, même gratuit ;
  un site gratuit abandonné depuis des années reste un prospect « refonte ».
- Une page générée automatiquement par un concurrent sans l'accord de l'artisan (ex. Artizo,
  « réclamez votre site ») n'est pas son site.
- **Page dans le site d'un groupe** ou **même dirigeant qu'une entreprise qui a un site** : la fiche
  le précise, et l'accroche ne dit jamais « vous n'avez aucun site ».

## Supports à pages A4 fixes : débordement (outil ajouté le 01/10/2026)

Le contrôle pymupdf « texte sur le pied de page » n'a pas vu un tableau qui passait **sous** le pied de
page de la page 8 du guide (le texte coupé n'est plus dans le PDF). Désormais, tout PDF d'un support à
`<section class="page">` est produit par `python3 outils/pdf_pages.py <html> <pdf>` : il mesure, page par
page, le bas de chaque bloc par rapport au haut du pied de page et **refuse d'écrire le PDF** si une page
déborde. Puis regarder l'image de chaque page modifiée.

## Prospects « sans site » : deux contrôles de plus (leçon du 01/10/2026, soir)

Sur 13 candidats RGE annoncés « aucun site » par la détection automatique, **13 avaient en réalité un
site ou étaient à écarter**. Deux erreurs n'auraient été vues ni par le sondage des domaines ni par la
recherche « nom + commune » :
1. **Rechercher le numéro de téléphone sur le web** (entre guillemets, **avec le nom ou la commune** : le numéro seul ne donne rien) : c'est ce qui a révélé
   `sorc16.fr` (sigle de l'entreprise) et `adigenieclimatique.com` (enseigne différente du nom
   légal). Obligatoire avant de déclarer un prospect « sans site ».
2. **Lire la fiche Pappers** : si elle affiche « s'est opposée à l'utilisation de ses données à des
   fins de prospection », on n'appelle pas (respect du choix de l'entreprise, cadre `35`).
`sonder_domaines.py` teste désormais aussi le sigle et le nom sans mots répétés.

**Troisième contrôle, à faire en premier (leçon de la nuit du 01/10)** : chercher chaque candidat dans la
feuille de suivi existante (même téléphone, puis même nom ou enseigne) **avant** toute vérification.
Sur 20 candidats du vivier « score 16 », 6 étaient déjà dans la liste (venus d'autres viviers) et une
reprise de garage partageait le numéro d'un prospect existant : 7 vérifications complètes évitées.
Un vivier n'est « hors listes » qu'au moment où il a été construit ; les ajouts suivants le périment.

**Téléphone partagé (leçon du 02/10)** : le registre attribue parfois le même numéro à plusieurs
entreprises différentes (trois peintres d'Angoulême sur un seul 06, trois poseurs sur un autre). Ce
n'est pas un doublon : c'est une donnée fausse. Le numéro est écarté, et le candidat n'est retenu que si
un annuaire public (Pages Jaunes, Kompass, guide local) donne son propre numéro ; sinon il est écarté.
Le contrôle de doublons (`etape0.py`) marque ces cas d'un drapeau au lieu de les rejeter.

## Orthographe et grammaire (outil ajouté le 01/10/2026)

Avant tout envoi d'un document ou d'une page : `python3 outils/typo_fr.py <fichier>` (espaces
insécables) puis `python3 outils/orthographe.py <fichier>` (LanguageTool hors ligne). Chaque
remarque est relue à la main : l'outil se trompe parfois (accord d'un participe avec un COD placé
avant, noms propres) ; on ne corrige que les vraies fautes.

Améliorations du 01/10 (soir) : le texte des pages HTML est lu **tel que le navigateur l'affiche**
(un mot coupé par une balise n'est plus signalé) ; code, commandes et adresses web sont remplacés par
« Truc » ; les mots à majuscule, chiffre ou « _ » (marques, prénoms, termes techniques) sont écartés.
Ajouter `--noms` pour les voir quand même, et les vérifier à la source. Bilan du premier passage
complet (site Dig, démos, 9 supports) : de 90 à une vingtaine de remarques, aucune vraie faute ;
le reste, ce sont des conseils de style ou des citations en anglais.

## Listes, feuilles et registre : contrôle croisé obligatoire (leçon du 01/10/2026)

La feuille de suivi Drive avait été construite par une lecture des fiches qui, quand une fiche
n'avait pas de lien téléphone, prenait le numéro de la fiche **suivante** et la fusionnait :
4 artisans « sans numéro » affichaient le numéro d'un autre prospect, et 4 prospects (dont une PME de
20 à 49 salariés) manquaient dans la feuille et dans le registre des doublons. Règle : après toute
création ou modification d'une liste, d'une feuille ou du registre, lancer le contrôle croisé
(script `verifier_tout.py` du dossier de travail privé) et n'envoyer qu'à **0 problème** :
- fiches ↔ feuille dans les deux sens : numéro, nom, commune, liste, téléphone ;
- doublons entre listes (même téléphone, même nom) ;
- chaque PDF contient toutes les fiches de sa liste et n'est pas plus ancien qu'elle ;
- chaque fiche figure au registre des doublons ;
- toute copie envoyée sur Drive est retéléchargée et comparée ligne à ligne au fichier contrôlé.
La lecture des fiches se fait **fiche par fiche** (découpage sur le début de chaque fiche), jamais
par une expression qui peut déborder d'une fiche sur la suivante.

## Sécurité irréprochable (exigence de l'utilisateur du 30/09/2026)

Tout site livré (Dig ou client) et toute démo publiée passent, **avant livraison et après chaque
mise en ligne** :
1. `outils/audit_securite.py https://site --proprietaire` → **100/100 exigé** (HTTPS et redirection,
   certificat, HSTS, CSP, anti-clickjacking, nosniff, Referrer-Policy, Permissions-Policy, aucune
   version de logiciel affichée, cookies sécurisés, pas de contenu mixte, scripts tiers avec
   empreinte SRI, formulaires chiffrés, consentement si traceurs, mentions légales, aucun fichier
   sensible exposé, security.txt).
2. Le skill **vibe-security** sur tout code écrit (clés, accès, formulaires, paiements).
3. `outils/audit_acces.py` (accessibilité et règles d'interface) → 0 défaut.
4. Aucune clé ni adresse email dans le code publié ; secrets uniquement dans les réglages de l'hébergeur.
5. **Paiement en ligne ou webhook** (ajout du 01/10, vidéo pZgw2WNOcHE) : tests d'abord en mode
   *sandbox* du prestataire ; **signature de chaque webhook vérifiée côté serveur** (secret dans les
   réglages de l'hébergeur, jamais dans le code) ; fichier `.env.local` exclu de Git ; limite de
   fréquence sur toute fonction qui appelle une IA payante (sinon facture qui explose).
6. Intégration d'un service tiers (paiement, authentification, suivi d'erreurs) : partir de la
   **documentation officielle lue directement**, jamais de mémoire.

**Audits de concurrents : mode PASSIF uniquement** (`audit_securite.py https://site`, sans
`--proprietaire`) : une lecture de la page d'accueil publique, comme n'importe quel visiteur.
Jamais de test d'intrusion, d'URL cachée essayée ni de formulaire envoyé sur un site sans l'accord
écrit de son propriétaire : accéder ou se maintenir frauduleusement dans un système informatique est
puni de 3 ans d'emprisonnement et 100 000 € d'amende (Code pénal, art. 323-1, version en vigueur
depuis le 26/01/2023, lu sur Légifrance le 30/09/2026). Résultats d'audits de concurrents : jamais
publiés ni utilisés pour dénigrer ; seulement pour montrer au prospect, factuellement, ce que Dig
fait mieux.

## Démos nominatives (décision du 05/10/2026)

- Aucune démo avec les photos, le logo ou les textes d'un professionnel n'est **envoyée** sans son
  accord préalable (droit d'auteur, CPI L122-4). Avec accord : montrée en direct (écran, visio,
  visite) ; le lien privé n'est remis que s'il le demande. Sans accord : photos d'illustration.
- Les 64 démos existantes restent hors diffusion tant que l'accord n'est pas obtenu.

## Polices hébergées sur le site (28/10/2026)

`outils/test_pages.py` signale en ALERTE toute page, feuille de style ou script du site contenant `fonts.googleapis.com` ou `fonts.gstatic.com` (RGPD, consigne du 15/10). À appliquer aussi à chaque site client avant livraison : `grep -rl "fonts.googleapis\|fonts.gstatic" <dossier du site>` doit être vide. Attention : le skill `ui-ux-pro-max` propose des liens Google Fonts dans ses paires de polices : télécharger la police (Fontsource, Fontshare) et l'héberger.

## Affirmations périmées : à chercher partout avant toute publication (27/10/2026, vidéo MSFFJ2ov0Fg)

Une promesse retirée doit disparaître **partout** (site, fiches Google, PagesJaunes, Bing, profils sociaux, YouTube,
publications programmées et brouillons, PDF, modèles de mails). Phrases interdites dans tout nouveau texte public :
« en ligne en 7 jours », « mise en ligne en 7 jours » ou tout délai de création (retiré le 24/10) ; « test du pouce »
(campagne abandonnée le 19/10) ; horaires « 9 h-18 h » ou « lundi au samedi » pour DIG16 (remplacés par « toujours
joignable, 7 jours sur 7 » le 24/10). Autorisé : « joignable 7 jours sur 7 ». À chaque décision qui retire une promesse :
l'ajouter ici le jour même, puis chercher et corriger toutes les copies.

Ajouts du 12/11/2026 (retouches du site validées le 11/11, détail `73-audits-externes-grok-gemini-1111.md`) : ne plus écrire
« Réservation en ligne incluse » pour Essentiel, Visibilité ou Achat (réservée à Prestige) ; « Rien n'est enregistré » (écrire
« L'adresse testée et son résultat ne sont pas enregistrés ») ; « y compris la facturation électronique » ; « C'est une obligation
légale pour les contrats signés chez vous » (écrire « Je l'applique à tous mes clients, par écrit sur le devis ») ; « je vous
l'envoie » pour la démo (écrire « je vous la montre ») ; des horaires « 00:00-23:59 » ou « 24 h/24 » dans les données du site ;
« 6 mois d'engagement » sans « 12 mois pour Prestige et pour 12 mois payés d'avance » quand Prestige est cité. Phrase unique sur
la propriété (changée le 18/11, « site aligné » de l'utilisateur, pour coller à l'article 9 des conditions v3) : « Nom de domaine à votre nom dès le départ, site à vous une fois l’engagement réglé. Après les 6 premiers mois, vous pouvez partir quand vous voulez,
et vous gardez tout. » « Joignable 7 jours sur 7 » s'écrit avec « réponse sous 24 h ». Sous un prix mensuel : « 6 mois minimum, soit
294 € » (Essentiel), « soit 474 € » (Visibilité), « 12 mois minimum, soit 2 388 € » (Prestige). Qui écrit les textes : « Je rédige,
avec l'aide d'un outil, à partir de notre échange, et vous validez chaque phrase avant la mise en ligne. »

## Aucune trace d'un autre client (27/10/2026, dépôt replica-skill, MIT)

Avant toute démo ou livraison d'un site client : `python3 outils/traces_autre_client.py <dossier du site> --avoid "<noms des
autres clients et du modèle>" --domains <leurs domaines> --colors <leurs couleurs>` doit répondre « Clean » (code 0). Il
cherche aussi dans les noms de fichiers et les identifiants. Un seul résultat bloque l'envoi ; corriger puis relancer.

## État d'un site : revérifié en ligne le jour même (leçon du 05/10/2026, soir)

Erreur signalée par l'utilisateur : le n° 1 de la liste « les plus probables » était présenté comme un site « pas
touché depuis 2021 » alors qu'il est en ligne, propre et adapté au téléphone. La date venait des fichiers stockés sur
le serveur (en-tête Last-Modified), qui ne dit rien du contenu. La revérification des 1 490 prospects a corrigé
268 fiches et retiré 4 entreprises fermées ; la priorité 1 est passée de 243 à 191 prospects.

- **Jamais** de date « pas mis à jour depuis » tirée des fichiers du serveur. Pour SoLocal seulement : date du plan
  du site (sitemap), citée comme telle (« d'après le plan du site »).
- Chaque affirmation sur un site (mort, inachevé, pas adapté au téléphone, à vendre) est **revérifiée le jour même**,
  depuis l'extérieur si l'hébergeur bloque (lecteur de pages), avec l'adresse complète (une adresse coupée en
  « nom.site » au lieu de « nom.site-solocal.com » a d'abord fait croire à des sites morts).
- Un site n'est attribué à une entreprise que si la page contient **son téléphone, ou son nom et sa commune**. Un nom de
  domaine qui ressemble au nom ne suffit pas (moreau.fr = un menuisier du Vaucluse) ; sinon : « à vérifier au téléphone ».
- Pages piratées (jeux d'argent), pages « en construction » de l'hébergeur, domaines à vendre : détectés et nommés.
- Une entreprise qui a déjà un site correct, adapté au téléphone, n'est **jamais** en priorité 1.
- Entreprise « fermée » au registre : retirée seulement si **aucun** établissement actif du même nom n'existe dans sa
  commune (les restaurants changent souvent de société sans changer d'enseigne).
- Outils (privés, hors dépôt) : `verif_tous.py`, `passe1b.py`, `devine_sites.py`, `analyse_verif.py`.

## Référencement d'un site client (ajouté le 12/10/2026)

Avant toute livraison ou mise en ligne d'un site client : `python3 outils/seo_client.py https://site-du-client.fr/`
doit afficher **0 ALERTE** (titres, descriptions, H1, canonique, noindex, données structurées « entreprise locale »,
sitemap, robots, liens internes, email masqué par Cloudflare). Méthode complète : `65-seo-sites-clients.md`.
Même contrôle sur dig16.fr après chaque modification du site (12/10 : 0 ALERTE).

## Mention France Rénov' (ajouté le 01/01/2027, fiche `80`)

Site ou imprimé d'un client qui propose des travaux de rénovation énergétique d'un logement : bannière officielle sur **chaque page**
concernée, cliquable vers france-renov.gouv.fr/servicepublic ; sur un imprimé, 7 % de la hauteur et 2 % de marge basse. Obligatoire
depuis le 01/10/2026. `controle_site.js` lit chaque page et bloque si elle manque ; un flyer se mesure à la main.

## Relecture « red team » (ajout du 20/10/2026, vidéo NarezKh3w4o)

Pour chaque document important (offre, contrat, CGV, page du site, texte d'appel) : après le contrôle ci-dessus, relire une fois **à la place d'un artisan méfiant** et noter ce qu'il reprocherait (prix flou, promesse invérifiable, jargon, engagement caché). Ne pas se juger soi-même : utiliser aussi un juge externe (tests automatiques, second avis Gemini `/api/avis`).

## Relecteur sans droit de modifier (21/10/2026, vidéo dl78bCncIe0)

Avant d'envoyer un document, une démo ou un texte important : le faire relire par un agent **en lecture seule** (agent « Explore », qui ne peut rien modifier). Il rend un verdict « validé » ou « à refaire » avec, pour chaque défaut, le fichier, le problème et le résultat attendu ; c'est Claude qui corrige. Trois allers-retours au plus ; ensuite, présenter à l'utilisateur ce qui reste douteux plutôt que de boucler.

## Documents pour un échange avec un tiers : remplissables au clavier (consigne du 28/10/2026)

Tout PDF fourni à l'utilisateur pour un appel, un entretien ou un rendez-vous avec un tiers (fiche d'appel, fiche d'entretien, questionnaire de lancement…) est livré **remplissable** : `python3 outils/pdf_remplissable.py entree.pdf sortie.pdf --notes "<étiquettes des cadres>" [--lignes]` (blancs ____ → champs, ☐ → cases, cadres de notes et lignes d'écriture → zones de saisie). `documents_client.py` le fait déjà pour le questionnaire du kit client. Contrôle avant envoi : remplir toutes les zones par programme (pymupdf) et vérifier sur image qu'aucune ne chevauche du texte.

## Fiche des effets : obligatoire avant de montrer un site ou une démo (15/11/2026)

`python3 outils/fiche_effets.py verifier <dossier du site>` sans ALERTE : chaque effet du catalogue `connaissances/effets-prestige.md` a une décision écrite (« retenu : où » ou « écarté : pourquoi »). Le message qui montre le site à l'utilisateur recopie `resume`. Une seule signature forte par page ; rapidité sur téléphone d'abord.

## Signes d'un site « fait par l'IA » : à éviter partout (02/11/2026, vidéo I3jQnfZXeS4 de la veille)

Avant de montrer un site ou une démo, vérifier qu'il ne porte aucun de ces signes : dégradé violet sur fond noir,
couleurs néon, bordures lumineuses, boutons indigo par défaut, gros titre centré + 2 gros boutons, 3 cartes égales côte
à côte, grille « bento », coins arrondis et ombre sur tout, effet verre partout, fond à points, bulles floues, icône
étincelle (✨), compteurs qui défilent (« 10 000 utilisateurs »), émojis dans les titres, coches vertes à chaque ligne,
phrase « ce n'est pas X, c'est Y », faux témoignages, 3 prix avec « le plus populaire » au milieu, aucune vraie
réalisation montrée. Et ce qui manque le plus souvent : mentions légales, politique de confidentialité, vrai titre
d'onglet. Les skills `taste-design` et `taste-redesign` portent déjà la plupart de ces règles. Contrôle du 02/11 sur
dig16.fr : mentions et confidentialité présentes, aucun des marqueurs textuels ; effet de flou (`backdrop-filter`)
utilisé 8 fois, à garder discret.

## Audit Unlighthouse de toutes les pages (03/11/2026)

Avant de montrer un site client (et à chaque refonte de dig16.fr) : `sh outils/unlighthouse/audit.sh https://adresse`
(téléphone, toutes les pages du plan du site). Exigence : 0,95 ou plus en vitesse, et 1,00 en accessibilité, bonnes
pratiques et référencement sur chaque page ; sinon corriger avant de montrer. Le rapport sert aussi de preuve chiffrée
au client, et de comparaison avec le site d'un concurrent (même commande sur son adresse). Premier passage sur
dig16.fr le 03/11 : 1,00 partout sauf vitesse 0,96 à 0,99 (Prestige 0,96).

## Liens cassés (03/11/2026)

Avant de montrer un site et à chaque modification : `sh outils/liens/verifier.sh https://adresse` ; exigence : 0 lien
cassé (pages, images, liens externes). dig16.fr le 03/11 : 159 liens, 0 cassé.
