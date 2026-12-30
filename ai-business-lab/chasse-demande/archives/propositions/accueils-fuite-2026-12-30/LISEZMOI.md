# Accueils propres pour les deux sites « recherche de fuite » (30/12/2026)

« oui fuites » puis « oui publier fuites » (30/12). **En ligne le 30/12/2026** (branche des sites, 0019d13ee), textes en ligne comparés à la version montrée.
Constat : les deux accueils en ligne sont identiques à 97 % ; les nouveaux à environ un tiers (textes communs de transparence).
- La Rochelle : bon numéro selon la commune, test d'une nuit avec coût par mois, maison fermée, assurance.
- Poitiers : facture au-delà du double (eau : double ; assainissement : moyenne, art. R2224-19-2 CGCT), démarches Grand Poitiers.
- Pour publier (branche des sites, dossier `ai-business-lab/sites-locaux/metier-ville`) : copier les fichiers `recherche-fuite-*` et `outils.css` dans `gabarit/accueils/`, appliquer `usine.patch` à `build.py`, construire les deux sites, ne copier que `index.html` dans `deploiement/<site>/site/`, changer le `lastmod` de `/` seulement.
- À revoir : tarif 2027 de Grand Poitiers (seul le tarif 2026 était publié le 30/12) ; tarif de La Rochelle chaque 1er janvier.
- Contrôles : `essai.py` (5 largeurs, clair et sombre, calculs, formulaire, liens), tests du dépôt, relecture indépendante.
