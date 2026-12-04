"""Jours fériés de France, d'Allemagne et d'Espagne.

- France et Allemagne : règles légales (dates fixes + fêtes calculées à partir de Pâques).
- Espagne 2026 et 2027 : lecture directe du tableau officiel du BOE (fichiers XML dans sources/).
- Espagne 2028 : seulement les fêtes nationales « no sustituibles », marquées « à confirmer ».

Chaque férié : dict(date, nom, cle, src, partiel=False, note="", confirmer=False).
"""
import datetime, functools, os, re, html
from .calcul import fetes_mobiles, buss_und_bettag

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(ICI, "..", "sources")
ANNEES = (2026, 2027, 2028)
D = datetime.date


def _f(date, nom, cle, src, **k):
    return dict(date=date, nom=nom, cle=cle, src=src, partiel=k.get("partiel", False),
                note=k.get("note", ""), confirmer=k.get("confirmer", False))


# =============================================================================================
# FRANCE
# =============================================================================================
REGIONS_FR = {
    "metropole": dict(nom="France métropolitaine", dans="en France métropolitaine", court="Métropole"),
    "alsace-moselle": dict(nom="Alsace-Moselle", dans="en Alsace-Moselle (Bas-Rhin, Haut-Rhin, Moselle)", court="Alsace-Moselle"),
    "guadeloupe": dict(nom="Guadeloupe", dans="en Guadeloupe", court="Guadeloupe", esclavage=(5, 27)),
    "martinique": dict(nom="Martinique", dans="en Martinique", court="Martinique", esclavage=(5, 22)),
    "guyane": dict(nom="Guyane", dans="en Guyane", court="Guyane", esclavage=(6, 10)),
    "la-reunion": dict(nom="La Réunion", dans="à La Réunion", court="La Réunion", esclavage=(12, 20)),
    "mayotte": dict(nom="Mayotte", dans="à Mayotte", court="Mayotte", esclavage=(4, 27)),
}


def feries_fr(annee, region="metropole"):
    m = fetes_mobiles(annee)
    s = "fr-ct-l3133-1"
    l = [
        _f(D(annee, 1, 1), "Jour de l'an", "jour-an", s),
        _f(m["lundi_paques"], "Lundi de Pâques", "lundi-paques", s),
        _f(D(annee, 5, 1), "Fête du Travail", "travail", s),
        _f(D(annee, 5, 8), "Victoire 1945", "8-mai", s),
        _f(m["ascension"], "Ascension", "ascension", s),
        _f(m["lundi_pentecote"], "Lundi de Pentecôte", "lundi-pentecote", s,
           note="Souvent choisi comme journée de solidarité : il peut alors être travaillé."),
        _f(D(annee, 7, 14), "Fête nationale", "14-juillet", s),
        _f(D(annee, 8, 15), "Assomption", "assomption", s),
        _f(D(annee, 11, 1), "Toussaint", "toussaint", s),
        _f(D(annee, 11, 11), "Armistice 1918", "11-novembre", s),
        _f(D(annee, 12, 25), "Noël", "noel", s),
    ]
    if region == "alsace-moselle":
        s2 = "fr-ct-l3134-13"
        l += [_f(m["vendredi_saint"], "Vendredi saint", "vendredi-saint", s2,
                 note="Férié dans les communes ayant un temple protestant ou une église mixte (article L3134-13)."),
              _f(D(annee, 12, 26), "Saint-Étienne", "saint-etienne", s2)]
    elif region in REGIONS_FR and "esclavage" in REGIONS_FR[region]:
        mo, j = REGIONS_FR[region]["esclavage"]
        l.append(_f(D(annee, mo, j), "Abolition de l'esclavage", "abolition", "fr-ct-l3422-2"))
    return sorted(l, key=lambda f: f["date"])


# =============================================================================================
# ALLEMAGNE
# =============================================================================================
LAENDER = {
    "bw": ("baden-wuerttemberg", "Baden-Württemberg"), "by": ("bayern", "Bayern"), "be": ("berlin", "Berlin"),
    "bb": ("brandenburg", "Brandenburg"), "hb": ("bremen", "Bremen"), "hh": ("hamburg", "Hamburg"),
    "he": ("hessen", "Hessen"), "mv": ("mecklenburg-vorpommern", "Mecklenburg-Vorpommern"),
    "ni": ("niedersachsen", "Niedersachsen"), "nw": ("nordrhein-westfalen", "Nordrhein-Westfalen"),
    "rp": ("rheinland-pfalz", "Rheinland-Pfalz"), "sl": ("saarland", "Saarland"), "sn": ("sachsen", "Sachsen"),
    "st": ("sachsen-anhalt", "Sachsen-Anhalt"), "sh": ("schleswig-holstein", "Schleswig-Holstein"), "th": ("thueringen", "Thüringen"),
}
# Préposition pour « in … » (articles : « im Saarland »).
IM = {"sl": "im Saarland"}
ALLE = tuple(LAENDER)

