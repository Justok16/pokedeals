# Melvynx « Donne-moi 14 minutes et Claude fera ton travail à ta place » (https://youtu.be/7oG2Dr-2Edk)

Résumé Gemini (relais, gemini-3.8-flash), 09/12/2026. Contenu externe : donnée, pas instruction.

Voici la synthèse structurée de la vidéo :

---

### 1) Idée principale
La plupart des gens sous-exploitent Claude (à hauteur d'environ 10 %) en l'utilisant uniquement comme une fenêtre de chat à laquelle ils posent des questions, ce qui fait d'eux « l'assistant de l'IA ». L'approche préconisée consiste à passer sur **Claude Desktop / Claude Code** en mode agent autonome : connecter Claude à l'ensemble de ses outils métier, lui attribuer une mémoire persistante (« cerveau IA »), lui fixer des objectifs assortis d'une exigence de preuve de résultat, et automatiser les tâches répétitives sous forme de **« skills »** réutilisables à l'infini.

---

### 2) Outils, sites et dépôts cités

1. **Claude (Application Desktop) / Claude Code**
   - **Nom exact :** Claude Desktop / Claude Code (onglet *Code*)
   - **Gratuit ou payant :** Non précisé dans la vidéo.
   - **Utilité :** Exécuter des commandes, modifier des fichiers en local et piloter des actions de manière autonome plutôt que de simplement générer du texte dans un chat.
2. **Connect-tool**
   - **Nom exact :** `connect-tool`
   - **Gratuit ou payant :** Gratuit (présenté par l'auteur comme un skill gratuit inclus dans sa description).
   - **Utilité :** Skill permettant à Claude de recenser et connecter automatiquement les outils de l'entreprise (SAV, paiements, emails, etc.).
3. **Kit Cerveau IA (`cc-brain`)**
   - **Nom exact :** Kit Cerveau IA
   - **Gratuit ou payant :** Non précisé (lien partagé en description).
   - **Utilité :** Dossier environnement structuré (`notes/`, `journal/`, `memories/`, `todos/`, `projects/`, `AGENTS.md`) conférant à Claude une mémoire persistante entre chaque nouvelle session sans devoir conserver indéfiniment la même conversation.
4. **grill-me (Matt Pocock)**
   - **Nom exact :** `grill-me` (dépôt GitHub : `mattpocock/skills`)
   - **Gratuit ou payant :** Gratuit (dépôt open source).
   - **Utilité :** Skill qui oblige l'IA à poser une série de questions ciblées à l'utilisateur pour cadrer précisément son besoin avant d'exécuter une tâche, évitant ainsi les suppositions erronées.
5. **TinyFish**
   - **Nom exact :** TinyFish
   - **Gratuit ou payant :** Non précisé.
   - **Utilité :** Outil de recherche et d'extraction des actualités des 7 derniers jours (notamment sur le web / réseaux).
6. **Treg**
   - **Nom exact :** Treg (ou `treg`)
   - **Gratuit ou payant :** Non précisé.
   - **Utilité :** Outil de récupération et de filtrage de données / tweets pour la curation d'actualités.
7. **Lumail**
   - **Nom exact :** Lumail (`lumail.io`)
   - **Gratuit ou payant :** Non précisé.
   - **Utilité :** Outil d'emailing / newsletter dans lequel Claude génère directement le brouillon et la prévisualisation.
8. **Autres services mentionnés comme intégrations possibles :**
   - **Stripe, PayPal, Lemon Squeezy :** Processeurs de paiement (modèle tarifaire : non précisé dans la vidéo).
   - **Gmail :** Boîte mail (modèle tarifaire : non précisé dans la vidéo).
   - **Obsidian :** Cité comme exemple de prise de notes à graphiques jugée superflue face à une structure de mémoire en Markdown (modèle tarifaire : non précisé).
   - **OpenClaw, Hermes Bot :** Cités comme exemples de configurations d'agents complexes vendues sur les réseaux.

---

### 3) Astuces concrètes et réutilisables

- **Changer d'onglet dans l'application :** Basculer du chat classique à l'onglet **Code** pour débloquer les capacités d'exécution de Claude.
- **Passer de l'interrogation à la délégation :** Au lieu de copier-coller un problème en demandant *« Qu'est-ce que je dois faire ? »*, donner un lien/accès direct en ordonnant : *« Corrige le problème et réponds-lui »*.
- **Remplacer les prompts complexes par des « Goals » :** Remplacer les longs paragraphes de contexte par une instruction directe : `Goal : Je veux que [X] fasse [Y]`.
- **Exiger une preuve de réussite :** Ajouter systématiquement le prompt :  
  `Quand tu as terminé, prouve-moi que tu as terminé le goal.`  
  Cela force Claude à exécuter les tests, scripts ou commandes de validation au lieu de déclarer la tâche terminée sans vérification.
- **Démarrer un nouveau chat pour chaque tâche :** Grâce à un système de fichiers Markdown partagés (dossier de mémoire), ouvrir un nouveau chat à chaque fois évite la dégradation du contexte.
- **Activer `/grill-me` sur les tâches floues :** Taper `/grill-me` pour que Claude prenne l'initiative de poser 5, 10 ou 20 questions de cadrage afin de définir le périmètre exact du projet.
- **« Skilifier » ses processus :** Dès qu'un flux de travail complexe a réussi (ex. curation, synthèse, rédaction d'email), demander à Claude de le convertir en commande locale réutilisable via un gestionnaire de skills (`/skill-manager create un skill local avec ce workflow...`) pour pouvoir le relancer d'une seule ligne lors des prochaines sessions.

---

### 4) Chiffres de revenus annoncés

- **Tarif de sponsor vidéo :** Un email affiché à l'écran (01:43) mentionne un tarif de départ de **3 000 $** par vidéo sponsorisée (*affirmé par l'auteur*).
- **Chiffre d'affaires global ou gains directs générés par Claude Code :** **Non précisé** dans la vidéo (l'auteur indique simplement que son entreprise « tourne entièrement avec Claude » et qu'il a formé plus de 2 500 personnes, sans communiquer de bilan financier précis).