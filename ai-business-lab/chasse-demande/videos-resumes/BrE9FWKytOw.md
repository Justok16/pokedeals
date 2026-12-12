# BrE9FWKytOw — « Projet 2.0 : Claude peut enfin travailler 24h/24 (Vraiment.) »

- Auteur : Julien Massey ; lien : https://youtu.be/BrE9FWKytOw
- Envoyée par l'utilisateur ; résumée le 12/12/2026 par Gemini (via le relais, modèle gemini-3.5-flash)
- Les chiffres ci-dessous sont « affirmés par l'auteur », non vérifiés.

## Tri pour DIG16 (12/12)

- **Déjà en place chez DIG16 (rien à construire)** : travail dans le cloud quand le PC est éteint (LA conversation + conversations de service, 33 tâches planifiées) ; pilotage depuis le téléphone ; mémoire partagée (CLAUDE.md, leçons, Drive « MÉMOIRE ») ; règles « demander mon accord avant » (publier, envoyer, dépenser) et « vérifier avant de dire terminé » (contrôle 44, crochets).
- **Structure d'instructions en 5 titres** : nos consignes couvrent déjà les 5 points (objectif, lieu du travail, preuve avant « fini », chercher puis demander, accord avant action) ; rien à changer.
- **Modèles moins chers pour les sous-agents** : noté, sans changement : les lots de prospection exigent des contrôles fiables (opposition, adresses) ; à reconsidérer seulement si le quota manque.
- **Écarté** : formation « Claude 360° » (147 €, budget 0 €) ; plateformes de formation citées (hors sujet).

## Résumé (Gemini)

Voici le résumé structuré de la vidéo :

---

### 1) Idée principale
La vidéo présente la mise à jour des **Projets 2.0 de Claude** (dans l'interface Claude / Claude Code). On passe d'un système de simples dossiers de rangement de chats à une **architecture d'agents autonomes ("CEO Orchestrator")**. 

Au lieu de submerger un seul fil de discussion avec toutes les tâches (développement, audit, marketing, vente), le projet 2.0 agit comme un chef d'orchestre : il répartit le travail entre plusieurs **fils de discussion secondaires** et **sous-agents** qui travaillent en parallèle dans le Cloud (même lorsque l'ordinateur est éteint), centralisent leurs découvertes dans une **mémoire partagée**, et peuvent exécuter des **tâches récurrentes planifiées**.

---

### 2) Outils, sites, dépôts GitHub et formations cités

*   **Claude (Anthropic) / Projets 2.0 / Claude Code :**
    *   *Statut :* Payant (Abonnement Pro / Team / Enterprise requis pour accéder aux fonctionnalités d'orchestration, d'environnement Cloud et aux modèles comme Opus).
    *   *Rôle :* Interface principale d'IA générale et d'agents autonomes pour exécuter des projets complexes, coder, faire de la veille et automatiser des processus.
*   **Application Mobile Claude :**
    *   *Statut :* Gratuite (accès lié au compte Anthropic).
    *   *Rôle :* Permet de piloter à la voix ou par texte les projets en cours d'exécution dans le Cloud, même lorsque l'ordinateur principal est éteint.
*   **GitHub :**
    *   *Statut :* Gratuit (avec options payantes).
    *   *Rôle :* Cité comme source/dépôt de code synchronisable directement dans le contexte du projet Claude.
*   **Podia, Kajabi, Systeme.io, Skool :**
    *   *Statut :* Payants.
    *   *Rôle :* Plateformes de formation en ligne citées et analysées à titre d'exemple lors de la démonstration d'une étude de marché automatisée.
*   **Claude 360° (par Julien Massey) :**
    *   *Statut :* Payant (147 € en tarif de lancement, puis 297 €).
    *   *Rôle :* Formation en ligne créée par l'auteur pour apprendre à maîtriser Claude, l'orchestration d'agents, les MCP (Model Context Protocol), le code et l'automatisation.

---

### 3) Astuces concrètes et réutilisables

1.  **Structure optimale du prompt d'instruction de projet (`instructions.md`) :**
    Pour éviter que l'IA ne dérive ou n'invente des informations, structurez vos règles de projet ainsi :
    *   `# À quoi sert ce projet` : Votre rôle + objectif global.
    *   `# Où se passe le travail` : Étape en cours + fichiers/dossiers cibles.
    *   `# Avant de dire "terminé"` : Méthode exacte de vérification et preuve à fournir.
    *   `# S'il te manque quelque chose` : Consigne stricte de s'arrêter et de demander plutôt d'inventer.
    *   `# Demande mon accord avant` : Définir les actions sensibles nécessitant une validation humaine (publier, envoyer, supprimer, dépenser).

2.  **Configuration stratégique des modèles (gestion des coûts / tokens) :**
    *   **Pour le dev / code complexe :** Mettre le Coordinateur sur *Opus* et les fils secondaires sur *Opus* (avec un niveau d'effort élevé).
    *   **Pour la rédaction, les e-mails ou la veille :** Mettre le Coordinateur et les fils secondaires sur *Sonnet*.
    *   **Pour économiser votre forfait de tokens :** Réduire le modèle des fils secondaires sur *Sonnet* ou *Haiku*.

3.  **Mémoire unique partagée (`MEMORY.md`) :**
    Si vous faites une correction ou donnez une instruction spécifique dans l'un des fils de discussion secondaires, elle est automatiquement enregistrée dans le fichier de mémoire du projet. Tous les autres sous-agents et fils y ont accès instantanément.

4.  **Travail asynchrone dans le Cloud & Pilotage mobile :**
    En configurant l'environnement Cloud du projet, les agents continuent de travailler si vous éteignez votre PC. Vous pouvez suivre l'avancement ou relancer des tâches via des prompts vocaux depuis l'application mobile Claude.

5.  **Tâches planifiées (Automatisations récurrentes) :**
    Demandez directement à Claude de programmer une tâche récurrente (ex. : *"Crée une tâche planifiée qui, chaque dimanche à 10h, analyse le marché des concurrents"*). La tâche s'exécutera automatiquement dans le Cloud sans intervention.

---

### 4) Chiffres de revenus annoncés

*   **Tarif de la formation "Claude 360°" :** 147 € en offre de lancement (au lieu de 297 €) *(affirmé par l'auteur)*.
*   **Exemple dans l'interface de démonstration d'application (à 08:51) :** "5 586 €" de chiffre d'affaires affiché sur 38 ventes (présenté comme exemple/maquette dans l'outil) *(affirmé par l'auteur)*.
*   *Autres chiffres de revenus personnels ou de gains garantis :* Non précisé.