# (clé, nom, Länder où le jour est férié partout, Länder où il ne l'est que dans une partie des communes, note)
REGLES_DE = [
    ("neujahr", "Neujahr", ALLE, (), ""),
    ("drei-koenige", "Heilige Drei Könige", ("bw", "by", "st"), (), ""),
    ("frauentag", "Internationaler Frauentag", ("be", "mv"), (), ""),
    ("karfreitag", "Karfreitag", ALLE, (), ""),
    ("ostersonntag", "Ostersonntag", ("bb",), (), "Im Gesetz genannt; fällt immer auf einen Sonntag."),
    ("ostermontag", "Ostermontag", ALLE, (), ""),
    ("1-mai", "Tag der Arbeit", ALLE, (), ""),
    ("himmelfahrt", "Christi Himmelfahrt", ALLE, (), ""),
    ("pfingstsonntag", "Pfingstsonntag", ("bb",), (), "Im Gesetz genannt; fällt immer auf einen Sonntag."),
    ("pfingstmontag", "Pfingstmontag", ALLE, (), ""),
    ("fronleichnam", "Fronleichnam", ("bw", "by", "he", "nw", "rp", "sl"), ("sn", "th"),
     "In Sachsen und Thüringen nur in den per Rechtsverordnung bestimmten Gemeinden."),
    ("friedensfest", "Augsburger Hohes Friedensfest", (), ("by",), "Nur in der Stadt Augsburg."),
    ("mariae-himmelfahrt", "Mariä Himmelfahrt", ("sl",), ("by",),
     "In Bayern nur in Gemeinden mit überwiegend katholischer Bevölkerung; das Landesamt für Statistik stellt fest, welche Gemeinden das sind."),
    ("weltkindertag", "Weltkindertag", ("th",), (), ""),
    ("einheit", "Tag der Deutschen Einheit", ALLE, (), ""),
    ("reformationstag", "Reformationstag", ("bb", "hb", "hh", "mv", "ni", "sn", "st", "sh", "th"), (), ""),
    ("allerheiligen", "Allerheiligen", ("bw", "by", "nw", "rp", "sl"), (), ""),
    ("buss-bettag", "Buß- und Bettag", ("sn",), (), ""),
    ("weihnacht-1", "1. Weihnachtstag", ALLE, (), ""),
    ("weihnacht-2", "2. Weihnachtstag", ALLE, (), ""),
]


def _date_de(cle, annee):
    m = fetes_mobiles(annee)
    fixes = {"neujahr": (1, 1), "drei-koenige": (1, 6), "frauentag": (3, 8), "1-mai": (5, 1), "friedensfest": (8, 8),
             "mariae-himmelfahrt": (8, 15), "weltkindertag": (9, 20), "einheit": (10, 3), "reformationstag": (10, 31),
             "allerheiligen": (11, 1), "weihnacht-1": (12, 25), "weihnacht-2": (12, 26)}
    if cle in fixes:
        return D(annee, *fixes[cle])
    return {"karfreitag": m["vendredi_saint"], "ostersonntag": m["paques"], "ostermontag": m["lundi_paques"],
            "himmelfahrt": m["ascension"], "pfingstsonntag": m["pentecote"], "pfingstmontag": m["lundi_pentecote"],
            "fronleichnam": m["fete_dieu"], "buss-bettag": buss_und_bettag(annee)}[cle]


def feries_de(annee, land=None):
    """land=None : jours fériés dans les 16 Länder ; sinon liste du Land (avec les jours partiels marqués)."""
    res = []
    for cle, nom, partout, partiel, note in REGLES_DE:
        d = _date_de(cle, annee)
        if land is None:
            if partout == ALLE:
                res.append(_f(d, nom, cle, "de-bmi" if cle == "einheit" else "de-alle", note=note))
            continue
        if land in partout or land in partiel:
            src = "de-bmi" if cle == "einheit" else "de-" + land
            # La note ne concerne que les Länder où le jour n'est férié que par endroits (ou les dimanches de Brandebourg).
            res.append(_f(d, nom, cle, src, partiel=land in partiel, note=note if (land in partiel or land in partout and len(partout) == 1) else ""))
    return sorted(res, key=lambda f: f["date"])


def tableau_de(annee):
    """Pour la page d'ensemble : [(clé, nom, date, {land: 'oui'|'teil'|''}, note)]."""
    lignes = []
    for cle, nom, partout, partiel, note in REGLES_DE:
        etat = {l: ("oui" if l in partout else "teil" if l in partiel else "") for l in ALLE}
        lignes.append((cle, nom, _date_de(cle, annee), etat, note))
    return sorted(lignes, key=lambda x: x[2])


