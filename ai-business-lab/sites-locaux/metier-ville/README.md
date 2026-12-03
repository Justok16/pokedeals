# Métier par ville (sites locaux de recherche de professionnel)

Générateur de petits sites statiques édités par DIG16 : un particulier décrit un besoin, DIG16 reçoit la demande,
cherche une entreprise indépendante disponible et rappelle lui-même (aucun professionnel partenaire pour l'instant). Le site n'est jamais une entreprise de plomberie ni d'électricité, ni un
service d'urgence ou de dépannage ; il n'affiche aucun prix, aucun délai, aucun faux avis. Modèle : `../plombier-ville/`
(non modifié, comme `../couvreur-charente/`).

Sites actuels (voir `gabarit/sites.json`) :

| Site (clé) | Famille | Ville | Domaine prévu (non acheté) |
| --- | --- | --- | --- |
| `recherche-fuite-la-rochelle` | `fuite` | La Rochelle | recherche-fuite-la-rochelle.com |
| `recherche-fuite-poitiers` | `fuite` | Poitiers | recherche-fuite-poitiers.com |
| `la-rochelle-electricien` | `electricien` | La Rochelle | la-rochelle-electricien.com |

- `gabarit/commun/` : gabarit de page, style, script du formulaire, étapes, mentions légales, page « Recevoir les demandes » (jetons `{{…}}`).
- `gabarit/familles/<famille>/` : textes propres au métier (`famille.json` : jetons, liste des besoins, icône d'onglet ;
  `pages.json` ; `contenu/` ; `verifier.html`). Un fichier présent dans la famille remplace celui de `commun/`.
- `gabarit/villes.json` : communes voisines, repères, crédit photo, position du fond. `gabarit/fonds/` : photos (Unsplash).
- `build.py` : `python3 build.py <site> <adresse>`, sortie dans `site/<site>/` (ignoré par git). Le build échoue si un titre
  dépasse 70 signes, une description 160, ou si un titre est en double.
- `functions/api/demande.js` : fonction Cloudflare Pages unique pour les trois sites ; le site est déduit du nom d'hôte
  (domaine, www, `<site>.pages.dev`), tout autre hôte ou origine est refusé. Case « C'est urgent » : préfixe `[URGENT]`.
- `tests/` : `demande.test.mjs` (fetch simulé), `serve.py` (serveur local sans `.html`), `navigateur.test.js` (Playwright).

```
python3 build.py recherche-fuite-la-rochelle https://recherche-fuite-la-rochelle.com
python3 build.py recherche-fuite-poitiers    https://recherche-fuite-poitiers.com
python3 build.py la-rochelle-electricien     https://la-rochelle-electricien.com

node tests/demande.test.mjs
python3 tests/serve.py site/recherche-fuite-poitiers 8102 &
NODE_PATH=/opt/node-tools/node_modules node tests/navigateur.test.js 8102 recherche-fuite-poitiers /tmp/captures
```

Déploiement (non fait) : un projet Cloudflare Pages par site, nommé comme la clé du site, déployé depuis ce dossier avec
`site/<site>` comme dossier de sortie. Ajouter un site : une entrée dans `gabarit/sites.json` (et dans `SITES` de `demande.js`).
Si la liste des besoins d'une famille change, la changer aussi dans `famille.json` et dans `demande.js`.

## Offre aux professionnels (« Ce site peut travailler pour vous »)

Les trois formules et leurs prix sont les mêmes sur tous les sites DIG16 : essai gratuit (les 3 premières demandes du
secteur offertes), demandes à l'unité (20 € la demande, sans abonnement), location du site en exclusivité (toutes les
demandes de la ville pour un seul professionnel, dès 79 € par mois, sans engagement de durée, résiliable chaque mois).
Prix nets, TVA non applicable (art. 293 B du CGI). Elles sont présentées sur la page `/<famille>-partenaire` (`/recherche-fuite-partenaire`, `/electricien-partenaire`) (adresse historique
conservée), dans un encart de l'accueil et dans un bandeau en haut du pied de page. Les mentions légales indiquent
qu'aucun professionnel ne rémunère DIG16 pour l'instant (art. L111-7 du Code de la consommation) : à mettre à jour
dès qu'un professionnel paie des demandes ou loue le site.

## Liste optionnelle de professionnels

La page `/liste-recherche-fuite-<ville>` ou `/liste-electriciens-<ville>` n'est générée que si le fichier `gabarit/pros/<site>.json` existe (il n'est pas fourni).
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
