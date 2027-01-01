# Étude RGE : « cent lumières » par département et dossier pour la presse (01/01/2027) : EN LIGNE depuis le 01/01/2027 (« Oui »)

Sert les objectifs « 1er client payant » et visibilité : aucune rédaction hors de Charente n'avait reçu l'étude nationale du 29/12.

- **Page** : une scène où chaque département devient cent points, allumés pour les professionnels qui indiquent un site (sous cent établissements : un point
  par établissement, sans pourcentage) ; image 1080 × 1350 à enregistrer ou partager ; lien direct `?dep=15` ; bloc « reprenez la carte » (PNG 3000 px, PDF
  vectoriel, CSV) ; paragraphe Afnic ; part sans les architectes (58,3 %) ; « Notre intérêt » ; limites France Rénov' et Qualit'EnR ; 5e rang corrigé (Orne).
- **Relecture indépendante du 01/01** : 16 points, tous traités. Retiré : « environ 60 % pour les entreprises de travaux » (non refaisable par un lecteur).
  Non fait faute d'accès direct : ouvrir 60 fiches Qualit'EnR au hasard pour compter celles qui montrent un site (la page le dit).
- **Mails** : 20 messages privés (scratchpad `presse-2027-01/`, copie au Drive « Dig ») : 6 corrections aux médias de Charente (ils ont reçu le 07/12 le
  chiffre faux de 35 %), 5 rédactions nationales, 9 locales. Au plus 10 mails par jour, lots de prospection et partenaires compris.

## Publier (fait le 01/01/2027 ; à refaire si les chiffres changent) (depuis `ai-business-lab/chasse-demande`)

1. `python3 archives/propositions/etude-presse-2027-01-01/construire.py site-dig/etude-sites-artisans-rge-france/index.html site-dig/etude-sites-artisans-rge-france <date AAAA-MM-JJ>`
   puis copier `carte-rge-france.png` et `carte-rge-france.pdf` dans le même dossier.
2. `python3 outils/pages_markdown.py`, `python3 outils/sitemap_lastmod.py`.
3. `python3 outils/test_pages.py` (seul), puis publication habituelle ; en ligne : `?dep=15`, les trois téléchargements, une image enregistrée.
4. Jour de chaque envoi : adresse relue sur la page citée dans `destinataires.json`, `NE-PLUS-CONTACTER`, Gmail, puis relais `/envoyer`.

## Refaire les fichiers

- `contours.py` et `carte_presse.py` : Python avec `shapely` ; contours IGN Admin Express (Licence Ouverte) du dépôt gregoiredavid/france-geojson
  (`departements.geojson` et un fichier par département d'outre-mer, nommés `971.geojson`…).
- `rendre.js` : PNG et PDF de la carte ; `controle.js <dossier du site> <préfixe>` : les 102 zones (cent points, bon nombre allumé) et des images témoins.
