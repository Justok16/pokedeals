# btj2jJ2tiY0 — « Claude Code gaspille vos tokens : ce plugin change tout » (Pentiminax, 17/12/2026, 9 min)
Lue le 18/12/2026 (sous-titres automatiques FR via Firecrawl).

## Ce qu'elle dit
- **Context Mode** (github.com/mksglu/context-mode, environ 41 000 étoiles selon l'auteur) : un serveur MCP + des crochets qui traitent les grosses sorties d'outils sur la machine (petit programme ou index SQLite FTS5) et n'envoient au modèle que l'extrait utile.
- Banc d'essai de l'auteur sur un vrai projet : 92,3 % de volume en moins, **mais** sur 5 cas, 3 réussis, 1 partiel, 1 raté (le bilan des tests PHPUnit perdu ; 6 noms de fonctions sur 17 retrouvés).
- Licence présentée comme « source disponible » (pas libre) ; une version hébergée payante existe à côté (Context Mode Gateway).
- Alternatives citées : commandes ciblées, sous-agents qui ne renvoient que leur conclusion, compaction.

## Tri pour DIG16
- **Ne pas installer.** Licence non libre à relire, risque de perdre une information (un contrôle de prospection ou un résultat de test perdu serait grave), et nos garde-fous de quota existent déjà.
- Ce que nous faisons déjà et qui marche : sous-agents en lecture seule, `head`/`grep` ciblés, lecture « par morceaux » des gros résultats Firecrawl. À garder.
- Réserve : le ressortir seulement si les sessions longues se coupent souvent pour manque de contexte, après lecture complète de la licence et du code.
