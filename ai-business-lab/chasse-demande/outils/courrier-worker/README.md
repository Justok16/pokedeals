# Worker « dig16-courrier » (05/12/2026)

Remplace « Envoyer en tant que » de Gmail (supprimé par Google en janvier 2027) et répare la réception de contact@dig16.fr.

- **Envoi** : `POST https://dig16-courrier.justokseize.workers.dev/envoyer` (en-tête `Authorization: Bearer <API_CLE>`, corps JSON `{a:[...], sujet, texte, pieces:[{nom,type,base64}], nom_expediteur?, sans_copie?}`). SMTP OVH `ssl0.ovh.net:465`. Copie cachée vers Gmail. Plafond de 30 envois par jour.
- **Réception** : toutes les 10 minutes, relève la boîte OVH en IMAP (lecture seule, aucun message marqué lu) et envoie à Gmail une copie « [Réponse reçue] … » avec l'original en pièce jointe. Premier passage : aucun ancien message copié.
- **Contrôle** : `GET /sante` (public, sans secret ; `releve_minutes` = âge de la dernière relève réussie, alerte de la sentinelle après 60), `GET /journal` et `POST /relever` (avec la clé).
- **Secrets** (jamais dans le dépôt) : `OVH_MOT_DE_PASSE` (saisi par l'utilisateur dans Cloudflare), `API_CLE` (fichier privé de Claude). Variables : `OVH_COMPTE`, `COPIE_GMAIL`. État : base D1 `dig16-courrier`.
- **Redéploiement** : toujours avec `keep_bindings: ["secret_text"]` dans les métadonnées, pour ne pas effacer le mot de passe saisi dans le tableau de bord.
- **Limites à surveiller** : plan gratuit = 10 ms de calcul par passage ; OVH = environ 200 mails par heure et par boîte (usage ici : au plus 10 par jour).
- Tests hors Cloudflare : `node test.mjs`.
