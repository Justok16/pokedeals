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

- `gabarit/commun/` : gabarit de page, style, script du formulaire, étapes, mentions légales (jetons `{{…}}`).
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
