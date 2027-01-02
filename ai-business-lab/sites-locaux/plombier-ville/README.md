# Plombier par ville (sites locaux de recherche de plombier)

Générateur de petits sites statiques édités par DIG16 : un particulier décrit un besoin de plomberie,
DIG16 reçoit la demande, cherche une entreprise de plomberie disponible dans le secteur et rappelle lui-même (aucun professionnel partenaire pour l'instant). Le site n'est jamais une
entreprise de plomberie ni un service d'urgence, n'affiche aucun prix, aucun délai, aucun faux avis.
Modèle : `../couvreur-charente/` (non modifié).

- `gabarit/` : gabarit commun, style, script du formulaire, textes (`contenu/`), `pages.json`, `villes.json`
  (communes voisines et repères locaux de chaque ville).
- `build.py` : `python3 build.py <ville> <adresse du site>`, sortie dans `site/<ville>/` (ignoré par git).
- `functions/api/demande.js` : fonction Cloudflare Pages unique ; la ville est déduite de l'adresse du site.

```
python3 build.py la-rochelle https://la-rochelle-plombier.com
python3 build.py poitiers    https://poitiers-plombier.com
python3 build.py limoges     https://limoges-plombier.com
python3 build.py angouleme   https://angouleme-plombier.com
```

Déploiement : domaines achetés, sites en ligne sur Cloudflare Pages, un projet par ville nommé `<ville>-plombier`, déployé depuis ce dossier avec `site/<ville>` comme dossier de sortie (la fonction `functions/` est prise à la racine). Ajouter une ville : une entrée dans `gabarit/villes.json` (et dans `VILLES` de `demande.js`).

| Ville | Domaine (en ligne) | Google |
| --- | --- | --- |
| angouleme | angouleme-plombier.com | indexé |
| la-rochelle | la-rochelle-plombier.com | indexé (réactivé le 04-12-2026) |
| poitiers | poitiers-plombier.com | indexé (réactivé le 04-12-2026) |
| limoges | limoges-plombier.com | indexé (réactivé le 04-12-2026) |

## Offre aux professionnels (prix validés par l'utilisateur le 4 décembre 2026)

Sur les 8 sites DIG16 : **la 1re demande est offerte, puis un prix par demande qualifiée selon le métier : couvreur 50 €,
plombier et recherche de fuite 30 € (40 € en cas d'urgence : fuite active, dégât des eaux, annoncée avant l'envoi),
électricien 30 €. Un seul professionnel par ville (ou par secteur). Sans abonnement, sans engagement, sans commission
sur les travaux.** Prix nets, TVA non applicable (art. 293 B du CGI). Le professionnel signale sous 48 h un numéro faux,
une personne injoignable ou une demande hors secteur : elle n'est pas facturée. Facturation mensuelle groupée.
Il n'y a plus de location mensuelle ni d'exclusivité payante. Seule phrase permise sur le sujet : « Une formule mensuelle
sera proposée plus tard, seulement quand un secteur reçoit assez de demandes. » Prix : constantes dans `build.py`
(couvreur, plombier) et jetons `prix_demande`, `prix_phrase`, `ligne_urgence` de `famille.json` (métier-ville).

Seule une demande **qualifiée** est facturée (la demande offerte est aussi une demande qualifiée) : DIG16 a rappelé la
personne et vérifié son numéro, le besoin correspond au métier, l'adresse est dans le secteur du professionnel, et la
personne a donné son accord pour la transmission. Sinon, la demande n'est pas facturée. Aucun volume n'est promis :
« Nous vous disons franchement combien de demandes le site reçoit. »

Où : page `/plombier-partenaire`, encart de l'accueil, bandeau du pied de page, FAQ de la page partenaire. Les mentions légales disent
qu'aucun professionnel ne rémunère DIG16 pour l'instant (art. L111-7 du Code de la consommation) : à mettre à jour dès
qu'un professionnel paie des demandes.

## Titres Google

Chaque page (accueil, pages communes, guides, partenaire, liste, mentions) a un `<title>` qui contient « mise en relation »
et une description qui contient « Service de mise en relation édité par DIG16, pas une entreprise de … » (ou au moins
« mise en relation »). Le build échoue si un titre dépasse 70 signes, une description 160, ou si « mise en relation » manque.

## Sites en noindex (retirés de Google, toujours en ligne)

`SITES_NOINDEX` en tête de `build.py` (vide depuis le 04-12-2026 : tous les sites sont indexables). Pour ces sites, le build met `<meta name="robots" content="noindex, follow">`
sur toutes les pages et ajoute `X-Robots-Tag: noindex` pour `/*` dans `_headers`. `robots.txt` reste `Allow: /` : Google
doit pouvoir explorer les pages pour voir le noindex. Le sitemap est gardé (et cité dans robots.txt) pour que Google
repasse vite sur les pages et constate le noindex ; une fois les pages sorties de l'index (Search Console), il pourra être
vidé. Pour réindexer un site : le retirer de `SITES_NOINDEX` et reconstruire. Les mentions légales restent noindex dans
tous les cas.

## Liste optionnelle de professionnels

La page `/liste-plombiers-<ville>` n'est générée que si le fichier `gabarit/pros/<ville>.json` existe (fournis pour les 4 villes).
Sans ce fichier, aucun lien vers la liste n'apparaît. Avec lui, la page est ajoutée au sitemap, et des liens apparaissent
dans le pied de page, dans la note « Ce que nous ne faisons pas » des étapes, dans le message affiché après l'envoi du
formulaire, et un paragraphe la décrit dans les mentions légales. Format : une liste d'objets JSON, sociétés uniquement (pas d'entrepreneurs individuels), triée automatiquement par ordre
alphabétique. **Aucun numéro mobile (06, 07) : le build s'arrête s'il en trouve.** `telephones` peut être vide : la carte
s'affiche alors sans numéro. `forme`, `siren`, `source_tel` sont des notes internes de vérification, jamais affichées.
La page affiche : « Ordre alphabétique. Personne ne paie pour figurer sur cette liste. Si un professionnel devient
partenaire, il sera signalé à part. »

```json
[
  {"nom": "Exemple Plomberie", "commune": "Lagord", "telephones": [["05 46 00 00 00", "+33546000000"]],
   "site": "https://www.exemple.fr", "forme": "SAS", "siren": "000000000", "source_tel": "https://www.exemple.fr"},
  {"nom": "Autre Entreprise", "commune": "Aytré", "telephones": [], "site": null}
]
```

`nom` et `commune` sont obligatoires ; `telephones` contient des couples [numéro affiché, numéro au format +33XXXXXXXXX]
(fixe) ; `site` est une adresse http(s) ou `null`. Le build s'arrête si le format n'est pas respecté. La page
précise : liste non exhaustive, ordre alphabétique sans classement ni recommandation, retrait ou correction sous 48 heures
sur simple demande à contact@dig16.fr. Pour tester sans créer de fichier dans `gabarit/pros/` :
`FICHIER_PROS=/chemin/essai.json python3 build.py …`.
