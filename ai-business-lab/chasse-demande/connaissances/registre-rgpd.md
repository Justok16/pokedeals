# Registre des activités de traitement de DIG16 (RGPD, article 30) — 05/12/2026

Registre créé le 05/12/2026 après le contrôle juridique du même jour. Sources lues le 05/12/2026 : CNIL, « Le registre
des activités de traitement » (l'obligation « concerne tous les organismes […] quelle que soit leur taille » ; la
dérogation des moins de 250 salariés ne couvre pas les traitements non occasionnels) — https://www.cnil.fr/fr/le-registre-des-activites-de-traitement ;
CNIL, « La prospection commerciale par courrier électronique » (page datée du 10/06/2026). Garanties de transfert lues
le 05/12/2026 : liste officielle du « Data Privacy Framework » (Google LLC, fiche 5780 ; Cloudflare, Inc., fiche 5666),
politique de confidentialité d'Anthropic (Anthropic Ireland, Limited pour l'Europe ; clauses contractuelles types),
politique de confidentialité de DocuSeal (docuseal.com : États-Unis, AWS Virginie du Nord ; docuseal.eu : Irlande,
clauses contractuelles types pour ses prestataires).

**Règle** : ce fichier ne contient que des **catégories**, jamais une donnée réelle (aucun nom, aucune adresse, aucun
prospect). Les fichiers réels sont dans le Drive « Dig » (privé). À relire à chaque nouvel outil, nouveau service ou
nouveau partenaire, et au garde-fou du 20 de chaque mois.

