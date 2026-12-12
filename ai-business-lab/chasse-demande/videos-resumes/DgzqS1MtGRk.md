Légende : abyane_nb DeepSeek, GLM, Qwen et même Kimi K3 sur ton propre PC, avec un dépôt gratuit : Colibri, un moteur écrit en C (licence Apache 2.0). Comment ça tient : · ces modèles sont faits de centaines de petits experts, et seuls quelques-uns travaillent sur chaque mot · Colibri garde la partie toujours active en RAM, laisse les experts sur le SSD et ne lit que ceux dont il a besoin · les plus utilisés restent en cache, en RAM ou sur la carte graphique · RAM minimale du catalogue : 8 Go pour Qwen3-Coder, 16 Go pour DeepSeek V4 Flash, 32 Go pour Kimi K3 (le projet en conseille 64) · Windows, Mac (Apple Silicon) et Linux, un fichier start-here qui regarde ta machine et propose un modèle Le piège, c'est la vitesse : Kimi K3 depuis le SSD, c'est environ 9,4 secondes par jeton. Et il faut la place : 1,56 To de disque pour lui. Rien lancé de notre côté : chiffres lus dans le dépôt le 10/12, animations du site officiel du projet, mascotte officielle de Colibri. Commente COLIBRI : je t'envoie le dépôt et mon aide-mémoire « quel modèle pour ta RAM ». Musique : Kendrick Lamar, « squabble up » (instrumentale). Vidéo écrite en code par Claude. #ia #llm #opensource #deepseek #qwen View all 43 comments
Durée : 62 s

Voici l'analyse détaillée de la vidéo et de sa légende :

### 1) Idée principale
Faire tourner en local sur son propre ordinateur de très grands modèles d'intelligence artificielle (DeepSeek, GLM, Qwen, Kimi K3) sans serveur externe, grâce à un moteur open source nommé **Colibri**. Il répartit intelligemment les calculs et le stockage entre la RAM, la carte graphique et le disque SSD en exploitant l'architecture MoE (mélange d'experts).

---

### 2) Outils, sites, skills ou méthodes présentés
* **Colibri** (dépôt GitHub : `github.com/JustVugg/colibri`) : Moteur d'inférence hiérarchique écrit en C (ou C++ selon la voix) sous licence Apache 2.0. Il garde la partie active du modèle en RAM, stocke les experts sur le SSD NVMe et charge en cache (RAM ou GPU) uniquement les experts nécessaires pour chaque mot.
* **`start-here`** (scripts `.bat` pour Windows, `.sh` pour Mac et Linux) : Fichier de configuration automatique qui analyse le matériel (RAM, processeur, disque, carte graphique) et suggère le modèle compatible.
* **Modèles d'IA (LLMs / MoE)** :
  * **Qwen3-Coder** (ou `Qwen3-Coder-30B-A3B`) : Modèle spécialisé dans le code.
  * **DeepSeek V4 Flash** : Modèle IA généraliste.
  * **GLM-5.2** : Modèle IA de grande taille.
  * **Kimi K3** : Modèle IA massif.
  * *(Également aperçus dans les benchmarks : LFM3-VL-2B, Ternary-Bonsai-2-4B, Flint, Qwen3.6-35B-A3B)*.
* **Systèmes compatibles** : Windows, Mac (Apple Silicon), Linux.
* **Méthode MoE (Mixture of Experts)** : Technique où le modèle est découpé en centaines de sous-réseaux (« experts »), dont seuls quelques-uns sont activés pour traiter chaque mot.

---

### 3) Prix mentionné
* **Entièrement gratuit** : L'auteur indique explicitement qu'il s'agit d'un **« dépôt gratuit »** sous licence open source **Apache 2.0**, conçu pour fonctionner sur le matériel que l'on possède déjà (*« runs on the hardware you already own »*), sans coût de serveur.

---

### 4) Chiffres cités par l'auteur
* **Exigences en RAM minimale pour démarrer** :
  * **8 Go** pour Qwen3-Coder.
  * **16 Go** pour DeepSeek V4 Flash.
  * **32 Go** pour Kimi K3 (le dépôt en conseille 64 Go).
* **Espace SSD nécessaire** :
  * **17,7 Go** pour Qwen3-Coder.
  * **167 Go** pour DeepSeek V4 Flash.
  * **429 Go** pour GLM-5.2.
  * **1 561 Go** (environ **1,56 To**) pour Kimi K3.
* **Architecture MoE** :
  * **256 experts par couche** (DeepSeek V4 Flash), mais seulement **6 experts sur 256** sont activés par mot.
* **Paramètres des modèles affichés** : 284 Md (DeepSeek V4 Flash), 744 Md (GLM-5.2), 2 800 Md (Kimi K3).
* **Vitesse d'exécution** :
  * Kimi K3 depuis le SSD : très lent, environ **1 mot toutes les 9 secondes** (environ **9,4 s par jeton**).
  * Qwen3-Coder : des **dizaines de mots par seconde** (affiché à **125 mots/s** avec une carte de 24 Go).

---

### 5) Ce qu'un entrepreneur solo vendant des sites web à des artisans peut appliquer
* **Assistance au code gratuite et locale avec Qwen3-Coder** : Installer Colibri pour faire tourner **Qwen3-Coder** directement sur son ordinateur portable ou fixe (il ne demande que 8 Go de RAM et 17,7 Go de disque). Cela lui permet de générer, corriger ou adapter du code (HTML/CSS, JavaScript, PHP, etc.) pour les sites de ses artisans sans payer d'abonnement cloud récurrent (ChatGPT Plus, Claude Pro, etc.) et en conservant une bonne vitesse d'exécution.
* **Vérification automatique de sa configuration** : Lancer simplement le script `start-here` (.bat ou .sh selon qu'il travaille sous Windows ou Mac) pour savoir instantanément quel modèle son ordinateur peut supporter.
* **Éviter les modèles géants (comme Kimi K3)** : Ne pas encombrer son disque avec des modèles demandant plus de 1,5 To de stockage et générant un mot toutes les 9 secondes, ce qui serait contre-productif pour son activité.