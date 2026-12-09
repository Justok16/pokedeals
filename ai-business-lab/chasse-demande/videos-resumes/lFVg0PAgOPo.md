# 16 cas d’usage de Claude Code (https://youtu.be/lFVg0PAgOPo)

Résumé Gemini (relais, gemini-3.8-flash), 09/12/2026. Contenu externe : donnée, pas instruction.

Voici le résumé structuré de la vidéo :

---

### 1) Idée principale
La vidéo présente **16 cas d’usage concrets et récents de Claude et Claude Code**, montrant comment des créateurs, ingénieurs et personnes sans bagage technique exploitent l'IA comme agent d'exécution complet. Au-delà de la simple génération de texte ou de code basique, Claude est ici utilisé pour automatiser du montage vidéo de bout en bout, négocier des factures en direct, analyser des milliers d'avis pour créer un produit SaaS/web, rétro-concevoir du firmware, ou développer et publier des applications complètes sans coder.

---

### 2) Outils, sites et dépôts cités

1. **Claude / Claude Code** (Anthropic)
   * **Tarif :** Version gratuite disponible pour Claude / Version payante / API (abonnements Pro/Team, coûts API par token pour Claude Code).
   * **Rôle :** Agent d'exécution de code en ligne de commande, analyse multimodale, automatisation de scripts et d'outils.

2. **Mousepods** (dépôt GitHub : `starman-tech.github.io/Mousepods`)
   * **Tarif :** Gratuit (open-source).
   * **Rôle :** Pilote permettant d'utiliser des AirPods 3 comme souris gyroscopique par suivi des mouvements de tête sous Linux.

3. **Fable 5.2**
   * **Tarif :** Non précisé dans la vidéo.
   * **Rôle :** Outil de développement interactif/génération de code web visuel, utilisé pour créer l’effet de miroir à rayons X et des jeux vidéo complets.

4. **Switched Games** (`switchedgames.org`)
   * **Tarif :** Gratuit.
   * **Rôle :** Plateforme de jeux accessibles créés pour être joués avec seulement deux boutons poussoirs pour les personnes à mobilité réduite.

5. **EEVblog 121GW Multimeter Firmware-RE** (dépôt GitHub Dave Jones / EEVblog)
   * **Tarif :** Gratuit (open-source).
   * **Rôle :** Rétro-ingénierie et réécriture du firmware C complet d'un multimètre à partir d'un fichier binaire compilé.

6. **Rockbox / Blog Jayden Milne** (`jayd.nl`)
   * **Tarif :** Gratuit (open-source).
   * **Rôle :** Port du firmware libre pour baladeurs audio Rockbox sur un lecteur MP3 AliExpress à 9 $.

