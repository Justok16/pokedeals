# Calculateurs de matériaux (site anglais, États-Unis)

Site statique de 16 calculateurs pour la maison et le bricolage (béton, parpaings, briques, surface, yards cubes,
gravier, paillis, terre, pavés, toiture, clôture, terrasse, peinture, plaques de plâtre, carrelage, isolation).
Unités US par défaut, bascule métrique. Aucune dépendance, aucun cookie, aucune publicité.

- `calc.js` : toutes les formules (unités US, conversions NIST exactes).
- `tools.js` : champs de chaque calculateur et affichage des résultats (valeurs internes en unités US).
- `ui.js` : interface (formulaire, bascule US/métrique mémorisée dans le navigateur, « Show the math »).
- `textes.py` : textes des pages, exemples calculés, hypothèses avec leurs sources (`SRC`), FAQ, familles du menu.
- `style.css` : thème clair et sombre (suivant le système).
- `build.py` : construit `site/` — `python3 build.py https://www.adresse.com "Nom du site"`.
  Échoue si un titre dépasse 70 signes, une description 160, s'il y a un doublon, un lien interne cassé ou plus d'un h1.
- `og.js` : régénère l'image d'aperçu 1200×630 `assets/og.jpg` (Playwright).
- `test.js` : contrôles des formules (`node test.js`, 317 contrôles).
- `check.js` : contrôles navigateur (`node check.js [dossier_captures]`) : toutes les pages en mobile 390×844 et bureau,
  clair et sombre ; erreurs console, débordement, h1 unique, résultats affichés.

Après toute modification : `node test.js`, `python3 build.py <adresse> "<nom>"`, puis `node check.js`.
Publication : dossier `site/` (Cloudflare Pages ; `_headers` fourni, 404.html, sitemap.xml, robots.txt).
