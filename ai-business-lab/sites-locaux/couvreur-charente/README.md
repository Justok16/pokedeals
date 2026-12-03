# Couvreur Charente (site local de mise en relation)

Site statique édité par DIG16 : il reçoit les demandes de particuliers qui cherchent un couvreur
en Charente ; DIG16 rappelle lui-même et cherche un couvreur local disponible (aucun couvreur
partenaire pour l'instant). Il ne se présente jamais comme une entreprise de couverture.

- `gabarit/` : gabarit commun, style, script du formulaire, contenus par secteur, `pages.json`.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (dossier racine du projet Vercel `couvreur-charente`).

Le formulaire ouvre pour l'instant un email pré-rempli. Pour l'envoyer à un service, renseigner
la constante `ADRESSE_API` en tête de `gabarit/script.js`.

Offre aux couvreurs (page `/couvreur-partenaire`, encart de l'accueil, bandeau du pied de page) : essai gratuit
(3 premières demandes du secteur offertes), 20 € la demande sans abonnement, ou location du site en exclusivité
pour une ville (Angoulême, Cognac, Ruffec, Mansle, La Rochefoucauld) dès 79 € par mois, sans engagement de durée.
Les mentions légales indiquent qu'aucun professionnel ne rémunère DIG16 (art. L111-7 du Code de la consommation) :
à mettre à jour dès qu'un couvreur paie. La liste non exhaustive de couvreurs est dans `build.py`.
