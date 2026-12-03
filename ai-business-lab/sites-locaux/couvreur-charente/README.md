# Couvreur Charente (site local de mise en relation)

Site statique édité par DIG16 : il reçoit les demandes de particuliers qui cherchent un couvreur
en Charente ; DIG16 rappelle lui-même et cherche un couvreur local disponible (aucun couvreur
partenaire pour l'instant). Il ne se présente jamais comme une entreprise de couverture.

- `gabarit/` : gabarit commun, style, script du formulaire, contenus par secteur, `pages.json`.
- `build.py` : assemble le site dans `site/` (`python3 build.py https://adresse-du-site`).
- `site/` : pages prêtes à publier (suivi par git). Domaine acheté : couvreurs-charente.com, en ligne sur Cloudflare Pages,
  indexé par Google (pas de noindex, sauf les mentions légales et l'adresse `couvreurs-charente.pages.dev`).

Le formulaire ouvre pour l'instant un email pré-rempli. Pour l'envoyer à un service, renseigner
la constante `ADRESSE_API` en tête de `gabarit/script.js`.

## Offre aux professionnels (offre unique, décidée le 3 décembre 2026)

Même offre sur les 8 sites DIG16 : **les 3 premières demandes sont offertes, puis 20 € par demande. Un seul professionnel
par ville (ou par secteur). Sans abonnement, sans engagement.** Prix nets, TVA non applicable (art. 293 B du CGI).
Il n'y a plus de location mensuelle ni d'exclusivité payante. Seule phrase permise sur le sujet : « Une formule mensuelle
sera proposée plus tard, seulement quand un secteur reçoit assez de demandes. »

Seule une demande **qualifiée** est facturée (les 3 offertes sont aussi des demandes qualifiées) : DIG16 a rappelé la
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
