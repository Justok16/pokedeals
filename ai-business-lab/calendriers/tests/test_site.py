#!/usr/bin/env python3
"""Contrôles du site généré : python3 tests/test_site.py

Reconstruit site/ (adresse https://exemple.com) puis vérifie chaque page : titre <= 70 signes et unique,
description 50-160 signes, un seul h1, canonical, hreflang réciproques, liens internes, données structurées
autorisées, sitemap, fichiers .ics valides, et surtout qu'aucune date affichée n'est « inventée » :
chaque ligne datée renvoie à une source connue, et sa date appartient aux dates produites par cette source.
"""
import datetime, json, os, re, subprocess, sys, unittest
from html.parser import HTMLParser

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.join(ICI, "..")
SITE = os.path.join(RACINE, "site")
BASE = "https://exemple.com"
sys.path.insert(0, RACINE)
from moteur import calcul as C, feries as F, vacances as V, ics as ICS, rendu as R  # noqa: E402
from moteur.sources import S  # noqa: E402

J = datetime.timedelta(days=1)


def lire(f):
    with open(f, encoding="utf-8") as fh:
        return fh.read()


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__()
        self.titre, self.desc, self.canon, self.h1, self.alt, self.liens, self.lignes, self.ld = "", "", "", 0, {}, [], [], []
        self.robots = ""
        self._dans, self._ld = None, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._dans = "titre"
        elif tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content", "")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canon = a["href"]
        elif tag == "link" and a.get("rel") == "alternate":
            self.alt[a["hreflang"]] = a["href"]
        elif tag == "h1":
            self.h1 += 1
        elif tag in ("a", "link", "script") and (a.get("href") or a.get("src") or "").startswith("/"):
            self.liens.append((a.get("href") or a.get("src")).split("#")[0].split("?")[0])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld = ""
        if "data-src" in a:
            self.lignes.append((a["data-src"], a.get("data-date") or a.get("data-debut")))

    def handle_endtag(self, tag):
        if tag == "title":
            self._dans = None
        if tag == "script" and self._ld is not None:
            self.ld.append(json.loads(self._ld))
            self._ld = None

    def handle_data(self, d):
        if self._dans == "titre":
            self.titre += d
        if self._ld is not None:
            self._ld += d


def pages():
    res = {}
    for racine, _, fics in os.walk(SITE):
        for n in fics:
            if n.endswith(".html") and n != "404.html":
                rel = os.path.relpath(os.path.join(racine, n), SITE)[:-5]
                chemin = "/" if rel == "index" else "/" + rel
                p = Lecteur()
                with open(os.path.join(racine, n), encoding="utf-8") as f:
                    p.feed(f.read())
                res[chemin] = p
    return res


def existe(chemin):
    if chemin == "/":
        return True
    f = os.path.join(SITE, chemin.strip("/"))
    return os.path.isfile(f) or os.path.isfile(f + ".html")


def dates_autorisees():
    """Dates que chaque famille de sources peut produire (règles légales, fichiers officiels, algorithme)."""
    ok = {"fr": set(), "de": set(), "es": set(), "algo": set(), "kmk": set(), "frvac": set(), "rd": set()}
    for a in F.ANNEES:
        for r in F.REGIONS_FR:
            ok["fr"] |= {f["date"] for f in F.feries_fr(a, r)}
        ok["de"] |= {x[2] for x in F.tableau_de(a)}
    for a in F.FICHIERS_BOE:
        ok["es"] |= {d for d, n, c in F.lire_boe(a)["lignes"]}
    ok["rd"] |= {f["date"] for f in F.feries_es(2028)}
    for a in range(2020, 2041):
        m = C.fetes_mobiles(a)
        ok["algo"] |= set(m.values()) | {m["paques"] - 52 * J, m["paques"] - 48 * J}
    for sj, d in V.kmk().items():
        for land, cats in d["laender"].items():
            for liste in cats.values():
                ok["kmk"] |= {datetime.date.fromisoformat(e["debut"]) for e in liste}
    for sco, zones in V.vacances_fr().items():
        for z, per in zones.items():
            ok["frvac"] |= {e["debut"] for e in per.values()}
    return ok


def famille(src):
    if src.startswith("fr-ct-"):
        return "fr"
    if src.startswith("es-boe-"):
        return "es"
    if src == "es-rd-2001-1983":
        return "rd"
    if src == "algo-paques":
        return "algo"
    if src == "de-kmk":
        return "kmk"
    if src == "fr-vacances-data":
        return "frvac"
    if src.startswith("de-"):
        return "de"
    raise AssertionError("source inconnue " + src)


