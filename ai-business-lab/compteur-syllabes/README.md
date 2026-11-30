# Compteur de syllabes

Site d'outils gratuits pour compter les syllabes en français : compteur de syllabes,
vérificateur de haïku, vérificateur d'alexandrin, compteur de pieds.

- `syllabes.js` : moteur de calcul (aucune dépendance).
- `test.js` : contrôles du moteur (`node test.js`, 364 cas : mots et vers connus).
- `gabarit/` : style, bloc outil, script d'interface et texte de l'accueil.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (hébergement Vercel, dossier racine du projet).

Après toute modification : `node test.js`, puis `python3 build.py <adresse>`.
