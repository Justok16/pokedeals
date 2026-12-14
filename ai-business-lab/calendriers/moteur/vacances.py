"""Vacances scolaires : France (jeu de données officiel du ministère) et Allemagne (Ferienkalender de la KMK).

Les fichiers lus sont dans sources/ ; aucune date n'est saisie à la main, sauf les ponts de l'Ascension
français, recopiés des arrêtés (texte cité dans PONTS_ASCENSION).
"""
import datetime, functools, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(ICI, "..", "sources")
D = datetime.date

# ---------------------------------------------------------------------------------------------
# France
# ---------------------------------------------------------------------------------------------
ZONES = ["Zone A", "Zone B", "Zone C", "Corse"]
ACADEMIES = {
    "Zone A": "Besançon, Bordeaux, Clermont-Ferrand, Dijon, Grenoble, Limoges, Lyon, Poitiers",
    "Zone B": "Aix-Marseille, Amiens, Lille, Nancy-Metz, Nantes, Nice, Normandie, Orléans-Tours, Reims, Rennes, Strasbourg",
    "Zone C": "Créteil, Montpellier, Paris, Toulouse, Versailles",
    "Corse": "Corse",
}
PERIODES_FR = [("toussaint", "Vacances de la Toussaint"), ("noel", "Vacances de Noël"), ("hiver", "Vacances d'hiver"),
               ("printemps", "Vacances de printemps"), ("ete", "Vacances d'été")]
_DESC = {"Vacances de la Toussaint": "toussaint", "Vacances de Noël": "noel", "Vacances d'Hiver": "hiver",
         "Vacances de Printemps": "printemps", "Vacances d'Été": "ete", "Début des Vacances d'Été": "ete"}
# Ponts de l'Ascension : texte des arrêtés (toutes zones de métropole).
PONTS_ASCENSION = {
    "2025-2026": dict(jours=[D(2026, 5, 15), D(2026, 5, 16)], src="fr-arrete-2025-2026",
                      texte="Les classes vaqueront le vendredi 15 mai 2026 et le samedi 16 mai 2026."),
    "2026-2027": dict(jours=[D(2027, 5, 7)], src="fr-vacances-ministere",
                      texte="Les élèves n'ont pas classe le vendredi 7 mai 2027."),
    "2027-2028": dict(jours=[D(2028, 5, 26), D(2028, 5, 27)], src="fr-arrete-2027-2028",
                      texte="Les classes vaqueront le vendredi 26 mai 2028 et le samedi 27 mai 2028."),
}


def _jour(iso):
    """Les dates du jeu de données sont des minuits de Paris exprimés en UTC (22 h ou 23 h la veille)."""
    t = datetime.datetime.fromisoformat(iso)
    return (t + datetime.timedelta(hours=3)).date()


@functools.lru_cache(maxsize=None)
def vacances_fr():
    """{année scolaire: {zone: {période: dict(debut=fin des cours, reprise=date ou None)}}}"""
    with open(os.path.join(SOURCES, "fr-en-calendrier-scolaire.json"), encoding="utf-8") as f:
        brut = json.load(f)
    res = {}
    for x in brut:
        if x["population"] == "Enseignants" or x["description"] not in _DESC:
            continue
        p = _DESC[x["description"]]
        debut, fin = _jour(x["start_date"]), _jour(x["end_date"])
        reprise = None if x["description"].startswith("Début") else fin
        e = dict(debut=debut, reprise=reprise)
        cible = res.setdefault(x["annee_scolaire"], {}).setdefault(x["zones"], {})
        if p in cible:
            assert cible[p] == e, ("incohérence dans le jeu de données", x)
        cible[p] = e
    return res


def annees_scolaires_publiees():
    return sorted(vacances_fr())


def vacances_fr_annee(annee):
    """Périodes qui touchent l'année civile `annee` : [(année scolaire, clé, nom, {zone: e})]."""
    v = vacances_fr()
    res = []
    for sco in sorted(v):
        for cle, nom in PERIODES_FR:
            zones = {z: v[sco][z][cle] for z in ZONES if z in v[sco] and cle in v[sco][z]}
            if not zones:
                continue
            touche = any(e["debut"].year == annee or (e["reprise"] and e["reprise"].year == annee) for e in zones.values())
            if touche:
                res.append((sco, cle, nom, zones))
    return res


# ---------------------------------------------------------------------------------------------
# Allemagne
# ---------------------------------------------------------------------------------------------
KATEGORIEN = {"Herbst": "Herbstferien", "Weihnachten": "Weihnachtsferien", "Winter": "Winterferien",
              "Ostern/Frühjahr": "Oster-/Frühjahrsferien", "Himmelfahrt/Pfingsten": "Himmelfahrts-/Pfingstferien", "Sommer": "Sommerferien"}


@functools.lru_cache(maxsize=None)
def kmk():
    with open(os.path.join(SOURCES, "kmk-ferien.json"), encoding="utf-8") as f:
        return json.load(f)


def ferien_de(annee, land_nom):
    """Ferien eines Landes, die das Kalenderjahr berühren: [dict(kat, debut, fin, unterrichtsfrei, schuljahr)]."""
    res = []
    for sj, d in sorted(kmk().items()):
        for kat, liste in d["laender"][land_nom].items():
            for e in liste:
                deb, fin = D.fromisoformat(e["debut"]), D.fromisoformat(e["fin"])
                if deb.year == annee or fin.year == annee:
                    res.append(dict(kat=kat, debut=deb, fin=fin, unterrichtsfrei=e["unterrichtsfrei"], schuljahr=sj))
    return sorted(res, key=lambda e: e["debut"])


def ferien_jahre_vollstaendig():
    """Années civiles entièrement couvertes par les Schuljahre publiés (janvier à décembre)."""
    sj = sorted(kmk())
    premiers = int(sj[0][:4])
    derniers = int(sj[-1][:4])
    return list(range(premiers + 1, derniers + 1))


def stand_kmk():
    return sorted({d["stand"] for d in kmk().values()})
