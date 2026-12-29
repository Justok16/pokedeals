# L'essentiel à savoir et à faire : service devis, factures, relances (19/10/2026, mis à jour le 05/12/2026)

Résumé des textes lus le 19/10 (détail et sources : `70` § 7 bis). **Règle permanente (demande du 19/10)** : relu par Claude et rappelé à l'utilisateur à chaque nouveau client du service et avant toute tâche de devis, facture ou relance ; la version pour le client (`charte-client.md`, PDF `DIG16-charte-client.pdf`) est remise avec le contrat et renvoyée à chaque changement de règle.

## À faire avant le premier contrat

1. **Déclarer l'activité** « assistance administrative aux professionnels » au guichet unique INPI (modification sous un
   mois, payante) ; nature **BNC** (adjonction d'activité, réponse de l'URSSAF du 20/10/2026). Pas-à-pas vérifié : `pas-a-pas-adjonction-activite.md`. Ne jamais écrire « comptabilité ».
2. **Assurance responsabilité civile professionnelle** couvrant cette activité (une erreur sur une facture est un
   dommage possible pour le client). Le contrat (article 9.1) ne dit plus « DIG16 est assuré » d'office : cocher la
   case exacte. **Ne pas proposer le contrat à la signature avant d'avoir l'attestation** (contrôle juridique du 05/12).
3. **Contrat corrigé le 05/12/2026** d'après le contrôle juridique (rétractation et formulaire, aucun paiement avant la
   fin du délai sauf demande expresse, acceptation expresse de chaque facture, sous-traitants listés, prix, plus de
   clause de tribunal). Pas de passage chez l'avocat le 17/12 (décision de l'utilisateur) ; deux zones grises restent à
   faire trancher si possible (tableau des impayés et comptabilité ; envoi des relances), voir `64`.
4. **Signer le contrat et le mandat de facturation AVANT la première facture**, jamais après ; refaire le modèle
   DocuSeal avant la première signature (Claude le fait seul, méthode de la fiche `72` § 6).
5. **Signature électronique** : le compte DocuSeal actuel est sur docuseal.com (données aux États-Unis) ; pour les
   documents des clients finaux, n'utiliser que la version européenne docuseal.eu (article 8.5 du contrat).

## Les six lignes rouges

1. **Jamais de comptabilité** : pas d'écritures, pas de TVA, pas de bilan, pas de rapprochement bancaire ; c'est un délit
   sans inscription à l'Ordre des experts-comptables (ordonnance de 1945, articles 2 et 20).
2. **Jamais une facture sans l'accord de l'artisan** : il accepte chaque facture par écrit et expressément (« OK » par
   message ou email ; sans réponse, on relance et rien ne part) ; elle porte sa numérotation, ses mentions, et « établie par DIG16 au nom et pour le compte de … » ;
   il en reçoit le double.
3. **Jamais une relance au nom de DIG16, jamais d'argent encaissé** : relances préparées par DIG16, envoyées par
   l'artisan lui-même, en son nom et depuis sa messagerie (DIG16 n'appuie jamais sur « envoyer » à sa place et ne parle
   jamais au débiteur), paiements sur son compte ; mise en demeure signée par lui. Sinon, règles du recouvrement pour
   autrui (assurance, compte dédié, déclaration au procureur, amende).
4. **Jamais de frais de recouvrement facturés au débiteur** : seulement les pénalités de retard et les 40 € déjà écrits
   sur la facture (entre professionnels).
5. **Jamais une donnée de client final hors du dossier convenu**, jamais réutilisée ; DIG16 est sous-traitant RGPD, tout
   est restitué puis supprimé à la fin du contrat.
6. **Jamais de donnée de client final transmise à Claude ou à Gmail** (décision du 05/12/2026, 0 €) : l'artisan décrit
   les travaux sans nom, adresse ni téléphone ; Claude rédige avec des champs [Client], [Adresse du chantier] ;
   l'artisan les remplit lui-même dans le PDF remplissable (`outils/pdf_remplissable.py`) ou le formulaire de signature.
   Vocal ou document avec des données : formulaire Cloudflare (Worker + R2, Whisper de Workers AI, masquage des noms,
   adresses et numéros dans le Worker avant toute lecture par Claude). Message reçu par erreur : suppression sous 24 h
   et information de l'artisan (contrat, art. 8.6). Contrôle avant chaque envoi à Claude : **aucun nom, adresse ou
   téléphone de client final dans ce qui est envoyé à Claude**.

## Les responsabilités

- L'artisan reste **seul responsable** de ses devis, de ses factures et de sa TVA vis-à-vis du fisc et de ses clients.
- DIG16 est responsable de **la conformité matérielle** de ce qu'il prépare : mentions obligatoires (liste de contrôle à
  passer à chaque envoi), chiffres exacts, numérotation sans trou, délais promis (24 h ouvrées).
- Un devis bâtiment est **obligatoire** pour 20 familles de travaux ; sans devis, amende jusqu'à 3 000 € pour l'artisan.
- Facture électronique : **réception obligatoire depuis le 1er septembre 2026** pour toutes les entreprises, émission
  **à partir du 1er septembre 2027** pour les petites entreprises (Service Public Entreprendre, A18953, lu le
  05/12/2026) : DIG16 aide à choisir la plateforme, mais c'est l'artisan qui la souscrit en son nom.
- Suivi des impayés : une simple liste des factures échues et des relances envoyées ; jamais de lettrage, de journal ni
  d'affectation dans des comptes (ligne rouge n° 1).

## Au quotidien

- Premier rendez-vous : remplir l'annexe « instructions du client » (modèle, prix, TVA, numérotation, assurance,
  comptable, acceptation écrite, calendrier des relances).
- Chaque document : contrôle complet (`controle-devis-facture.md`), validation du client, envoi, double, archivage,
  registre des numéros.
- Chaque impayé : liste des factures échues, rappel J+3, relance J+15, mise en demeure J+30 (`relances-modeles.md`).
- Prix : 50 € par mois pour 4 documents, puis 12 € par document supplémentaire ; premier devis offert (`71` § 5 bis).
- Paiement du client : jamais avant la fin des 14 jours de rétractation, sauf demande expresse cochée au contrat, et
  jamais avant le 8e jour suivant la signature.
