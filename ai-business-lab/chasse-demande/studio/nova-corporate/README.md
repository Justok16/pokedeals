# NOVA CORPORATE

Site vitrine de démonstration pour un cabinet de conseil **fictif**. Six pages, un hero 3D, un formulaire de contact
traité par le serveur.

> **Tout le contenu est fictif.** L'entreprise, l'équipe, les études de cas, l'adresse, le numéro et le courriel
> n'existent pas. Chaque élément fictif est étiqueté sur le site. Par défaut, le site demande aux moteurs de
> recherche de ne pas l'indexer.

## Installation

Il faut Node.js 20.9 ou plus récent.

```bash
npm install
cp .env.example .env.local   # facultatif : les valeurs par défaut suffisent pour la démonstration
npm run dev                  # http://localhost:3000
```

## Commandes

| Commande | Rôle |
|---|---|
| `npm run dev` | Serveur de développement |
| `npm run lint` | Contrôle ESLint |
| `npm run typecheck` | Contrôle TypeScript |
| `npm run build` | Compilation de production |
| `npm start` | Sert la compilation de production |
| `npm run audit` | Audit Playwright (voir plus bas) |

## Variables d'environnement

Aucune n'est obligatoire pour la démonstration. Modèle : `.env.example`.

| Variable | Défaut | Rôle |
|---|---|---|
| `NEXT_PUBLIC_SITE_URL` | `https://nova-corporate.example` | Adresse publique : liens canoniques, plan du site, balises de partage. **À régler avant toute mise en ligne.** |
| `NEXT_PUBLIC_INDEXABLE` | `false` | `true` autorise les moteurs de recherche (balise robots et `robots.txt`). À laisser sur `false` tant que le contenu est fictif. |
| `CONTACT_WEBHOOK_URL` | vide | Adresse `https` qui reçoit chaque message du formulaire. Privée, lue seulement par le serveur. **Nécessaire sur un hébergement sans disque durable.** |
| `CONTACT_DEMO` | `false` | `true` sur un site public de démonstration : le message est vérifié mais ni conservé ni transmis, et le visiteur en est informé. |

Les deux variables `NEXT_PUBLIC_…` sont lues à la compilation : après un changement, relancer `npm run build`.

## Audit automatique

Le script `tests/audit.js` ouvre les six pages en quatre tailles d'écran et vérifie navigation, menu téléphone,
formulaire, serveur, accessibilité (axe-core), référencement, en-têtes de sécurité, 3D et performance.

Playwright n'est pas une dépendance du projet : il faut l'avoir installé (`npm i -g playwright`, puis
`npx playwright install chromium`).

```bash
npm run build && npx next start -p 3210     # dans un premier terminal
NODE_PATH=$(npm root -g) npm run audit      # dans un second ; captures dans tests/resultats/
```

Relancer le serveur entre deux audits : le test de rafale du formulaire remplit le compteur d'envois.

## Documentation

- [Documentation technique](docs/TECHNIQUE.md) : structure, choix techniques, formulaire, sécurité, limites connues.
- [Déploiement](docs/DEPLOIEMENT.md) : liste de contrôle avant mise en ligne, hébergements, passage à un vrai client.
- [Aide-mémoire](docs/AIDE-MEMOIRE.md) : les commandes du quotidien sur un PC Windows.

## Licences

Polices Manrope et Cormorant Garamond : SIL Open Font License 1.1 (servies depuis le site, aucune requête vers un
tiers). Texte de la licence dans `assets/polices/`.
