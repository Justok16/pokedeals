#!/usr/bin/env python3
"""Contrôles des calculs et des données : python3 tests/test_calcul.py

- Pâques (Meeus/Jones/Butcher) sur des années connues ;
- semaines ISO 8601, dont les années à 53 semaines ;
- jours fériés nationaux 2026 et 2027 des trois pays, comparés aux sources officielles ;
- ponts, Buß- und Bettag, fichiers .ics.
"""
import datetime, os, sys, unittest

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, ".."))
from moteur import calcul as C, feries as F, vacances as V, ics as ICS  # noqa: E402

D = datetime.date

# Dimanches de Pâques connus (calendrier grégorien) : tables des Églises et calendriers officiels.
PAQUES_CONNUES = {
    1818: D(1818, 3, 22), 1943: D(1943, 4, 25), 1961: D(1961, 4, 2), 1974: D(1974, 4, 14), 1981: D(1981, 4, 19),
    1990: D(1990, 4, 15), 1995: D(1995, 4, 16), 2000: D(2000, 4, 23), 2001: D(2001, 4, 15), 2002: D(2002, 3, 31),
    2003: D(2003, 4, 20), 2004: D(2004, 4, 11), 2005: D(2005, 3, 27), 2006: D(2006, 4, 16), 2007: D(2007, 4, 8),
    2008: D(2008, 3, 23), 2009: D(2009, 4, 12), 2010: D(2010, 4, 4), 2011: D(2011, 4, 24), 2012: D(2012, 4, 8),
    2013: D(2013, 3, 31), 2014: D(2014, 4, 20), 2015: D(2015, 4, 5), 2016: D(2016, 3, 27), 2017: D(2017, 4, 16),
    2018: D(2018, 4, 1), 2019: D(2019, 4, 21), 2020: D(2020, 4, 12), 2021: D(2021, 4, 4), 2022: D(2022, 4, 17),
    2023: D(2023, 4, 9), 2024: D(2024, 3, 31), 2025: D(2025, 4, 20), 2026: D(2026, 4, 5), 2027: D(2027, 3, 28),
    2028: D(2028, 4, 16), 2029: D(2029, 4, 1), 2030: D(2030, 4, 21), 2038: D(2038, 4, 25), 2285: D(2285, 3, 22),
}

# France : article L3133-1 du Code du travail, appliqué aux années 2026 et 2027 (dates vérifiées une à une).
FR_ATTENDU = {
    2026: ["2026-01-01", "2026-04-06", "2026-05-01", "2026-05-08", "2026-05-14", "2026-05-25", "2026-07-14",
           "2026-08-15", "2026-11-01", "2026-11-11", "2026-12-25"],
    2027: ["2027-01-01", "2027-03-29", "2027-05-01", "2027-05-06", "2027-05-08", "2027-05-17", "2027-07-14",
           "2027-08-15", "2027-11-01", "2027-11-11", "2027-12-25"],
}
# Allemagne : tableau officiel du ministère de l'Intérieur de Rhénanie-Palatinat (mdi.rlp.de, « Sonn- und Feiertagsrecht »,
# consulté le 2 décembre 2026) : les 9 jours fédéraux + Fronleichnam + Allerheiligen.
RP_ATTENDU = {
    2026: ["2026-01-01", "2026-04-03", "2026-04-06", "2026-05-01", "2026-05-14", "2026-05-25", "2026-06-04",
           "2026-10-03", "2026-11-01", "2026-12-25", "2026-12-26"],
    2027: ["2027-01-01", "2027-03-26", "2027-03-29", "2027-05-01", "2027-05-06", "2027-05-17", "2027-05-27",
           "2027-10-03", "2027-11-01", "2027-12-25", "2027-12-26"],
}
# Hessen : innen.hessen.de « Feiertage in Hessen im Jahr 2026 ».
HE_2026 = ["2026-01-01", "2026-04-03", "2026-04-06", "2026-05-01", "2026-05-14", "2026-05-25", "2026-06-04",
           "2026-10-03", "2026-12-25", "2026-12-26"]
