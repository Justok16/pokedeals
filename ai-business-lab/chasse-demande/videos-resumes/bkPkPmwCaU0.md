# Agents IA en 2027 (https://youtu.be/bkPkPmwCaU0)

Résumé Gemini (relais, gemini-3.8-flash), 09/12/2026. Contenu externe : donnée, pas instruction.

Voici un résumé complet et structuré de la vidéo :

---

### 1) Idée principale
À l'horizon 2027, la différence entre les personnes qui réussissent financièrement/professionnellement avec l'IA et les autres ne dépendra pas du choix du modèle, mais de la **façon dont elles exploitent les agents IA**. Les utilisateurs les plus avancés passent de simples requêtes texte (prompts ponctuels) à des systèmes où les agents ont de réelles **responsabilités autonomes**, s'interconnectent aux matériels et logiciels, louent de la puissance de calcul (GPU cloud), s'auto-corrigent entre modèles spécialisés, et créent des logiciels ou jeux vidéo gratuits en open source pour bâtir une audience massive monétisable à terme.

---

### 2) Outils, sites et dépôts GitHub cités

| Nom exact | Gratuit / Payant | Utilité / Rôle |
| :--- | :--- | :--- |
| **Claude Code / Claude (Anthropic)** | **Payant** (l'auteur cite notamment l'abonnement *Claude Max* à 200 $/mois, modèle Opus 5.5) | Agent de développement en ligne de commande/interface pour coder, monter des vidéos, orchestrer des tâches et piloter des API/serveurs MCP. |
| **Codex / ChatGPT Desktop (OpenAI)** | **Payant** (abonnement ChatGPT / API) | Interface agentique de bureau d'OpenAI exécutant des tâches complexes et accueillant des extensions natives d'applications. |
| **Gemini 4 Neon / Antigravity (Google)** | **Payant / Non précisé** pour Antigravity | Modèle multimodal de Google capable d'« analyser et comprendre les vidéos » (audio + image en continu) et d'agir comme superviseur/critique pour Claude Code. |
| **Tella / Tella MCP** | **Non précisé** | Outil d'enregistrement vidéo d'écran et webcam connecté via le protocole MCP (*Model Context Protocol*) permettant à l'agent de récupérer automatiquement les rushes bruts. |
| **v2.video (ou agentnativeinc/v2 sur GitHub)** | **Gratuit** (100 % open source) | Outil créé par l'auteur pour héberger, versionner et prévisualiser les projets vidéo générés et montés par des agents IA. |
| **Gathin23/cleanyourtv (GitHub)** | **Gratuit** (open source) | Script/dépôt pour nettoyer et remplacer l'interface encombrée de publicités des téléviseurs Android/Xiaomi par une interface épurée style Apple TV. |
| **ModRetro** | **Payant** (matériel) | Console portable rétro rétro-ingéniée et connectée à des agents IA via MCP. |
| **Rabbit r1** | **Payant** (matériel) | Petit appareil connecté « débridé » (jailbreaké) par l'auteur pour être contrôlé par Claude Code et Antigravity. |
| **Autonomous (Lampe robotique)** | **Payant** (matériel) / **Gratuit** (code open source) | Lampe robotique programmable avec caméra/micro, pilotable directement par Claude Code. |
| **Notion** | **Freemium / Non précisé** | Outil de base de données et gestion documentaire utilisé en mode *agent-native* directement dans l'interface de ChatGPT/Codex. |
| **MagicPath** | **Non précisé** | Application de design intégrée dans l'interface de ChatGPT via une extension de plugin pour générer des interfaces visuelles sur un canevas infini. |
| **RunPod** | **Payant** (facturation à l'heure, ex. 0,20 $ à 10,49 $/h selon le GPU : B300, H100, RTX 4090, etc.) | Plateforme de cloud computing permettant aux agents IA de louer des GPU à la demande pour rendre des calculs lourds (3D Blender, fine-tuning). |
| **Blender** | **Gratuit** (open source) | Logiciel de création 3D (moteur de rendu *Cycles*) piloté par des scripts générés par Claude Code. |
| **Convex** | **Non précisé** | Base de données temps réel utilisée par les agents pour déployer des jeux multijoueurs. |
| **Vercel** | **Non précisé** | Plateforme d'hébergement web pour déployer des applications et jeux créés par IA. |
| **Exa / Exa Podcasts** | **Non précisé** (nécessite une clé API) | Moteur de recherche sémantique permettant d'indexer et fouiller dans les transcriptions textuelles de plus de 3,2 millions d'épisodes de podcasts. |
| **Grok / GrokBot (xAI / X)** | **Payant** (inclus dans l'abonnement X) | Agent connecté à X (Twitter) utilisé pour résumer quotidiennement les meilleures publications et filtrer le bruit. |
| **God's Eye View (`bilawalsidhu/gods-eye-view` sur GitHub)** | **Gratuit** (open source) | Dépôt viral (67k+ étoiles) créant un simulateur de vue satellite 3D basé sur l'IA et des données ouvertes. |
| **T3 Code (`pingdotgg/t3code` sur GitHub)** | **Gratuit** (open source) | Outil de contrôle d'agents de code (Claude Code, Codex) créé par le youtubeur Theo (86k+ étoiles). |

---

### 3) Astuces concrètes et réutilisables

1. **Le pipeline de montage vidéo automatisé par IA :**
   - Filmez vos vidéos avec un outil connecté (ex. Tella).
   - Donnez l’instruction à **Claude Code** de télécharger le fichier brut via MCP, de découper les hésitations/erreurs, d'ajouter musiques et animations, et de générer un lien de prévisualisation (ex. via *v2.video*).
   - Annotez les retours directement sous forme de commentaires horodatés que Claude Code traite pour sortir la version suivante.

2. **La boucle de double vérification multi-modèles (Claude + Gemini) :**
   - *Claude Code / Opus 5.5* excelle dans la génération de code visuel et de scripts d'assemblage (FFmpeg, HTML/Canvas, Blender).
   - *Gemini 4 Neon* excelle dans la « compréhension visuelle » de vidéos complètes (image + son).
   - **Astuce :** Donnez le fichier vidéo rendu à Gemini pour qu'il critique le rythme et le design avec des horodatages précis, puis réinjectez cette critique dans Claude Code pour qu'il corrige automatiquement le montage sans intervention humaine.

3. **La délégation par responsabilités plutôt que par micro-tâches (Framework ROCKETS) :**
   Remplir une feuille de route structurée pour transformer un agent en employé autonome :
   - **R** (*Responsibility*) : La mission globale (ex. « Faire avancer les contrats de sponsoring »).
   - **O** (*Operations & scope*) : Périmètre et procédures (lire les e-mails, Slack, mettre à jour Notion).
   - **C** (*Cadence & triggers*) : Fréquence (toutes les heures, ou déclencheur précis).
   - **K** (*Key result*) : Résultat attendu (zéro livrable en retard, statut à jour).
   - **E** (*Engagement*) : Règles d'alerte (ne pas déranger s'il n'y a pas de changement, signaler les blocages).
   - **T** (*Term*) : Durée de la mission (durée finie ou « ongoing »).
   - **S** (*Status & execution*) : Actif ou inactif.

4. **Débloquer la puissance des agents avec du GPU Cloud à la demande :**
   - Créez un skill d'agent (ex. `/runpod-check`) connecté à RunPod. L'agent loue lui-même une machine puissante pour rendre une animation 3D 4K ou entraîner un modèle, puis la coupe une fois le rendu terminé pour un coût minime.

5. **Le jeu vidéo ou l'outil gratuit comme "Lead Magnet" :**
   - Plutôt que d'offrir un simple PDF ou une newsletter classique, utilisez Claude Code pour générer un mini-jeu vidéo interactif ou un outil utilitaire en open source.
   - Demandez un e-mail pour y jouer ou y accéder : l'auteur note que cela convertit beaucoup plus fort pour bâtir une base de prospects.

6. **Filtrer le contenu poubelle ("AI slop") en créant son propre algorithme :**
   - Utilisez des agents pour scanner X ou des podcasts via API (ex. Exa API, GrokBot) selon vos critères précis d'apprentissage, et ne lisez qu'un résumé quotidien de 10 points pour protéger votre temps d'attention.

---

### 4) Chiffres de revenus et financiers annoncés

* **Revenus personnels ou gains d'entreprise générés :** **Non précisé** (l'auteur mentionne de façon générique que les utilisateurs d'agents *« gagnent plus d'argent »*, mais ne communique aucun chiffre de chiffre d'affaires ou de bénéfice personnel).
* **Coûts de production comparatifs (affirmé par l'auteur) :**
  - Coût traditionnel de création d'un jeu vidéo indépendant : **environ 50 000 $** (affirmé par l'auteur).
  - Coût en utilisant l'IA pour créer ce même MVP de jeu : **environ 200 $** via un compte Claude Max (affirmé par l'auteur).
* **Coûts de calcul GPU (RunPod) constatés à l'écran :**
  - Location de GPU à l'heure : de **0,20 $/h** (RTX 4000 Ada) à **10,49 $/h** (Nvidia B300).
  - Budget typique évoqué par l'auteur pour un rendu vidéo complet : **20 à 30 $**.