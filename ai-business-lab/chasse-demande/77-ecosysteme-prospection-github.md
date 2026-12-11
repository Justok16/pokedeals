# 77 — Écosystème gratuit de prospection avec GitHub (étude du 11/12/2026)

Demande de l'utilisateur du 11/12/2026. Objectifs à 90 jours servis : n° 2 (200 mails) et n° 3 (10 réponses intéressées).

**Méthode.** 55 dépôts relevés le 11/12/2026 : étoiles, licence, dernier envoi de code, nombre de contributeurs
(index public ecosyste.ms, synchronisé entre le 01/12 et le 11/12/2026) ; fichiers `LICENSE` et `README` lus
directement dans chaque dépôt (raw.githubusercontent.com). L'API GitHub elle-même n'est pas accessible depuis
cette session : les chiffres peuvent avoir quelques jours de retard.
**Faits** = colonnes chiffrées, licences, commandes. **Avis** = notes sur 10, classements, recommandations.
**Non vérifié aujourd'hui** = mémoire vive nécessaire à chaque logiciel, prix des serveurs loués, documentation
complète de chaque projet (seuls les README ont été lus).

**Hypothèses** (activité connue : DIG16, sites pour artisans et commerçants, une personne, budget 0 €, pas de
serveur, un PC Windows avec carte graphique 8 Go, prospection par mail B2B validée lot par lot).
L'architecture générique B2B est donnée au § 6 ; ce qui est conseillé pour DIG16 est au § 1 et au § 13.

---

## 1. Synthèse stratégique

1. **Un écosystème complet et gratuit existe** : recherche (API publique Recherche d'entreprises, Crawl4AI,
   Scrapy, Playwright), tri (RapidFuzz, Splink), IA locale (Ollama), CRM (Twenty, EspoCRM), automatisation
   (n8n, Activepieces), envoi (Mautic, listmonk), réponses (Chatwoot), rendez-vous (Cal.diy), formulaires (Formbricks).
2. **« Gratuit » veut dire « logiciel gratuit »**, pas « service gratuit ». Trois coûts restent : une machine
   allumée en permanence (PC ou serveur loué), l'envoi des mails (un vrai service d'envoi ou sa propre
   boîte, avec ses limites), et le temps d'entretien (mises à jour, sauvegardes, sécurité).
3. **Plusieurs outils très connus ne sont pas « open source » au sens strict** : n8n et NocoDB (licence
   « Sustainable Use »), Dify (Apache modifiée), Open WebUI (licence maison). Gratuits pour un usage interne,
   mais avec des limites de revente.
4. **Pour DIG16, la machine existe déjà à 80 %** (skill `lot-prospection` : recherche, contrôle d'opposition,
   « jamais deux fois », validation, envoi par le Worker, suivi). Elle a coûté 0 € et respecte déjà le cadre CNIL.
5. **Le frein actuel n'est pas l'outil.** Compteurs réels au 11/12 : mails 10/200 (9 distribués), réponses
   intéressées 0/10, client 0/1. Avec 10 mails par jour au plus, installer n8n + un CRM + Mautic n'apporterait
   aucun prospect de plus et prendrait du temps d'entretien. **Avis : ne pas installer la pile complète maintenant.**
6. **Ce qui vaut le coup tout de suite** (3 briques légères, sans serveur) : voir § 13.

Aucun nombre de clients n'est promis : seul le suivi des compteurs dira ce qui marche.

---

## 2. Classement des 20 meilleurs dépôts

Notes (avis) dans l'ordre : **U** utilité commerciale, **T** qualité technique, **I** facilité d'installation,
**A** automatisation, **IA** compatibilité IA, **G** gratuité réelle, **M** maintenance, **P** intégration. **Moy.** = moyenne.
Niveau de gratuité : 1 = libre et auto-hébergeable ; 2 = gratuit avec limites ; 3 = libre mais dépend d'un service payant ; 4 = freemium.

