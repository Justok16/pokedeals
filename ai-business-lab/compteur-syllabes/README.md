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

## Outils pratiques (`generateurs/`)

Dix outils en six langues (60 pages) : calculateur de pourcentage, nombre au hasard, lancer de dés, générateur de mot de passe, roue de la chance, puis IMC, TVA, jours entre deux dates, calcul de l'âge, convertisseur heures-minutes.

- `generateurs/gen.js` : calculs (hasard par `crypto.getRandomValues`, tirage par rejet sans biais, entropie des mots de passe). `node generateurs/test.js` : plus de 800 contrôles, dont un khi-deux sur 100 000 tirages.
- `generateurs/interface_gen.js` : interface des cinq outils (clavier, `aria-live`, roue en canvas, `prefers-reduced-motion`).
- `generateurs/textes_fr.py` … `textes_pt.py` (cinq premiers outils) et `textes2_fr.py` … `textes2_pt.py` (IMC, TVA, dates, âge, heures) : textes et libellés, une langue par fichier ; `textes_gen.py` les réunit.
- `generateurs/build_gen.py` : construit les pages, ajoute les cartes « Outils pratiques » aux accueils fr, es, it, en (de et pt : `mots/build_plus.py`). Appelé par `build.py` après `build_plus`.
- `langues.py` : adresses dans `GROUPES` (hreflang), `OUTILS_PRATIQUES`, `PIED_OUTILS` (liens ajoutés au pied de page de toutes les pages), `section_outils()`.

## Langues

`langues.py` liste les pages équivalentes d'une langue à l'autre (balises hreflang).