# Espagne : fêtes nationales non substituables (code « * ») lues dans le BOE ; la liste ci-dessous est saisie à la main
# à partir du tableau publié et sert à contrôler la lecture automatique du XML.
ES_NO_SUSTITUIBLES = {
    2026: ["2026-01-01", "2026-04-03", "2026-05-01", "2026-08-15", "2026-10-12", "2026-12-08", "2026-12-25"],   # 1/11 et 6/12 sont des dimanches
    2027: ["2027-01-01", "2027-03-26", "2027-05-01", "2027-10-12", "2027-11-01", "2027-12-06", "2027-12-08", "2027-12-25"],  # 15/8 dimanche
}
ES_COMUNES = {
    2026: ["2026-01-01", "2026-01-06", "2026-04-03", "2026-05-01", "2026-08-15", "2026-10-12", "2026-12-08", "2026-12-25"],
    2027: ["2027-01-01", "2027-01-06", "2027-03-26", "2027-05-01", "2027-10-12", "2027-11-01", "2027-12-06", "2027-12-08", "2027-12-25"],
}


def iso(liste):
    return [f["date"].isoformat() for f in liste]


class Paques(unittest.TestCase):
    def test_annees_connues(self):
        self.assertGreaterEqual(len(PAQUES_CONNUES), 20)
        for a, d in PAQUES_CONNUES.items():
            self.assertEqual(C.paques(a), d, a)

    def test_bornes_et_dimanche(self):
        for a in range(1583, 4100):
            p = C.paques(a)
            self.assertEqual(p.weekday(), 6, a)
            self.assertTrue(D(a, 3, 22) <= p <= D(a, 4, 25), a)

    def test_concordance_sources(self):
        # Le Vendredi saint calculé doit être celui des tableaux du BOE 2026 et 2027.
        for a in (2026, 2027):
            vs = [d for d, n, c in F.lire_boe(a)["lignes"] if n == "Viernes Santo"]
            self.assertEqual(vs, [C.fetes_mobiles(a)["vendredi_saint"]])

    def test_avant_gregorien(self):
        with self.assertRaises(ValueError):
            C.paques(1500)


class Semaines(unittest.TestCase):
    def test_nombre(self):
        attendu = {2015: 53, 2020: 53, 2021: 52, 2025: 52, 2026: 53, 2027: 52, 2028: 52, 2032: 53, 2037: 53}
        for a, n in attendu.items():
            self.assertEqual(C.nb_semaines_iso(a), n, a)
            self.assertEqual(len(C.semaines(a)), n)

    def test_cas_limites(self):
        self.assertEqual(C.semaine_iso(D(2027, 1, 1)), (2026, 53))
        self.assertEqual(C.semaine_iso(D(2021, 1, 3)), (2020, 53))
        self.assertEqual(C.semaine_iso(D(2024, 12, 30)), (2025, 1))
        self.assertEqual(C.semaine_iso(D(2008, 12, 29)), (2009, 1))
        self.assertEqual(C.lundi_semaine(2026, 53), D(2026, 12, 28))
        self.assertEqual(C.lundi_semaine(2027, 1), D(2027, 1, 4))
        self.assertEqual(C.lundi_semaine(2026, 1), D(2025, 12, 29))

    def test_4_janvier_et_premier_jeudi(self):
        for a in range(1990, 2101):
            self.assertEqual(C.semaine_iso(D(a, 1, 4)), (a, 1))
            lu = C.lundi_semaine(a, 1)
            self.assertEqual(lu.weekday(), 0)
            jeudi = lu + datetime.timedelta(days=3)
            self.assertEqual(jeudi.year, a)
            self.assertLessEqual(jeudi.day, 7)
            # 53 semaines ⇔ année commençant un jeudi, ou un mercredi si bissextile
            j1 = D(a, 1, 1).weekday()
            bis = a % 4 == 0 and (a % 100 != 0 or a % 400 == 0)
            self.assertEqual(C.nb_semaines_iso(a) == 53, j1 == 3 or (bis and j1 == 2), a)