# =============================================================================================
# ESPAGNE
# =============================================================================================
# Colonnes du tableau du BOE, dans l'ordre.
CCAA = [
    ("andalucia", "Andalucía", "en Andalucía"), ("aragon", "Aragón", "en Aragón"), ("asturias", "Asturias", "en Asturias"),
    ("baleares", "Illes Balears", "en Illes Balears"), ("canarias", "Canarias", "en Canarias"), ("cantabria", "Cantabria", "en Cantabria"),
    ("castilla-la-mancha", "Castilla-La Mancha", "en Castilla-La Mancha"), ("castilla-y-leon", "Castilla y León", "en Castilla y León"),
    ("cataluna", "Cataluña", "en Cataluña"), ("extremadura", "Extremadura", "en Extremadura"), ("galicia", "Galicia", "en Galicia"),
    ("madrid", "Comunidad de Madrid", "en la Comunidad de Madrid"), ("murcia", "Región de Murcia", "en la Región de Murcia"),
    ("navarra", "Navarra", "en Navarra"), ("pais-vasco", "País Vasco", "en el País Vasco"), ("la-rioja", "La Rioja", "en La Rioja"),
    ("comunitat-valenciana", "Comunitat Valenciana", "en la Comunitat Valenciana"), ("ceuta", "Ceuta", "en Ceuta"), ("melilla", "Melilla", "en Melilla"),
]
MOIS_ES = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
           "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12}
FICHIERS_BOE = {2026: ("BOE-A-2025-21667.xml", "es-boe-2026"), 2027: ("BOE-A-2026-21254.xml", "es-boe-2027")}
CODES = {"*": "nacional", "**": "nacional-no-sustituida", "***": "autonomica"}


def _texte(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()


@functools.lru_cache(maxsize=None)
def lire_boe(annee):
    """Lit le tableau du BOE. Résultat : dict(lignes=[(date, nom, {ccaa: code})], notas=[...], fichier, src)."""
    fichier, src = FICHIERS_BOE[annee]
    with open(os.path.join(SOURCES, fichier), encoding="utf-8") as f:
        t = f.read()
    assert ("fiestas laborales para el año %d" % annee) in t
    tableau = t[t.index("<table"):t.index("</table>")]
    mois, lignes = None, []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", tableau, re.S):
        cases = [_texte(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
        if len(cases) != 20:
            continue
        tete = cases[0]
        if tete.lower() in MOIS_ES and not any(cases[1:]):
            mois = MOIS_ES[tete.lower()]
            continue
        r = re.match(r"(\d{1,2})\s+(.+?)\.?$", tete)
        assert r and mois, tete
        codes = {}
        for (cle, _, _), c in zip(CCAA, cases[1:]):
            if c:
                assert c in CODES, (tete, c)
                codes[cle] = c
        lignes.append((D(annee, mois, int(r.group(1))), r.group(2).strip(), codes))
    notas = re.findall(r'<p class="parrafo(?:_2)?">\s*(\d\.\s*En .*?)</p>', t[t.index("</table>"):], re.S)
    assert len(lignes) >= 20, "tableau du BOE incomplet"
    return dict(lignes=lignes, notas=[_texte(n) for n in notas], fichier=fichier, src=src)


NO_SUSTITUIBLES = [((1, 1), "Año Nuevo"), (None, "Viernes Santo"), ((5, 1), "Fiesta del Trabajo"),
                   ((8, 15), "Asunción de la Virgen"), ((10, 12), "Fiesta Nacional de España"), ((11, 1), "Todos los Santos"),
                   ((12, 6), "Día de la Constitución Española"), ((12, 8), "Inmaculada Concepción"), ((12, 25), "Natividad del Señor")]


def _cle_es(nom):
    s = nom.lower()
    for a, b in (("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"), ("ñ", "n"), ("ü", "u")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def feries_es(annee, ccaa=None):
    """ccaa=None : fêtes communes aux 19 territoires (toutes « * » ou « ** »). 2028 : seulement les « no sustituibles », à confirmer."""
    if annee not in FICHIERS_BOE:
        if ccaa is not None:
            return []
        p = fetes_mobiles(annee)["vendredi_saint"]
        return [_f(D(annee, *md) if md else p, nom, _cle_es(nom), "es-rd-2001-1983", confirmer=True) for md, nom in NO_SUSTITUIBLES]
    b = lire_boe(annee)
    res = []
    for d, nom, codes in b["lignes"]:
        if ccaa is None:
            if len(codes) == len(CCAA) and all(c in ("*", "**") for c in codes.values()):
                res.append(_f(d, nom, _cle_es(nom), b["src"]))
        elif ccaa in codes:
            res.append(_f(d, nom, _cle_es(nom), b["src"], note=CODES[codes[ccaa]]))
    return res


def tableau_es(annee):
    b = lire_boe(annee)
    return b


def notas_es(annee, ccaa):
    """Notes du BOE propres à une communauté (îles des Canaries, Val d'Aran)."""
    if annee not in FICHIERS_BOE:
        return []
    noms = {"canarias": "Canarias", "cataluna": "Cataluña"}
    return [n for n in lire_boe(annee)["notas"] if ccaa in noms and ("Comunidad Autónoma de " + noms[ccaa]) in n]