class Site(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run([sys.executable, os.path.join(RACINE, "build.py"), BASE], capture_output=True, text=True, cwd=RACINE)
        assert r.returncode == 0, r.stderr
        cls.sortie = r.stdout
        cls.p = pages()

    def test_nombre_de_pages(self):
        n = {"fr": 0, "de": 0, "es": 0}
        for c in self.p:
            n["de" if c.startswith("/de") else "es" if c.startswith("/es") else "fr"] += 1
        self.assertGreaterEqual(n["fr"], 30)
        self.assertGreaterEqual(n["de"], 100)
        self.assertGreaterEqual(n["es"], 45)

    def test_titres_descriptions(self):
        titres, descs = {}, {}
        for c, p in self.p.items():
            t = p.titre.replace("&amp;", "&")
            self.assertLessEqual(len(t), 70, c)
            self.assertTrue(50 <= len(p.desc) <= 160, (c, len(p.desc)))
            self.assertNotIn(t, titres, (c, titres.get(t)))
            self.assertNotIn(p.desc, descs, (c, descs.get(p.desc)))
            titres[t], descs[p.desc] = c, c
            self.assertEqual(p.h1, 1, c)
            self.assertEqual(p.canon, BASE + c if c != "/" else BASE + "/", c)

    def test_build_refuse_titre_long(self):
        with self.assertRaises(AssertionError):
            R.page("fr", "/x", "x" * 71, "d" * 80, "h1", "")
        with self.assertRaises(AssertionError):
            R.page("fr", "/x", "Titre correct", "trop court", "h1", "")

    def test_hreflang_reciproques(self):
        n = 0
        for c, p in self.p.items():
            if not p.alt:
                continue
            n += 1
            moi = BASE + c if c != "/" else BASE + "/"
            self.assertEqual(set(p.alt), {"fr", "de", "es", "x-default"}, c)
            self.assertEqual(p.alt["fr" if not c.startswith(("/de", "/es")) else c[1:3]], moi, c)
            for l, u in p.alt.items():
                cible = u[len(BASE):] or "/"
                self.assertIn(cible, self.p, (c, u))
                self.assertEqual(self.p[cible].alt, p.alt, (c, cible))   # même groupe de pages des deux côtés
        self.assertGreaterEqual(n, 20)

    def test_liens_internes(self):
        for c, p in self.p.items():
            for l in p.liens:
                self.assertTrue(existe(l), "%s -> %s" % (c, l))

    def test_donnees_structurees(self):
        permis = {"WebPage", "WebSite", "Organization", "BreadcrumbList", "FAQPage", "Dataset"}
        for c, p in self.p.items():
            self.assertEqual(len(p.ld), 1, c)
            types = {x["@type"] for x in p.ld[0]["@graph"]}
            self.assertTrue(types <= permis, (c, types))
            brut = json.dumps(p.ld)
            for interdit in ("Event", "Review", "AggregateRating", "Rating"):
                self.assertNotIn('"%s"' % interdit, brut, c)

    def test_aucune_date_inventee(self):
        ok = dates_autorisees()
        n = 0
        for c, p in self.p.items():
            for src, d in p.lignes:
                self.assertIn(src, S, (c, src))
                if d:
                    n += 1
                    self.assertIn(datetime.date.fromisoformat(d), ok[famille(src)], (c, src, d))
        self.assertGreater(n, 2000)

    def test_espagne_2028(self):
        self.assertFalse([c for c in self.p if re.match(r"/es/festivos-2028-", c)])
        self.assertFalse([c for c in self.p if c == "/es/puentes-2028"])
        h = lire(os.path.join(SITE, "es", "festivos-2028.html"))
        filas = re.findall(r'<tr data-date="[^"]+" data-src="([^"]+)">(.*?)</tr>', h)
        self.assertEqual(len(filas), 9)
        for src, fila in filas:
            self.assertEqual(src, "es-rd-2001-1983")
            self.assertIn("a confirmar en el BOE", fila)

    def test_vacances_non_publiees(self):
        h = lire(os.path.join(SITE, "vacances-scolaires-2028.html"))
        self.assertIn("Pas encore publié", h)
        self.assertNotIn("Vacances de la Toussaint 2028", h)
        self.assertIn("Vacances d'hiver 2028", h)

    def test_ics(self):
        ok = dates_autorisees()
        tous = ok["fr"] | ok["de"] | ok["es"] | ok["rd"]
        from moteur import vacances as V
        debuts_vacances = {e["debut"] for z in V.vacances_fr().values() for p in z.values() for e in p.values()}
        n = 0
        for racine, _, fics in os.walk(os.path.join(SITE, "ics")):
            for f in fics:
                with open(os.path.join(racine, f), encoding="utf-8", newline="") as fh:
                    evts = ICS.valider(fh.read())
                self.assertTrue(evts, f)
                for e in evts:
                    if f.startswith("vacances-scolaires-"):  # 08/12 : périodes de vacances, contrôlées contre le jeu officiel
                        self.assertIn(e["date"], debuts_vacances, (f, e))
                        continue
                    self.assertIn(e["date"], tous, (f, e))
                n += 1
        self.assertGreater(n, 100)

    def test_sitemap_et_noindex(self):
        sm = lire(os.path.join(SITE, "sitemap.xml"))
        urls = re.findall(r"<loc>([^<]+)</loc>", sm)
        self.assertEqual(len(urls), len(set(urls)))
        for u in urls:
            self.assertTrue(existe(u[len(BASE):] or "/"), u)
        for c, p in self.p.items():
            dedans = (BASE + c if c != "/" else BASE + "/") in urls
            self.assertEqual(dedans, "noindex" not in p.robots, c)
        for f in ("robots.txt", "_headers", "404.html", "favicon.svg", "assets/style.css", "assets/app.js"):
            self.assertTrue(os.path.isfile(os.path.join(SITE, f)), f)

    def test_sources_citees(self):
        # Chaque page de jours fériés, de vacances ou de calendrier cite au moins une source avec sa date de consultation.
        for c in self.p:
            if re.search(r"(jours-feries|feiertage|festivos|vacances|ferien|calendrier|kalender|calendario|paques|ostern|semana-santa)-\d{4}", c):
                h = lire(os.path.join(SITE, (c.strip("/") or "index") + ".html"))
                self.assertRegex(h, r'id="t-sources"', c)
                self.assertRegex(h, r"(consultée le|abgerufen am|consultada el) ", c)


if __name__ == "__main__":
    unittest.main(verbosity=1)