class France(unittest.TestCase):
    def test_nationaux(self):
        for a, l in FR_ATTENDU.items():
            self.assertEqual(iso(F.feries_fr(a)), l)

    def test_regions(self):
        am = iso(F.feries_fr(2027, "alsace-moselle"))
        self.assertEqual(len(am), 13)
        self.assertIn("2027-03-26", am)   # Vendredi saint
        self.assertIn("2027-12-26", am)
        for r, md in (("mayotte", "04-27"), ("martinique", "05-22"), ("guadeloupe", "05-27"), ("guyane", "06-10"), ("la-reunion", "12-20")):
            l = iso(F.feries_fr(2026, r))
            self.assertEqual(len(l), 12)
            self.assertIn("2026-" + md, l)

    def test_2028_regle(self):
        l = iso(F.feries_fr(2028))
        self.assertEqual(len(l), 11)
        self.assertIn("2028-04-17", l)  # lundi de Pâques (Pâques 16 avril 2028)
        self.assertIn("2028-05-25", l)  # Ascension
        self.assertIn("2028-06-05", l)  # lundi de Pentecôte


class Allemagne(unittest.TestCase):
    def test_rheinland_pfalz_source_officielle(self):
        for a, l in RP_ATTENDU.items():
            self.assertEqual(iso(F.feries_de(a, "rp")), l)

    def test_hessen_2026(self):
        self.assertEqual(iso([f for f in F.feries_de(2026, "he")]), HE_2026)

    def test_federaux(self):
        for a in (2026, 2027):
            self.assertEqual(len(F.feries_de(a)), 9)
        self.assertEqual(iso(F.feries_de(2027)), ["2027-01-01", "2027-03-26", "2027-03-29", "2027-05-01", "2027-05-06",
                                                  "2027-05-17", "2027-10-03", "2027-12-25", "2027-12-26"])

    def test_laender(self):
        def a(k, cle, annee=2027):
            return [f for f in F.feries_de(annee, k) if f["cle"] == cle]
        self.assertTrue(a("sn", "buss-bettag") and a("sn", "buss-bettag")[0]["date"] == D(2027, 11, 17))
        self.assertFalse(a("by", "buss-bettag"))
        self.assertTrue(a("be", "frauentag") and a("mv", "frauentag"))
        self.assertFalse(a("bb", "frauentag"))
        self.assertEqual(a("th", "weltkindertag")[0]["date"], D(2027, 9, 20))
        self.assertTrue(a("th", "fronleichnam")[0]["partiel"] and a("sn", "fronleichnam")[0]["partiel"])
        self.assertFalse(a("by", "fronleichnam")[0]["partiel"])
        self.assertTrue(a("by", "mariae-himmelfahrt")[0]["partiel"])
        self.assertFalse(a("sl", "mariae-himmelfahrt")[0]["partiel"])
        for k in ("bb", "hb", "hh", "mv", "ni", "sn", "st", "sh", "th"):
            self.assertTrue(a(k, "reformationstag"), k)
        for k in ("bw", "by", "be", "he", "nw", "rp", "sl"):
            self.assertFalse(a(k, "reformationstag"), k)
        for k in ("bw", "by", "nw", "rp", "sl"):
            self.assertTrue(a(k, "allerheiligen"), k)
        self.assertEqual({k for k in F.ALLE if a(k, "drei-koenige")}, {"bw", "by", "st"})
        # Nombre de jours fériés valables dans tout le Land (sans jours partiels ni dimanches de Pâques/Pentecôte), 2027
        n = {k: len([f for f in F.feries_de(2027, k) if not f["partiel"] and f["cle"] not in ("ostersonntag", "pfingstsonntag")]) for k in F.ALLE}
        self.assertEqual(n, {"bw": 12, "by": 12, "be": 10, "bb": 10, "hb": 10, "hh": 10, "he": 10, "mv": 11, "ni": 10, "nw": 11,
                             "rp": 11, "sl": 12, "sn": 11, "st": 11, "sh": 10, "th": 11})

    def test_buss_und_bettag(self):
        for a, d in ((2024, D(2024, 11, 20)), (2025, D(2025, 11, 19)), (2026, D(2026, 11, 18)), (2027, D(2027, 11, 17)), (2028, D(2028, 11, 22))):
            self.assertEqual(C.buss_und_bettag(a), d)


