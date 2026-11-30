# Compteur de syllabes

Site d'outils gratuits pour compter les syllabes en français : compteur de syllabes,
vérificateur de haïku, vérificateur d'alexandrin, compteur de pieds.

- `syllabes.js` : moteur de calcul (aucune dépendance).
- `test.js` : contrôles du moteur (`node test.js`, 364 cas : mots et vers connus).
- `gabarit/` : style, bloc outil, script d'interface et texte de l'accueil.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (hébergement Vercel, dossier racine du projet).

Après toute modification : `node test.js`, puis `python3 build.py <adresse>`.

## Version espagnole (`es/`)

- `es/silabas.js` : moteur espagnol (séparation en syllabes, syllabe tonique, syllabes métriques avec synalèphe et loi de l'accent final).
- `es/test.js` : contrôles (`node es/test.js`, 214 cas : mots et vers connus).
- `es/interface_es.js`, `es/build_es.py` : interface et pages `/es/`, `/es/contador-de-silabas`, `/es/silabas-metricas`, `/es/aviso-legal`. Appelé par `build.py`.
