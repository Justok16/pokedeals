"""Tests de l'atelier : python3 -m unittest test_atelier (dans outils/maquettes, environ 20 s). Exemples inventés seulement."""
import concurrent.futures as cf
import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import atelier  # noqa: E402


def exemple(m):
    with open(os.path.join(ICI, "exemples", m + ".json"), encoding="utf-8") as f:
        return json.load(f)


def lire(d, n):
    with open(os.path.join(d, n), encoding="utf-8") as f:
        return f.read()


class Atelier(unittest.TestCase):
    def test_les_sept_metiers(self):
        """Chaque exemple donne une page complète, ni référencée ni prise pour le site officiel, sans rien aller chercher ailleurs."""
        with tempfile.TemporaryDirectory() as t, cf.ThreadPoolExecutor(4) as ex:
            list(ex.map(lambda m: subprocess.run([sys.executable, os.path.join(ICI, "atelier.py"), "faire", os.path.join(ICI, "exemples", m + ".json"), os.path.join(t, m)], check=True, capture_output=True), atelier.METIERS))
            for m in atelier.METIERS:
                with self.subTest(m):
                    d = os.path.join(t, m)
                    h, c = (lire(d, n) for n in ("index.html", "style.css"))
                    for x in ("noindex,nofollow", "Ce n’est pas le site officiel", "sera supprimée sur simple demande", "À confirmer ensemble" if m != "menuiserie" else "à confirmer ensemble", "<h1>"):
                        self.assertIn(x, h)
                    self.assertIn("data-suite", h, "scène fixe sans consigne « faire défiler »")
                    self.assertEqual(re.findall(r"https?://", h + c), [])
                    for n in set(re.findall(r'(?:src|href)="([\w-]+\.\w+)"', h) + re.findall(r"url\(([\w-]+\.\w+)\)", h + c)):
                        self.assertTrue(os.path.getsize(os.path.join(d, n)), n)
                    self.assertNotRegex(h, r">[^<]* [:;?!][^<]*<")
                    self.assertNotIn("|  |", lire(d, "EFFETS.md"))
                    self.assertIn("|  |", lire(d, "QUALITE.md"), "la fiche qualité se remplit à la main, site par site")
                    for options, police in (([], "data:font/woff2"), (["--en-ligne"], "url(/m/polices/")):
                        u = os.path.join(t, m + ".html")
                        subprocess.run([sys.executable, "-I", os.path.join(ICI, "atelier.py"), "seul", d, u, *options], check=True, capture_output=True)
                        s = lire(t, m + ".html")
                        self.assertIn(police, s)
                        self.assertEqual(re.findall(r'(?:src|href)="[\w-]+\.\w+"|url\([\w-]+\.\w+\)', s), [])
                    self.assertLess(sum(os.path.getsize(os.path.join(d, n)) for n in os.listdir(d)), 2_300_000)

    def test_fiche_incomplete_refusee(self):
        bon = exemple("platrerie")
        atelier.verifier(bon)
        for c in atelier.OBLIGATOIRES:
            x = copy.deepcopy(bon)
            x.pop(c)
            with self.assertRaises(SystemExit, msg=c):
                atelier.verifier(x)
        for c, v in (("chapo", "À COMPLÉTER"), ("metier", "boulangerie"), ("services", bon["services"][:2])):
            with self.assertRaises(SystemExit, msg=c):
                atelier.verifier({**bon, c: v})

    def test_exemples_inventes(self):
        """Dépôt public : aucune vraie entreprise. Les numéros en 05 36 49 sont réservés à la fiction par l'Arcep."""
        self.assertEqual(sorted(os.listdir(os.path.join(ICI, "exemples"))), sorted(m + ".json" for m in atelier.METIERS))
        for m in atelier.METIERS:
            x = exemple(m)
            self.assertIn("Exemple", x["nom"])
            self.assertTrue(x["tel"].startswith("05 36 49") and x["mail"].endswith("@exemple.fr"))

    def test_departements_et_casse(self):
        self.assertEqual(len(atelier.DEPTS), 95)
        for cp, nom in (("16700", "Charente"), ("2A000", "Corse"), ("20200", "Corse"), ("63340", "Puy-de-Dôme"), ("90000", "Territoire de Belfort"), ("95000", "Val-d’Oise"), ("97400", "À COMPLÉTER"), ("", "À COMPLÉTER")):
            self.assertEqual(atelier.departement(cp), nom)
        self.assertEqual(atelier.casse("SAINT-ETIENNE-SUR-USSON"), "Saint-Etienne-sur-Usson")
        self.assertEqual(atelier.casse("LA COURONNE"), "La Couronne")
        self.assertEqual(atelier.casse("DE L'EGLISE"), "De l'Eglise")

    def test_codes_naf(self):
        self.assertEqual(set(atelier.NAF.values()), set(atelier.METIERS))


if __name__ == "__main__":
    unittest.main()
