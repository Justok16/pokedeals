# Plombier par ville (sites locaux de recherche de plombier)

Générateur de petits sites statiques édités par DIG16 : un particulier décrit un besoin de plomberie,
DIG16 reçoit la demande, cherche une entreprise de plomberie disponible dans le secteur et rappelle lui-même (aucun professionnel partenaire pour l'instant). Le site n'est jamais une
entreprise de plomberie ni un service d'urgence, n'affiche aucun prix, aucun délai, aucun faux avis.
Modèle : `../couvreur-charente/` (non modifié).

- `gabarit/` : gabarit commun, style, script du formulaire, textes (`contenu/`), `pages.json`, `villes.json`
  (communes voisines et repères locaux de chaque ville).
- `build.py` : `python3 build.py <ville> <adresse du site>`, sortie dans `site/<ville>/` (ignoré par git).
- `functions/api/demande.js` : fonction Cloudflare Pages unique ; la ville est déduite de l'adresse du site.

```
python3 build.py la-rochelle https://la-rochelle-plombier.com
python3 build.py poitiers    https://poitiers-plombier.com
python3 build.py limoges     https://limoges-plombier.com
python3 build.py angouleme   https://angouleme-plombier.com
```

Déploiement (non fait) : un projet Cloudflare Pages par ville, nommé `<ville>-plombier`, déployé depuis ce
dossier avec `site/<ville>` comme dossier de sortie (la fonction `functions/` est prise à la racine).
Domaines prévus, pas encore achetés. Ajouter une ville : une entrée dans `gabarit/villes.json` (et dans `VILLES`
de `demande.js`).

## Offre aux professionnels (« Ce site peut travailler pour vous »)

Les trois formules et leurs prix sont les mêmes sur tous les sites DIG16 : essai gratuit (les 3 premières demandes du
secteur offertes), demandes à l'unité (20 € la demande, sans abonnement), location du site en exclusivité (toutes les
demandes de la ville pour un seul professionnel, dès 79 € par mois, sans engagement de durée, résiliable chaque mois).
Prix nets, TVA non applicable (art. 293 B du CGI). Elles sont présentées sur la page `/plombier-partenaire` (adresse historique
conservée), dans un encart de l'accueil et dans un bandeau en haut du pied de page. Les mentions légales indiquent
qu'aucun professionnel ne rémunère DIG16 pour l'instant (art. L111-7 du Code de la consommation) : à mettre à jour
dès qu'un professionnel paie des demandes ou loue le site.

## Liste optionnelle de professionnels

La page `/liste-plombiers-<ville>` n'est générée que si le fichier `gabarit/pros/<ville>.json` existe (il n'est pas fourni).
Sans ce fichier, aucun lien vers la liste n'apparaît. Avec lui, la page est ajoutée au sitemap, et des liens apparaissent
dans le pied de page, dans la note « Ce que nous ne faisons pas » des étapes, dans le message affiché après l'envoi du
formulaire, et un paragraphe la décrit dans les mentions légales. Format : une liste d'objets JSON, sociétés uniquement
(pas d'entrepreneurs individuels), triée automatiquement par ordre alphabétique :

```json
[
  {"nom": "Exemple Plomberie", "commune": "Lagord",
   "telephones": [["05 46 00 00 00", "+33546000000"], ["06 00 00 00 00", "+33600000000"]],
   "site": "https://www.exemple.fr"},
  {"nom": "Autre Entreprise", "commune": "Aytré", "telephones": [["05 46 11 11 11", "+33546111111"]], "site": null}
]
```

`nom` et `commune` sont obligatoires ; `telephones` contient au moins un couple [numéro affiché, numéro au format
+33XXXXXXXXX] ; `site` est une adresse http(s) ou `null`. Le build s'arrête si le format n'est pas respecté. La page
précise : liste non exhaustive, ordre alphabétique sans classement ni recommandation, retrait ou correction sous 48 heures
sur simple demande à contact@dig16.fr. Pour tester sans créer de fichier dans `gabarit/pros/` :
`FICHIER_PROS=/chemin/essai.json python3 build.py …`.
