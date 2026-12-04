"""Calculs de dates : Pâques (calendrier grégorien), semaines ISO 8601, Buß- und Bettag, ponts.

Aucune dépendance : bibliothèque standard seulement.
"""
import datetime

J = datetime.timedelta(days=1)


def paques(annee):
    """Dimanche de Pâques grégorien, algorithme « anonyme grégorien » de Meeus/Jones/Butcher.

    Valable pour toute année du calendrier grégorien (à partir de 1583)."""
    if annee < 1583:
        raise ValueError("calendrier grégorien seulement (1583 et après)")
    a = annee % 19
    b, c = divmod(annee, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mois, jour = divmod(h + l - 7 * m + 114, 31)
    return datetime.date(annee, mois, jour + 1)


def fetes_mobiles(annee):
    """Fêtes chrétiennes qui dépendent de Pâques (décalage en jours)."""
    p = paques(annee)
    return {
        "mardi_gras": p - 47 * J,
        "cendres": p - 46 * J,
        "rameaux": p - 7 * J,
        "jeudi_saint": p - 3 * J,
        "vendredi_saint": p - 2 * J,
        "paques": p,
        "lundi_paques": p + 1 * J,
        "ascension": p + 39 * J,
        "pentecote": p + 49 * J,
        "lundi_pentecote": p + 50 * J,
        "trinite": p + 56 * J,
        "fete_dieu": p + 60 * J,  # Fronleichnam / Corpus Christi : jeudi après la Trinité
    }


def buss_und_bettag(annee):
    """Mercredi précédant le 23 novembre (dernier mercredi avant le dimanche des morts, Totensonntag)."""
    d = datetime.date(annee, 11, 22)
    while d.weekday() != 2:
        d -= J
    return d


def semaine_iso(d):
    """(année ISO, numéro de semaine) selon ISO 8601 : la semaine 1 contient le premier jeudi de l'année."""
    a, s, _ = d.isocalendar()
    return a, s


def nb_semaines_iso(annee):
    """52 ou 53. Le 28 décembre est toujours dans la dernière semaine ISO de l'année."""
    return datetime.date(annee, 12, 28).isocalendar()[1]


def lundi_semaine(annee, semaine):
    """Lundi de la semaine ISO donnée."""
    return datetime.date.fromisocalendar(annee, semaine, 1)


def semaines(annee):
    """Liste (numéro, lundi, dimanche) pour toutes les semaines ISO de l'année ISO `annee`."""
    return [(s, lundi_semaine(annee, s), lundi_semaine(annee, s) + 6 * J) for s in range(1, nb_semaines_iso(annee) + 1)]


def ponts(feries):
    """Ponts possibles : un jour férié tombant un mardi (pont le lundi) ou un jeudi (pont le vendredi).

    `feries` : liste de dicts {date, nom, ...}. Le jour de pont n'est retenu que s'il n'est pas lui-même férié.
    Résultat : liste de dicts {ferie, pont, du, au, jours} ; `du`-`au` = période de repos obtenue avec un jour pris."""
    dates = {f["date"] for f in feries}
    res = []
    for f in sorted(feries, key=lambda x: x["date"]):
        d = f["date"]
        if d.weekday() == 1:      # mardi : lundi de pont, du samedi au mardi
            pont, du, au = d - J, d - 3 * J, d
        elif d.weekday() == 3:    # jeudi : vendredi de pont, du jeudi au dimanche
            pont, du, au = d + J, d, d + 3 * J
        else:
            continue
        if pont in dates:
            continue
        res.append(dict(ferie=f, pont=pont, du=du, au=au, jours=(au - du).days + 1))
    return res


def jours_ouvres_feries(feries):
    """Nombre de fériés tombant du lundi au vendredi."""
    return sum(1 for f in feries if f["date"].weekday() < 5)
