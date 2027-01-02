# Couvreur Charente (site local de mise en relation)

Site statique édité par DIG16 : il reçoit les demandes de particuliers qui cherchent un couvreur
en Charente ; DIG16 rappelle lui-même et cherche un couvreur local disponible (un couvreur partenaire a donné son accord le 4 décembre 2026 ;
aucune demande ne lui est transmise avant la vérification de son assurance décennale). Il ne se présente jamais comme une entreprise de couverture.

- `gabarit/` : gabarit commun, style, script du formulaire, contenus par secteur, `pages.json`.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (suivi par git). Domaine acheté : couvreurs-charente.com, en ligne sur Cloudflare Pages,
  indexé par Google (pas de noindex, sauf les mentions légales et l'adresse `couvreurs-charente.pages.dev`).

Le formulaire envoie la demande à `/api/demande` (fonction Cloudflare `functions/api/demande.js`, base D1). Si le service
ne répond pas, le script propose un email pré-rempli (constante `ADRESSE_API` en tête de `gabarit/script.js`).

## Édition de janvier 2027 : la visite du toit

- Accueil : une seule scène fixe (`gabarit/scene.js`) pilotée par le défilement. Une maison charentaise imaginaire, calculée
  en 3D avec notre propre programme (`ai-business-lab/chasse-demande/outils/toit3d/`) ; les gros plans sortent du même point
  de vue et se superposent exactement à la vue large. Onze haltes : besoin, gros plan, bouton « C'est mon cas » qui coche le
  besoin dans le formulaire, puis le toit s'ouvre (tuiles, voliges, charpente) et se referme refait.
- Sans JavaScript : l'image large, les textes et le formulaire restent lisibles. Mouvement réduit : pas de zoom, fondu.
- `gabarit/images/` : images AVIF + WebP (version `-m` pour le téléphone), police Archivo (licence OFL), `suite.js`
  (« Continuez avec le pouce », copie de `site-dig/moteur/suite.js`).
- Une image est toujours présentée comme imaginaire (« Ce n'est pas un chantier ») : ne jamais retirer cette phrase.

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

Où : page `/couvreur-partenaire`, encart de l'accueil, bandeau du pied de page, FAQ de la page partenaire. Les mentions légales disent
qu'aucun professionnel ne rémunère DIG16 pour l'instant (art. L111-7 du Code de la consommation) : à mettre à jour dès
qu'un professionnel paie des demandes.

## Titres Google

Chaque page (accueil, pages communes, guides, partenaire, liste, mentions) a un `<title>` qui contient « mise en relation »
et une description qui contient « Service de mise en relation édité par DIG16, pas une entreprise de … » (ou au moins
« mise en relation »). Le build échoue si un titre dépasse 70 signes, une description 160, ou si « mise en relation » manque.

Couvreur : « un seul couvreur par ville » vaut pour les 10 plus grandes villes de Charente (liste dans `HERO_PRO` de
`build.py`) ; ailleurs, un seul couvreur par secteur.

## Liste de couvreurs

Page `/liste-couvreurs-charente`, données dans `build.py` : sociétés uniquement, nom commercial, commune, site, et
numéros fixes seulement (aucun 06 ni 07 ; le build s'arrête s'il en trouve). Une société sans fixe garde sa carte, sans
numéro. La page affiche : « Ordre alphabétique. Personne ne paie pour figurer sur cette liste. Si un professionnel devient
partenaire, il sera signalé à part. »
