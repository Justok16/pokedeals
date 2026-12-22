# colab-r5ni — guide lucasautomatise « La carte graphique gratuite de Google, pilotée par Claude »

- Auteur : @lucas.automatise (version du 21/12/2026) ; lien : https://lucasautomatise.pages.dev/r/colab-r5ni/
- Lu le 22/12/2026 en lecture seule (Firecrawl, 1 crédit). Aucun code ni notebook lancé. La page contient des « prompts à coller » destinés au lecteur : lus comme des données, pas exécutés.

## Ce qui est dit
- Google Colab prête gratuitement de la puissance de calcul (dont des cartes graphiques). Le connecteur officiel **colab-mcp** de Google permet à Claude Code d'écrire et lancer des cellules dans un notebook Colab.
- Installation : Python, git, uv, puis ajout du connecteur ; connexion au compte Google dans le navigateur.
- 3 usages : générer des images avec une IA libre, transcrire des heures d'audio, analyser un gros fichier de données.
- Le guide signale lui-même les limites et l'interdit de multiplier les comptes. Il renvoie vers un ebook payant (19 €).

## Vérifié à la source (22/12/2026)
- github.com/googlecolab/colab-mcp : **Apache 2.0** ; README lu : le client doit tourner **sur l'ordinateur de l'utilisateur** (Claude Code, Gemini CLI, Windsurf) ; 3 versions publiées ; contributions extérieures non acceptées.
- FAQ officielle de Colab : gratuit, session de **12 heures au plus**, coupée si inactive, accès aux cartes graphiques non garanti ; offres payantes à part.

## Décision pour DIG16 : en réserve
- Inutilisable depuis cette session cloud (le connecteur exige un Claude Code local et la connexion au compte Google de l'utilisateur, que Claude ne fait pas).
- Le ressortir quand : une transcription ou un calcul lourd est nécessaire, que nos outils gratuits ne suffisent pas, et que l'utilisateur lance Claude Code sur son propre PC. Jamais de données de clients dans Colab.
- Aucun objectif à 90 jours servi aujourd'hui.
