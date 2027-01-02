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

## Allemand : Silbentrennung et rimes (`de/`, `de_reime/`)

- `de/silben.js` : moteur allemand. Deux résultats par mot : les syllabes parlées (`silben`, A·bend = 2) et les coupures autorisées en fin de ligne (`trenn`, Abend = aucune) selon l'Amtliches Regelwerk 2024 (§§ 84–90). Méthode : dictionnaire d'exceptions tiré du Wiktionary allemand, puis motifs TeX hyph-de-1996 (MIT, algorithme de Liang), puis règles de syllabes.
- `de/silben_daten.js` : motifs + 4 700 exceptions (format `na-ti~on` : `-` coupure et syllabe, `·` syllabe seule, `~` coupure seule).
- Chaîne de fabrication : `python3 de/extrahiere_kaikki.py` (extrait kaikki.org, 3,4 Go lus au vol) → `python3 de/make_silben.py` (référence `de/quellen/referenz_de.tsv`) → `node de/make_ausnahmen.js` (mesure, exceptions, `de/silben_stat.json`, échantillon `de/stichprobe_300_seed7.tsv`) → `python3 de_reime/make_reime.py` (`reime_dict.js`) → `node de_reime/make_seiten.js` (`reime_seiten.json`, pages « Reime auf … »). Les sources téléchargées vont dans `de/quellen/` (non versionné).
- `de/test.js` : contrôles (`node de/test.js`, 783 contrôles : mots, règles, vers, rimes, pages). `de/kontrolle_browser.js` : contrôles Playwright après `python3 build.py`.
- `de/build_silben.py` (`/de/silbentrennung`) et `de_reime/build_reime.py` (`/de/reime`, `/de/reime-auf/<mot>`), appelés par `build.py`. Sources et licences : `de/LIZENZ-DATEN.txt` (publié en `/de/LIZENZ-DATEN.txt`).

## Langues

`langues.py` liste les pages équivalentes d'une langue à l'autre (balises hreflang).

## Pages « par mot » (`syllabes_mots/`, rimes, anagrammes)

- `syllabes_mots/moteurs.js` : interroge les moteurs existants (Node) et choisit les mots : mots vus dans la Search Console, puis les plus courants, puis seulement ceux qui posent une vraie question de découpage. Contrôles croisés : rimario (it), Lexique (fr), CMUdict seul (en), prononciation du Wiktionary (de). Liste fermée de mots écartés : `syllabes_mots/exclus.json`.
- `syllabes_mots/regles.py` : phrase d'explication propre au mot, écrite à partir du découpage du moteur. `syllabes_mots/build_syllabes.py` : pages `/it/divisione-in-sillabe/<parola>`, `/es/separar-en-silabas/<palabra>`, `/syllabes/<mot>`, `/en/syllables-in/<word>`, `/de/silbentrennung/<wort>` et un index par langue (nombres de pages : `NB`).
- Rimes : une page par rime nouvelle, ajoutée par fréquence après les listes faites à la main (`fr_rimes/build_rimes.py` : `MAX_PAGES` ; `node es_rimas/make_paginas.js` ; `node it_rime/make_pagine.js` ; `node de_reime/make_seiten.js`). Anagrammes : `NB_PAGES` dans `mots/build_mots.py`, index par longueur à l'adresse du préfixe.
- Les pages par mot sont statiques, prennent leur style dans `/commun.css` et ont un menu allégé (`langues.menu_leger`).
- `build.py` échoue (code 1) si : titre > 70 signes, description > 165, titre en double, lien interne cassé, page par mot > 25 Ko ou avec script, page par mot à plus de 3 clics de l'accueil de sa langue, plus de 9 000 fichiers ou plus de 110 Mo.
- Contrôles : `node syllabes_mots/test.js [graine]` (200 pages par langue tirées au hasard, comparées aux moteurs ; `ECHANTILLON=100000` pour toutes) et `node syllabes_mots/controle_navigateur.js site <dossier de captures>` (Playwright).
