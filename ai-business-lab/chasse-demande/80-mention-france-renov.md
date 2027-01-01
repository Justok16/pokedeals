# 80. Mention France Rénov' : obligation, page de dig16.fr et usage commercial (01/01/2027)

Objectif servi : 1er client payant (un besoin daté et vérifiable, que l'artisan peut constater seul) et visibilité.

## La règle, en bref (sources lues le 01/01/2027)
- **Texte** : arrêté du 7 juillet 2026 (NOR ECOC2611290A), Journal officiel du 31/07/2026, en vigueur le **01/10/2026**.
  <https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054569418>
- **Réponses de la DGCCRF** (10/11/2026) : <https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/faq-reglementation-sur-la-publicite-dans-le-secteur-de-la-renovation-energetique>
- **Qui** : tout professionnel qui fait la publicité de travaux de rénovation énergétique d'un logement, label RGE ou non.
- **Sur un site** : bannière blanche officielle, **cliquable** vers <https://france-renov.gouv.fr/servicepublic>, sur **chaque page** qui propose ces travaux.
- **Imprimé** : hauteur d'au moins 7 % du support, marge basse d'au moins 2 %, découpage des lignes imposé.
- **Fichiers officiels** : <https://france-renov.gouv.fr/professionnels> (site de France Rénov' en maintenance du 31/12 16 h au 04/01 14 h).

## Ce que DIG16 en fait
| Quoi | Où | État |
|---|---|---|
| Page et test gratuit « Mention France Rénov' » | <https://dig16.fr/mention-france-renov/> ; fabrication : `archives/propositions/mention-france-renov-2027-01/` | **en ligne depuis le 01/01/2027** (« Oui » de l'utilisateur, même jour) |
| Publications | Facebook le 08/01/2027 à 12 h 15, Threads et Bluesky à 12 h 20 (Metricool 498110799 et 498110828) | programmées |
| Règle de lecture d'une page (unique) | `outils/mention_renov/regles.js`, essais `test_regles.js` | en service |
| Ouverture d'une page avec capture, pour les mails | `outils/mention_renov/lire_page.js` (quelques pages à la fois, jamais en masse) | en service depuis le 01/01/2027 |
| Contrôle des sites de clients | `outils/controle_site.js` : ALERTE si un vrai site cite ces travaux sans la mention, simple information pour une démo fictive | en service |
| Procédure nouveau client, contrôle qualité | skill `nouveau-client` étape 8, `44` | en service |
| Imprimés d'un client concerné (flyer, carte, véhicule) | même règle : 7 % et 2 % | à appliquer à chaque commande |

## Nos propres pages
Le test a lu toutes les pages de dig16.fr et les 111 pages des sites de demandes (01/01/2027). Sites de demandes : aucune page concernée
(un conseil de sécurité gaz, « ouvrez les fenêtres », déclenchait à tort « peut-être concerné » : corrigé le 01/01 au soir ; l'électricien parle d'un défaut d'isolation **électrique**, sans rapport). dig16.fr : quatre pages d'exemples citent ces travaux, pour des
entreprises **fictives** qui n'en proposent pas réellement ; bannière à poser si l'un de ces exemples devient le site d'un vrai client.

## Limites à garder
- Pas un conseil juridique ; DIG16 est une entreprise privée sans lien avec France Rénov', l'Anah ni l'État : toujours l'écrire.
- Ne jamais écrire à un prospect « vous êtes en infraction » ni citer l'amende comme une menace : dire ce que la page montre, et donner le test gratuit.
- Le test lit le code de la page : une bannière ajoutée par JavaScript ou dans une image sans texte peut lui échapper. Il dit « je n'ai pas trouvé », jamais « vous n'êtes pas en règle ».
- **Mesure à grande échelle non faite** (01/01/2027) : lire environ 2 000 sites d'artisans depuis GitHub a été refusé par le contrôle automatique des actions. Ne pas la refaire par un autre moyen. Donc aucun pourcentage de sites en règle à annoncer.
- Les formes exactes du bandeau sont des fichiers de l'État : les télécharger sur le site officiel, ne pas les redessiner ni les héberger dans ce dépôt.

## Et ensuite (idées, rien n'est engagé)
1. **Nouvel angle de mail** pour les entreprises RGE qui ont **déjà** un site (nos lots n'écrivent qu'à celles qui n'en ont pas) : « je n'ai pas trouvé la mention France Rénov' sur votre page isolation, voici le test et le code ». **Accepté par l'utilisateur le 01/01/2027 (« Oui ») : 19 mails prêts**, du 12 au 15/01 et le 28/01 (5 petits lots, 37 à 41), plus 5 entreprises en réserve. Page rouverte une par une le matin même (`moteur.py mention --lot N`, règle `regles.js`) : si la mention est apparue, le mail ne part pas. 10 par jour au plus, tous lots confondus ; jamais l'amende en argument (le moteur bloque ces mots). Réponses comptées à part du texte habituel, pour comparer.
2. **Pose de la bannière à la demande** : ce serait un nouveau service, donc un prix à décider par l'utilisateur.
