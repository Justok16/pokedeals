"""Fichiers iCalendar (RFC 5545) : un événement « journée entière » par jour férié, et un validateur."""
import datetime, hashlib, re

J = datetime.timedelta(days=1)


def _echapper(t):
    return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")


def _plier(ligne):
    """Lignes de 75 octets au plus, suite précédée d'une espace (RFC 5545, 3.1), sans couper un caractère UTF-8."""
    b = ligne.encode("utf-8")
    if len(b) <= 75:
        return ligne
    morceaux, cour, limite = [], b"", 75
    for ch in ligne:
        c = ch.encode("utf-8")
        if len(cour) + len(c) > limite:
            morceaux.append(cour.decode("utf-8"))
            cour, limite = b"", 74
        cour += c
    morceaux.append(cour.decode("utf-8"))
    return "\r\n ".join(morceaux)


def calendrier(nom, evenements, domaine, horodatage, lang):
    """evenements : [dict(date, titre, description)] -> texte .ics (CRLF)."""
    l = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//DIG16//Calendriers %s//%s" % (domaine, lang.upper()),
         "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:" + _echapper(nom)]
    stamp = horodatage.strftime("%Y%m%dT%H%M%SZ")
    for e in evenements:
        uid = hashlib.sha1(("%s|%s|%s" % (nom, e["date"].isoformat(), e["titre"])).encode("utf-8")).hexdigest()[:20]
        l += ["BEGIN:VEVENT", "UID:%s@%s" % (uid, domaine), "DTSTAMP:" + stamp,
              "DTSTART;VALUE=DATE:" + e["date"].strftime("%Y%m%d"),
              "DTEND;VALUE=DATE:" + (e.get("fin") or (e["date"] + J)).strftime("%Y%m%d"),  # « fin » exclue (08/12 : périodes de vacances)
              "SUMMARY:" + _echapper(e["titre"]), "TRANSP:TRANSPARENT"]
        if e.get("description"):
            l.append("DESCRIPTION:" + _echapper(e["description"]))
        l.append("END:VEVENT")
    l.append("END:VCALENDAR")
    return "\r\n".join(_plier(x) for x in l) + "\r\n"


def valider(texte):
    """Contrôle la structure d'un fichier .ics. Renvoie la liste des événements (dict) ou lève AssertionError."""
    assert texte.endswith("\r\n"), "le fichier doit finir par CRLF"
    brut = texte.split("\r\n")[:-1]
    assert all("\n" not in x and "\r" not in x for x in brut), "fin de ligne non CRLF"
    assert all(len(x.encode("utf-8")) <= 75 for x in brut), "ligne de plus de 75 octets"
    lignes = []
    for x in brut:
        if x.startswith(" "):
            assert lignes, "ligne de suite au début"
            lignes[-1] += x[1:]
        else:
            lignes.append(x)
    assert lignes[0] == "BEGIN:VCALENDAR" and lignes[-1] == "END:VCALENDAR"
    props = [x.split(":", 1)[0].split(";")[0] for x in lignes]
    assert "VERSION" in props and "PRODID" in props
    assert next(x for x in lignes if x.startswith("VERSION:")) == "VERSION:2.0"
    pile, evts, cour, uids = [], [], None, set()
    for x in lignes:
        assert re.match(r"^[A-Z-]+(;[A-Z-]+=[^:;]+)*:", x), "ligne mal formée : " + x
        if x.startswith("BEGIN:"):
            pile.append(x[6:])
            if x == "BEGIN:VEVENT":
                cour = {}
        elif x.startswith("END:"):
            assert pile and pile.pop() == x[4:], "BEGIN/END non appariés"
            if x == "END:VEVENT":
                for p in ("UID", "DTSTAMP", "DTSTART", "SUMMARY"):
                    assert p in cour, "VEVENT sans " + p
                assert cour["UID"] not in uids, "UID en double"
                uids.add(cour["UID"])
                d1 = datetime.datetime.strptime(cour["DTSTART"], "%Y%m%d").date()
                d2 = datetime.datetime.strptime(cour["DTEND"], "%Y%m%d").date()
                assert d2 > d1 and (d2 - d1).days <= 120, "durée d'événement impossible"  # 08/12 : périodes de vacances (jusqu'à l'été) en plus des jours fériés
                cour["date"] = d1
                evts.append(cour)
                cour = None
        elif cour is not None:
            nom, val = x.split(":", 1)
            base = nom.split(";")[0]
            if base in ("DTSTART", "DTEND"):
                assert nom.endswith(";VALUE=DATE") and re.fullmatch(r"\d{8}", val), x
            if base == "DTSTAMP":
                assert re.fullmatch(r"\d{8}T\d{6}Z", val), x
            cour[base] = val
    assert not pile, "composant non fermé"
    return evts
