# Page et test « Mention France Rénov' » (publiés le 01/01/2027, « Oui » de l'utilisateur)

Détail, sources et limites : fiche `80-mention-france-renov.md`.

| Fichier | Rôle |
|---|---|
| `construire.py` | fabrique la page (textes, questions, sources écrits une seule fois) |
| `mention-france-renov/` | la page, son style et son programme ; `regles.js` est une copie de `outils/mention_renov/regles.js` |
| `images.js`, `images/` | image de partage et image pour les réseaux |
| `controle.js` | essais en 7 tailles d'écran avec des sites simulés ; `AXE_JS=…` pour l'accessibilité |
| `publications.md` | textes pour Facebook, Threads et Bluesky |
| `publier.py AAAA-MM-JJ` | met la page dans `site-dig/`, les liens, le plan du site, `llms.txt`, les listes des outils |

## Après le « oui » de l'utilisateur
1. `git fetch` et fusion de la branche, puis `python3 publier.py <jour>` ; `construire.py` prend la date du jour.
2. `python3 outils/test_pages.py` sans ALERTE ; `pages_markdown.py` ; `sitemap_lastmod.py` ; `node outils/mention_renov/test_regles.js`.
3. Mise en ligne, puis essai réel du test sur dig16.fr et sur une page de France Rénov' une fois leur site rouvert (04/01, 14 h) ; ouvrir les deux liens officiels de téléchargement.
4. IndexNow pour la page et les pages modifiées ; demande d'indexation à proposer à l'utilisateur, une seule fois, avec le lien direct.
5. Programmer les 2 publications (Metricool), vérifier les 20 de janvier, puis ranger ce dossier dans `archives/propositions/`.
