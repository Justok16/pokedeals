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
