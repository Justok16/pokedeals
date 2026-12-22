# Veille des jeunes artisans (partenaires des 8 sites DIG16)

`veille.py` lit les annonces de **création d'entreprise** du Bodacc (API publique et gratuite) dans la Charente,
la Charente-Maritime, la Vienne et la Haute-Vienne, garde les couvreurs, plombiers et électriciens des zones où un site
DIG16 existe, écarte ceux qui ont depuis une annonce de radiation ou de procédure collective, et sort un tableau.

```
python3 veille.py --jours 8 --sortie liste.tsv      # chaque lundi (tâche planifiée)
python3 veille.py --jours 730 --sortie liste.tsv    # premier passage : 2 ans
```

Colonnes utiles : `pertinence` (forte = le métier est cité au début de l'activité), `zone_du_site` (commune du site ou
voisine), `tous_corps_etat` (multiservice, « homme toutes mains »). Le tableau est brut : il faut le relire (sens sans
rapport, producteurs d'électricité solaire, commerces…) avant de garder une entreprise.

Limites : le Bodacc ne publie que les entreprises inscrites au RCS ; les artisans inscrits seulement au registre des
métiers n'y sont pas. Aucun téléphone ni email : le contact se cherche ensuite sur le site de l'entreprise ou sa fiche
Google. **Aucun message n'est envoyé par ce programme** ; tout premier contact attend l'accord de l'utilisateur.
