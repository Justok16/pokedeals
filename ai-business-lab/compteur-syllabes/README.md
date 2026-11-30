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

## Version italienne (`it/`)

- `it/sillabe.js` : moteur italien (division en syllabes selon les règles scolaires ; lexique des hiatus non visibles dans l'écriture : far-ma-ci-a, pa-u-ra).
- `it/test.js` : contrôles (`node it/test.js`, 339 cas).
- `it/interface_it.js`, `it/build_it.py` : interface et pages `/it`, `/it/contatore-di-sillabe`, `/it/note-legali`. Appelé par `build.py`.

## Version anglaise (`en/`)

- `en/syllables.js` : moteur anglais (règles + dictionnaire). `en/dict.js` : dictionnaire compact tiré de CMUdict (125 938 mots), chargé en différé ; `en/make_dict.py` le régénère. Licence et attribution : `en/LICENCE-CMUDICT.txt`.
- `en/test.js` : contrôles (`node en/test.js`, 874 cas). Après toute retouche des règles : `python3 en/make_dict.py` puis `node en/test.js`.
- `en/interface_en.js`, `en/build_en.py` : pages `/en`, `/en/haiku-checker`, `/en/legal`.

## Langues

`langues.py` liste les pages équivalentes d'une langue à l'autre (balises hreflang).
