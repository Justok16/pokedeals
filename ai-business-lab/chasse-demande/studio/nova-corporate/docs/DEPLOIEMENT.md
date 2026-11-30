# Déploiement

Le site de démonstration est publié sur Vercel (offre gratuite) depuis le 30/11/2026 :
https://nova-corporate-justok1.vercel.app

Réglages de ce site public : `NEXT_PUBLIC_INDEXABLE=false` (pas d'indexation), `CONTACT_DEMO=true` (le formulaire ne
garde ni ne transmet rien). Le projet Vercel ne reconstruit le site que lorsque ce dossier change
(« Ignored Build Step » : `git diff --quiet HEAD^ HEAD -- .`). Un déploiement lancé à la main sur un commit qui ne
touche pas ce dossier est donc annulé : c'est voulu.

## Avant toute mise en ligne

- [ ] `npm run lint`, `npm run typecheck` et `npm run build` sans erreur.
- [ ] Audit Playwright sans échec (`npm run audit`, voir le README).
- [ ] `NEXT_PUBLIC_SITE_URL` réglée sur la vraie adresse.
- [ ] `CONTACT_WEBHOOK_URL` réglée si l'hébergement n'a pas de disque durable, puis un envoi de test vérifié à l'arrivée.
- [ ] `NEXT_PUBLIC_INDEXABLE` laissée sur `false` tant que le contenu est fictif.

## Hébergement avec serveur Node (VPS, conteneur)

```bash
npm ci
npm run build
npm start            # port 3000 ; changer avec : npm start -- -p 8080
```

Placer le site derrière un serveur frontal (Caddy, nginx) qui gère le HTTPS et pose l'en-tête `x-forwarded-for`.
Le dossier `.data/` doit être inscriptible et sauvegardé : il contient des données personnelles.

## Hébergement sans serveur (Vercel et équivalents)

Importer le dépôt, choisir comme dossier racine `ai-business-lab/chasse-demande/studio/nova-corporate`, puis saisir
les variables d'environnement dans l'interface de l'hébergeur. La compilation est détectée automatiquement.

Sur ce type d'hébergement, le disque n'est pas durable : **sans `CONTACT_WEBHOOK_URL`, le formulaire répond par une
erreur** au lieu de confirmer un message perdu. Ce mode n'a pas été testé en conditions réelles.

## Passer de la démonstration à un vrai client

1. Remplacer le contenu dans `src/content/site.ts` et les coordonnées (pied de page, page Contact).
2. Retirer les mentions « fictif » et « démonstration » : `src/content/site.ts`, pages Réalisations, À propos,
   Contact, formulaire, pied de page, métadonnées.
3. Remplacer les dessins SVG par les photographies du client (avec `next/image`).
4. Ajouter mentions légales et politique de confidentialité ; adapter le texte de consentement du formulaire.
5. Régler les trois variables d'environnement, puis `NEXT_PUBLIC_INDEXABLE=true`.
6. Relancer l'audit.
