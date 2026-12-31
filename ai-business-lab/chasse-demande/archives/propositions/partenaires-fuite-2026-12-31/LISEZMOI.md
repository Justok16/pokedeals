# Page « recevoir les demandes » des deux sites de recherche de fuite, nouvelle version (31/12/2026)

**En ligne le 31/12/2026** (« oui » de l'utilisateur ; branche des sites, a04906b43). Pages construites identiques à la version montrée.

But (objectif : 1er client payant) : c'est la page que les deux professionnels ouvriront le mercredi 06/01/2027 au matin.
L'ancienne était exacte mais répétitive (12,7 écrans de téléphone, trois fois les mêmes phrases, cartes toutes pareilles).

**Contenu** : une scène que le pouce fait avancer (le particulier écrit, DIG16 rappelle et vérifie, le professionnel appelle),
un exemple fictif de facture, « Je ne vous promets aucun volume », secteur et pièces demandées, cinq questions, contact.
Barre Appeler / Écrire sur téléphone. Police de titre DIG16 hébergée sur le site (`site-dig/moteur/polices/d65c264453.woff2`).

**Ce qui change dans les engagements** (accepté par l'utilisateur le 31/12) : contestation 7 jours au lieu de 48 h (le projet
d'accord disait déjà 7 jours) ; urgence = « l'eau coule encore », annoncée et refusable ; pas disponible = pas facturé ;
secteur réservé 90 jours à partir de la signature, renouvelés tant que des demandes sont transmises ; nom, commune et SIREN
du partenaire affichés après la demande offerte. Prix inchangés : 1re offerte, 30 €, 40 € en urgence.

**Accord à signer** : `outils/accord_partenaire.py` → `supports/Dig-Accord-partenaire-fuite.pdf` (2 pages, remplissable),
mêmes règles mot pour mot. À signer à distance avant la première demande payante, jamais le jour du premier contact.

**Comment la mise en ligne a été faite** (branche des sites, dossier `ai-business-lab/sites-locaux/metier-ville`) :
1. copier `fuite.*` dans `gabarit/partenaires/`, avec `titre.woff2` (police ci-dessus) et `suite.js` (`site-dig/moteur/suite.js`) ;
2. appliquer `build.patch` sur `build.py` ; reconstruire les deux sites ; ne reprendre que la page partenaire et `titre.woff2`,
   et garder les dates du plan de site des autres pages ;
3. `node essais.js <port>` (72 combinaisons : 9 formats, clair et sombre, animations réduites ou non, et sans JavaScript),
   `node outils/scenes_fixes.js <dossier> recherche-fuite-partenaire.html` ;
4. contrôle en ligne avec Firecrawl (le réseau de la session n'ouvre pas ces deux adresses), IndexNow.
**Le jour de la première demande transmise** : modifier « DIG16 seul » (destinataires) dans les mentions légales des sites.

Contrôles du 31/12 : 144 cas sans défaut, scène fixe OK, relecteur indépendant (11 remarques, toutes traitées sauf la pastille
animée quand Windows réduit les mouvements : choix déjà validé, un mouvement utile reste visible).

**Reste ouvert** : `Dig-Accord-partenaire-fuite.pdf` n'est pas encore suivi par `outils/marque/regenerer_supports.py`. Son empreinte
de sources est refusée par le garde-fou des secrets (fausse alerte : suite de chiffres et de lettres). Ne pas modifier les
exceptions du garde-fou sans l'accord de l'utilisateur. En attendant, `accord_partenaire.py` refait le PDF à chaque lancement :
le relancer après toute modification du texte ou de la charte.