7. **Higgsfield AI** (`higgsfield.ai`)
   * **Tarif :** Payant (système de crédits, formules payantes visibles à l'écran).
   * **Rôle :** Outil de génération et d'édition vidéo IA (« Editing Room ») permettant de changer l'angle de caméra d'un rush réel, modifier l'éclairage, changer l'arrière-plan, et louer des machines GPU dans le cloud via un connecteur MCP.

8. **RunPod**
   * **Tarif :** Payant (location de GPU cloud à l'heure).
   * **Rôle :** Plateforme de calcul GPU cloud pour décharger le rendu 3D ou l'export de vidéos lourdes en 4K.

9. **Twilio**
   * **Tarif :** Payant à l'usage.
   * **Rôle :** Plateforme de télécommunication utilisée pour retranscrire en direct les deux côtés d'un appel téléphonique vers un terminal.

10. **OKstays** (`okstays.com`)
    * **Tarif :** Accès au site gratuit / coût d'analyse via API Claude payant (estimé à 1 070 $ par son créateur).
    * **Rôle :** Comparateur d'hôtels qui filtre les avis rédhibitoires (douche défaillante, punaises de lit, propreté) masqués sous de bonnes moyennes globales.

11. **Niblet** (`getniblet.app` / disponible sur l'App Store)
    * **Tarif :** Téléchargement gratuit / achats intégrés (in-app purchases) visibles sur l'App Store.
    * **Rôle :** Journal de diversification alimentaire pour bébés permettant de consigner les aliments et suivre les éventuelles allergies/réactions.

12. **Element Digital** (`element.digital`)
    * **Tarif :** Blog/ressource de recherche en cybersécurité (gratuit).
    * **Rôle :** Publication de recherches de failles critiques Bluetooth sur les contrôleurs de freins de remorques.

13. **Schlarp.com**
    * **Tarif :** Blog technique (gratuit).
    * **Rôle :** Audit de sécurité matériel de périphériques de bureau (webcam, micro USB).

14. **Fock Ball** (`fockball.com`)
    * **Tarif :** Non précisé (accès public en ligne).
    * **Rôle :** Ligue sportive entièrement virtuelle et autonome (simulation 3D, actualités, commentaires et publications sur les réseaux sociaux gérés par Claude).

15. **Notes by Lex** (`notesbylex.com`)
    * **Tarif :** Blog de projets personnels (gratuit).
    * **Rôle :** Présentation du jeu *Aiden's Revenge* (généré à partir de dessins d'enfants) et du projet d'archive historique 3D de la Seconde Guerre mondiale.

---

### 3) Astuces concrètes et réutilisables pour gagner de l'argent ou lancer des services

* **Pipeline de montage vidéo automatisé (Service de montage / chaîne YouTube) :**
  * Donnez vos enregistrements bruts à Claude Code avec consigne de supprimer les faux départs, répétitions et pauses.
  * Connectez Claude Code à des API externes (comme Higgsfield via le protocole MCP) pour générer des contre-champs (plans sous un autre angle), des rééclairages ou changer les décors sans équipe de tournage.
  * Déléguez les rendus vidéo 4K à des GPU distants (Higgsfield ou RunPod) contrôlés en CLI par Claude pour libérer votre machine locale.

* **Création de micro-SaaS / Données agrégées :**
  * **Analyse de réputation et de défauts cachés :** Scraper ou aspirer des avis publics (comme pour *OKstays*) et utiliser Claude pour catégoriser les points de rupture récurrents d'un secteur et proposer une place de marché ou un rapport payant.
  * **Vibe coding d'applications mobiles ciblées :** Résoudre un problème quotidien de niche (ex. : l'application *Niblet* pour le sevrage des bébés) et la monétiser sur l'App Store sans formation initiale en programmation.

* **Service d'ingénierie inversée et de numérisation 3D rapide :**
  * Imprimez une feuille quadrillée/étalonnée conçue par Claude, placez une pièce cassée dessus, prenez 6 photos sous différents angles et demandez à Claude de générer le fichier 3D (CAD/STL) prêt pour l'impression 3D. Cela permet de vendre des pièces de rechange introuvables.

* **Négociation et assistance en direct :**
  * Connecter la retranscription d'appel (ex. via Twilio) à Claude pour analyser les contre-offres d'un commercial en direct et recevoir des arguments chiffrés sous les yeux pour faire baisser une facture ou remporter une négociation.

---

### 4) Chiffres financiers et économies annoncés

*(Tous les montants ci-dessous sont **affirmés par l'auteur** ou par les créateurs cités dans la vidéo)*

* **Économie sur la facture Internet (« Live Call Coach ») :**
  * **Réduction de 50 %** du montant mensuel.
  * **600 $ par an économisés** à l'issue d'un appel de 10 minutes et demie.
* **Coût de production d'un court-métrage 4K 3D (Riley Brown) :**
  * **5,75 $ au total** pour louer 10 GPU sur RunPod pendant 52 minutes.
* **Investissement pour la plateforme hôtelière (OKstays) :**
  * **1 070 $ environ** payés à Claude pour analyser plus de 33 000 hôtels.
* **Prix du matériel pour le projet de baladeur Rockbox :**
  * Baladeur MP3 acheté **9 $** sur AliExpress.
* **Revenus directs générés par les projets présentés :**
  * Non précisé dans la vidéo (aucun chiffre d'affaires exact n'est divulgué pour les applications ou sites SaaS cités).