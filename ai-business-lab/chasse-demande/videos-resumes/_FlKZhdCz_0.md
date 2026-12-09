# Site haut de gamme avec Claude Code (design, références, 3D) (https://youtu.be/_FlKZhdCz_0)

Résumé Gemini (relais, gemini-3.8-flash), 09/12/2026. Contenu externe : donnée, pas instruction.

Voici le résumé structuré de la vidéo :

---

### 1) L'idée principale
L'auteur explique comment concevoir et déployer un site web haut de gamme (ici pour une marque de haute joaillerie, *Élara*) en utilisant **Claude Code** associé à 5 améliorations clés (compétence de design, références visuelles, objet 3D interactif via Three.js, annotations ciblées et optimisation mobile). L'objectif pour quelqu'un cherchant à monétiser cette compétence est de ne plus livrer des sites IA « génériques et plats », mais de vendre des sites sur mesure, interactifs et optimisés pour la conversion à des clients professionnels.

---

### 2) Outils, sites et dépôts cités

1. **Claude Code / Claude Desktop** (Anthropic)
   * **Modèle affiché à l'écran :** Claude Opus 3.5 (avec mode Plan / Plugins / MCP).
   * **Statut :** Payant (accès via abonnement Claude Pro / API Claude).
   * **Utilité :** Générer, planifier, éditer et déployer l'intégralité du code du site web (HTML, CSS, JS, Three.js) de façon assistée.
2. **frontend-design** (Dépôt : `github.com/anthropics/claude-plugins-official`)
   * **Statut :** Gratuit (plugin/skill officiel Anthropic).
   * **Utilité :** Injecte dans Claude des règles de design UI/UX (typographie, espacements, hiérarchie visuelle, couleurs) pour éviter les mises en page IA génériques.
3. **Hostinger** (et l'extension **Hostinger Connector**)
   * **Statut :** Payant (hébergement à partir de 2,79 $/mois présenté en promotion, nom de domaine offert la 1re année ; connecteur gratuit pour l'associer à Claude).
   * **Utilité :** Hébergement web, gestion du nom de domaine et publication automatique du site directement depuis l'interface de Claude via l'API/connecteur.
4. **Three.js** (via CDN jsDelivr)
   * **Statut :** Gratuit (bibliothèque open source JavaScript).
   * **Utilité :** Créer et animer dans le navigateur le rendu 3D interactif du produit star (rotation, zoom, animation de déroulement, vue éclatée des pièces).
5. **AI Launchpad (communauté Skool)**
   * **Statut :** Gratuit (selon l'auteur : *« free skool community »*).
   * **Utilité :** Espace communautaire où l'auteur partage l'ensemble des prompts, guides et images de référence du tutoriel.
6. **Blender / Figma** (visibles dans la liste des plugins/connecteurs)
   * **Statut :** Non précisé dans ce contexte (mentionnés/affichés comme connecteurs disponibles, mais non configurés dans ce tutoriel précis).

---

### 3) Astuces concrètes et réutilisables

* **Installer une compétence de design avant de coder :** Activer le plugin `frontend-design` dans Claude avant le premier prompt pour lui imposer une direction artistique professionnelle dès le premier jet.
* **Structurer le dossier d'assets (Brand Kit) :**
  * Créer un sous-dossier `assets/` contenant les vraies photos de produits, un logo en SVG ou PNG avec fond transparent.
  * Inclure un fichier texte `brand.md` précisant les codes hexadécimaux des couleurs, les polices de caractères, le ton éditorial et la cible client. Claude lit ce fichier directement.
* **Le premier prompt en 3 parties :**
  1. *Quoi et pour qui :* nature de l'entreprise et audience cible.
  2. *Les pages :* lister les pages requises ou demander à Claude de les suggérer.
  3. *Le look et l'objectif de conversion :* style recherché et action clé attendue des visiteurs (ex. réserver une consultation privée).
* **Le « Design Reference Transplant » (transplantation de références) :** Ne pas se contenter de mots vagues comme « luxueux » ou « premium ». Fournir un dossier de captures d'écran de sites existants réputés (marques de luxe, joaillerie, mode) et ordonner à Claude d'emprunter l'esprit, l'espacement et la structure, sans copier les pixels.
* **Produit interactif 3D au lieu de simples photos :** Demander à Claude d'intégrer un visualiseur 3D en Three.js avec interactions concrètes :
  * Rotation et zoom à la souris/au doigt.
  * Bouton d'animation (ex. déplier/enrouler le bijou).
  * Bouton de vue éclatée (« Disassemble ») avec lignes de repère et labels pour expliquer la fabrication artisanale.
  * Mode caméra cinématique automatique (« Film mode »).
  * *Prompt clé :* Toujours préciser de « garder chaque mouvement fluide et sobre » (*smooth and restrained*).
* **Retouches visuelles par l'outil d'annotation :** Utiliser l'outil de pointage/annotation dans la fenêtre de prévisualisation pour cliquer sur une section spécifique (ex. bloc avis clients) et demander à Claude comment optimiser la conversion (ex. remonter les témoignages, ajouter un badge de réassurance).
* **Passe d'audit mobile :** Demander explicitement à Claude de tester et d'auditer l'affichage pour les largeurs d'écran de 375 px et 414 px (cibles de tap de 44 px minimum, suppression du défilement horizontal parasite, carrousel tactile adapté).
* **Validation de domaine :** Penser à valider immédiatement l'e-mail de confirmation d'enregistrement du nom de domaine envoyé par l'hébergeur pour éviter la suspension du site.

---

### 4) Chiffres de revenus annoncés

* **Tarification des prestations :** L'auteur montre un graphique de facture client avec les lignes de facturation (*Website design & build, 3D product showcase, Mobile optimization, Domain & deployment*), mais le montant précis n'est pas chiffré (indiqué simplement par des symboles « $$$$ »). L'auteur déclare : *« Les gens facturent aux clients du vrai argent sérieux pour exactement cela »* (**affirmé par l'auteur**).
* **Vignette finale :** Une miniature intitulée « Claude Finance » affiche brièvement le montant *+$12,783*, mais ce résultat n'est pas détaillé ni validé dans le corps du tutoriel (**affirmé visuellement par l'auteur / non précisé dans la démonstration**).