class Espagne(unittest.TestCase):
    def test_lecture_boe(self):
        for a in (2026, 2027):
            b = F.lire_boe(a)
            etoile = [d.isoformat() for d, n, c in b["lignes"] if len(c) == 19 and set(c.values()) == {"*"}]
            self.assertEqual(etoile, ES_NO_SUSTITUIBLES[a])
            self.assertEqual(iso(F.feries_es(a)), ES_COMUNES[a])
            self.assertEqual(len(b["notas"]), 2)

    def test_ccaa(self):
        for a in (2026, 2027):
            for c, _, _ in F.CCAA:
                n = len(F.feries_es(a, c))
                # 12 fêtes (14 au plus avec les 2 locales) ; Canarias : 11 + la fête de chaque île (note du BOE)
                self.assertEqual(n, 11 if c == "canarias" else 12, (a, c))
        mad = iso(F.feries_es(2027, "madrid"))
        self.assertIn("2027-03-25", mad)  # Jueves Santo
        self.assertIn("2027-08-16", mad)  # lundi après le 15 août (dimanche)
        cat = [f["nom"] for f in F.feries_es(2027, "cataluna")]
        self.assertIn("Lunes de Pascua", cat)
        self.assertNotIn("Jueves Santo", cat)
        self.assertEqual([f["date"] for f in F.feries_es(2027, "extremadura") if "15 de agosto" in f["nom"]], [D(2027, 10, 11)])

    def test_2028_sans_invention(self):
        l = F.feries_es(2028)
        self.assertTrue(all(f["confirmer"] for f in l))
        self.assertEqual(len(l), 9)
        self.assertIn(D(2028, 4, 14), [f["date"] for f in l])  # Vendredi saint 2028
        self.assertEqual(F.feries_es(2028, "madrid"), [])     # aucune fête autonomique avant le BOE


class Ponts(unittest.TestCase):
    def test_regle(self):
        mardi, jeudi, mercredi = D(2026, 7, 14), D(2026, 5, 14), D(2027, 7, 14)
        p = C.ponts([dict(date=mardi, nom="a"), dict(date=jeudi, nom="b"), dict(date=mercredi, nom="c")])
        self.assertEqual([(x["pont"], x["jours"]) for x in p], [(D(2026, 5, 15), 4), (D(2026, 7, 13), 4)])
        self.assertEqual(p[0]["du"], jeudi)
        self.assertEqual(p[1]["du"], D(2026, 7, 11))

    def test_pont_deja_ferie(self):
        # 25 et 26 décembre : si le 25 est un jeudi, le vendredi 26 est férié en Alsace-Moselle : pas de pont.
        p = C.ponts([dict(date=D(2025, 12, 25), nom="Noël"), dict(date=D(2025, 12, 26), nom="Saint-Étienne")])
        self.assertEqual(p, [])

    def test_france(self):
        self.assertEqual([x["pont"] for x in C.ponts(F.feries_fr(2026))], [D(2026, 1, 2), D(2026, 5, 15), D(2026, 7, 13)])
        self.assertEqual([x["pont"] for x in C.ponts(F.feries_fr(2027))], [D(2027, 5, 7), D(2027, 11, 12)])


