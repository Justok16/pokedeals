# Documentation technique

## Socle

| Élément | Choix |
|---|---|
| Cadre | Next.js 16 (App Router, Turbopack, `cacheComponents`), React 19, TypeScript strict |
| Styles | Tailwind CSS 4 (jetons dans `src/app/globals.css`), composants shadcn/ui |
| 3D | three.js, React Three Fiber, drei |
| Animation | GSAP + ScrollTrigger, défilement lissé Lenis |
| Validation | zod (mêmes règles navigateur et serveur) |
| Icônes | Lucide |

La documentation de Next.js qui correspond à la version installée est dans `node_modules/next/dist/docs/` : la lire
avant de modifier une convention de fichier (voir `AGENTS.md`).

## Structure

```
src/app/                 pages et fichiers spéciaux
  page.tsx               accueil
  services|expertises|realisations|a-propos|contact/page.tsx
  api/contact/route.ts   traitement du formulaire
  not-found.tsx          page 404
  layout.tsx             gabarit, métadonnées par défaut, lien d'évitement
  robots.ts sitemap.ts manifest.ts icon.svg opengraph-image.tsx
src/components/site/     en-tête, pied, hero, formulaire, fil de bronze, blocs communs
src/components/three/    scène 3D du hero
src/content/site.ts      TOUT le contenu (textes, services, équipe, études) : un seul fichier à modifier
src/lib/meta.ts          adresse du site, indexation, métadonnées par page
src/lib/contact.ts       règles du formulaire
assets/polices/          polices de l'image de partage (+ licence)
tests/audit.js           audit Playwright
```

## Direction artistique

Palette : noir `#101010`, papier `#F4F2ED`, bronze `#A58A62` (clair `#C9B08A`). Titres en Cormorant Garamond,
texte en Manrope. Les polices sont servies par le site (paquets `@fontsource`), affichées avec `font-display: swap` ;
seuls trois fichiers sont téléchargés (environ 70 Ko au total).

## Hero 3D (`src/components/three/ribbon-scene.tsx`)

- Géométrie calculée dans le code : aucun fichier 3D ni image HDR à télécharger.
- Chargé à part (`next/dynamic`, sans rendu serveur) : le texte du hero s'affiche sans attendre la 3D.
- Remplacé par un dessin fixe si WebGL manque, si le visiteur demande moins d'animations, ou en mode économie de données.
- Rendu mis en pause hors écran ; résolution abaissée si l'appareil peine ; géométrie libérée au démontage.

## Animations

`src/components/site/smooth-scroll.tsx` gère Lenis et les apparitions (`data-reveal`, `data-lines`). Les états de
départ ne s'appliquent que si JavaScript tourne (classe `js-anim`) : sans JavaScript ou avec « animations réduites »,
tout le contenu est visible d'emblée.

## Transitions et animations des pages

- `rideau.tsx` : rideau noir entre deux pages (montée 0,5 s, retrait 0,7 s). Désactivé avec « animations réduites ».
  Un clic pendant le retrait n'est jamais perdu ; si la page ne change pas, le rideau se retire seul après 4 s.
- `sommaire.tsx` : le sommaire de la page Services suit la lecture.
- `data-parallax` (visuels des Réalisations) et `data-trait` (filets qui se tracent) : gérés dans `smooth-scroll.tsx`.

## Formulaire de contact

1. Le navigateur vérifie les champs (`src/lib/contact.ts`) et place le focus sur la première erreur.
2. `POST /api/contact` revérifie tout, puis enregistre le message :
   - dans `.data/messages.jsonl` (une ligne JSON par message, dossier exclu du dépôt) ;
   - et vers `CONTACT_WEBHOOK_URL` si elle est réglée (adresse `https` uniquement).
3. Si rien n'a pu être enregistré, la réponse est une erreur 503 : le visiteur ne voit jamais de fausse confirmation.

Mode démonstration (`CONTACT_DEMO=true`) : l'étape d'enregistrement est sautée et le message de confirmation dit
que rien n'est conservé. C'est le réglage du site public de démonstration.

Protections : refus des envois venus d'un autre site (403), taille limitée à 20 Ko (413), champ piège invisible
contre les robots, 10 envois au plus par adresse IP en 10 minutes (429).

## Sécurité

En-têtes posés dans `next.config.ts` sur toutes les réponses : `Content-Security-Policy`, `X-Content-Type-Options`,
`X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`. Le site ne charge rien depuis un autre serveur.
Aucun secret dans le dépôt ; `.env*` et `.data/` sont exclus par `.gitignore`.

## Référencement

Chaque page a un titre, une description, une adresse canonique et des balises de partage (Open Graph, Twitter)
uniques, via `meta()` dans `src/lib/meta.ts`. `robots.txt` et la balise robots dépendent de `NEXT_PUBLIC_INDEXABLE`.

## Limites connues

- **Compteur d'envois en mémoire** : remis à zéro au redémarrage, non partagé entre plusieurs serveurs, et basé sur
  l'en-tête `x-forwarded-for` (fiable seulement derrière un hébergeur qui le pose lui-même).
- **Fichier `.data/`** : perdu sur un hébergement sans disque durable. Régler alors `CONTACT_WEBHOOK_URL`.
- **CSP avec `'unsafe-inline'`** : nécessaire aux scripts d'amorçage de Next.js en rendu statique. Une politique à
  jeton unique (nonce) imposerait un rendu dynamique de toutes les pages.
- **Polices non préchargées** : un bref changement de police peut se voir au tout premier affichage.
- **Aucune photographie** : les visuels sont des dessins SVG. Pas de `next/image` tant qu'il n'y a pas d'image.
- **Pas de mentions légales ni de politique de confidentialité** : à écrire avant tout usage réel du formulaire.
- **Tests manuels non faits** : vrai téléphone (fluidité 3D), lecteur d'écran, Safari et Firefox.
