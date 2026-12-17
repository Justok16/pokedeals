# Relais d'une conversation à la suivante, sans perte de mémoire

Demande de l'utilisateur du 17/12/2026, après une liste de tâches qui redemandait des choses déjà faites :
« j'aimerais que ce soit le cas aussi quand tu crées une nouvelle conversation parce que l'autre est trop longue ».
Rien de personnel ici (dépôt public) : les faits eux-mêmes vont au Drive « Dig ».

## A. Dans l'ANCIENNE conversation, avant de passer la main

1. Écrire au Drive « Dig » une note « Dig – MÉMOIRE, ajout du <date> : relais (PRIVÉ) » en 3 parties, chaque ligne avec sa preuve datée :
   - **Fait, ne plus redemander** (tout ce que l'utilisateur a envoyé, décidé ou fait depuis la dernière note) ;
   - **Attend un tiers ou Claude** (ce n'est pas une tâche de l'utilisateur) ;
   - **Seul vrai « À TOI »** (ce qui attend vraiment son geste, avec la date limite).
2. Relire cette note (read_file_content) : contenu complet, pas un fichier vide.
3. Mettre à jour 64 § 0 : corriger toute ligne démentie ; pousser.
4. Le message de relais donné à la nouvelle conversation cite le titre de cette note et l'identifiant de l'ancienne session.

## B. Dans la NOUVELLE conversation, avant le premier message à l'utilisateur

1. Lire en entier « Dig – MÉMOIRE : à lire en premier », « FAITS ACQUIS » (version la plus récente) et **toutes** les notes « MÉMOIRE, ajout du … » plus récentes.
2. Lire les derniers échanges de l'ancienne conversation (`list_events`, kinds ["user","assistant"], au moins les 2 derniers jours) : ce que l'utilisateur a envoyé ou promis, ce qui a été tranché.
3. Ne rien redemander de ce qui y figure ; une liste « ce qu'il te reste » ne contient que la partie « Seul vrai À TOI », vérifiée.
4. Dire en une ligne : « les 6 consignes sont chargées, mémoire relue (notes du … au …) ».