class Vacances(unittest.TestCase):
    def test_france_ministere(self):
        v = V.vacances_fr()
        # Transcription du site du ministère (2026-2027) et arrêté du 21 juillet 2026 (2027-2028)
        self.assertEqual(v["2026-2027"]["Zone A"]["hiver"], dict(debut=D(2027, 2, 13), reprise=D(2027, 3, 1)))
        self.assertEqual(v["2026-2027"]["Zone C"]["printemps"], dict(debut=D(2027, 4, 3), reprise=D(2027, 4, 19)))
        self.assertEqual(v["2026-2027"]["Zone B"]["noel"], dict(debut=D(2026, 12, 19), reprise=D(2027, 1, 4)))
        self.assertEqual(v["2027-2028"]["Zone A"]["printemps"], dict(debut=D(2028, 4, 22), reprise=D(2028, 5, 9)))
        self.assertEqual(v["2027-2028"]["Zone B"]["hiver"], dict(debut=D(2028, 2, 5), reprise=D(2028, 2, 21)))
        self.assertEqual(v["2027-2028"]["Zone C"]["ete"], dict(debut=D(2028, 7, 4), reprise=None))
        self.assertNotIn("Corse", v["2027-2028"])
        self.assertNotIn("2028-2029", v)

    def test_kmk(self):
        by = V.ferien_de(2027, "Bayern")
        self.assertIn(dict(kat="Sommer", debut=D(2027, 8, 2), fin=D(2027, 9, 13), unterrichtsfrei=False, schuljahr="2026/2027"), by)
        be = [e for e in V.ferien_de(2027, "Berlin") if e["kat"] == "Himmelfahrt/Pfingsten"]
        self.assertEqual([(e["debut"], e["fin"], e["unterrichtsfrei"]) for e in be], [(D(2027, 5, 7), D(2027, 5, 7), True), (D(2027, 5, 18), D(2027, 5, 19), False)])
        nw = [e for e in V.ferien_de(2026, "Nordrhein-Westfalen") if e["kat"] == "Weihnachten"]
        self.assertEqual([(e["debut"], e["fin"]) for e in nw], [(D(2025, 12, 22), D(2026, 1, 6)), (D(2026, 12, 23), D(2027, 1, 6))])
        self.assertEqual(V.ferien_jahre_vollstaendig(), [2026, 2027, 2028])


class Ics(unittest.TestCase):
    def test_valide_et_pliage(self):
        evts = [dict(date=D(2027, 5, 6), titre="Ascension, jeudi; test", description="é" * 120)]
        t = ICS.calendrier("Jours fériés 2027 – test", evts, "exemple.com", datetime.datetime(2026, 12, 2), "fr")
        r = ICS.valider(t)
        self.assertEqual(len(r), 1)
        self.assertEqual(r[0]["date"], D(2027, 5, 6))
        self.assertIn("SUMMARY:Ascension\\, jeudi\\; test", t)
        self.assertTrue(all(len(x.encode()) <= 75 for x in t.split("\r\n")))

    def test_rejets(self):
        bon = ICS.calendrier("x", [dict(date=D(2027, 1, 1), titre="a")], "exemple.com", datetime.datetime(2026, 12, 2), "fr")
        for mauvais in (bon.replace("\r\n", "\n"), bon.replace("END:VEVENT\r\n", ""), bon.replace("DTEND;VALUE=DATE:20270102", "DTEND;VALUE=DATE:20261231"), bon.replace("DTEND;VALUE=DATE:20270102", "DTEND;VALUE=DATE:20271231"),
                        bon.replace("VERSION:2.0", "VERSION:1.0")):
            with self.assertRaises(AssertionError):
                ICS.valider(mauvais)


if __name__ == "__main__":
    unittest.main(verbosity=1)
