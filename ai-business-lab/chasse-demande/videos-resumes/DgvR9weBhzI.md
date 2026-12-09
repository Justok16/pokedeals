# DgvR9weBhzI — reel Instagram @uncode.ia (envoyé le 09/12, publié le 09/12)

Lu le 09/12/2026 (légende du reel, Firecrawl).

## Ce que dit le reel

- Un site fait avec une IA « marche », mais contient des méthodes datées : l'IA a appris sur du vieux code.
- Réponse : **Modern Web Guidance**, guide gratuit sur GitHub tenu par les équipes de Chrome, Edge et Firefox ; Claude lit les règles du jour avant de construire et peut passer un site existant au peigne fin.
- Chiffre annoncé : « tests de Google du 6 décembre : 93 % des bonnes pratiques respectées avec le guide, 54 % sans » : **non trouvé** dans l'annonce officielle (developer.chrome.com/blog/modern-web-guidance-v1, publiée le 10/11/2026, lue le 09/12) : à vérifier, ne pas le citer.

## Tri pour DIG16 (09/12)

- **Déjà en place** : guide appliqué à dig16.fr le 22/11 (2 corrections) et repassé le 30/11 (version 1.0.3 : 0 point) ; consigne « à refaire sur chaque site client avant livraison » (reserve-prete).
- **Nouveau** : version **1.0.4** du 07/12 (npm, lu le 09/12), Apache 2.0. Le paquet contient le guide « Visually Stable Font Fallbacks » : notre correction du CLS du 09/12 (descripteurs size-adjust / ascent-override recalés, test avec police bloquée) suit sa méthode de repli ; `font-size-adjust: from-font` (taille des minuscules) non ajouté : il cale la hauteur, pas la largeur, et s'ajouterait à nos réglages déjà mesurés.
- Nouveau passage de l'analyse du vieux code avec la 1.0.4 : bloqué par la protection automatique de la session (programme externe) ; accord demandé à l'utilisateur le 09/12.
