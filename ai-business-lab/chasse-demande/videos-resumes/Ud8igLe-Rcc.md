# Ud8igLe-Rcc — « 6 astuces SEO que les pros connaissent (la 4e ne marche qu'en Europe) »

- Auteur : Scripts SEO (IA & Web Marketing) ; lien : https://youtu.be/Ud8igLe-Rcc
- Envoyée par l'utilisateur ; résumée le 05/12/2026 par Gemini (via le relais, modèle gemini-3.5-flash)
- Les chiffres ci-dessous sont « affirmés par l'auteur », non vérifiés.

## Tri pour DIG16 (05/12)

Court, technique, utile en partie. Chiffres de l'auteur non vérifiés (249 fichiers par page, baisse des visites venues de ChatGPT).
- **Appliqué** : avant de faire acheter un nom de domaine **déjà utilisé** par le passé à un client, regarder son historique sur web.archive.org (spam passé = handicap sur Google). Ajouté à `72-kit-client-complet.md`.
- **Appliqué (rapport mensuel)** : les visites venues des IA (ChatGPT…) apparaissent souvent en « accès direct » dans les statistiques : le dire au client quand ce chiffre monte, sans promettre d'interprétation sûre.
- **Déjà en place** : pages légères (dig16.fr très loin de 249 fichiers) ; pas de contenu IA en masse (règle 67, pas de pages par commune).
- **Noté** : en cas de maintenance d'un site, renvoyer un code 503 (Google repasse plus tard) et non une page « en travaux » normale. Sites statiques Cloudflare : cas rare.
- **Écarté** : parasite SEO (hors sujet).

## Résumé (Gemini)

Voici le résumé de la vidéo, structuré selon tes critères :

---

### 1) Idée principale
La vidéo présente **6 astuces et faits méconnus en SEO (référencement naturel)** technique et stratégique. Elle explique comment optimiser la gestion des erreurs HTTP, comprendre les limites de crawl de Googlebot, suivre le trafic généré par l'IA, anticiper les sanctions de Google et vérifier l'historique des noms de domaine expirés.

*(Remarque : la vidéo traite exclusivement de SEO et ne mentionne pas l'outil Claude Code).*

---

### 2) Outils, sites ou dépôts GitHub cités

*   **Googlebot / Google Search :** Moteur de recherche et son robot d'exploration *(Gratuit)*. Sert à explorer, rendre et indexer les pages web.
*   **Wayback Machine (`web.archive.org`) :** Site web d'archives Internet *(Gratuit)*. Sert à consulter l'historique passé d'un nom de domaine (pour vérifier s'il a subi du spam) avant de l'acheter.
*   **Scripts SEO (`scripts-seo.com`) :** Forum d'entraide SEO francophone *(Gratuit - Inscription gratuite)*. Sert à échanger des astuces, des scripts et des conseils sur le SEO et l'IA.
*   **ChatGPT / GPT-6 (OpenAI) :** Modèles d'IA *(Gratuit / Payant)*. Cités pour expliquer la perte du suivi UTM/référent vers les sites web.
*   **Dépôts GitHub / Claude Code :** *Non précisé (aucun dépôt ni outil nommé Claude n'est cité dans la vidéo).*

---

### 3) Astuces concrètes et réutilisables

1.  **Gestion des pannes (Code HTTP 503) :** Si votre site tombe en panne ou passe en maintenance, ne renvoyez jamais un code `HTTP 200` avec un texte d'erreur. Renvoyez un code **`HTTP 503`**. Cela indique à Google de repasser plus tard sans risquer d'indexer votre message d'erreur ou de fusionner vos pages en doublons.
2.  **Limite de 249 fichiers par page :** Googlebot s'arrête de charger les ressources d'une page au-delà de **249 fichiers** (images, scripts, CSS). Veillez à ne pas surcharger vos pages pour que tous vos scripts vitaux soient exécutés.
3.  **Analyser le trafic IA camouflé :** Le trafic provenant de ChatGPT n'envoie plus d'UTM ni de référent. Pour analyser votre audience IA, sachez qu'elle apparaît désormais sous la catégorie **Trafic « Direct »** dans vos outils d'analyse.
4.  **Parasite SEO et Europe :** En Europe, même si la sanction manuelle pour *Parasite SEO* ne s'applique plus directement depuis le 30 août, Google peut isoler la section concernée et faire baisser progressivement l'autorité globale du site hôte.
5.  **Contenu IA et autorité du domaine :** Le contenu généré par IA en masse est sanctionné sur les petits sites, mais est indexé et positionné sur les très gros domaines à forte autorité (exemple donné avec Facebook).
6.  **Achat de domaines expirés :** Google garde en mémoire le passé d'un domaine pendant longtemps. Avant d'acheter un nom de domaine expiré, inspectez toujours son historique complet sur **Wayback Machine** pour vérifier s'il a servi à faire du spam.

---

### 4) Chiffres de revenus annoncés
*   **Chiffres de revenus :** *Non précisé / Aucun chiffre de revenus annoncés par l'auteur.*
*   *(Les seuls chiffres cités dans la vidéo concernent la volumétrie technique : 249 fichiers max/page, -31 000 visites ChatGPT vs +26 000 visites directes, et 6 millions de pages d'IA indexées sur Facebook).*
