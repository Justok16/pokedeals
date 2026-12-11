# iuW6qNhTmyU — « CLAUDE APPS : crée ton studio IA de A à Z »

- Auteur : Henri · ExplorIA ; lien : https://youtu.be/iuW6qNhTmyU
- Envoyée par l'utilisateur ; résumée le 11/12/2026 par Gemini (via le relais, modèle gemini-3.5-flash)
- Les chiffres ci-dessous sont « affirmés par l'auteur », non vérifiés.

## Tri pour DIG16 (11/12)

À REMPLIR

## Résumé (Gemini)

Voici le résumé détaillé de la vidéo, structuré selon vos critères :

---

### 1) Idée principale
L'idée principale de la vidéo est de créer, **sans savoir coder**, une application de bureau sur mesure (baptisée *Studio ExplorIA*) à l'aide de **Claude Code** (Claude Apps) et de la connecter à un moteur de génération d'images et vidéos par IA. L'application permet de générer automatiquement un kit marketing complet (photos produits, affiches, vidéos de démonstration, avis face caméra, films publicitaires longs de 45 secondes) pour une marque. L'opportunité d'affaires consiste à **commercialiser ces studios IA personnalisés ou des services de création de contenu auprès de clients professionnels (modèle d'agence IA)**.

---

### 2) Outils, sites et dépôts GitHub cités

*   **Claude Code / Claude Apps (Anthropic)**
    *   *Gratuit / Payant* : Payant (nécessite l'accès/abonnement à Claude / utilisation API).
    *   *À quoi il sert* : Agent IA qui développe, code, installe et fait évoluer l'application de bureau en temps réel sur Mac à partir de simples consignes données en français.
*   **Higgsfield (et son modèle vidéo HappyWAN)**
    *   *Gratuit / Payant* : Payant (mention d'un essai gratuit de 3 jours sur la version Ultra avec 1 "skill" offert).
    *   *À quoi il sert* : Plateforme d'IA générative visuelle spécialisée dans la création de photos HD et de vidéos de haute qualité (jusqu'en 1080p avec son et voix).
*   **Le Cercle (par ExplorIA)**
    *   *Gratuit / Payant* : Payant (*non précisé explicitement, mais présenté comme un accompagnement privé*).
    *   *À quoi il sert* : Programme d'accompagnement de l'auteur pour apprendre à créer et vendre des prestations ou solutions IA à des entreprises.
*   **ExplorIA / Cockpit IA**
    *   *Gratuit / Payant* : Payant.
    *   *À quoi il sert* : Agence/service B2B de l'auteur proposant le déploiement de studios et d'agents IA personnalisés pour les entreprises.
*   **Skool (Communauté ExplorIA)**
    *   *Gratuit / Payant* : Gratuit.
    *   *À quoi il sert* : Espace communautaire où l'auteur partage gratuitement tous les prompts et ressources utilisés dans la vidéo.
*   **Dépôts GitHub cités** : *Non précisé* (L'auteur utilise des commandes CLI pour installer les connecteurs, mais aucun nom exact de dépôt GitHub public n'est mentionné).

---

### 3) Astuces concrètes et réutilisables

1.  **Connexion simplifiée par MCP (Model Context Protocol)** : Pour lier un outil d'IA externe (comme Higgsfield) à Claude Code, il suffit de copier-coller la ligne de commande de connexion fournie par le site dans Claude. L'IA installe les dépendances et gère la connexion toute seule.
2.  **Création d'un « Brand Kit » (Panneau Ma Marque)** : Fournir une seule fois à l'application les ressources clés d'un client (logo, visuels du produit, photos du magasin, visage du présentateur, extrait vocal de 10 secondes). Cela garantit la cohérence visuelle et vocale de toutes les futures générations d'images et de vidéos.
3.  **Prompt vidéo structuré chronologiquement** : Demander à l'IA de découper le prompt vidéo seconde par seconde (ex. : 0 à 3s, 3 à 7s, 7 à 10s) sous forme de storyboard pour obtenir des mouvements et des actions extrêmement réalistes.
4.  **Fonctionnalité « Retouche » sans repartir de zéro** : Demander à Claude Code d'ajouter un bouton de retouche. L'application conserve les éléments clés (produit, présentateur) et modifie uniquement les éléments demandés (ex. : ajouter du décor de Noël en arrière-plan) avec une vue comparative « Avant / Après ».
5.  **Génération en lot en un clic (« Tout le kit »)** : Programmer un bouton capable d'exécuter en parallèle la création de 4 formats d'images et 6 types de vidéos à partir d'une seule photo produit, puis de ranger tous les fichiers dans une bibliothèque classée par produit.
6.  **Personnalisation de l'interface (UI) pour le client** : Demander à Claude Code de modifier l'apparence, le thème et les couleurs de l'application de bureau pour qu'elle adopte la charte graphique exacte du client final auquel vous la vendez.

---

### 4) Chiffres de revenus et d'impact (affirmé par l'auteur)

*   **Revenus personnels générés par l'auteur** : *Non précisé*.
*   **Coût de production par rapport à un tournage traditionnel** *(affirmé par l'auteur)* :
    *   1 image = 2 crédits
    *   1 vidéo de 10s = 27 crédits
    *   1 retouche vidéo = 58 crédits
    *   1 film complet de 45s = 236 crédits
    *   1 kit complet (4 images + 6 vidéos) = 173 crédits
    *   **Coût total généré pour la démonstration** (~609 crédits) : estimé entre **8,43 € et 24,15 € HT** (selon le tarif d'abonnement), comparé à **plusieurs milliers d'euros par mois** pour une équipe de tournage/montage traditionnelle.
*   **Chiffres d'impact d'exemples clients affichés à l'écran** *(affirmé par l'auteur)* :
    *   Client *MCD Community* : **Chiffre d'affaires multiplié par 2 en 2 mois**.
    *   Client *Jérémy Calnaud (FollaWorks)* : **8 heures gagnées par semaine**.
