# Accueil plus court sur téléphone et liens directs réparés (30/12/2026) : PUBLIÉ le 30/12/2026 (« oui accueil »)

Sert l'objectif « 1er client payant ». Archive : ne pas relancer `construire.py` sur la page déjà publiée.

- **Le défaut** (vérifié sur le vrai site, 30/12) : 67 liens des autres pages vers l'accueil (`/#contact`, `/#offres`, `/#demos`, `/#faq`, `/#garanties`)
  déposaient le visiteur tout en haut. Le défilement doux du navigateur était interrompu par `ScrollTrigger.refresh()`.
- **La page** : 17 écrans de téléphone au lieu de 26 ; prix à l'écran 8 au lieu de 14 ; formulaire à l'écran 15 au lieu de 24. Mêmes textes, mêmes prix.
  Seuls textes ajoutés : « Voir les 22 questions », « À lire avant de choisir » et ses 4 liens (pages déjà en ligne, dont l'étude et le guide que Google a lus sans les classer).

## Publier (depuis `ai-business-lab/chasse-demande`)

1. « oui accueil » : `python3 propositions/accueil-court/construire.py site-dig/index.html site-dig/index.html`
   « oui correction seule » : la même commande avec un troisième mot, `seule`.
2. `patch outils/test_pages.py propositions/accueil-court/test_pages.patch` (contrôle permanent des liens directs).
3. Mettre à jour la date du bas de page et du plan du site, puis `python3 outils/pages_markdown.py`.
4. `python3 outils/test_pages.py`, seul (deux contrôles à la fois se coupent le serveur), puis publication habituelle.
5. En ligne : refaire le geste « Recevoir ma démo gratuite » depuis /le-projet/ ; vider ce dossier vers `archives/`.
