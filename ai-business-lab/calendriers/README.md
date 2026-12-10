# Calendriers : jours fériés, ponts, vacances (France, Allemagne, Espagne)

Site statique multilingue édité par DIG16 : jours fériés par pays et par région, ponts, vacances scolaires,
calendrier annuel imprimable, numéro de semaine ISO, Pâques et fêtes mobiles. Aucune publicité, aucun cookie,
aucune mesure d'audience. Le nom de domaine n'est pas encore choisi : l'adresse est un paramètre.

```
python3 build.py https://exemple.com      # génère site/ (~200 pages, ~110 fichiers .ics), bibliothèque standard seulement
python3 tests/test_calcul.py              # Pâques, semaines ISO, fériés FR/DE/ES contre les sources, ponts, .ics
python3 tests/test_site.py                # reconstruit le site et contrôle chaque page (titres, liens, hreflang, dates)
node tests/navigateur.test.js [captures]  # Playwright : mobile/bureau, clair/sombre, compte à rebours à horloge simulée
node outils/apercu_og.js                  # images de partage 1200×630 (assets/og/), à relancer si le texte change
```

## Organisation

- `moteur/calcul.py` : Pâques (Meeus/Jones/Butcher), fêtes mobiles, semaines ISO 8601, Buß- und Bettag, ponts.
- `moteur/feries.py` : règles légales France (Code du travail L3133-1, L3134-13, L3422-2) et Länder ; lecture du tableau XML du BOE (Espagne 2026, 2027).
- `moteur/vacances.py` : vacances françaises (jeu de données du ministère) et Ferien de la KMK.
- `moteur/sources.py` : toutes les sources citées, avec leur lien et la date de consultation.
- `moteur/pages_fr.py`, `pages_de.py`, `pages_es.py` : textes et pages de chaque langue ; `rendu.py` : gabarit et composants ; `ics.py` : iCalendar et validateur.
- `gabarit/style.css`, `gabarit/app.js` : style (clair/sombre, impression A4 paysage) et script minimal (compte à rebours, semaine du jour).
- `sources/` : copies des documents officiels lus (XML du BOE, PDF de la KMK, extrait du jeu de données data.education.gouv.fr).
  `outils/extraire_kmk.py` (besoin de `pdftohtml`) convertit les PDF de la KMK en `sources/kmk-ferien.json`.

## Mettre à jour

- Espagne 2028 : quand le BOE publie la résolution (en général en octobre 2027), enregistrer le XML
  (`https://www.boe.es/diario_boe/xml.php?id=BOE-A-…`) dans `sources/`, l'ajouter à `FICHIERS_BOE` (`moteur/feries.py`) et à `sources.py`.
- France : nouvelle année scolaire → réexporter le jeu de données `fr-en-calendrier-scolaire` dans `sources/`, ajouter le pont de l'Ascension de l'arrêté dans `PONTS_ASCENSION`.
- Allemagne : nouveau PDF de la KMK dans `sources/`, puis `python3 outils/extraire_kmk.py`.
- Après toute modification : les trois commandes de test.

Déploiement (non fait) : Cloudflare Pages, dossier de sortie `site/` (ignoré par git, se reconstruit à tout moment).