**Responsable des traitements** : DIG16, entrepreneur individuel, SIREN 131 256 091, RCS Angoulême ; contact pour les
données : contact@dig16.fr. Pas de délégué à la protection des données (non obligatoire : pas de suivi à grande échelle
ni de données sensibles ; à revoir si l'activité change).

Mesures de sécurité communes (sauf mention contraire) : comptes protégés par mot de passe unique et validation en deux
étapes ; appareils verrouillés ; liaisons chiffrées (HTTPS) ; aucune donnée réelle dans le dépôt public (contrôle
`outils/controle_global.py`) ; accès réservé à l'entrepreneur ; Claude n'agit que dans ses sessions et n'a pas accès aux
comptes personnels de l'utilisateur.

---

## Partie A — DIG16 responsable de traitement

### A1. Prospection commerciale B2B (emails, appels arrêtés le 01/12/2026, flyers)

| Rubrique | Contenu |
|---|---|
| Finalité | Présenter les services de DIG16 à des professionnels (artisans, commerçants) en rapport avec leur activité ; éviter tout second envoi et respecter les oppositions. |
| Base légale | Intérêt légitime (RGPD 6.1.f) ; prospection B2B par email admise par la CNIL si l'objet est en rapport avec la profession, avec information et opposition simple (`35`). |
| Personnes | Dirigeants et contacts professionnels d'entreprises ; pas de particuliers. |
| Données | Dénomination, SIREN, adresse professionnelle, téléphone et email publiés par l'entreprise elle-même, secteur, score de priorité, date et contenu des envois, réponse ou opposition. |
| Source | Site de l'entreprise, annuaires publics, Annuaire des entreprises (contrôle de la mention « s'est opposé à la prospection »). |
| Durée | 3 ans après le dernier contact sans réponse, puis suppression ; liste d'opposition (STOP) gardée tant qu'elle sert à ne plus écrire à la personne. |
| Destinataires | DIG16 seul. |
| Outils et transferts | Google (Gmail, Drive, Sheets, offres gratuites : Google y agit selon ses propres conditions, sans accord de sous-traitance au sens de l'article 28 ; transferts vers Google LLC, « Data Privacy Framework ») ; OVH (redirection de contact@dig16.fr, France) ; Claude, offre grand public (Anthropic Ireland, Limited agit alors selon ses propres conditions et n'est pas sous-traitant ; Anthropic n'est sous-traitant que pour les offres Team, Enterprise et API, aide Anthropic article 9267385 citée par la relecture du 05/12, **à relire**) pour préparer les textes, sans y mettre plus de données que nécessaire ; Firecrawl et Tavily pour lire des pages publiques (aucune donnée de prospect envoyée, seulement des adresses de pages publiques). |
| Mesures propres | Contrôle d'opposition avant chaque mail ; liste privée `DEJA-CONTACTES.txt` et recherche dans les messages envoyés ; pied de mail avec origine des coordonnées, durée et droits (`41` § 7, corrigé le 05/12/2026). |

### A2. Demandes reçues sur dig16.fr (formulaire et appels)

| Rubrique | Contenu |
|---|---|
| Finalité | Répondre à la demande, préparer une démo et un devis. |
| Base légale | Mesures précontractuelles prises à la demande de la personne (6.1.b), comme écrit dans les mentions du site. |
| Personnes | Professionnels qui écrivent ou appellent. |
| Données | Nom, entreprise, commune, téléphone ou email, site existant, message. |
| Durée | 3 ans après le dernier échange sans suite ; si la personne devient cliente : voir A3. |
| Destinataires | DIG16 seul. |
| Sous-traitants et transferts | Cloudflare (hébergement et base de données en Europe de l'Ouest ; Cloudflare, Inc., « Data Privacy Framework ») ; Google (messagerie) ; OVH (redirection) ; Metricool (Espagne) pour le comptage des visites, sans cookie (exemption de consentement à vérifier sur cnil.fr, rapport du 05/12). |
| Mesures propres | Aucun cookie ; polices hébergées sur le site ; formulaire en HTTPS. |

### A3. Clients, contrats, facturation, recouvrement

| Rubrique | Contenu |
|---|---|
| Finalité | Exécuter les contrats (sites internet, service devis-factures), facturer, encaisser, gérer les impayés, respecter les obligations comptables et fiscales. |
| Base légale | Contrat (6.1.b) ; obligation légale (6.1.c) pour les factures et pièces comptables. |
| Personnes | Clients professionnels et leurs représentants. |
| Données | Identité et coordonnées professionnelles, SIREN, contrat signé, factures, mandat de prélèvement (IBAN), historique des paiements et des échanges. |
| Durée | Durée du contrat ; factures et pièces comptables : 10 ans (code de commerce L123-22, **à vérifier** à la source) ; reste du dossier : 5 ans après la fin du contrat (prescription, **à vérifier**). |
| Destinataires | DIG16 ; administrations sur demande légale (impôts, URSSAF) ; banque pour les prélèvements. |
| Sous-traitants et transferts | Indy (plateforme agréée de facturation électronique et compte pro, France) ; DocuSeal (signature des contrats : compte actuel sur docuseal.com, données aux **États-Unis** ; aucune garantie de transfert n'est écrite pour docuseal.com dans sa politique lue le 05/12/2026 → **à régler** : passer sur docuseal.eu, Irlande, ou obtenir l'accord de traitement de DocuSeal) ; Google (messagerie, Drive) ; Claude (préparation des documents). |
| Mesures propres | Kit client privé (Drive « Dig »), PDF hors du dépôt ; contrôle `44` avant envoi. |

### A4. Mise en relation de particuliers avec des artisans (sites de demandes)

| Rubrique | Contenu |
|---|---|
| Finalité | Recevoir la demande d'un particulier, le rappeler, puis, avec son accord, la transmettre à un artisan (partenaire rémunéré ou non). |
| Base légale | Mesures précontractuelles à la demande de la personne (6.1.b) pour le rappel ; transmission à l'artisan seulement avec l'accord donné au rappel. Liste d'entreprises affichée sur les sites : intérêt légitime, retrait sous 48 h sur demande. |
| Personnes | Particuliers demandeurs ; artisans partenaires et leurs représentants ; entreprises citées dans les listes publiques des sites. |
| Données | Nom, téléphone, commune, nature des travaux, message, date ; accord de transmission ; pour les artisans : identité professionnelle, SIREN, attestation d'assurance, factures. |
| Durée | Demandes : durée affichée dans les mentions des sites (**à aligner** avec ce registre) ; artisans : comme A3. |
| Destinataires | DIG16 ; l'artisan à qui la demande est transmise, avec l'accord du particulier (responsable de traitement distinct pour la suite). **Les mentions des sites doivent le dire dès le premier partenaire actif** (rapport du 05/12, § 2.4). |
| Sous-traitants et transferts | Cloudflare (sites, Worker et base de données en Europe de l'Ouest ; « Data Privacy Framework ») ; Cloudflare Web Analytics (sans cookie) ; si l'alerte par email est mise en service : Google (messagerie, transferts vers Google LLC, « Data Privacy Framework »), à ajouter alors aux mentions. |
| Mesures propres | Rappel et accord avant toute transmission ; aucun avis ni note ; conditions écrites signées par chaque partenaire (`supports/conditions-partenaires-mise-en-relation.md`, complétées le 08/12 : rappel du particulier par l'artisan sous 5 jours ouvrables, limité à sa demande, démarchage interdit et sanctionné par la fin du partenariat ; transmissions suspendues dès qu'une attestation expire). |
| Preuve de l'accord (ajout 08/12) | Formulaire : case d'accord **non pré-cochée**, enregistrée avec la date, l'heure et le texte exact affiché ; accord redit oralement au rappel et noté (date, heure) avant toute transmission. Mention à côté du champ téléphone (code de la consommation, L223-2, version en vigueur depuis le 11/08/2026, loi n° 2025-594 du 30/06/2025, lue sur Légifrance le 09/12/2026) : le professionnel qui recueille un numéro informe la personne que **toute sollicitation téléphonique à des fins commerciales suppose son consentement préalable** (régime du consentement, l'ancienne liste d'opposition ne suffit plus). Texte en ligne sur les 8 sites (vérifié le 09/12/2026, sous le bouton d'envoi) : « Nous vous rappelons seulement au sujet de cette demande : aucun démarchage téléphonique commercial ne peut vous être fait sans votre accord préalable (article L223-2 du Code de la consommation). » ; case d'accord présente et non pré-cochée sur les 8 ; l'accord est enregistré avec la demande par le Worker (refus si absent). Justificatifs gardés 3 ans (R223-4). |

---

## Partie B — DIG16 sous-traitant (article 30, paragraphe 2)

Registre tenu pour le compte de chaque client (le client est responsable de traitement ; son nom figure seulement dans
le dossier privé du client, jamais ici).

### B1. Formulaire des sites des clients (CGV, annexe de sous-traitance)

| Rubrique | Contenu |
|---|---|
| Responsables | Chaque client « site internet » (liste privée, Drive « Dig »). |
| Traitement | Acheminement par email des messages des visiteurs du site du client. |
| Données | Nom, coordonnées et message des visiteurs ; aucune donnée de santé ni bancaire demandée. |
| Durée | DIG16 ne conserve pas les messages (acheminés vers l'adresse du client). |
| Sous-traitant ultérieur et transferts | Cloudflare, dans un compte ouvert au nom du client (« Data Privacy Framework »). |
| Mesures | Celles de l'annexe des CGV v4 du 05/12/2026 (accès réservé, HTTPS, validation en deux étapes). |

### B2. Service devis-factures-relances (contrat, article 8)

| Rubrique | Contenu |
|---|---|
| Responsables | Chaque client du service (liste privée). Service pas encore ouvert au 05/12/2026 (activité à déclarer, assurance à souscrire). |
| Traitement | Préparation des devis, des factures (mandat de facturation) et des relances ; classement ; transmission à l'expert-comptable du client. |
| Personnes | Clients et prospects du client (souvent des particuliers). |
| Données | Identité et coordonnées des clients finaux, adresse du chantier, nature et montant des prestations, échéances et relances. |
| Durée | Durée du contrat ; restitution puis suppression dans les 30 jours après la fin (contrat, article 6). |
| Sous-traitants ultérieurs et transferts | Liste de l'article 8.5 du contrat (décision du 05/12/2026, 0 €) : Cloudflare, Inc. (compte DIG16 : formulaire Worker, transcription Whisper de Workers AI, masquage des noms, adresses et numéros, stockage R2 ; accord de traitement inclus dans le Self-Serve Subscription Agreement, plan gratuit compris, page trust-hub/us-privacy-compliance lue le 05/12/2026 ; entrées de Workers AI traitées comme « Customer Content », page workers-ai/platform/data-usage lue le 05/12/2026 ; UE et États-Unis, « Data Privacy Framework » et clauses contractuelles types ; offre gratuite : 10 000 neurons par jour) ; DocuSeal **seulement sur docuseal.eu** (Irlande). **Pseudonymisation** : Claude (Anthropic) et Google (Gmail, Drive) ne reçoivent **aucune** donnée de client final (champs [Client], [Adresse du chantier] remplis par l'artisan lui-même) et ne servent qu'à la relation DIG16-artisan. Message reçu par erreur : suppression sous 24 h, information de l'artisan, note au registre (contrat, art. 8.6). **Le formulaire Worker et le masquage ne sont pas encore construits** (à faire au 1er client, `64` § 0). Ajout ou remplacement annoncé au client 15 jours avant. |
| Mesures | Contrat, article 8.3 (confidentialité, double authentification, sauvegardes, chiffrement des appareils, violation notifiée sous 48 heures) ; relectures humaines avant tout envoi ; les 6 lignes rouges (`supports/service-devis-factures/l-essentiel.md`), dont la pseudonymisation (n° 6). |

---

## Suivi

| Date | Changement |
|---|---|
| 05/12/2026 | Création (contrôle juridique du 05/12). Points ouverts : DocuSeal sur docuseal.com (A3) ; durées des sites de demandes à aligner (A4) ; Metricool et exemption CNIL (A2) ; durées comptables à vérifier à la source (A3). |
| 08/12/2026 | A4 : preuve de l'accord (case non pré-cochée, date et texte enregistrés), mention L223-2 (régime du consentement depuis le 11/08/2026, relu le 09/12), rappel sous 5 jours ouvrables et suspension automatique, alignés sur les conditions partenaires complétées (audit 76 § 8). |
