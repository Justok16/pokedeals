# HGT2HY4OQrI — « Donne-moi 10 minutes et ton Claude devient bien plus intelligent »

- Auteur : Melvynx ; lien : https://youtu.be/HGT2HY4OQrI
- Envoyée par l'utilisateur ; résumée le 11/12/2026 par Gemini (via le relais, modèle gemini-3.5-flash)
- Les chiffres ci-dessous sont « affirmés par l'auteur », non vérifiés.

## Tri pour DIG16 (11/12)

À REMPLIR

## Résumé (Gemini)

Voici un résumé structuré et complet de la vidéo pour vous aider à optimiser l'utilisation de Claude Code et démultiplier votre productivité.

---

### 1) Idée principale
Les longs prompts ultra-détaillés et rigides (du type *"Tu es un copywriter de classe mondiale avec 20 ans d'expérience..."*) sont désormais obsolètes. Les modèles d'IA récents n'ont plus besoin d'être « babysittés ». Pour rendre Claude extrêmement performant et rentable, la clé ne réside pas dans la rédaction du prompt, mais dans **la qualité de l'environnement auquel l'IA a accès** (votre ordinateur, vos outils, vos fichiers locaux et vos méthodes spécifiques). L'auteur présente une méthode en 7 étapes pour transformer Claude en un agent autonome d'exécution.

---

### 2) Outils, sites et dépôts GitHub cités

*   **Claude Desktop / Claude Code (Application locale)**
    *   *Statut :* Gratuit avec options payantes (abonnements Anthropic).
    *   *Utilité :* Permet à l'IA d'agir directement sur les fichiers et scripts de votre ordinateur, contrairement à la version web de Claude qui ne peut que "réfléchir" sans exécuter d'actions.
*   **Connect-Tool (`/connect-tool`)**
    *   *Statut :* Gratuit (intégré dans le "Kit Cerveau IA" offert par l'auteur).
    *   *Utilité :* Un skill / outil CLI permettant de connecter Claude à plus de 22 applications externes (Notion, Stripe, Gmail, Google Calendar, PostHog, etc.) via la ligne de commande. Il remplace avantageusement les plugins natifs de l'interface qui ont tendance à alourdir le contexte et dégrader l'intelligence de l'IA.
*   **Treg (`treg.to`)**
    *   *Statut :* Gratuit au démarrage ("Start free"), puis payant à l'usage via crédits API.
    *   *Utilité :* Routeur d'API tout-en-un offrant à votre agent un accès direct à plus de 4 300 outils et bases de données de scraping/recherche (SEO, Google Search, Meta Ads, profils social media, extraction de transcripts YouTube/TikTok/Instagram). Cela permet de fournir de la donnée fraîche à Claude pour éviter les réponses génériques.
*   **Skill Anthropic `doctor prompt audit` (`/doctor prompt audit`)**
    *   *Statut :* Gratuit (inclus dans l'environnement Claude Code).
    *   *Utilité :* Analyse vos fichiers d'instructions (`CLAUDE.md`, `AGENTS.md`) pour détecter et supprimer les consignes inutiles, contradictoires ou trop longues.
*   **Obsidian / Vue Graphique (Brain)**
    *   *Statut :* Gratuit.
    *   *Utilité :* Utilisé dans la vidéo pour visualiser le réseau de notes Markdown et la structure du "Cerveau IA" hébergé localement sur la machine.
*   **Kit Cerveau IA (par l'auteur)**
    *   *Statut :* 100 % Gratuit (1er lien en description de la vidéo).
    *   *Utilité :* Modèle de dossier de travail local pré-structuré et scripts d'intégration pour configurer rapidement le système.
*   **Kit Editing IA (par l'auteur)**
    *   *Statut :* 100 % Gratuit (2e lien en description de la vidéo).
    *   *Utilité :* Kit de méthodes et de scripts pour réaliser du montage vidéo automatisé assisté par IA.

---

### 3) Astuces concrètes et réutilisables

1.  **Utiliser l'application locale plutôt que le Web :** Installez Claude sur votre machine pour lui donner la capacité de lancer des scripts, classer des fichiers ou exécuter des tâches en arrière-plan.
2.  **Bannir les plugins natifs de l'interface :** Privilégiez les connexions par CLI ou des outils légers (`connect-tool`) pour éviter d'inonder le contexte de l'IA de consignes inutiles.
3.  **Ajuster le niveau d'effort (*Effort / Thinking Level*) selon la nature de la tâche :**
    *   *Low / Medium :* À utiliser pour des tâches d'exécution pure sans créativité (ex. ranger un dossier Téléchargements, trier des e-mails).
    *   *High / Extra / Max :* À réserver pour les tâches complexes et créatives (ex. rédaction de scripts vidéo, montage, analyse stratégique).
4.  **Fournir de la Data brute pour éviter le « Slop » (le contenu médiocre) :** Par défaut, l'IA génère des réponses correspondant à la moyenne des données d'Internet. Pour obtenir du contenu original et percutant, fournissez-lui vos propres données (transcripts, fichiers CSV/PDF) ou utilisez une API de scraping comme Treg.
5.  **Créer un fichier `CLAUDE.md` ou `AGENTS.md` concis :**
    *   Ce fichier est lu automatiquement au début de chaque session pour donner le cadre de travail à l'IA.
    *   Distinguez les règles globales (`~/.claude/CLAUDE.md`) des règles spécifiques à un projet (fichier local dans le dossier du projet).
    *   Limitez idéalement ce fichier à **moins de 200 lignes** avec des consignes claires et directes.
6.  **Créer des Skills sur-mesure (`SKILL.md`) basés sur vos propres réussites :**
    *   N'installez pas de scripts/prompts génériques trouvés au hasard sur Internet.
    *   Prenez du contenu référent (ex. les transcripts des vidéos d'un créateur reconnu comme EGO), puis demandez à Claude d'analyser le style et d'en générer un fichier de compétences réutilisable (ex. `/skill-manager` ou la consigne *"Crée-moi un skill de style de script pour..."*).

---

### 4) Chiffres de revenus annoncés

*   **Non précisé :** La vidéo se concentre exclusivement sur les workflows techniques, l'architecture des fichiers et l'optimisation de Claude Code. Aucun chiffre de revenu ou de chiffre d'affaires n'est mentionné par l'auteur.
