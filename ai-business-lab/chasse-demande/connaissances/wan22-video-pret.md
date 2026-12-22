# Wan 2.2 (vidéo par IA, gratuit) : prêt à installer le jour où DIG16 en a besoin

Demande de l'utilisateur du 22/12/2026 : « mets ça en place au cas où j'ai besoin pour l'entreprise DIG16 ».
**État : préparé, pas installé.** Le programme tourne sur le PC de l'utilisateur, que Claude n'atteint pas depuis le cloud. Aucun essai fait sur ce PC.

## L'essentiel
- Wan 2.2 (Alibaba) fabrique une vidéo de 5 secondes environ, sans son, à partir d'un texte ou d'une photo. Licence Apache 2.0, usage commercial permis (LICENSE.txt et README lus le 22/12/2026).
- **Ne pas suivre la méthode de la page shumcreates** (`git clone` + `generate.py`) : le README officiel demande une carte graphique d'au moins 24 Go. Le PC de l'utilisateur a une RTX 4060 de 8 Go et 16 Go de mémoire vive.
- **La bonne voie : Comfy Desktop.** Sa documentation écrit que la version 5B « should fit well on 8GB vram » (docs.comfy.org, lue le 22/12/2026).
- Place : 18,1 Go de modèles (10,0 + 6,7 + 1,4, tailles lues sur Hugging Face) + 4,85 Go pour Comfy. Prévoir 30 Go libres.
- Inconnu tant qu'on n'a pas essayé : la durée de calcul, et si 16 Go de mémoire vive suffisent sans lenteur. Fermer les autres programmes.

## Installation (relire la documentation le jour même, les menus changent)
Source : docs.comfy.org, pages « Install Comfy Desktop », « Templates » et « Wan2.2 », lues le 22/12/2026.
1. Sur le PC, ouvrir https://comfy.org/download et cliquer sur **DOWNLOAD DESKTOP**.
2. Lancer le fichier `.exe` téléchargé, suivre les étapes, puis ouvrir **Comfy Desktop** depuis le menu Démarrer. Garder l'installation sur l'ordinateur (« local ») ; Comfy Cloud n'est pas nécessaire.
3. Dans la colonne de gauche, ouvrir **Templates** et chercher **Wan2.2 5B**. Ne pas prendre un modèle marqué **Uses credits** (payant) ni un modèle **14B** (trop gros).
4. Cliquer sur **Download models & open** et attendre la fin des téléchargements.
5. Premier essai léger, dans le bloc `Wan22ImageToVideoLatent` : largeur 832, hauteur 480, `length` 49 (environ 2 secondes). Cliquer sur **Run**.
6. Si l'essai passe : 1280, 704 et 121 (environ 5 secondes, réglages d'origine).
7. Partir d'une photo : activer le bloc `Load image` (Ctrl+B) et choisir la photo.

En cas d'erreur de mémoire : revenir à 832 × 480 et 49, fermer les autres programmes. En cas de blocage : une capture d'écran à Claude.

## Textes prêts à coller (en anglais, plans d'ambiance sans personne)
- **Boulangerie** : `Close-up of golden crusty bread loaves on a wooden shelf, soft morning light from the left, light steam rising, slow camera push-in, shallow depth of field, realistic, no people, no text.`
- **Menuiserie** : `Close-up of fine wood shavings on an oak workbench, warm side light, dust floating in the air, slow camera slide to the right, realistic, no people, no text.`
- **Restaurant** : `A rustic restaurant table set for two, warm evening light, a candle flame gently moving, slow camera push-in, realistic, no people, no text.`
- **Animer une photo** : `Keep the scene exactly as in the photo. Very slow camera push-in, subtle natural light movement, nothing else changes.`

## Règles DIG16
- Ambiance seulement. **Jamais** une vidéo IA présentée comme un chantier, un produit, un local ou une équipe réels de l'artisan : ce serait trompeur pour ses clients.
- Pas de visage ni de personne réelle sans accord écrit. Photo d'un client : son accord d'abord. Signaler « image créée par IA ».
- Relire chaque vidéo image par image (textes déformés, objets impossibles), la compresser avant de la mettre sur un site, garder une image fixe pour les téléphones lents.
- Les vidéos restent en pause jusqu'au premier client payant : **le ressortir quand** un client paie un site avec une vidéo d'ambiance et n'a pas de film à lui.
- Autre outil déjà étudié : Wan2GP (`supports/Dig-Guide-MiniMax-H3.pdf`), même usage. N'en installer qu'un.
