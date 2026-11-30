# Aide-mémoire : travailler sur NOVA CORPORATE depuis un PC Windows

Commandes à taper dans PowerShell. Il faut Git et Node.js 20.9 ou plus récent installés sur le PC.

## Une seule fois : récupérer le projet

```powershell
mkdir "$HOME\STUDIO-DIGITAL"
cd "$HOME\STUDIO-DIGITAL"
git clone -b claude/ai-business-portfolio-strategy-96yf4g https://github.com/justok16/pokedeals.git
cd pokedeals\ai-business-lab\chasse-demande\studio\nova-corporate
npm install
```

## À chaque séance

```powershell
# DÉMARRER LE PROJET
cd "$HOME\STUDIO-DIGITAL\pokedeals\ai-business-lab\chasse-demande\studio\nova-corporate"

# DÉMARRER LE SITE (puis ouvrir http://localhost:3000)
npm run dev

# OUVRIR CLAUDE CODE (dans une 2e fenêtre, car « npm run dev » occupe la première)
claude

# VÉRIFIER LES MCP
claude mcp list

# VÉRIFIER LES ERREURS
npm run lint
npm run typecheck

# CONSTRUIRE LA VERSION DE PRODUCTION
npm run build

# ENREGISTRER LES MODIFICATIONS GIT
git add .
git commit -m "Amélioration du site NOVA CORPORATE"

# ENVOYER VERS GITHUB (le commit seul reste sur le PC)
git push
```

## À savoir

- **`npm install`** se lance avant `npm run dev`. Une fois suffit, puis seulement quand les dépendances changent
  (après un `git pull` qui modifie `package.json`, par exemple).
- **Récupérer les dernières modifications** faites ailleurs : `git pull`, avant de commencer à travailler.
- **Ajouter un composant shadcn** : `npx shadcn@latest add card dialog`. Le bouton (`button`) existe déjà : si la
  commande propose de l'écraser, répondre non. N'ajouter un composant que le jour où une page en a besoin.
- **`claude mcp list`** montre les connecteurs du PC. Ils peuvent différer de ceux d'une conversation sur claude.ai.
- **Le dépôt est public** : ne jamais enregistrer de fichier `.env.local` ni de clé. Le projet les exclut déjà
  (`.gitignore`).
- **Arrêter le site** : `Ctrl + C` dans la fenêtre où tourne `npm run dev`.