| # | Projet | Rôle | Étoiles | Dernier code | Contrib. | Licence (lue) | Niv. | U T I A IA G M P | Moy. |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [n8n](https://github.com/n8n-io/n8n) | Enchaîner les étapes (workflows), 1 500+ connecteurs | 213 598 | 10/12/2026 | 877 | Sustainable Use (pas open source ; fichiers « .ee » sous licence entreprise) | 2 | 9 9 8 10 9 7 10 10 | 9,0 |
| 2 | [Crawl4AI](https://github.com/unclecode/crawl4ai) | Lire des sites et les rendre lisibles par une IA | 88 799 | 30/11/2026 | 111 | Apache-2.0 | 1 | 8 8 8 8 10 10 9 9 | 8,8 |
| 3 | [Ollama](https://github.com/ollama/ollama) | Faire tourner une IA sur son PC | 189 790 | 10/12/2026 | 638 | MIT | 1 (matériel) | 7 9 9 7 10 9 10 10 | 8,9 |
| 4 | [Playwright](https://github.com/microsoft/playwright) | Piloter un navigateur (voir une page comme un humain) | 102 053 | 08/12/2026 | 827 | Apache-2.0 | 1 | 7 10 8 8 8 10 10 9 | 8,8 |
| 5 | [Twenty](https://github.com/twentyhq/twenty) | CRM moderne (contacts, entreprises, opportunités) | 61 918 | 05/12/2026 | 799 | AGPL-3.0 en majorité ; fichiers « Enterprise » sous licence commerciale | 1-2 | 9 9 7 7 9 8 10 9 | 8,5 |
| 6 | [Scrapy](https://github.com/scrapy/scrapy) | Collecte de pages en série (respecte robots.txt si réglé) | 65 860 | 03/12/2026 | 738 | BSD-3 | 1 | 7 10 7 8 6 10 10 8 | 8,3 |
| 7 | [API Recherche d'entreprises](https://github.com/annuaire-entreprises-data-gouv-fr/search-api) | Trouver les entreprises françaises + opposition à la prospection | 32 | 29/10/2026 | n. c. | MIT | 1 (API publique de l'État) | 10 8 10 8 7 10 8 8 | 8,6 |
| 8 | [EspoCRM](https://github.com/espocrm/espocrm) | CRM classique et léger (PHP 8.4-8.5) | 3 717 | 10/12/2026 | 69 | AGPL-3.0 | 1 | 8 8 8 7 6 10 9 8 | 8,0 |
| 9 | [Activepieces](https://github.com/activepieces/activepieces) | Automatisation, plus simple que n8n | 25 999 | 10/12/2026 | 475 | MIT (édition communautaire) ; dossiers « ee » commerciaux | 1-2 | 8 8 8 9 8 9 10 9 | 8,6 |
| 10 | [check-if-email-exists (Reacher)](https://github.com/reacherhq/check-if-email-exists) | Vérifier qu'une adresse existe sans envoyer de mail | 10 606 | 26/11/2026 | 40 | MIT | 1 (port 25 sortant obligatoire) | 8 8 6 8 6 8 8 8 | 7,5 |
| 11 | [Mautic](https://github.com/mautic/mautic) | Campagnes, séquences, score des contacts | 11 177 | 06/12/2026 | 496 | GPL-3.0 | 3 (il faut un service d'envoi) | 8 8 5 9 6 7 9 8 | 7,5 |
| 12 | [Chatwoot](https://github.com/chatwoot/chatwoot) | Boîte commune pour toutes les réponses (mail, site, réseaux) | 41 021 | 04/12/2026 | 416 | MIT ; dossier « enterprise » à part | 1-2 | 7 9 6 7 8 8 10 9 | 8,0 |
| 13 | [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz) | Repérer les doublons (noms proches) | 4 243 | 08/12/2026 | 52 | MIT | 1 | 6 9 10 6 5 10 9 8 | 7,9 |
| 14 | [Splink](https://github.com/moj-analytical-services/splink) | Dédoublonnage de gros fichiers | 2 629 | 08/12/2026 | 90 | MIT | 1 | 6 9 7 7 5 10 9 7 | 7,5 |
| 15 | [listmonk](https://github.com/knadh/listmonk) | Lettres d'information à des inscrits | 24 601 | 06/12/2026 | 311 | AGPL-3.0 | 3 (service d'envoi) | 6 9 9 7 5 8 9 7 | 7,5 |
| 16 | [Formbricks](https://github.com/formbricks/formbricks) | Formulaires de qualification | 13 344 | 08/12/2026 | 324 | AGPL-3.0 (cœur) ; dossier « ee » commercial | 1-2 | 6 8 7 6 6 8 10 8 | 7,4 |
| 17 | [Cal.diy](https://github.com/calcom/cal.diy) | Prise de rendez-vous en ligne | 50 630 | 13/11/2026 | 970 | MIT | 1 (voir mise en garde) | 7 8 5 7 6 8 7 8 | 7,0 |
| 18 | [CrewAI](https://github.com/crewAIInc/crewAI) | Équipe d'agents IA en Python | 61 519 | 04/12/2026 | 410 | MIT | 3 (il faut un modèle : local ou payant) | 6 8 7 8 10 7 10 8 | 8,0 |
| 19 | [Krayin CRM](https://github.com/krayin/laravel-crm) | CRM Laravel (PHP 8.2+) | 24 305 | 07/12/2026 | 67 | MIT | 1 | 7 7 6 6 5 10 9 7 | 7,1 |
| 20 | [Atomic CRM](https://github.com/marmelab/atomic-crm) | Petit CRM à adapter (React + Supabase) | 1 479 | 06/12/2026 | 30 | MIT | 2 (Supabase : offre gratuite limitée, non relue) | 7 8 6 6 7 8 9 8 | 7,4 |

Le n° 7 a 32 étoiles et il est pourtant le plus utile pour la France : les étoiles ne font pas le classement.

### Écartés, et pourquoi (faits relevés le 11/12/2026)

| Projet | Raison |
|---|---|
| [Flowise](https://github.com/FlowiseAI/Flowise) | Dépôt **archivé** (dernier code le 13/08/2026) |
| [SalesGPT](https://github.com/filip-michalsky/SalesGPT) | Plus de code depuis le 17/09/2024 : abandonné de fait |
| [dedupe](https://github.com/dedupeio/dedupe) | Plus de code depuis le 29/07/2025 → préférer RapidFuzz ou Splink |
| [Automatisch](https://github.com/automatisch/automatisch) | Dernier code le 11/02/2026 : ralenti |
| [BillionMail](https://github.com/Billionmail/BillionMail) | Dernier code le 11/06/2026 : à surveiller avant de s'y fier |
| [google-maps-scraper](https://github.com/gosom/google-maps-scraper) | Son README prévient lui-même : « Unauthorized scraping may violate terms of service » → contraire à ta règle |
| [Scrapling](https://github.com/D4Vinci/Scrapling) | Met en avant des navigateurs « stealth » et le passage des protections Cloudflare → contournement interdit par ta règle |
| [theHarvester](https://github.com/laramies/theHarvester) | Outil d'enquête qui ramasse des adresses de personnes : hors cadre RGPD pour de la prospection |
| Cal.com | Le dépôt `calcom/cal.com` n'est plus trouvé ; l'édition libre s'appelle Cal.diy, et son README la dit « strictement recommandée pour un usage personnel, hors production » |
| [NocoDB](https://github.com/nocodb/nocodb), [Dify](https://github.com/langgenius/dify), [Open WebUI](https://github.com/open-webui/open-webui) | Utiles, mais licences non libres (Sustainable Use depuis le 29/01/2026 ; Apache modifiée ; licence maison) : à connaître avant d'en dépendre |

Autres dépôts relevés et sérieux, hors top 20 : [Frappe CRM](https://github.com/frappe/crm) (AGPL, 4 075 ★),
[Huginn](https://github.com/huginn/huginn) (MIT, 50 687 ★), [Crawlee](https://github.com/apify/crawlee) (Apache, 26 741 ★),
[browser-use](https://github.com/browser-use/browser-use) (MIT, 123 195 ★), [LangGraph](https://github.com/langchain-ai/langgraph) (MIT, 45 924 ★),
[LiteLLM](https://github.com/BerriAI/litellm) (MIT hors dossier entreprise), [Postal](https://github.com/postalserver/postal) (MIT, 17 005 ★),
[email-verifier](https://github.com/AfterShip/email-verifier) (MIT, 1 656 ★), [Umami](https://github.com/umami-software/umami) (MIT, 40 700 ★),
[Plausible](https://github.com/plausible/analytics) (AGPL, 30 063 ★), [DocuSeal](https://github.com/docusealco/docuseal) (AGPL, 19 212 ★, déjà utilisé par DIG16),
[Windmill](https://github.com/windmill-labs/windmill) (AGPL/Apache + partie propriétaire), [Firecrawl](https://github.com/firecrawl/firecrawl) (AGPL ; le service en ligne est à crédits).

---

## 3. Liens directs

Tous les liens sont dans les tableaux du § 2 (forme `https://github.com/<propriétaire>/<dépôt>`), relevés le 11/12/2026.

---

## 4. Gratuité réelle

| Niveau | Outils | Ce qui reste à payer ou à fournir |
|---|---|---|
| 1. Libre, auto-hébergeable | Crawl4AI, Playwright, Scrapy, EspoCRM, Krayin, RapidFuzz, Splink, API Recherche d'entreprises, Reacher, Ollama, Chatwoot (cœur), Twenty (cœur), Activepieces (cœur), Cal.diy | Une machine allumée. Reacher : port 25 sortant, souvent fermé chez les hébergeurs et les box. Ollama : un PC assez puissant et l'électricité |
| 2. Gratuit avec limites | n8n (usage interne seulement ; pas le droit d'en faire un service vendu), Atomic CRM (dépend de Supabase) | Fonctions « entreprise » payantes |
| 3. Libre mais dépend d'un service | Mautic, listmonk (il faut un service d'envoi de mails), CrewAI et LangGraph (il faut un modèle d'IA) | Envoi de mails ; IA payante si elle n'est pas locale |
| 4. Freemium | Versions en ligne de n8n, Twenty, Firecrawl, Formbricks, Chatwoot | Abonnement ou crédits au-delà de l'offre d'essai (prix non relevés aujourd'hui) |

---

## 5. Top 10 incontournables et sélections

**Les 10 incontournables** : n8n, Crawl4AI, Ollama, Playwright, Twenty, Scrapy, API Recherche d'entreprises, EspoCRM, Activepieces, Reacher.

| Sélection | Outils | Avantage |
|---|---|---|
| Trouver des prospects | API Recherche d'entreprises ; Crawl4AI ; Scrapy ; Playwright ; Crawlee | Données officielles d'abord, puis lecture des sites publiés par les entreprises elles-mêmes |
| Automatiser | n8n ; Activepieces ; Huginn ; Windmill ; scripts Python planifiés | Du plus complet (n8n) au plus libre (Huginn, MIT) |
| Enrichir et qualifier | Reacher ; email-verifier ; RapidFuzz ; Splink ; Ollama | Adresse valide, pas de doublon, tri par IA locale |
| CRM libres | Twenty ; EspoCRM ; Frappe CRM ; Krayin ; Atomic CRM | Twenty = le plus moderne ; EspoCRM = le plus léger ; Atomic = le plus simple à adapter |
| IA commerciale | Ollama ; CrewAI ; LangGraph ; LiteLLM ; browser-use | Modèle local, agents, passerelle entre modèles ; aucun « vendeur IA » tout fait n'est fiable (SalesGPT abandonné) |

---

## 6. Architecture complète (générique B2B)

| Étape | Outil | Rôle |
|---|---|---|
| 1. Recherche des entreprises | API Recherche d'entreprises (activité, lieu, date de création) | Liste officielle, gratuite |
| 2. Client idéal | Script Python + règles (secteur, forme, taille, zone) | Écarter ce qui ne correspond pas |
| 3. Collecte | Crawl4AI ou Playwright sur le site de l'entreprise (robots.txt respecté) | Site présent ou non, état du site, adresse publiée par l'entreprise |
| 4. Enrichir, vérifier | RapidFuzz (doublons), contrôle du domaine de l'adresse, Reacher si le port 25 est ouvert | Fiche propre |
| 5. Besoin, qualification | Ollama (modèle local) ou IA en ligne | Résumé du besoin, point observé |
| 6. Score | Règles simples chiffrées, puis avis de l'IA | Priorité 1, 2, 3 |
| 7. Message | Modèle validé + une phrase personnalisée | Brouillon |
| 8. Validation humaine | Liste montrée, accord écrit | Rien ne part sans accord |
| 9. Envoi | Boîte professionnelle ou Mautic + service d'envoi | Petits lots, lien d'opposition |
| 10. Réponses, relances | Chatwoot ou la boîte mail ; une relance au plus | Ne rien perdre |
| 11. CRM | Twenty ou EspoCRM (API) | Historique, base légale, oppositions |
| 12. Rendez-vous, ventes | Cal.diy, DocuSeal, CRM | Devis, signature, suivi |

## 7. Diagramme

```
 [API Recherche d'entreprises] ──► [Filtre client idéal] ──► [Liste d'opposition + « déjà contactés »]
                                                                      │ (retire)
                                                                      ▼
 [Crawl4AI / Playwright : site de l'entreprise] ──► [Doublons : RapidFuzz] ──► [Adresse vérifiée]
                                                                      ▼
                                   [IA : besoin + score] ──► [Brouillon du message]
                                                                      ▼
                                        ★ VALIDATION HUMAINE (« envoie ») ★
                                                                      ▼
            [Envoi par petits lots] ──► [Réponses] ──► [STOP → liste d'opposition]
                                              │
                                              ▼
                 [CRM : fiche, historique] ──► [Rendez-vous] ──► [Devis signé] ──► [Client]

 n8n (ou des tâches planifiées) déclenche chaque flèche et note tout dans le CRM.
```

## 8. Pile technique recommandée

| Besoin | Démarrage à 0 € (sans serveur) | Version « petit serveur » |
|---|---|---|
| Données | API Recherche d'entreprises | idem |
| Collecte | Playwright ou Crawl4AI en script | Crawl4AI en service |
| Qualité | RapidFuzz + contrôle du domaine | + Reacher (port 25) |
| IA | IA déjà disponible, ou Ollama sur le PC | Ollama |
| Suivi | Tableau privé | Twenty ou EspoCRM |
| Automatisation | Tâches planifiées | n8n |
| Envoi | Boîte professionnelle, petits lots | Mautic + service d'envoi |

## 9. Installation pas à pas (commandes copiées des README officiels le 11/12/2026)

Prérequis communs : Docker avec Docker Compose version 2 (exigé par le script de Twenty).

**n8n** ([README](https://github.com/n8n-io/n8n))
```
docker volume create n8n_data
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```
Puis ouvrir `http://localhost:5678`. Variante : `curl -fsSL https://get.n8n.io | sh`.

**Crawl4AI** ([README](https://github.com/unclecode/crawl4ai))
```
pip install -U crawl4ai
crawl4ai-setup
```
En service : `export CRAWL4AI_API_TOKEN="$(openssl rand -hex 32)"` puis
`docker run -d -p 11235:11235 --name crawl4ai --shm-size=1g -e CRAWL4AI_API_TOKEN="$CRAWL4AI_API_TOKEN" unclecode/crawl4ai:latest`.
Sans jeton, le service ne répond que dans son conteneur (README).

**Ollama** ([README](https://github.com/ollama/ollama)) : Linux `curl -fsSL https://ollama.com/install.sh | sh` ; image Docker officielle `ollama/ollama`.
Déjà installé sur le PC de DIG16.

**Twenty** ([README](https://github.com/twentyhq/twenty)) : par Docker Compose, guide officiel
`https://docs.twenty.com/developers/self-host/capabilities/docker-compose` ; le script `packages/twenty-docker/scripts/install.sh`
vérifie Docker, Compose ≥ 2 et curl. Commande exacte et mémoire nécessaire : **à lire dans ce guide avant d'installer** (non relues aujourd'hui).

**EspoCRM** ([dépôt Docker](https://github.com/espocrm/espocrm-docker)) : copier l'exemple `docker-compose.yml` du README, puis
`docker compose up -d` et ouvrir `http://localhost:8080`. Mise à jour : `docker compose pull && docker compose up -d`.

**listmonk** ([README](https://github.com/knadh/listmonk))
```
curl -LO https://github.com/knadh/listmonk/raw/master/docker-compose.yml
docker compose up -d
```

**Reacher** ([README](https://github.com/reacherhq/check-if-email-exists)) : `docker run -p 8080:8080 reacherhq/backend:latest` — le port 25 sortant doit être ouvert.

**RapidFuzz** : `pip install rapidfuzz`. **Splink** : `pip install splink`. **Huginn** : `docker run -it -p 3000:3000 ghcr.io/huginn/huginn`.
**DocuSeal** : `docker run --name docuseal -p 3000:3000 -v.:/data docuseal/docuseal`.

Erreurs courantes : Docker non démarré ; `docker-compose` (ancienne version) au lieu de `docker compose` ; port déjà pris
(changer le premier nombre de `-p`) ; port 25 fermé (Reacher ne peut alors rien vérifier).
Variables d'environnement et fichiers Compose de Mautic, Chatwoot, Cal.diy, Formbricks : non relus aujourd'hui, à lire dans leur documentation.

## 10. Exemple concret de flux

1. Chaque lundi : interroger l'API Recherche d'entreprises (activité + département + forme de société).
2. Retirer les entreprises opposées à la prospection (champ `opposition_diffusion_commerciale`), déjà contactées ou dans la liste STOP.
3. Pour chacune : chercher un site à son nom ; s'il n'y en a pas ou s'il est cassé, noter le point observé.
4. Lire l'adresse **affichée par l'entreprise elle-même** ; vérifier le domaine.
5. Score : pas de site (+), photos et logo disponibles (+), secteur exclu (retiré).
6. Brouillon : modèle validé + le point observé.
7. Montrer la liste ; attendre « envoie ».
8. Envoyer 10 mails au plus par jour ouvré ; noter chaque envoi.
9. Chaque matin : lire les réponses ; STOP → liste d'opposition ; « oui » → maquette puis appel.
10. Compter : envoyés, distribués, réponses, rendez-vous, par secteur et par texte.

C'est, à peu de chose près, ce que fait déjà le skill `lot-prospection` de DIG16.

## 11. Coûts mensuels

| Poste | Démarrage | Petit serveur |
|---|---|---|
| Logiciels | 0 € | 0 € |
| Machine | PC existant (électricité) | Location d'un serveur : payant, prix non relevé aujourd'hui |
| IA | 0 € en local (PC avec carte graphique) | idem, ou IA en ligne payante à l'usage |
| Envoi de mails | Boîte existante, petits volumes | Service d'envoi : souvent une offre gratuite limitée, à lire à la source |
| Temps d'entretien | faible | réel : mises à jour, sauvegardes, sécurité |

## 12. Limites et risques

- **Juridique** : prospection B2B par mail cadrée par l'article L34-5 du CPCE et la CNIL (fiche `35`, vérifiée le 25/09/2026) :
  message lié au métier du destinataire, expéditeur identifié, moyen simple de s'opposer, respect des oppositions
  (dont celle inscrite au registre des entreprises). Pas de particuliers. Tenir : liste STOP, date et source de chaque adresse, base légale.
- **Plateformes** : pas de collecte sur Google Maps, LinkedIn ou PagesJaunes contre leurs conditions ; aucun contournement de CAPTCHA ni d'anti-robot.
- **Délivrabilité** : monter en volume trop vite ou viser des adresses fausses abîme la réputation du domaine d'envoi.
- **Technique** : un serveur mal tenu est une faille (données de prospects exposées) ; chaque brique en plus est une panne possible.
- **IA locale** : mesuré chez DIG16 le 27/11 : un petit modèle local réussit une tâche courte, pas un travail complet.
- **Licences** : AGPL et « Sustainable Use » n'interdisent pas l'usage interne, mais encadrent la revente d'un service bâti dessus.

## 13. Plan d'amélioration pour DIG16

À faire maintenant (léger, sans serveur, sert les objectifs 2 et 3) :

1. **Recherche par l'API officielle au lieu du tri à la main** : interroger l'API Recherche d'entreprises par activité et par
   département, avec le filtre d'opposition dès la recherche. Plus de candidats, moins de crédits de lecture dépensés.
2. **Contrôle de l'adresse avant l'envoi** (domaine qui reçoit bien du courrier) : 1 mail sur 10 est revenu le 11/12.
3. **Tableau de suivi par secteur et par texte** (envoyés, distribués, réponses) : avec 0 réponse à ce jour, c'est le texte,
   la cible ou l'offre qu'il faut tester, pas l'outil.

Gardé en réserve (condition pour le ressortir) :

- **CRM (Twenty ou EspoCRM)** : à partir de 3 à 5 clients ou de 50 échanges en cours.
- **n8n** : si une machine reste allumée en permanence et que les tâches planifiées actuelles ne suffisent plus.
- **Reacher** : si le taux de retour dépasse 10 % sur 50 mails et qu'un port 25 est disponible.
- **Mautic / listmonk** : seulement pour une lettre d'information à des inscrits volontaires, jamais pour du démarchage en masse.
- **Ollama pour le tri** : si le quota de l'IA en ligne devient le frein.

---

## Annexe — deux rapports d'autres IA reçus le 11/12/2026 (même question), comparés à cette étude

| Rapport | Ce qu'il dit | Vérification |
|---|---|---|
| « Écosystème de Prospection Commerciale Open Source » (12 pages) | Pile n8n + Ollama + Dify + Crawl4AI + NocoDB + Twenty + listmonk + Chatwoot + Cal.diy | Recommande Flowise (dépôt archivé) ; classe NocoDB et Dify en « libre » (licences non libres) ; peu de chiffres |
| « Rapport technique et stratégique » (11 pages) | Démarrer petit : EspoCRM + Activepieces + Ollama + Scrapy/Crawl4AI ; ne pas automatiser l'envoi en masse ; n8n n'est pas open source | Chiffres conformes aux relevés de cette étude ; 5 dépôts en plus, relevés le 11/12 : [Kestra](https://github.com/kestra-io/kestra) (Apache-2.0, 30 464 ★), [Qdrant](https://github.com/qdrant/qdrant) (Apache-2.0, 35 974 ★), [pgvector](https://github.com/pgvector/pgvector) (23 991 ★), [Mailpit](https://github.com/axllent/mailpit) (MIT, 11 155 ★), [python-email-validator](https://github.com/JoshData/python-email-validator) (Unlicense, 1 465 ★) ; tous actifs en décembre 2026 |

Aucun des deux ne change l'avis du § 1. Deux idées du second rapport sont retenues :
- **date de purge** des données d'un prospect sans suite (durée de conservation : à relire sur cnil.fr avant d'écrire un chiffre) ;
- **Mailpit** pour tester un nouveau modèle de mail sans rien envoyer (en réserve : utile seulement si l'envoi change d'outil).

### Troisième rapport reçu le 11/12/2026 (« Le meilleur écosystème gratuit de prospection commerciale avec GitHub », 14 pages)

Le plus solide des trois : il part lui aussi de l'API Recherche d'entreprises, donne des chiffres lus sur l'API GitHub le 11/12 (proches des nôtres,
par exemple n8n 213 826 ★, Crawl4AI 88 855 ★), écarte les mêmes outils (scrapers LinkedIn, contournements, Flowise) et conclut : « le système durable est petit ».
- Idées retenues : paramètres de l'API confirmés dans sa spécification (`tranche_effectif_salarie`, `ca_min`, `ca_max`, `per_page` 25 au plus) ;
  [changedetection.io](https://github.com/dgtlmoon/changedetection.io) (Apache-2.0) pour surveiller quelques pages, en réserve.
- Point vérifié à la source : il écrit « pas d'e-mail personnel (gmail, orange…) traité comme du B2B ». La page de la CNIL du 10/06/2026
  (« La prospection commerciale par courrier électronique, SMS-MMS et automate d'appel », relue le 11/12/2026) ne dit pas cela : elle exige que l'objet soit
  « en rapport avec la profession de la personne démarchée », que la personne soit informée et puisse s'opposer simplement, et que chaque message donne
  l'identité de l'expéditeur et un moyen de refus. La règle de DIG16 (adresse publiée par l'entreprise elle-même, sociétés seulement, mention STOP,
  expéditeur identifié, opposition du registre respectée) reste conforme à cette page ; la prudence du rapport est gardée comme critère de tri
  (préférer une adresse au nom de l'entreprise quand elle existe).
