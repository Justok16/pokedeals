# Atelier de maquettes DIG16

Créé le 29/12/2026. Sert l'objectif « 1er client payant » : quand un artisan répond « oui » à un mail, sa maquette doit
partir vite et être belle. Sept métiers, chacun avec sa scène dessinée, ses couleurs et ses lettres ; 89 des 98 entreprises
en attente ce jour-là ont leur métier ici. Rien n'est envoyé ni mis en ligne sans l'accord de l'utilisateur.

| Métier | Ce qu'on voit | Codes d'activité (jusqu'au 31/12/2026, puis NAF 2025) |
|---|---|---|
| platrerie | la cloison se monte : ossature, isolant, plaques vertes, bleues et roses, puis mur lisse | 43.31Z 43.29A, puis 43.31Y 43.23Y |
| chauffage | la maison se réchauffe de 12° à 19° ; curseur de température | 43.22A 43.22B, puis 43.22G 43.22H |
| electricite | la nuit tombe, la maison s'allume ; vrai interrupteur | 43.21A, puis 43.21G |
| peinture | le rouleau peint le mur ; six teintes repeignent la page | 43.34Z, puis 43.34G |
| maconnerie | le mur se monte pierre à pierre ; année ou mot rempli de pierre | 43.99C 41.20A 41.20B, puis 43.91Y 41.00G 41.00H |
| toiture | fermes, tuiles, zinc | 43.91A 43.91B, puis 43.41G 43.41H |
| menuiserie | les prestations arrivent lame par lame | 43.32A 43.32B 31.09B, puis 43.32G 43.32H 31.00J |

Boulangerie et pâtisserie : socle à part, validé le 12/12 (archive au Drive « Dig », voir le skill `lot-prospection` § 6).
Autre métier : `outils/prospects/demo_perso.py`, ou un nouveau fichier dans `metiers/` (SIGNATURE, MANQUE, `faire(d, F)`).

## Quand un artisan dit « oui »

Depuis le 30/12/2026, chaque mail dit « la page s'anime » : la maquette doit donc s'animer au défilement, même pour un métier sans modèle ici.

1. `python3 -I atelier.py fiche <SIREN> > <dossier privé>/fiche.json` : nom, ville, département, adresse, année, métier.
   Les vraies fiches restent dans le dossier privé, **jamais dans ce dépôt** (les exemples portent des noms inventés).
2. Compléter les champs « À COMPLÉTER » avec ce que l'entreprise publie elle-même : téléphone, email, prestations (3 à 7).
   Remettre les accents. Une prestation non prouvée porte `"a_confirmer": true`. Aucun avis, prix, label ni chiffre inventé.
   En maçonnerie, `"mot"` remplace l'année si elle ne se lit pas bien (4 à 6 lettres au mieux).
3. `python3 atelier.py faire <fiche.json> <dossier>` : la page, `EFFETS.md` rempli, `QUALITE.md` à finir.
4. `node outils/controle_site.js <dossier>` : cinq largeurs, avec et sans animations. La seule alerte normale est
   « QUALITE.md : une ligne n'est pas remplie » ; elle disparaît quand la page a été regardée et la fiche remplie.
5. Regarder la page à 390 et 1366 px, à côté de la démo Prestige, puis montrer les captures à l'utilisateur. Envoi après son oui.
   `python3 -I atelier.py seul <dossier> maquette.html` donne un fichier unique, qu'il ouvre sur son téléphone.
6. Lien privé pour l'artisan, après l'accord : `atelier.py seul <dossier> <pages>/<nom neutre>.html --en-ligne`, puis
   `python3 outils/prospects/publier_maquettes.py <pages> <registre privé.json>` : la page est chiffrée dans `site-dig/m/x/`, la clé
   n'existe que dans le lien `https://dig16.fr/m/#…` du registre privé. Mise en ligne, ouvrir le lien soi-même, puis l'envoyer.
   Dans le mail qui porte le lien, une phrase simple : « Ouvrez-la sur votre téléphone et faites défiler avec le pouce. »
   Un refus : `--retirer <nom>`. Chaîne essayée en entier le 29/12 (sept pages, règles de sécurité réelles du site).

## Champs de la fiche

Obligatoires : `metier nom ville dept tel mail chapo description services zone_texte source`.
Facultatifs : `adresse depuis horaires zone sous titre mot photos etapes`. `python3 atelier.py metiers` liste les signatures.

## Comparaison avec la démo Prestige (29/12/2026, captures téléphone et ordinateur côte à côte)

- Au niveau : premier écran plein cadre, une seule idée forte par page, récit qui avance avec le doigt, lettres propres à chaque
  métier, boutons Appeler et Écrire toujours visibles.
- En dessous : photos d'illustration, moins riches que de vraies photos de chantier. C'est la première chose à demander.
- Relevé pendant la relecture : dessins qui passaient sous les titres sur ordinateur, tableau caché en peinture, noms très longs
  coupés dans l'en-tête, filet de la section suivante au-dessus des boutons.

## Contrôles

- Scène fixe : l'indication « Continuez avec le pouce » vient de `site-dig/moteur/suite.js` (un seul fichier pour tous nos sites) ;
  `node outils/scenes_fixes.js <dossier>` vérifie qu'elle se voit et que l'image ne se fige jamais (0 alerte sur les sept, 30/12/2026).

- `python3 -m unittest test_atelier` (5 s) : les sept pages, leur version en un fichier, l'absence de lien extérieur, les fiches incomplètes refusées,
  les exemples inventés, la casse des villes.
- Cas extrêmes passés le 29/12 : nom de 53 lettres, ville de 35, sept prestations longues, département le plus long, à 320 px.
- Lettres : `polices/`, licences libres SIL OFL (`polices/LICENCES.txt`), servies par la page elle-même.
