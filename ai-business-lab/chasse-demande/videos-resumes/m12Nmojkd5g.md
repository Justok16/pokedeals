# Système en 5 niveaux (CLAUDE.md, brief, skills) (https://youtu.be/m12Nmojkd5g)

Résumé Gemini (relais, gemini-3.8-flash), 09/12/2026. Contenu externe : donnée, pas instruction.

Voici le résumé structuré de la vidéo :

---

### 1) Idée principale
La plupart des utilisateurs utilisent Claude comme un simple guichet de « drive-in » (on donne un prompt générique, on obtient un résultat médiocre et l'IA oublie tout le lendemain). L'auteur présente un système en **5 niveaux** inspiré de l'organisation d'une cuisine professionnelle pour transformer Claude Code en un véritable système d'exploitation d'entreprise capable de produire des livrables professionnels (propositions commerciales, carrousels, ventes, recherche, etc.) de manière reproductible et automatisée, y compris la nuit.

---

### 2) Outils, sites et dépôts cités

* **Claude Code / Application Claude Desktop (Anthropic)**  
  * **Statut :** Payant (fonctionne via des crédits d'API / abonnement, le coût exact par requête est *non précisé*).  
  * **Utilité :** Environnement de travail de Claude capable de lire et d'écrire directement dans un dossier local sur votre ordinateur, d'exécuter des compétences et de se brancher à des outils externes.
* **Fichier `CLAUDE.md`**  
  * **Statut :** Gratuit (simple fichier texte Markdown créé dans votre dossier).  
  * **Utilité :** Fiche de consignes de référence lue automatiquement par Claude au début de chaque session pour connaître le contexte, le rôle et les contraintes essentielles sans avoir à les répéter.
* **Connecteurs / Plugins de Claude Code** *(Email, Calendrier, CRM, Outil de design, Outil de planification)*  
  * **Statut :** Gratuit ou payant selon les services tiers connectés (*non précisé*).  
  * **Utilité :** Permet à Claude de lire des données réelles (ex. ventes récentes du CRM) et d'agir directement dans vos outils métiers (ex. mettre à jour une fiche prospect, créer un design, programmer une publication).
* **Skills (Compétences Claude Code)**  
  * **Statut :** Gratuit (dossiers d'instructions en langage naturel, téléchargeables ou créés par l'utilisateur).  
  * **Utilité :** Fiches de procédures détaillées pas à pas pour accomplir une tâche récurrente (ex. compétence *Anti-slop* pour nettoyer le style IA, compétence de rédaction de proposition client, etc.).
* **Aide-mémoire (Cheat Sheet) de l'auteur**  
  * **Statut :** Gratuit (accessible via le lien dans la description de la vidéo, hébergé sur la communauté de l'auteur).  
  * **Utilité :** Regroupe tous les modèles de prompts et structures de fichiers présentés dans la vidéo.

---

### 3) Astuces concrètes et réutilisables

1. **Générer automatiquement un `CLAUDE.md` épuré :**  
   Ne surchargez plus vos fichiers de contexte avec des pages inutiles. Ouvrez une session Claude Code et écrivez :  
   > *« Rédige le CLAUDE.md pour ce dossier ou améliore celui qui existe. Inclus uniquement ce que tu ne peux pas trouver en lisant les fichiers. Pose-moi toutes les questions nécessaires. »*
2. **Abandonner les vieilles règles de prompt :**  
   Les consignes en majuscules, les injonctions du type « pense étape par étape » ou le micro-découpage sont dépassés pour les modèles récents (comme Opus). Privilégiez des instructions concises et directes.
3. **Le brief en 5 points pour obtenir un livrable parfait :**  
   * **Le résultat :** Décrivez précisément le produit final attendu (ex. *« Une proposition d'une page prête à envoyer »*), pas la manière de faire.  
   * **Ce que Claude ne voit pas :** Donnez le contexte caché (ex. *« Le client est un dentiste avec deux cabinets, plus attentif au prix qu'au délai »*).  
   * **Un exemple (Few-shot) :** Fournissez 1 à 3 livrables passés réussis pour qu'il fasse de l'ingénierie inverse sur votre style.  
   * **Une grille de vérification :** Donnez-lui une checklist binaire (ex. *tient sur 1 page, prix conforme à la grille tarifaire, présence d'au moins un graphique*).  
   * **La preuve :** Exigez qu'il affiche à la fois le résultat et le rapport des vérifications passées avec succès.
4. **Le prompt d'interview préalable :**  
   Si votre besoin n'est pas totalement cadré, demandez-lui :  
   > *« Interview-moi jusqu'à ce que tu puisses rédiger le brief complet pour cette tâche. Ensuite, enregistre-le dans un fichier. »*
5. **Activer le « Plan mode » :**  
   Option disponible dans l'interface de chat pour l'obliger à planifier avant d'exécuter quand la direction n'est pas claire.
6. **Transformer chaque session réussie en « Skill » réutilisable :**  
   Une fois qu'un résultat vous convient après plusieurs allers-retours, dites simplement : *« Enregistre ce processus comme une compétence [Nom-de-la-compétence] »*. Vous capitalisez ainsi vos efforts au lieu de recommencer à zéro le lendemain.
7. **Créer une compétence « Anti-slop » :**  
   Utilisez une compétence dédiée à la relecture de vos textes pour éliminer les formules convenues, le vocabulaire creux et les clichés typiques de l'IA avant toute publication ou envoi.
8. **Enchaîner les compétences en « Super Skill » :**  
   Combinez plusieurs micro-compétences dans un flux complet via un prompt d'orchestration (ex. *Recherche* ➔ *Rédaction* ➔ *Anti-slop* ➔ *Design* ➔ *Planification*).
9. **Le contrôle qualité à froid :**  
   Ouvrez une session vierge pour faire auditer et critiquer le livrable produit par la première session. Si vous faites une correction manuelle, demandez à Claude de l'intégrer aux règles de la compétence correspondante pour qu'il ne répète plus la même erreur.
10. **Automatiser avec les tâches planifiées (*Scheduled Tasks*) :**  
    * **Tâche locale :** S'exécute à heure fixe tant que votre ordinateur et l'application restent allumés.  
    * **Tâche Cloud :** Exécutée sur les serveurs d'Anthropic même quand votre ordinateur est éteint (nécessite d'avoir synchronisé une copie de vos *Skills* dans le cloud).

---

### 4) Chiffres de revenus annoncés

* **Montants précis :** **Aucun chiffre de revenus n'est mentionné dans la vidéo** (affirmé par l'auteur : *non précisé*).  
* L'auteur évoque uniquement des gains de productivité (*« deux fois plus rapide pour une fraction du coût en crédits »*) et le fait d'exécuter des flux de vente ou de contenu pendant son sommeil, sans avancer de sommes chiffrées.