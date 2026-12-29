"""Tests de briques.py (python3 -m unittest outils/prospects/test_briques.py). Entreprises fictives, aucun réseau."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import briques


def entreprise(siren, nom, **plus):
    e = {"siren": siren, "nom_complet": nom, "etat_administratif": "A", "activite_principale": "10.71C",
         "nature_juridique": "5499", "statut_diffusion": "O", "opposition_diffusion_commerciale": False,
         "siege": {"libelle_commune": "VILLE-TEST", "code_postal": "16000"}, "dirigeants": []}
    e.update(plus)
    return e


class Recherche(unittest.TestCase):
    def test_url(self):
        u = briques.url_recherche("10.71C", "16", 2)
        self.assertIn("activite_principale=10.71C", u)
        self.assertIn("departement=16", u)
        self.assertIn("page=2", u)

    def test_secteurs_exclus_ancien_et_nouveau_code(self):
        """Au 01/01/2027 tous les codes changent (NAF 2025) : le filtre doit tenir avec l'ancien code, le nouveau, ou les deux."""
        for ancien, nouveau in (("56.30Z", "56.30Y"), ("47.26Z", "47.92H"), ("92.00Z", "92.00Y"), ("86.90E", "86.95Y"), ("68.31Z", "68.31Y"), ("71.11Z", "71.11Y"), ("25.40Z", "25.30Y")):
            for e in ({"activite_principale": ancien}, {"activite_principale": nouveau}, {"activite_principale": "43.32A", "activite_principale_naf25": nouveau}):
                self.assertTrue(briques.secteur_exclu(e), e)
        for ancien, nouveau in briques.NAF_2025.items():
            self.assertIsNone(briques.secteur_exclu({"activite_principale": ancien, "activite_principale_naf25": nouveau}))
        self.assertIsNone(briques.secteur_exclu({"activite_principale": "25.40Y"}), "forge en 2025, pas armurerie")
        self.assertIsNone(briques.secteur_exclu({"activite_principale": "25.30Z"}), "chaudronnerie jusqu'en 2026")

    def test_tri(self):
        r = [entreprise("111111111", "FOURNIL EXEMPLE"),
             entreprise("222222222", "OPPOSEE", opposition_diffusion_commerciale=True),
             entreprise("333333333", "SANS INFO", opposition_diffusion_commerciale=None),
             entreprise("444444444", "INDIVIDUELLE", nature_juridique="1000"),
             entreprise("555555555", "BAR TEST", activite_principale="56.30Z"),
             entreprise("666666666", "DEJA ECRITE"),
             entreprise("777777777", "PAIN ESSAI SARL"),
             entreprise("888888888", "FERMEE", etat_administratif="C"),
             entreprise("111111111", "FOURNIL EXEMPLE")]
        deja = "x@exemple.fr | Déjà Écrite (666666666) | lot 1 | 01/12/2026\ny@exemple.fr | Pain Essai SARL | lot 2 | 02/12/2026"
        gardees, ecarts = briques.trier(r, deja, "")
        self.assertEqual([g["siren"] for g in gardees], ["111111111"])
        self.assertEqual(ecarts["opposée à la prospection"], 1)
        self.assertEqual(ecarts["opposition inconnue"], 1)
        self.assertEqual(ecarts["entreprise individuelle"], 1)
        self.assertEqual(ecarts["secteur exclu"], 1)
        self.assertEqual(ecarts["déjà contactée ou à ne plus contacter"], 2)
        self.assertEqual(ecarts["fermée"], 1)
        self.assertEqual(ecarts["doublon"], 1)


class Adresse(unittest.TestCase):
    def dns(self, reponse):
        return lambda domaine, genre: reponse

    def test_forme_et_faute(self):
        self.assertEqual(briques.controler_adresse("pas une adresse")[0], "ALERTE")
        self.assertEqual(briques.controler_adresse("a..b@exemple.fr")[0], "ALERTE")
        v, pourquoi = briques.controler_adresse("contact@orage.fr")
        self.assertEqual(v, "ALERTE")
        self.assertIn("orange.fr", pourquoi)

    def test_domaine(self):
        ok = {"Status": 0, "Answer": [{"type": 15, "data": "10 mx.exemple.fr."}]}
        self.assertEqual(briques.controler_adresse("contact@exemple.fr", self.dns(ok))[0], "OK")
        self.assertEqual(briques.controler_adresse("contact@exemple.fr", self.dns({"Status": 3}))[0], "ALERTE")
        nul = {"Status": 0, "Answer": [{"type": 15, "data": "0 ."}]}
        self.assertEqual(briques.controler_adresse("contact@exemple.fr", self.dns(nul))[0], "ALERTE")

        def panne(domaine, genre):
            raise OSError("réseau")
        self.assertEqual(briques.controler_adresse("contact@exemple.fr", panne)[0], "INCONNU")


class Suivi(unittest.TestCase):
    def test_tableaux(self):
        deja = ("# titre\nseule@exemple.fr\n"
                "a@exemple.fr | PIZZA TEST (111111111, Ville) | lot 12 texte court | 11/12/2026\n"
                "b@exemple.fr | GARAGE ESSAI (222222222) | lot 12 texte court | 11/12/2026 | ADRESSE INVALIDE\n"
                "c@exemple.fr | Fournil Exemple (333333333) | lot 9 page d'accueil | 10/12/2026\n")
        lignes = briques.suivi(deja, "01/12/2026 STOP reçu : Fournil Exemple (SIREN 333333333)",
                               "111111111 | 12/12/2026 | intéressé")
        self.assertEqual(len(lignes), 3)
        self.assertEqual([l["secteur"] for l in lignes], ["restauration", "garage", "boulangerie"])
        t = briques.tableau(lignes, "texte")
        self.assertIn("| texte court | 2 | 1 | 0 | 1 | 0 |", t)
        self.assertIn("| page d'accueil | 1 | 0 | 1 | 0 | 0 |", t)


class Texte(unittest.TestCase):
    def test_information_rgpd(self):
        self.assertEqual(len(briques.controler_texte("Bonjour. Répondez STOP.")), 4)
        self.assertEqual(briques.controler_texte(
            "Votre adresse a été trouvée sur votre page. Supprimée au bout de 3 ans. Vous pouvez accéder à vos données. "
            "Répondez STOP. Réclamation possible auprès de la CNIL."), [])


class Purge(unittest.TestCase):
    def test_trois_ans(self):
        deja = "# titre\nseule@exemple.fr\na@exemple.fr | PIZZA TEST | lot 1 | 10/01/2027\n"
        total, a_purger, premiere = briques.purge(deja, "04/12/2026", "05/12/2029")
        self.assertEqual((total, a_purger), (2, [2]))
        self.assertEqual(premiere.strftime("%d/%m/%Y"), "04/12/2029")
        self.assertEqual(briques.purge(deja, "04/12/2026", "11/12/2026")[1], [])


if __name__ == "__main__":
    unittest.main()
