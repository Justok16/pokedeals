# Q6baPMPJZyo — « Google a fait passer un examen à Claude »

- Auteur : TechUnlocked ; lien : https://youtu.be/Q6baPMPJZyo
- Envoyée par l'utilisateur ; résumée le 29/11/2026 par Gemini (via le relais, modèle gemini-3.5-flash)
- Les chiffres ci-dessous sont « affirmés par l'auteur », non vérifiés.

## Tri pour DIG16 (29/11)

Déjà connu et appliqué : Modern Web Guidance (GoogleChrome/modern-web-guidance, Apache 2.0) est en réserve depuis le 22/11 et le scan a été passé sur dig16.fr le 22/11 (2 points corrigés). Nouveau passage tenté le 29/11 : refusé par la protection automatique de la session (téléchargement et exécution d'un paquet externe) ; à relancer seulement avec l'accord de l'utilisateur, ou sur son PC. Chiffres 54 % → 94 % : affirmés par l'auteur, non vérifiés.

## Résumé (Gemini)

Voici le résumé détaillé de la vidéo :

---

### 1) Idée principale
Les agents IA de codage comme **Claude Code** ont tendance à générer du code web obsolète (plus lourd, plus lent, peu accessible) car ils ont été entraînés sur de vieux projets. Pour résoudre ce problème, Google, Microsoft, Mozilla et MDN se sont associés pour créer **Modern Web Guidance**, un outil gratuit qui analyse et modernise automatiquement le code web généré par l'IA, faisant passer le taux de réussite des tests techniques de **54 % à 94 %**.

---

### 2) Outils, sites et dépôts GitHub cités

*   **Claude Code (Anthropic)**
    *   **Statut :** Non précisé (gratuit/payant dans la vidéo).
    *   **À quoi il sert :** Agent de développement IA utilisé pour écrire et modifier du code.
*   **Modern Web Guidance** (`googlechrome/modern-web-guidance`)
    *   **Statut :** Gratuit (open source, licence Apache 2.0).
    *   **À quoi il sert :** Dépôt GitHub / skill CLI créé par Google Chrome, Microsoft (Edge), Mozilla (Firefox) et MDN. Il scanne le code source pour repérer les pratiques/API obsolètes et fournit à l'IA les alternatives modernes (performance, accessibilité clavier/ARIA, réactivité).
*   **MDN (Mozilla Developer Network)**
    *   **Statut :** Gratuit.
    *   **À quoi il sert :** Base de documentation de référence ("bible des développeurs web") partenaire du projet.
*   **GitHub**
    *   **Statut :** Gratuit / Freemium.
    *   **À quoi il sert :** Plateforme d'hébergement du code où se trouve le projet (qui compte plus de 26 000 étoiles sur la vidéo).

---

### 3) Astuces concrètes et réutilisables

1.  **Scanner et moderniser son code via CLI :**
    *   Exécuter la commande dédiée (ex. `npx modern-web-guidance@latest legacy-scan .`) dans le terminal du projet.
2.  **Corriger l'accessibilité et la performance sans effort :**
    *   Laisser l'outil identifier les composants obsolètes (menus déroulants, formulaires, gestion du clavier) et laisser Claude appliquer les correctifs modernes automatiquement.
3.  **Livrer des sites web de meilleure qualité à ses clients :**
    *   Utiliser ce plugin pour s'assurer que le code généré par l'IA respecte les normes actuelles (sites plus rapides, mieux référencés et accessibles aux normes PMR/clavier), augmentant ainsi la valeur perçue du service vendu.

---

### 4) Chiffres de revenus annoncés
*   **Chiffres de revenus :** **Non précisé** *(l'auteur ne mentionne aucun chiffre d'affaires ou revenu financier dans cette vidéo)*.
*   **Statistiques de performance citées par l'auteur (affirmé par l'auteur) :**
    *   Taux de réussite de Claude Code aux tests web : passe de **54 %** (sans l'outil) à **94 %** (avec l'outil).
    *   Score sur le test d'accessibilité/menu : passe de **0/25** à **25/25**.
