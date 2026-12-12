# 78 — Répertoire des meilleurs outils et dépôts GitHub pour des sites web d'exception (12/12/2026)

Demande de l'utilisateur du 12/12/2026 (« MISSION : identifier les meilleurs outils et repositories GitHub au monde »).
Objectif à 90 jours servi : indirect (qualité des maquettes faites pour chaque « oui » d'un prospect). Rien n'est installé par cette fiche.

## Méthode et limites (à lire avant les tableaux)

- **Vérifié** : chaque dépôt des tableaux a été lu le 12/12/2026 sur ecosyste.ms (miroir public de GitHub ; l'API GitHub n'est pas ouverte ici pour les dépôts de tiers) : existence, étoiles, licence détectée, date du dernier envoi de code, état « archivé ». Ces chiffres peuvent avoir quelques jours de retard (constaté le 12/12 sur notre propre dépôt).
- **Mon jugement** : les notes sur 100 et les commentaires. Ils reposent sur ma connaissance des projets (arrêtée à mi-2026) et sur les critères demandés (rendu possible, code, intégration, documentation, activité, accessibilité, performance). Ce ne sont pas des mesures.
- **Non fait, dit clairement** : pas de fiche à 18 rubriques par outil ; pas de « top 20 » rempli quand il n'existe pas 20 dépôts de bon niveau (gabarits de pages d'accueil surtout) ; Awwwards, FWA, CSS Design Awards, Product Hunt et CodePen n'ont pas été relus un par un aujourd'hui.
- **Écartés car introuvables ou non libres** : Aceternity UI, Skiper UI et Origin UI (pas de dépôt public trouvé à l'adresse testée ; composants en partie payants), Spline et Unicorn Studio (services fermés), Framer et Webflow (plateformes payantes, hors budget 0 €).
- « Licence non détectée » ou « non standard » = à relire dans le dépôt avant tout usage commercial. Une licence absente interdit la réutilisation.
- Étoiles ≠ qualité : michalsnik/aos (28 000 ★) est dépassé ; darkroomengineering/satus (1 000 ★) est le meilleur exemple d'architecture de studio.

## 1. Bibliothèques UI premium (socles et composants accessibles)

Les socles « sans style » (Radix, React Aria, Base UI, Ark) donnent l'accessibilité ; le style reste à faire, ce qui est voulu pour un design d'auteur.

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | 130 184 | mit | 2026-12-07 | 93 | Composants copiés dans le projet (pas une dépendance) : contrôle total du style. Limite : React + Tailwind ; tout le monde l'utilise, donc risque de « look shadcn » si on ne le restyle pas. |
| [adobe/react-spectrum](https://github.com/adobe/react-spectrum) | 16 119 | apache-2.0 | 2026-12-09 | 92 | React Aria : la meilleure accessibilité du marché (clavier, lecteurs d'écran, international). Limite : plus verbeux. |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | 19 778 | mit | 2026-12-11 | 90 | Socle historique de shadcn ; très solide. Limite : rythme de sorties plus lent que Base UI. |
| [mui/base-ui](https://github.com/mui/base-ui) | 11 624 | mit | 2026-12-12 | 90 | Successeur moderne (équipe Radix + MUI), très actif. Limite : plus jeune. |
| [chakra-ui/ark](https://github.com/chakra-ui/ark) | 5 506 | mit | 2026-12-10 | 86 | Socle multi-frameworks (React, Vue, Solid, Svelte) à machines d'état. Limite : communauté plus petite. |
| [ariakit/ariakit](https://github.com/ariakit/ariakit) | 8 676 | non détectée | 2026-12-10 | 85 | Socle accessible très soigné. Limite : licence non détectée par ecosyste.ms (à relire dans le dépôt). |
| [unovue/reka-ui](https://github.com/unovue/reka-ui) | 7 002 | mit | 2026-12-11 | 84 | L'équivalent Radix pour Vue/Nuxt. |
| [nuxt/ui](https://github.com/nuxt/ui) | 7 128 | mit | 2026-12-06 | 83 | Bibliothèque complète pour Nuxt, bien finie. Limite : liée à Nuxt. |
| [unovue/shadcn-vue](https://github.com/unovue/shadcn-vue) | 10 896 | mit | 2026-12-06 | 82 | shadcn pour Vue. |
| [huntabyte/shadcn-svelte](https://github.com/huntabyte/shadcn-svelte) | 9 270 | mit | 2026-11-16 | 82 | shadcn pour Svelte. |
| [mantinedev/mantine](https://github.com/mantinedev/mantine) | 32 101 | mit | 2026-12-10 | 82 | Très complète (100+ composants, hooks). Limite : style reconnaissable, plutôt applications que vitrines. |
| [heroui-inc/heroui](https://github.com/heroui-inc/heroui) | 31 373 | apache-2.0 | 2026-12-07 | 78 | Jolie par défaut (ex-NextUI). Limite : moins personnalisable en profondeur. |
| [tailwindlabs/headlessui](https://github.com/tailwindlabs/headlessui) | 28 850 | mit | 2026-04-13 | 76 | Simple et fiable. Limite : peu de composants, dernier envoi en avril 2026. |
| [saadeghi/daisyui](https://github.com/saadeghi/daisyui) | 43 165 | mit | 2026-12-10 | 74 | Classes Tailwind prêtes, sans JavaScript : utile sur site statique. Limite : rendu vite générique. |
| [themesberg/flowbite](https://github.com/themesberg/flowbite) | 9 411 | mit | 2026-12-05 | 70 | Blocs Tailwind avec JS simple. Limite : esthétique standard. |
| [markmead/hyperui](https://github.com/markmead/hyperui) | 12 292 | mit | 2026-12-06 | 72 | Blocs HTML + Tailwind à copier, sans dépendance : bien pour sites statiques. |
| [emilkowalski/sonner](https://github.com/emilkowalski/sonner) | 13 465 | mit | 2026-08-10 | 84 | Notifications : petit composant, finition exemplaire (référence de « détail »). |
| [emilkowalski/vaul](https://github.com/emilkowalski/vaul) | 8 847 | mit | 2025-10-03 | 80 | Tiroir mobile au geste naturel. Limite : dernier envoi en octobre 2025. |
| [dip/cmdk](https://github.com/dip/cmdk) | 13 324 | mit | 2025-10-29 | 80 | Palette de commandes (⌘K). Limite : dernier envoi en octobre 2025. |
| [chakra-ui/chakra-ui](https://github.com/chakra-ui/chakra-ui) | 40 779 | mit | 2026-12-06 | 76 | Mature, accessible. Limite : orienté applications. |

## 2. Animation web

GSAP + Lenis restent le duo des studios primés ; Motion domine côté React.

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [greensock/GSAP](https://github.com/greensock/GSAP) | 31 957 | non détectée | 2026-11-04 | 97 | La référence : timelines, ScrollTrigger, SplitText, Flip, MorphSVG. Déjà notre moteur (GSAP 3.15). Licence propre à GSAP (pas MIT) : gratuite, à relire à la source avant chaque nouvel usage. |
| [motiondivision/motion](https://github.com/motiondivision/motion) | 36 290 | mit | 2026-12-11 | 93 | Ex-Framer Motion : animations déclaratives React, gestes, layout ; existe aussi en JavaScript pur. Limite : poids si mal importé. |
| [darkroomengineering/lenis](https://github.com/darkroomengineering/lenis) | 17 755 | mit | 2026-12-09 | 92 | Défilement doux standard des sites primés ; léger. Déjà utilisé chez nous. Limite : à couper si « mouvement réduit ». |
| [juliangarnier/anime](https://github.com/juliangarnier/anime) | 75 644 | mit | 2026-12-08 | 88 | Anime.js v4 : léger, élégant, modulaire. Limite : moins d'outils de défilement que GSAP. |
| [swup/swup](https://github.com/swup/swup) | 5 265 | mit | 2026-12-01 | 85 | Transitions entre pages pour sites classiques (multi-pages), actif. Bon candidat pour nos sites statiques. |
| [barbajs/barba](https://github.com/barbajs/barba) | 13 022 | mit | 2024-12-02 | 78 | Transitions de pages historiques des sites Awwwards. Limite : dernier envoi en décembre 2024. |
| [formkit/auto-animate](https://github.com/formkit/auto-animate) | 13 982 | mit | 2026-11-24 | 82 | Une ligne pour animer ajouts/retraits. Limite : effets simples. |
| [pmndrs/react-spring](https://github.com/pmndrs/react-spring) | 29 382 | mit | 2026-12-11 | 80 | Physique de ressorts. Limite : Motion l'a dépassé en usage. |
| [theatre-js/theatre](https://github.com/theatre-js/theatre) | 13 268 | apache-2.0 | 2024-08-14 | 80 | Éditeur de séquences (caméra, 3D) façon logiciel de montage. Limite : dernier envoi en août 2024. |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | 32 817 | mit | 2025-09-01 | 76 | Lecture d'animations After Effects. Limite : dernier envoi en septembre 2025 ; fichiers lourds. |
| [rive-app/rive-wasm](https://github.com/rive-app/rive-wasm) | 1 055 | mit | 2026-12-07 | 84 | Rive : animations interactives à états, plus légères que Lottie. Limite : l'éditeur est un service (offre gratuite à relire). |
| [locomotivemtl/locomotive-scroll](https://github.com/locomotivemtl/locomotive-scroll) | 8 903 | mit | 2026-12-03 | 80 | v5 bâtie sur Lenis : parallaxe par attributs HTML. |
| [mojs/mojs](https://github.com/mojs/mojs) | 18 961 | mit | 2026-07-30 | 70 | Effets « burst » graphiques. Limite : niche. |
| [michalsnik/aos](https://github.com/michalsnik/aos) | 28 047 | mit | 2024-03-26 | 55 | Apparitions au défilement par attributs. Limite : dernier envoi en mars 2024 ; à remplacer par CSS natif ou GSAP. |
| [darkroomengineering/tempus](https://github.com/darkroomengineering/tempus) | 360 | mit | 2026-10-28 | 74 | Une seule boucle d'animation partagée (propre et performant). |
| [darkroomengineering/hamo](https://github.com/darkroomengineering/hamo) | 322 | mit | 2026-12-08 | 72 | Petits hooks de studio (taille, défilement). |
| [codrops/ScrollBasedLayoutAnimations](https://github.com/codrops/ScrollBasedLayoutAnimations) | 340 | mit | 2026-10-31 | 80 | Démos Codrops : mises en page qui se transforment au défilement (GSAP Flip) ; à étudier. |
| [codrops/OnScrollTypographyAnimations](https://github.com/codrops/OnScrollTypographyAnimations) | 352 | mit | 2023-12-05 | 78 | Démos Codrops : typographie animée au défilement. Limite : 2023. |
| [lukePeavey/SplitType](https://github.com/lukePeavey/SplitType) | 738 | non détectée | 2023-12-03 | 68 | Découpe du texte en lettres/mots (alternative à SplitText). Limite : dernier envoi en 2023, licence non détectée. |
| [Wombosvideo/tw-animate-css](https://github.com/Wombosvideo/tw-animate-css) | 824 | mit | 2026-02-28 | 66 | Animations CSS pour Tailwind 4 (remplace tailwindcss-animate). |

## 3. 3D et WebGL



| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 120 285 | mit | 2026-12-04 | 96 | Le standard 3D du web ; WebGPU et TSL en cours. Limite : courbe d'apprentissage. |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 34 251 | mit | 2026-12-08 | 93 | Three.js en composants React ; écosystème énorme. |
| [pmndrs/drei](https://github.com/pmndrs/drei) | 10 242 | mit | 2026-12-07 | 91 | Boîte à outils R3F (caméras, environnements, texte, défilement). |
| [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) | 3 042 | zlib | 2026-11-22 | 86 | Effets d'image performants (bloom, grain, profondeur de champ). |
| [pmndrs/react-postprocessing](https://github.com/pmndrs/react-postprocessing) | 1 940 | mit | 2026-10-21 | 82 | Les mêmes effets en composants R3F. |
| [oframe/ogl](https://github.com/oframe/ogl) | 4 780 | non détectée | 2025-04-13 | 84 | WebGL minimal, apprécié des studios pour des effets légers. Limite : dernier envoi en avril 2025 ; licence non détectée. |
| [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) | 26 590 | apache-2.0 | 2026-12-04 | 86 | Moteur complet (physique, éditeur). Limite : lourd pour une vitrine. |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | 49 071 | mit | 2026-12-10 | 86 | 2D WebGL/WebGPU très rapide (effets, particules). |
| [threlte/threlte](https://github.com/threlte/threlte) | 3 374 | mit | 2026-12-04 | 82 | Three.js pour Svelte. |
| [Tresjs/tres](https://github.com/Tresjs/tres) | 3 803 | mit | 2026-12-10 | 80 | Three.js pour Vue. |
| [playcanvas/engine](https://github.com/playcanvas/engine) | 17 440 | mit | 2026-12-05 | 82 | Moteur performant ; très bon sur mobile. |
| [google/model-viewer](https://github.com/google/model-viewer) | 8 366 | apache-2.0 | 2026-11-18 | 84 | Afficher un objet 3D avec une simple balise, réalité augmentée incluse : utile pour un artisan (meuble, pièce). |
| [sparkjsdev/spark](https://github.com/sparkjsdev/spark) | 4 053 | mit | 2026-12-08 | 82 | Rendu « Gaussian splats » (scènes scannées) dans Three.js ; récent et actif. |
| [patriciogonzalezvivo/lygia](https://github.com/patriciogonzalezvivo/lygia) | 3 565 | non standard (à relire) | 2026-10-24 | 84 | Bibliothèque de shaders réutilisables. Limite : licence propre (à relire pour usage commercial). |
| [FarazzShaikh/THREE-CustomShaderMaterial](https://github.com/FarazzShaikh/THREE-CustomShaderMaterial) | 1 377 | mit | 2025-10-12 | 78 | Étendre les matériaux Three.js par shader sans tout réécrire. |

## 4. Composants React animés (à copier)

Tous à restyler : repris tels quels, ils donnent un site « déjà vu ».

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [DavidHDev/react-bits](https://github.com/DavidHDev/react-bits) | 53 953 | non standard (à relire) | 2026-12-06 | 90 | La plus riche collection d'effets (textes, fonds, curseurs). Licence non standard : à relire avant usage commercial. |
| [magicuidesign/magicui](https://github.com/magicuidesign/magicui) | 24 048 | mit | 2026-12-01 | 87 | Composants animés pour pages d'accueil, compatibles shadcn. |
| [ibelick/motion-primitives](https://github.com/ibelick/motion-primitives) | 7 161 | mit | 2026-09-28 | 85 | Primitives sobres et élégantes. Limite : dernier envoi en septembre 2026. |
| [imskyleen/animate-ui](https://github.com/imskyleen/animate-ui) | 5 280 | non standard (à relire) | 2026-12-06 | 83 | Composants animés (Motion + shadcn). Licence non standard : à relire. |
| [kokonut-labs/kokonutui](https://github.com/kokonut-labs/kokonutui) | 2 462 | mit | 2026-12-07 | 78 | Composants soignés, plus petit projet. |
| [ui-layouts/uilayouts](https://github.com/ui-layouts/uilayouts) | 3 794 | mit | 2026-08-23 | 76 | Mises en page et effets. Limite : dernier envoi en août 2026. |
| [pqoqubbw/icons](https://github.com/pqoqubbw/icons) | 8 347 | mit | 2026-11-15 | 78 | Icônes Lucide animées. |
| [shuding/cobe](https://github.com/shuding/cobe) | 6 112 | mit | 2026-12-02 | 82 | Globe WebGL de 5 Ko. |
| [uiverse-io/galaxy](https://github.com/uiverse-io/galaxy) | 14 083 | mit | 2024-09-02 | 66 | Milliers de petits éléments CSS de la communauté. Limite : qualité inégale, 2024. |
| [ibelick/background-snippets](https://github.com/ibelick/background-snippets) | 2 028 | non détectée | 2024-09-26 | 64 | Fonds CSS à copier. Limite : 2024, licence non détectée. |
| [paper-design/shaders](https://github.com/paper-design/shaders) | 4 159 | apache-2.0 | 2026-12-02 | 86 | Fonds et dégradés en shaders, sans dépendance, très beaux (mesh gradients, grain). |
| [tsparticles/tsparticles](https://github.com/tsparticles/tsparticles) | 9 159 | mit | 2026-12-10 | 76 | Particules configurables. Limite : effet vite daté si mal dosé. |
| [nolimits4web/swiper](https://github.com/nolimits4web/swiper) | 41 918 | mit | 2026-12-02 | 84 | Carrousel tactile de référence. |
| [davidjerleke/embla-carousel](https://github.com/davidjerleke/embla-carousel) | 8 536 | mit | 2026-11-01 | 85 | Carrousel léger et précis, sans style imposé. |
| [dimsemenov/PhotoSwipe](https://github.com/dimsemenov/PhotoSwipe) | 25 320 | mit | 2025-12-04 | 82 | Galerie photo plein écran au doigt. Limite : dernier envoi en décembre 2025. |
| [0xGF/boneyard](https://github.com/0xGF/boneyard) | 7 620 | mit | 2026-08-31 | 74 | Écrans de chargement « squelette » générés automatiquement. |

## 5 et 10. Pages d'accueil, gabarits et sites complets

Constat honnête : il existe peu de dépôts libres de niveau « studio primé ». Les meilleurs studios publient leurs outils, rarement leurs sites. Je ne remplis pas un « top 20 » avec des gabarits moyens.

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [darkroomengineering/satus](https://github.com/darkroomengineering/satus) | 1 012 | mit | 2026-11-02 | 88 | Le socle de départ du studio darkroom (ex-Studio Freight, auteurs de Lenis) : Next.js, Lenis, GSAP, WebGL. Le meilleur exemple public d'architecture de studio. |
| [basementstudio/website-2k25](https://github.com/basementstudio/website-2k25) | 273 | non détectée | 2026-12-10 | 86 | Le vrai site 3D du studio basement, code ouvert. À étudier, pas à copier (licence non détectée). |
| [brunosimon/folio-2019](https://github.com/brunosimon/folio-2019) | 4 747 | mit | 2024-05-25 | 84 | Portfolio 3D célèbre (voiture pilotable), MIT. Limite : 2019, à lire pour apprendre. |
| [14islands/r3f-scroll-rig](https://github.com/14islands/r3f-scroll-rig) | 989 | mit | 2025-12-17 | 82 | Marier défilement HTML et WebGL (studio 14islands). Limite : dernier envoi en décembre 2025. |
| [pmndrs/examples](https://github.com/pmndrs/examples) | 140 | mit | 2026-11-30 | 78 | Exemples officiels R3F. |
| [arthelokyo/astrowind](https://github.com/arthelokyo/astrowind) | 6 188 | mit | 2026-09-12 | 80 | Gabarit Astro + Tailwind propre et rapide (dépôt anciennement onwidget/astrowind). |
| [satnaing/astro-paper](https://github.com/satnaing/astro-paper) | 5 249 | mit | 2026-12-11 | 80 | Blog Astro minimal, accessible, très rapide. |
| [withastro/starlight](https://github.com/withastro/starlight) | 9 725 | mit | 2026-12-09 | 84 | Documentation Astro : modèle d'accessibilité et de vitesse. |
| [shadcn-ui/taxonomy](https://github.com/shadcn-ui/taxonomy) | 19 281 | mit | 2026-04-20 | 78 | Application modèle Next.js. Limite : dernier envoi en avril 2026. |
| [nextjs/saas-starter](https://github.com/nextjs/saas-starter) | 16 295 | mit | 2025-12-11 | 78 | Départ officiel Next.js (connexion, paiement). Limite : dernier envoi en décembre 2025. |
| [timlrx/tailwind-nextjs-starter-blog](https://github.com/timlrx/tailwind-nextjs-starter-blog) | 10 550 | mit | 2026-02-08 | 76 | Blog Next.js très utilisé. |
| [steven-tey/precedent](https://github.com/steven-tey/precedent) | 5 115 | mit | 2024-10-02 | 70 | Gabarit soigné. Limite : 2024. |
| [medusajs/medusa](https://github.com/medusajs/medusa) | 37 684 | non standard (à relire) | 2026-12-11 | 84 | Commerce en ligne libre et moderne (le moteur ; la vitrine est à faire). |
| [saleor/storefront](https://github.com/saleor/storefront) | 1 658 | non standard (à relire) | 2026-12-02 | 76 | Vitrine Next.js pour Saleor. |
| [vercel/commerce](https://github.com/vercel/commerce) | 14 309 | mit | 2026-10-19 **archivé** | 70 | Vitrine de référence Next.js. **Archivé** : à lire seulement. |
| [adrianhajdin/award-winning-website](https://github.com/adrianhajdin/award-winning-website) | 1 154 | non détectée | 2024-11-25 | 72 | Tutoriel d'un site « à effets » (GSAP). Pédagogique ; licence non détectée. |
| [emmabostian/developer-portfolios](https://github.com/emmabostian/developer-portfolios) | 27 517 | non détectée | 2026-11-02 | 70 | Liste de portfolios pour l'inspiration. |
| [cruip/tailwind-landing-page-template](https://github.com/cruip/tailwind-landing-page-template) | 4 529 | non détectée | 2025-12-12 | 68 | Page d'accueil Tailwind gratuite, propre. Licence non détectée ; rendu classique. |

## 6. Design systems

À étudier pour la rigueur (jetons, accessibilité, documentation) plus que pour la beauté.

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [adobe/spectrum-web-components](https://github.com/adobe/spectrum-web-components) | 1 585 | apache-2.0 | 2026-12-11 | 86 | Spectrum d'Adobe en composants web. |
| [carbon-design-system/carbon](https://github.com/carbon-design-system/carbon) | 9 687 | apache-2.0 | 2026-12-11 | 86 | IBM Carbon : documentation exemplaire. |
| [primer/css](https://github.com/primer/css) | 13 068 | mit | 2026-12-11 | 82 | GitHub Primer. |
| [microsoft/fluentui](https://github.com/microsoft/fluentui) | 20 467 | non standard (à relire) | 2026-12-10 | 82 | Microsoft Fluent. |
| [material-components/material-web](https://github.com/material-components/material-web) | 11 531 | apache-2.0 | 2026-12-11 | 80 | Material 3 en composants web. |
| [alphagov/govuk-frontend](https://github.com/alphagov/govuk-frontend) | 1 488 | mit | 2026-12-10 | 88 | Service public britannique : la référence mondiale de clarté et d'accessibilité. |
| [GouvernementFR/dsfr](https://github.com/GouvernementFR/dsfr) | 405 | non standard (à relire) | 2026-12-02 | 84 | Système de design de l'État français. Attention : son usage est réservé aux sites de l'État ; à étudier, pas à réutiliser. |
| [uswds/uswds](https://github.com/uswds/uswds) | 7 260 | non standard (à relire) | 2026-12-08 | 80 | Système de design fédéral américain. |
| [ant-design/ant-design](https://github.com/ant-design/ant-design) | 100 500 | mit | 2026-12-05 | 78 | Très complet pour applications de gestion. |
| [argyleink/open-props](https://github.com/argyleink/open-props) | 5 600 | mit | 2026-10-11 | 84 | Jetons de design en variables CSS, sans framework : parfait pour nos sites statiques. |
| [lit/lit](https://github.com/lit/lit) | 21 922 | bsd-3-clause | 2026-12-08 | 80 | Base pour écrire ses propres composants web. |
| [shoelace-style/shoelace](https://github.com/shoelace-style/shoelace) | 13 814 | mit | 2026-05-14 **archivé** | 70 | Composants web. **Archivé** (suite : Web Awesome). |

## 7. Typographie, icônes, images et vidéo

Hors GitHub (pages lues lors de nos recherches précédentes) : Fontshare (polices de fonderie gratuites, licence ITF lue le 28/10), Unsplash (photos).

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [fontsource/fontsource](https://github.com/fontsource/fontsource) | 6 318 | mit | 2026-12-03 | 88 | Polices libres à héberger soi-même (notre règle : pas de Google Fonts en direct). |
| [google/fonts](https://github.com/google/fonts) | 20 864 | non détectée | 2026-12-08 | 84 | Les fichiers sources des polices libres. |
| [rsms/inter](https://github.com/rsms/inter) | 20 180 | ofl-1.1 | 2024-11-19 | 86 | Inter : la police d'interface de référence (OFL). |
| [vercel/geist-font](https://github.com/vercel/geist-font) | 3 824 | ofl-1.1 | 2026-11-06 | 82 | Geist : sans et mono modernes (OFL). |
| [shuding/react-wrap-balancer](https://github.com/shuding/react-wrap-balancer) | 4 213 | mit | 2026-03-25 | 76 | Titres équilibrés. Aujourd'hui, `text-wrap: balance` en CSS suffit souvent. |
| [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | 26 449 | non standard (à relire) | 2026-12-12 | 86 | Icônes fines et cohérentes. |
| [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | 22 992 | mit | 2026-12-09 | 84 | 5 000+ icônes MIT. |
| [lovell/sharp](https://github.com/lovell/sharp) | 32 899 | apache-2.0 | 2026-12-04 | 92 | Traitement d'images le plus rapide (AVIF, WebP). |
| [GoogleChromeLabs/squoosh](https://github.com/GoogleChromeLabs/squoosh) | 26 287 | apache-2.0 | 2026-12-06 | 82 | Compression d'images dans le navigateur. |
| [unjs/ipx](https://github.com/unjs/ipx) | 2 463 | mit | 2026-12-06 | 78 | Service de redimensionnement d'images. |
| [svg/svgo](https://github.com/svg/svgo) | 22 866 | mit | 2026-12-06 | 86 | Alléger les SVG (déjà en réserve chez nous). |
| [video-dev/hls.js](https://github.com/video-dev/hls.js) | 17 082 | non standard (à relire) | 2026-12-04 | 84 | Vidéo en flux adaptatif. |
| [muxinc/media-chrome](https://github.com/muxinc/media-chrome) | 2 774 | mit | 2026-11-12 | 80 | Lecteur vidéo en composants web, entièrement stylable. |
| [sampotts/plyr](https://github.com/sampotts/plyr) | 29 963 | mit | 2026-12-01 | 78 | Lecteur vidéo simple et accessible. |
| [vercel/satori](https://github.com/vercel/satori) | 14 258 | mpl-2.0 | 2026-12-03 | 80 | Fabriquer des images de partage à partir de HTML/CSS. |

## 8. Expériences immersives et effets expérimentaux



| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [martinlaxenaire/gpu-curtains](https://github.com/martinlaxenaire/gpu-curtains) | 192 | mit | 2026-11-24 | 82 | Plans HTML convertis en WebGPU (images déformées au défilement). Jeune, actif. |
| [martinlaxenaire/curtainsjs](https://github.com/martinlaxenaire/curtainsjs) | 1 835 | mit | 2025-04-03 | 76 | La version WebGL, plus ancienne (avril 2025). |
| [regl-project/regl](https://github.com/regl-project/regl) | 5 613 | mit | 2026-12-01 | 80 | WebGL fonctionnel, bas niveau. |
| [processing/p5.js](https://github.com/processing/p5.js) | 24 486 | lgpl-2.1 | 2026-12-04 | 82 | Art génératif, idéal pour prototyper un fond. |
| [mattdesl/canvas-sketch](https://github.com/mattdesl/canvas-sketch) | 5 341 | mit | 2026-06-02 | 78 | Atelier d'art génératif. |
| [shader-park/shader-park-core](https://github.com/shader-park/shader-park-core) | 833 | mit | 2026-10-05 | 74 | Sculpter des formes par code. |
| [aframevr/aframe](https://github.com/aframevr/aframe) | 17 742 | mit | 2026-07-13 | 76 | Réalité virtuelle en balises HTML. |
| [visgl/deck.gl](https://github.com/visgl/deck.gl) | 14 883 | mit | 2026-12-12 | 84 | Cartes et données en 3D. |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) | 12 292 | non standard (à relire) | 2026-12-11 | 86 | Cartes vectorielles libres (carte de zone d'intervention d'un artisan). |
| [vasturiano/three-globe](https://github.com/vasturiano/three-globe) | 1 672 | mit | 2026-11-30 | 76 | Globe de données. |
| [protectwise/troika](https://github.com/protectwise/troika) | 2 011 | mit | 2026-11-28 | 78 | Texte net en 3D (troika-three-text). |
| [pmndrs/uikit](https://github.com/pmndrs/uikit) | 3 273 | non standard (à relire) | 2026-11-27 | 78 | Interfaces dans la scène 3D. Licence non standard. |
| [pmndrs/react-three-rapier](https://github.com/pmndrs/react-three-rapier) | 2 008 | mit | 2026-10-12 | 78 | Physique pour R3F. |
| [cables-gl/cables](https://github.com/cables-gl/cables) | 579 | non détectée | 2026-12-09 | 78 | Éditeur visuel WebGL par nœuds. Licence non détectée. |
| [tengbao/vanta](https://github.com/tengbao/vanta) | 7 508 | mit | 2024-03-03 | 62 | Fonds 3D animés tout prêts. Limite : 2024, effet très vu. |
| [cocopon/tweakpane](https://github.com/cocopon/tweakpane) | 4 869 | mit | 2026-03-15 | 80 | Panneau de réglages pour ajuster un effet en direct. |
| [pmndrs/leva](https://github.com/pmndrs/leva) | 6 285 | mit | 2025-11-09 | 76 | Idem pour React. Limite : novembre 2025. |

## 9. Outils d'IA pour l'interface

Claude Code est déjà notre outil principal, avec les skills installés (impeccable, taste-design, emil-design-eng, review-animations…). Les dépôts ci-dessous sont des compléments ou des alternatives.

| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [onlook-dev/onlook](https://github.com/onlook-dev/onlook) | 28 203 | apache-2.0 | 2026-12-06 | 84 | « Figma pour le code » : éditer visuellement une application React, l'IA écrit le code. |
| [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code) | 81 647 | mit | 2026-11-15 | 80 | Une capture devient du HTML/Tailwind/React. Pour ses propres maquettes, jamais pour copier un tiers. |
| [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | 20 209 | mit | 2026-12-04 | 78 | Générateur d'applications dans le navigateur, modèles au choix. |
| [dyad-sh/dyad](https://github.com/dyad-sh/dyad) | 22 592 | non standard (à relire) | 2026-12-10 | 78 | Générateur local d'applications. Licence non standard. |
| [cline/cline](https://github.com/cline/cline) | 72 083 | apache-2.0 | 2026-12-05 | 82 | Agent de code dans VS Code. |
| [continuedev/continue](https://github.com/continuedev/continue) | 36 654 | apache-2.0 | 2026-12-09 | 78 | Assistant de code ouvert. |
| [vercel/ai](https://github.com/vercel/ai) | 28 504 | non standard (à relire) | 2026-12-11 | 84 | Boîte à outils pour interfaces d'IA. |
| [penpot/penpot](https://github.com/penpot/penpot) | 63 245 | mpl-2.0 | 2026-12-07 | 86 | Outil de design libre (alternative à Figma), exporte du CSS réel. |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | 137 215 | mit | 2026-12-10 | 80 | Croquis de maquettes rapides. |
| [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | 31 336 | apache-2.0 | 2026-12-08 | 90 | Mesure performance, accessibilité, SEO (déjà utilisé). |
| [harlan-zw/unlighthouse](https://github.com/harlan-zw/unlighthouse) | 4 968 | mit | 2026-11-24 | 82 | Lighthouse sur tout un site d'un coup. |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | 7 998 | mpl-2.0 | 2026-12-08 | 90 | Moteur de tests d'accessibilité de référence. |
| [pa11y/pa11y](https://github.com/pa11y/pa11y) | 4 611 | lgpl-3.0 | 2026-11-16 | 78 | Tests d'accessibilité en ligne de commande. |

## Annexe : frameworks, styles et gestion de contenu



| Dépôt | ★ | Licence | Dernier envoi | Note /100 | Pourquoi, limites, usage |
|---|---|---|---|---|---|
| [withastro/astro](https://github.com/withastro/astro) | 64 666 | non standard (à relire) | 2026-12-09 | 95 | Le meilleur choix pour des sites vitrines : HTML d'abord, zéro JavaScript par défaut, îlots interactifs. Licence signalée « non standard » par ecosyste.ms (à relire). |
| [vercel/next.js](https://github.com/vercel/next.js) | 143 859 | mit | 2026-11-30 | 90 | Standard React pour sites-applications. Limite : complexité, poids. |
| [nuxt/nuxt](https://github.com/nuxt/nuxt) | 61 210 | mit | 2026-12-09 | 88 | L'équivalent Vue, très soigné. |
| [sveltejs/kit](https://github.com/sveltejs/kit) | 20 940 | mit | 2026-12-07 | 88 | Léger, transitions natives élégantes. |
| [remix-run/react-router](https://github.com/remix-run/react-router) | 56 666 | mit | 2026-12-09 | 84 | React Router 7 (ex-Remix). |
| [vitejs/vite](https://github.com/vitejs/vite) | 84 609 | mit | 2026-12-11 | 92 | Outil de construction de référence. |
| [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) | 99 195 | mit | 2026-12-04 | 90 | CSS utilitaire v4. |
| [unocss/unocss](https://github.com/unocss/unocss) | 18 999 | non standard (à relire) | 2026-12-11 | 80 | Alternative plus légère. |
| [gohugoio/hugo](https://github.com/gohugoio/hugo) | 90 686 | apache-2.0 | 2026-12-10 | 82 | Générateur statique le plus rapide. |
| [payloadcms/payload](https://github.com/payloadcms/payload) | 46 201 | mit | 2026-12-10 | 90 | CMS headless moderne, s'installe dans Next.js. |
| [directus/directus](https://github.com/directus/directus) | 39 077 | non standard (à relire) | 2026-12-09 | 84 | CMS sur base SQL. Licence non standard (BSL). |
| [strapi/strapi](https://github.com/strapi/strapi) | 73 676 | non standard (à relire) | 2026-12-07 | 82 | CMS headless le plus répandu. |
| [sanity-io/sanity](https://github.com/sanity-io/sanity) | 6 423 | mit | 2026-12-11 | 84 | Studio libre, hébergement de contenu en service. |
| [Thinkmill/keystatic](https://github.com/Thinkmill/keystatic) | 2 551 | mit | 2026-12-07 | 82 | CMS dans les fichiers du dépôt : parfait pour petits sites Astro. |
| [decaporg/decap-cms](https://github.com/decaporg/decap-cms) | 19 510 | mit | 2026-12-06 | 76 | CMS Git historique (ex-Netlify CMS). |
| [tinacms/tinacms](https://github.com/tinacms/tinacms) | 13 901 | apache-2.0 | 2026-12-05 | 78 | Édition visuelle sur Git. |
| [QwikDev/partytown](https://github.com/QwikDev/partytown) | 13 836 | mit | 2026-12-01 | 76 | Déporte les scripts tiers hors du fil principal. |
| [GoogleChromeLabs/quicklink](https://github.com/GoogleChromeLabs/quicklink) | 11 314 | apache-2.0 | 2026-11-01 | 76 | Précharge les liens visibles. |

## Les trois stacks

**A. Ultra-premium (l'effet visuel avant tout)** : Next.js + React, Tailwind 4, socle Base UI ou React Aria restylé à la main, GSAP (ScrollTrigger, SplitText, Flip) + Lenis, Motion pour les micro-interactions, Three.js via React Three Fiber + drei + postprocessing, shaders (lygia, paper-design/shaders), polices de fonderie hébergées (Fontshare, Fontsource), images par sharp (AVIF), vidéo par hls.js + media-chrome, CMS Payload ou Sanity. Compromis : lourd à maintenir, exige un vrai travail de performance et un repli « mouvement réduit ».

**B. Studio international (équilibre)** : Astro (pages statiques, îlots React seulement là où il faut), Tailwind 4 ou CSS moderne + Open Props, shadcn/ui restylé pour les rares composants interactifs, GSAP + Lenis, transitions de pages natives (View Transitions) ou Swup, un seul moment WebGL léger (OGL ou paper-design/shaders), Keystatic ou Payload, contrôles Lighthouse + axe-core à chaque mise en ligne. Compromis : moins spectaculaire que A, mais rapide, accessible et tenable par une petite équipe. **C'est la plus proche de ce que fait déjà DIG16.**

**C. Expérimentale (immersif)** : Three.js (WebGPU/TSL) ou R3F, Theatre.js pour la mise en scène, gpu-curtains, Spark (scènes scannées), Rapier (physique), Rive, tweakpane pour régler. Compromis : coûteux, fragile sur vieux téléphones, accessibilité difficile ; à réserver à une page événement.

## Répertoire final

**30 dépôts incontournables** : greensock/GSAP, darkroomengineering/lenis, motiondivision/motion, juliangarnier/anime, swup/swup, mrdoob/three.js, pmndrs/react-three-fiber, pmndrs/drei, pmndrs/postprocessing, oframe/ogl, patriciogonzalezvivo/lygia, paper-design/shaders, withastro/astro, vercel/next.js, sveltejs/kit, vitejs/vite, tailwindlabs/tailwindcss, shadcn-ui/ui, adobe/react-spectrum, mui/base-ui, radix-ui/primitives, DavidHDev/react-bits, magicuidesign/magicui, ibelick/motion-primitives, argyleink/open-props, fontsource/fontsource, lovell/sharp, payloadcms/payload, darkroomengineering/satus, dequelabs/axe-core.

**20 outils à connaître** : GSAP, Lenis, Motion, Three.js, React Three Fiber, Astro, Next.js, Tailwind, shadcn/ui, React Aria, Rive, Theatre.js, Penpot, Lighthouse, axe-core, sharp, SVGO, Fontshare, Payload, Claude Code avec ses skills de design.

**10 ressources les plus impressionnantes à l'œil** : basementstudio/website-2k25, brunosimon/folio-2019, paper-design/shaders, DavidHDev/react-bits, darkroomengineering/satus, les démos Codrops (ScrollBasedLayoutAnimations, OnScrollTypographyAnimations), sparkjsdev/spark, martinlaxenaire/gpu-curtains, pmndrs/drei (ses exemples), shuding/cobe.

**10 outils au plus fort potentiel créatif** : GSAP, Three.js, lygia, Theatre.js, Rive, gpu-curtains, OGL, p5.js, Motion, View Transitions (natif au navigateur).

**10 projets à étudier pour apprendre** : darkroomengineering/satus, basementstudio/website-2k25, brunosimon/folio-2019, 14islands/r3f-scroll-rig, pmndrs/examples, les deux dépôts Codrops, withastro/starlight (accessibilité), alphagov/govuk-frontend (clarté), emilkowalski/sonner (finition d'un petit composant), adrianhajdin/award-winning-website (pas à pas GSAP).

**Stack recommandée pour DIG16** : rester sur notre base actuelle, qui est la stack B sans framework : HTML/CSS écrits à la main, GSAP 3.15 + ScrollTrigger + Lenis, polices hébergées, images optimisées, contrôle `controle_site.js`. Raisons : sites d'artisans de 1 à 5 pages, vitesse 99-100 déjà mesurée, aucune dépendance à maintenir chez le client, budget 0 €. React, Next.js et la 3D n'apporteraient rien à un boulanger et coûteraient en vitesse.

**Ce que cette étude ajoute à notre réserve (rien installé)** :
1. **View Transitions natives, sinon Swup** : transitions entre pages pour un site multi-pages. Le ressortir quand : premier site client de plusieurs pages.
2. **paper-design/shaders** : fond animé léger pour un haut de page Prestige. Le ressortir quand : formule Prestige vendue ; repli image fixe si mouvement réduit.
3. **Open Props** : jetons CSS (espacements, courbes d'animation) pour harmoniser nos socles. Le ressortir quand : second socle métier après la boulangerie.
4. **google/model-viewer** : objet 3D en une balise. Le ressortir quand : un artisan fournit un modèle 3D (meuble, pièce).
5. **MapLibre** : carte de la zone d'intervention sans Google Maps. Le ressortir quand : un client veut une carte.
6. **embla-carousel et PhotoSwipe** : galerie de réalisations au doigt. Le ressortir quand : un client a plus de 12 photos.
7. **Unlighthouse** : Lighthouse sur toutes les pages d'un site. Le ressortir quand : un site dépasse 10 pages.
8. **Keystatic** : laisser un client modifier ses textes lui-même. Le ressortir quand : un client le demande (formule avec mises à jour).
9. **satus, website-2k25, folio-2019** : à lire avant une fabrication Prestige, avec `effets-prestige.md`.

**Plan d'apprentissage et d'intégration (progressif)** :
1. Maintenant : rien à changer ; les lots de mails passent avant.
2. Au premier « oui » : socle boulangerie tel quel ; essayer View Transitions sur la maquette si elle a 2 pages.
3. Au premier client payant : Open Props dans le second socle ; embla + PhotoSwipe si galerie.
4. Première formule Prestige : un seul effet WebGL (paper-design/shaders ou OGL), mesuré sur téléphone, avec repli.
5. Si un jour un client demande un site-application (espace client, boutique) : stack B avec Astro + Payload ou Medusa.

## Annexe : comparaison avec le PDF d'une autre IA (« Répertoire Ultime : Créer des Sites Web d'Exception », reçu le 12/12/2026)

PDF de 9 pages (Google Docs), même mission. Ses dépôts ont été relus le 12/12 sur ecosyste.ms (même limite : quelques jours de retard possibles).

**D'accord avec nous** : GSAP + Lenis + Motion pour le mouvement ; Three.js, React Three Fiber, postprocessing, OGL pour la 3D ; shadcn/ui, Base UI, Radix, React Aria, Ark pour les socles ; Astro pour les vitrines ; Payload et Sanity pour le contenu ; « popularité ≠ excellence ».

**Erreurs ou points faibles du PDF (vérifiés)** :
- Sa liste des « 30 dépôts incontournables » contient des dépôts presque vides : draftbase-co/sdk (0 ★), YutaUra/bestcss (0 ★), sami12344/framer-motion (0 ★, 2023, sans licence), Dass23M/Portfolio (2 ★), IPedrax/motion-ui (2 ★), josedacosta/tailwindcss-obfuscator (9 ★), DevMartinese/awwwards-animations-skill (16 ★, sans licence), CreativesLibrary/Components (17 ★), darkroomengineering/lenify (21 ★, une extension Chrome). Ce ne sont pas des références mondiales.
- Deux adresses introuvables : ZenithFr/web-element-repositories et dmnsgn/WebGL-WebGPU-frameworks-libraries.md (404 le 12/12).
- Chiffres faux ou anciens : Radix « ~93k ★ » (lu : 19 778) ; Strapi « ~60k ★, MIT » (lu : 73 676, licence non standard) ; Precedent « ~3,0k ★ » (lu : 5 115) ; next-forge est sous vercel/next-forge (7 808 ★), pas un dépôt personnel.
- Plusieurs « classements » listent des techniques ou des services, pas des dépôts (« Shaders GLSL », « Technique FLIP », Figma, Framer, Webflow, Cursor, v0, Lovable : payants ou fermés, hors budget 0 €).
- Les numéros de version cités (Motion 15.0.1, Three.js 0.187.0, R3F 9.8.2…) n'ont pas été vérifiés ici : à relire à la source avant de les citer.

**Ajouts utiles du PDF, vérifiés et gardés** :

| Dépôt | ★ | Licence | Dernier envoi | Intérêt |
|---|---|---|---|---|
| [nolly-studio/cult-ui](https://github.com/nolly-studio/cult-ui) | 7 893 | mit | 2026-10-29 | Composants animés pour shadcn, bon niveau |
| [chakra-ui/park-ui](https://github.com/chakra-ui/park-ui) | 2 388 | mit | 2026-04-10 | Composants à copier sur Ark UI + Panda CSS |
| [vercel/next-forge](https://github.com/vercel/next-forge) | 7 808 | mit | 2026-05-28 | Socle Next.js complet (monorepo) |
| [sadmann7/skateshop](https://github.com/sadmann7/skateshop) | 5 419 | mit | 2026-12-08 | Boutique en ligne libre Next.js, à étudier |
| [ixartz/SaaS-Boilerplate](https://github.com/ixartz/SaaS-Boilerplate) | 7 493 | mit | 2026-11-01 | Socle d'application Next.js |
| [TanStack/router](https://github.com/TanStack/router) | 15 518 | mit | 2026-12-11 | Routeur typé + TanStack Start |
| [chakra-ui/panda](https://github.com/chakra-ui/panda) | 6 271 | mit | 2026-12-09 | CSS typé généré à la construction |
| [vanilla-extract-css/vanilla-extract](https://github.com/vanilla-extract-css/vanilla-extract) | 10 462 | mit | 2026-12-09 | Styles en TypeScript sans code à l'exécution |
| [gkjohnson/three-mesh-bvh](https://github.com/gkjohnson/three-mesh-bvh) | 3 615 | mit | 2026-12-12 | Accélère les calculs sur objets 3D |
| [CesiumGS/cesium](https://github.com/CesiumGS/cesium) | 16 041 | apache-2.0 | 2026-12-11 | Globes et terrains 3D |
| [goldfire/howler.js](https://github.com/goldfire/howler.js) | 25 480 | mit | 2025-11-23 | Sons d'interface (à doser ; jamais de son automatique) |
| [amandaghassaei/gpu-io](https://github.com/amandaghassaei/gpu-io) | 1 495 | mit | 2024-01-31 | Simulations sur carte graphique ; plus mis à jour depuis janvier 2024 |
| [mui/material-ui](https://github.com/mui/material-ui), [palantir/blueprint](https://github.com/palantir/blueprint), [primefaces/primereact](https://github.com/primefaces/primereact), [rsuite/rsuite](https://github.com/rsuite/rsuite), [grommet/grommet](https://github.com/grommet/grommet) | 99 471 / 22 278 / 8 311 / 8 697 / 8 352 | mit ou apache-2.0 | décembre 2026 | Bibliothèques d'applications de gestion : solides, hors sujet pour des vitrines |

Idées natives au navigateur citées par le PDF et justes : animations pilotées par le défilement en CSS, View Transitions, Web Animations API : à préférer à une bibliothèque quand elles suffisent (déjà dans notre réserve pour View Transitions).

**Conclusion inchangée** : la recommandation pour DIG16 reste notre base actuelle (HTML/CSS à la main, GSAP + Lenis). Le PDF recommande Next.js + Cursor + Figma : adapté à une équipe de studio, pas à des sites d'artisans de 1 à 5 pages avec un budget de 0 €.

## Annexe 2 : comparaison avec un second PDF (« Créer des sites web d'exception — Field guide 2026 », 54 pages, reçu le 12/12/2026)

Même mission, document daté du 12/12/2026. Dépôts relus le 12/12 sur ecosyste.ms.

**Qualité : bien meilleure que le premier PDF.** Les étoiles qu'il annonce concordent avec nos relevés (shadcn/ui ~130k, Radix ~19,5k contre 19 778 lus, Motion ~36,3k, GSAP ~32,1k, Lenis ~17,7k, Three.js ~121k contre 120 285 lus). Il sépare les dépôts libres des produits fermés, signale quand une donnée n'est pas confirmée, rappelle qu'une licence MIT ne couvre pas les images et polices d'un gabarit, et qu'Aider n'a plus d'envoi depuis mai 2026 (confirmé : 2026-05-22). Sa liste des 30 dépôts recoupe la nôtre aux deux tiers.

**Points à corriger ou à nuancer** :
- Ses gabarits de pages d'accueil confirment notre constat : peu de dépôts de niveau studio. Il classe un portfolio à 149 ★ sans envoi depuis février 2024 (realstoman/nextjs-tailwindcss-portfolio) et en cite d'autres à 7 ★ ou 0 ★, en le disant honnêtement.
- « Cruip : GPL » : licence non détectée par ecosyste.ms ; à relire dans le dépôt avant tout usage.
- weijunext/landing-page-boilerplate (noté 90) : 1 349 ★, licence non détectée, dernier envoi en janvier 2026 : note trop haute à mon avis.
- calcom/cal.com et dubinc/dub : non retrouvés sur ecosyste.ms le 12/12 (non vérifiés ici, pas forcément faux).
- Recommandation centrale « Next.js + shadcn/ui + Sanity/Payload + Figma + Cloudinary » : bonne pour un studio ; Figma, Cursor, Spline et Cloudinary sont des services payants ou à offre gratuite limitée (hors budget 0 € ; offres non relues aujourd'hui). Il dit lui-même : « pour un site principalement éditorial, choisir Astro », ce qui rejoint notre stack B.

**Ajouts utiles du second PDF, vérifiés et gardés** :

| Dépôt | ★ | Licence | Dernier envoi | Intérêt |
|---|---|---|---|---|
| [LottieFiles/dotlottie-web](https://github.com/LottieFiles/dotlottie-web) | 978 | mit | 2026-12-09 | Lecteur Lottie moderne et actif (lottie-web n'a plus d'envoi depuis septembre 2025) |
| [imgproxy/imgproxy](https://github.com/imgproxy/imgproxy) | 11 231 | apache-2.0 | 2026-11-30 | Serveur de redimensionnement d'images à héberger soi-même |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | 19 867 | mit | 2026-07-29 | Skills officiels GSAP pour agents : **déjà installés chez nous** |
| [ixartz/Next-js-Boilerplate](https://github.com/ixartz/Next-js-Boilerplate) | 13 095 | mit | 2026-11-01 | Socle Next.js très outillé (tests, Storybook) |
| [twentyhq/twenty](https://github.com/twentyhq/twenty) | 61 918 | non standard | 2026-12-05 | Application métier complète à étudier (c'est aussi un outil de suivi de clients libre) |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 20 808 | mit | 2026-07-02 | Animations explicatives écrites en code (vidéos en pause chez nous) |
| [theodorusclarence/ts-nextjs-tailwind-starter](https://github.com/theodorusclarence/ts-nextjs-tailwind-starter) | 3 405 | non détectée | 2026-10-23 | Socle Next.js + Tailwind |

Galeries d'inspiration qu'il cite (sites, pas des dépôts ; godly.website déjà dans notre réserve) : Awwwards, FWA, CSS Design Awards, Codrops, SiteInspire, Lapa Ninja, One Page Love, Hoverstat.es, Httpster. Le ressortir quand : avant une maquette, chercher 3 sites du même métier pour des idées de mise en page (jamais copier).

Bonne idée de méthode reprise de ce PDF : son plan d'apprentissage commence par « reproduire deux pages sans aucune animation » ; c'est aussi notre règle (la qualité vient de la typographie, des photos et de la composition avant les effets).

**Conclusion inchangée** pour DIG16 (base actuelle : HTML/CSS à la main, GSAP + Lenis).

## Annexe 3 : comparaison avec le dossier de Grok (archive « grok-workspace.zip », reçue le 12/12/2026)

L'archive (312 fichiers) est le code d'une petite application web fabriquée par Grok pour afficher son dossier ; rien n'a été exécuté ni installé (elle contient aussi les skills internes de Grok, non repris). Seul le fichier de données `src/data/dossier.ts` a été lu : **162 fiches** complètes (rôle, forces, limites, licence, étoiles, date), dont 152 avec dépôt GitHub. Dépôts relus le 12/12 sur ecosyste.ms.

**Qualité : le plus rigoureux des trois documents reçus.** Sur 152 dépôts, 150 ont des étoiles à moins de 10 % de nos relevés et des dates identiques (ex. Radix 19 776 contre 19 778 lus). Il baisse lui-même la note des projets qui ne bougent plus (Theatre.js 64, Barba 68, portfolio 3D d'Adrian Hajdin 58) et dit « licence à confirmer » quand il doute. Ses 10 fiches sans dépôt sont des produits fermés annoncés comme tels (Figma, Framer, Webflow, v0, Cursor, Lovable, Aceternity UI…).

**Écarts relevés** :
- bilalgursen/liquid-glass : 6 265 ★ annoncées, 721 lues sur ecosyste.ms (l'un des deux relevés est faux ou en retard : à relire sur GitHub avant de citer).
- shuding/next-view-transitions : introuvable sur ecosyste.ms le 12/12 (non vérifié ici).
- greensock/react (noté 80) : dernier envoi en janvier 2025, licence non détectée.
- vercel/commerce est archivé (il le note 74, à lire seulement).

**Ajouts utiles de Grok, vérifiés et gardés** (55 dépôts nouveaux pour nous ; les plus utiles) :

| Dépôt | ★ | Licence | Dernier envoi | Intérêt |
|---|---|---|---|---|
| [brunosimon/folio-2025](https://github.com/brunosimon/folio-2025) | 2 106 | mit | 2026-11-04 | Le nouveau portfolio 3D de Bruno Simon, code ouvert : à étudier à la place de folio-2019 |
| [barvian/number-flow](https://github.com/barvian/number-flow) | 7 867 | mit | 2026-09-20 | Chiffres qui défilent proprement (prix, compteurs) ; existe hors React |
| [GoogleChrome/web-vitals](https://github.com/GoogleChrome/web-vitals) | 8 721 | apache-2.0 | 2026-11-12 | Mesurer la vitesse réelle chez les visiteurs |
| [microsoft/playwright](https://github.com/microsoft/playwright) | 102 053 | apache-2.0 | 2026-12-08 | Tests dans un vrai navigateur : **déjà utilisé chez nous** (`controle_site.js`) |
| [made-in-common/fontaine](https://github.com/made-in-common/fontaine) | 2 027 | mit | 2026-12-09 | Évite le saut de mise en page quand une police arrive (problème corrigé à la main chez nous le 09-10/12) |
| [github/mona-sans](https://github.com/github/mona-sans), [adobe-fonts/source-serif](https://github.com/adobe-fonts/source-serif), [IBM/plex](https://github.com/IBM/plex) | 4 217 / 2 416 / 11 822 | ofl-1.1 | fin 2026 | Polices libres de qualité, à héberger sur le site |
| [iconify/iconify](https://github.com/iconify/iconify), [simple-icons/simple-icons](https://github.com/simple-icons/simple-icons) | 6 429 / 26 360 | mit / cc0-1.0 | décembre 2026 | Icônes ; logos de marques (attention : un logo reste une marque déposée) |
| [donmccurdy/glTF-Transform](https://github.com/donmccurdy/glTF-Transform) | 2 128 | mit | 2026-11-30 | Alléger un modèle 3D avant mise en ligne |
| [pmndrs/detect-gpu](https://github.com/pmndrs/detect-gpu) | 1 230 | mit | 2026-12-06 | Couper un effet 3D sur les téléphones faibles |
| [rive-app/rive-react](https://github.com/rive-app/rive-react) | 1 198 | mit | 2026-12-03 | Rive dans React |
| [floating-ui/floating-ui](https://github.com/floating-ui/floating-ui) | 32 941 | mit | 2026-11-12 | Placement des bulles et menus |
| [radix-ui/colors](https://github.com/radix-ui/colors) | 1 772 | mit | 2025-12-17 | Palettes de couleurs aux contrastes calculés |
| [webstudio-is/webstudio](https://github.com/webstudio-is/webstudio) | 9 213 | agpl-3.0 | 2026-12-05 | Constructeur visuel libre (alternative à Webflow) |
| [storybookjs/storybook](https://github.com/storybookjs/storybook) | 91 964 | mit | 2026-12-11 | Atelier de composants (utile en équipe) |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 136 777 | mit | 2026-12-06 | Fichiers DESIGN.md de marques : **déjà installé chez nous** (skill `design-md-references`) |
| [patriciogonzalezvivo/glslViewer](https://github.com/patriciogonzalezvivo/glslViewer) | 5 368 | bsd-3-clause | 2026-12-01 | Essayer un shader hors navigateur |
| [Shopify/hydrogen](https://github.com/Shopify/hydrogen), [saleor/saleor](https://github.com/saleor/saleor) | 2 191 / 23 643 | mit / bsd-3-clause | décembre 2026 | Commerce en ligne (si un client veut une boutique) |

Le reste de ses ajouts (TanStack Query/Table/Virtual, zod, react-hook-form, dnd-kit, fumadocs, next-enterprise, Codex…) sert à des applications React, pas à des vitrines d'artisans.

**Synthèse des trois documents reçus** : tous convergent vers le même noyau (GSAP, Lenis, Motion, Three.js/R3F, socles accessibles, Astro ou Next.js). Fiabilité : Grok > second PDF > premier PDF. Aucun ne change la recommandation pour DIG16.
