# 79 — « Master prompt officiel DIG16 » (14/12/2026) : analyse et plan

Origine : long texte envoyé par l'utilisateur le 14/12/2026 au soir (14 parties : offres, prospection, partenaires,
CRM, production, marque, indicateurs, plan). Analyse faite à partir des fiches du dépôt et du site en ligne
(dig16.fr lu le 14/12). **Décision de l'utilisateur du 14/12/2026 : « Oui » aux 6 propositions du § 3** : prix et engagement de 6 mois
inchangés, immobilier exclu, mails seulement, commissions partenaires et logiciel de suivi au 1er client, nouveau
slogan réservé à la plaquette et aux réseaux (pas sur le site).

## 1. Verdict

**En partie.** Environ 80 % du texte existe déjà, souvent en plus précis : offres, CGV v5, kit client en
12 documents, prospection par mails avec contrôles, parrainage, contrôle qualité, objectifs à 90 jours.
Six points contredisent des décisions déjà prises : **prix, engagement, secteurs, canaux, commissions et CRM**.
Ils sont détaillés au § 3, avec une proposition pour chacun.

## 2. Ce qui existe déjà (ne pas refaire)

| Partie du texte | Où c'est fait | État |
|---|---|---|
| 1. Identité, positionnement | dig16.fr en ligne depuis le 09/10 ; « 0 € de création » | Fait |
| 2-3. Offres et conditions | Essentiel 49 €/mois, Visibilité 79 €/mois, Achat 690 €, Prestige 199 €/mois ou 1 990 € ; 6 mois minimum (12 pour Prestige) ; domaine au nom du client ; fichiers remis après l'engagement ; CGV v5 (`41` § 6 bis) | Fait, en ligne |
| 3. Documents (CGV, contrat, RGPD, maintenance, résiliation) | `72-kit-client-complet.md` (12 documents, `outils/kit_client.py`) ; skill `nouveau-client` | Fait. Relecture par un avocat prévue le 17/12 |
| 4. Prospection, fiche prospect, aucune donnée inventée | Skill `lot-prospection` : SIREN, mention d'opposition, adresse publiée par l'entreprise, jamais deux fois la même entreprise, score ≥ 55 | Fait, 10 mails par jour au plus |
| 5. Campagnes par métier et par zone | Lots 14 à 18 programmés du 14 au 17/12 ; toute la France depuis le 09/12 | En cours |
| 6. Objections | `41` (questionnaire et textes) ; garanties écrites sur le site | Fait pour les mails |
| 7. Partenaires | Parrainage plafonné (`47` § 6) ; offre Atout Ruffec (`47` § 7) ; couvreur partenaire | Fait (particuliers et réseau local) |
| 9. Production des sites | Démo Prestige, `connaissances/effets-prestige.md`, `outils/controle_site.js` (5 largeurs), `44` contrôle qualité, crochet avant publication | Fait |
| 10. Marque | Site, logo, démos, publications Facebook, TikTok, Threads et Bluesky, presse (Charente Libre 10/11) | Fait. Instagram en pause, LinkedIn abandonné |
| 11. Indicateurs | `objectifs-90-jours.md` (client, mails, réponses) ; point du matin ; mesure Search Console mensuelle (`67`) | Fait |
| 11. Rentabilité | `39-business-plan-sites.md` ; franchise de TVA (art. 293 B) | Fait |
| 13. Ne rien inventer, distinguer faits et hypothèses | Règles de `CLAUDE.md` (« vérifier à la source ») | Fait |

## 3. Désaccords (consigne 6 : oser le désaccord) et propositions

1. **Prix 59 / 89 / 129 € et engagement de 12 mois.** Les prix en ligne sont 49 / 79 € (+ Prestige) avec
   6 mois d'engagement. Il n'y a encore aucun client, donc aucune preuve qu'un prix plus haut se vendrait.
   L'engagement court est notre argument face aux offres à 12-48 mois (Solocal MyConnect : 48 mois, `39`).
   Le « Starter 59 € / 4 pages » serait moins bon que l'Essentiel actuel (49 € / 5 pages). Changer les prix
   oblige aussi à refaire les CGV, le site, les PDF et les textes des mails déjà validés.
   **Proposition** : garder les prix actuels jusqu'au point du 10/03/2027 (ou jusqu'à 3 clients signés), puis
   décider avec de vrais chiffres (taux de réponse, objections entendues).
2. **Secteurs.** « Immobilier » est exclu par nos règles (profession réglementée), comme santé, bars, tabac,
   alcool, assurance et crédit. **Proposition** : garder l'exclusion ; les autres métiers de la liste sont déjà acceptés.
3. **Canaux de prospection.** LinkedIn est abandonné. La campagne d'appels est arrêtée depuis le 01/12
   (« je préfère les mails »). Les messages privés en série sont exclus. Et une adresse trouvée sur Google Maps
   ou par un outil n'est utilisable que si l'entreprise l'a publiée elle-même (CNIL, `35`).
   **Proposition** : rester aux mails B2B contrôlés ; pas de script téléphonique sauf si un prospect demande un appel.
