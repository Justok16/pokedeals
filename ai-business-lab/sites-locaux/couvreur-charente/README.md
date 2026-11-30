# Couvreur Charente (site local de mise en relation)

Site statique édité par DIG16 : il reçoit les demandes de particuliers qui cherchent un couvreur
en Charente et les transmet à un couvreur local. Il ne se présente jamais comme une entreprise
de couverture.

- `gabarit/` : gabarit commun, style, script du formulaire, contenus par secteur, `pages.json`.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (dossier racine du projet Vercel `couvreur-charente`).

Le formulaire ouvre pour l'instant un email pré-rempli. Pour l'envoyer à un service, renseigner
la constante `ADRESSE_API` en tête de `gabarit/script.js`.
