# Étude RGE nationale : refaire le calcul (29/12/2026)

Page : https://dig16.fr/etude-sites-artisans-rge-france/ (et la page Charente, qui reprend la même règle).

1. Télécharger avec Firecrawl (`rawHtml`, maxAge 0, domainTools false), dans l'ordre des SIRET :
   `https://data.ademe.fr/data-fair/api/v1/datasets/liste-des-entreprises-rge-2/lines?size=10000&collapse=siret&select=siret,code_postal,site_internet&sort=siret`
   (puis la page suivante, environ 8 crédits), et la même chose avec les seules lignes dont `site_internet` n'est pas une fiche qualit-enr.org (3 crédits).
2. `calc.py <dossier des téléchargements> <dossier de travail>` classe chaque SIRET ; changer les noms de fichiers en tête du script.
3. `dns.py` deux fois (garder la 1re passe sous `dns1.json`), puis `dep.py` : tableau par département (`dep.json`).
4. `page.py` écrit les deux pages et le CSV (carte : paquet npm `@svg-maps/france.departments`, CC BY 4.0). Il part de l'ancien gabarit
   `modele-page.html`, puis applique la mise en page commune (`outils/guides.py`) et la typographie (`outils/typographie_fr.py`) : ne jamais
   retoucher la page publiée à la main, sinon la retouche disparaît à la prochaine étude (29/12/2026).

Règle apprise : regarder d'abord les adresses les plus fréquentes ; une fiche d'annuaire ou un réseau social n'est pas le site de l'artisan.
Aucun SIRET ni nom d'entreprise dans le dépôt : seulement les totaux.