4. **Commissions 60 / 100 / 150 € (Bronze, Silver, Gold).** Avec nos prix, 60 € dépasse le premier mois
   d'un Essentiel (49 €) : chaque vente apportée coûterait plus qu'elle ne rapporte au départ. Un contrat
   d'apporteur d'affaires demande aussi une relecture juridique.
   **Proposition** : après le 1er client, commission = 1 mois de la formule, payée une fois le 2e mois encaissé,
   contrat écrit relu par l'avocat. En attendant, le parrainage actuel reste en place.
5. **CRM Next.js + Supabase (22 fonctions).** C'est plusieurs semaines de travail avant la première vente,
   ce qui va contre la règle n° 1 (vérifier l'argent avant de construire) et le filtre des 90 jours. À
   10 mails par jour, nos listes privées suffisent (déjà contactés, opposition, état des réponses).
   **Proposition** : pas de CRM maintenant ; un simple tableau privé dans le Drive « Dig » au 1er client ;
   un vrai CRM seulement au-delà d'environ 15 clients ou avec un 2e commercial.
6. **Slogan « Votre savoir-faire mérite d'être visible… ».** Il est bon, mais c'est un texte public : il faut
   l'accord de l'utilisateur. L'accroche actuelle (« Vos clients vous cherchent sur leur téléphone. Ils vous
   trouvent ? ») est concrète et parle du problème du client.
   **Proposition** : la garder sur le site ; utiliser le slogan dans la plaquette et les réseaux si l'utilisateur dit oui.

## 4. Plan priorisé (14/12/2026 → 10/03/2027)

**Indispensable avant de vendre** (tout est prêt ou en cours) :
1. Relecture du contrat et des CGV par l'avocat (17/12, skill review-contract en appui).
2. Prospection quotidienne : lots 14 à 18 (14-17/12), puis un nouveau lot chaque jour ouvré ; objectif 200 mails.
3. Réponse à chaque intérêt sous 24 h : démo de la page d'accueil, puis devis lu à tête reposée et signé en ligne.

**Au premier client** :
4. Kit client complet (`72`), facture, suivi mensuel ; tableau privé de suivi (Drive).
5. Étude de cas réelle avec son accord (première preuve publique) ; demande d'avis Google réel.

**Peut attendre** (réserve, `connaissances/reserve-prete.md`) :
6. Programme partenaires rémunéré (§ 3.4), CRM (§ 3.5), plaquette avec le nouveau slogan (§ 3.6).
7. Révision des prix au 10/03/2027 avec les chiffres réels (§ 3.1).

**Automatisable plus tard** : relances (jamais sans accord), suivi MRR, rapports mensuels clients.

## 5. Nombre de clients nécessaires (rappel de `39`, à recalculer avec les vrais coûts)

Avec les prix actuels, en franchise de TVA : 10 clients Essentiel = 490 €/mois ; 10 Visibilité = 790 €/mois.
Coûts directs par client : presque nuls (hébergement Cloudflare gratuit, domaine payé par le client).
Les cotisations sociales et l'impôt sont à déduire : le chiffre d'affaires n'est pas un bénéfice.
Le plafond de 15 clients la 1re année (décision en vigueur) donne au plus environ 1 200 €/mois de revenus
récurrents, avant charges.

## Annexe — Application construite par Grok à partir du même texte (zip reçu le 14/12/2026)

Contenu lu le 14/12 (archive `grok-workspace.zip`, 3,7 Mo, empreinte e446b8fe…, extraite hors du dépôt) :
un site vitrine « DIG16 » (TanStack Start + React, polices hébergées sur le site) avec les pages Offres,
Méthode et Partenaires, et un « QG fondateur » en 10 onglets : architecture, offres, rentabilité, conditions,
prospection, pipeline, scripts, production, partenaires, 90 jours. Les données sont gardées dans le navigateur
(stockage local), sans base de données ni connexion. Rien n'indique une mise en ligne publique : l'archive ne
contient qu'un aperçu local.

**Il applique le texte à la lettre, donc tout ce que l'utilisateur a refusé le 14/12** : Starter 59 €,
Business 89 €, Premium 129 €, engagement de 12 mois, commissions de 60, 100 et 150 €, slogan en titre du
site. **Décision appliquée : on ne l'utilise pas et on ne le publie pas.** Publié, il afficherait d'autres prix
et un autre engagement que dig16.fr et les CGV v5 : deux prix publics différents pour la même entreprise
seraient trompeurs et créeraient un risque de litige.

Points corrects, déjà couverts chez nous : aucune entreprise inventée, « un critère non vérifié reste inconnu »,
« pas de promesse de position sur Google », opposition = arrêt immédiat (`35`, skill `lot-prospection`).
Le cadre de prospection affiché (« téléphone professionnel publié ») ne correspond plus à notre choix des mails
seulement. Le tableau de bord pourra servir d'idée quand un logiciel de suivi sera utile (au-delà d'environ
15 clients, voir § 3.5).
