"""Tests du moteur de prospection, sans réseau ni donnée réelle : python3 -m unittest outils/prospects/test_moteur.py"""
import datetime as dt
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur  # noqa: E402

BON = ("Madame, Monsieur,\n\nVotre adresse email utilise le nom exemple-toit.fr, mais un client qui tape exemple-toit.fr arrive sur une "
       "page vide. Écrire à contact@autre-nom.fr.\n\nJe m'appelle X : https://dig16.fr/le-projet/\n49 € par mois (294 €) ou 690 €.\n"
       "SIREN 131 256 091 RCS Angoulême\nVotre adresse a été trouvée sur votre page. Supprimée au bout de 3 ans. Vous pouvez accéder à vos "
       "données : répondez STOP. Réclamation possible auprès de la CNIL.")
FICHE = dict(siren="111222333", nom="Exemple", mail="contact@exemple-toit.fr", dns={"exemple-toit.fr": {"A": [], "www": [], "MX": ["1 mx."], "TXT": []}})


def mail(**k):
    return {"a": ["contact@exemple-toit.fr"], "sujet": "s", "texte": BON, "pieces": [{"nom": "Signature-DIG16.png"}], **k}


def reseau(opp=False, etat="A", collective=(), naf="43.91B", panne=False):
    def lire(url):
        if panne:
            return None
        if "bodacc" in url:
            return {"results": [{"dateparution": d} for d in collective]}
        return {"results": [{"siren": "111222333", "etat_administratif": etat, "opposition_diffusion_commerciale": opp, "activite_principale": naf}]}
    return lire


def dns(nom, genre):
    return {"MX": ["1 mx."]}.get(genre, []) if nom == "exemple-toit.fr" else []


def verdicts(fiche=FICHE, m=None, deja="x", stop="x", lire=None, d=dns):
    r = moteur.controler(fiche, m or mail(), deja, stop, lire or reseau(), d, adresse=lambda a: ("OK", ""))
    return {n: v for n, v, _ in r}


class Controles(unittest.TestCase):
    def test_tout_bon(self):
        self.assertEqual(set(verdicts().values()), {"OK"})

    def test_chaque_blocage(self):
        for attendu, nom, k in [("BLOQUE", "opposition", dict(lire=reseau(opp=True))), ("NON LU", "opposition", dict(lire=reseau(opp=None))),
                                ("BLOQUE", "active", dict(lire=reseau(etat="F"))), ("BLOQUE", "BODACC", dict(lire=reseau(collective=["2026-01-01"]))),
                                ("BLOQUE", "secteur", dict(lire=reseau(naf="56.30Z"))), ("NON LU", "entreprise", dict(lire=reseau(panne=True))),
                                ("BLOQUE", "déjà contacté", dict(deja="bonjour@exemple-toit.fr | X")), ("BLOQUE", "déjà contacté", dict(deja="X (111 222 333)")),
                                ("NON LU", "ne plus contacter", dict(stop=None)), ("BLOQUE", "destinataire", dict(m=mail(a=["x@y.fr"]))),
                                ("BLOQUE", "texte", dict(m=mail(texte=BON.replace("690 €", "")))), ("BLOQUE", "texte", dict(m=mail(texte=BON.replace("CNIL", "")))),
                                ("BLOQUE", "signature", dict(m=mail(pieces=[]))),
                                ("A REVOIR", "nom exemple-toit.fr", dict(d=lambda n, g: ["5.5.5.5"] if g == "A" else [])),
                                ("NON LU", "nom exemple-toit.fr", dict(d=lambda n, g: None))]:
            with self.subTest(nom=nom, attendu=attendu):
                self.assertEqual(verdicts(**k)[nom], attendu)

    def test_annuaire_seul(self):
        for a, v in (("contact@exemple-toit.fr", "OK"), ("jean.dupond@exemple-toit.fr", "BLOQUE"), ("contact@orange.fr", "BLOQUE")):
            f = {**FICHE, "mail": a, "page": "annuaire RGE seul"}
            self.assertEqual(verdicts(f, mail(a=[a]))["adresse générale"], v, a)
        self.assertNotIn("adresse générale", verdicts())

    def test_temoins(self):
        def lire(url, casse=""):
            if "bodacc" in url:
                return {"results": [] if casse == "bodacc" else [{"dateparution": "2024-04-30"}]}
            s = url[-9:]
            return {"results": [{"siren": s, "opposition_diffusion_commerciale": s == moteur.TEMOIN_OPPOSE and casse != "api"}]}
        self.assertTrue(moteur.temoins(lire))
        self.assertFalse(moteur.temoins(lambda u: lire(u, "api")))
        self.assertFalse(moteur.temoins(lambda u: lire(u, "bodacc")))
        self.assertFalse(moteur.temoins(lambda u: None))


class Lecture(unittest.TestCase):
    def test_noms_cites(self):
        self.assertEqual(moteur.noms_cites(BON), ["exemple-toit.fr"])

    def test_deux_formats_de_fiche(self):
        a = moteur.lire_fiche("- A | 111222333 | Exemple | Brive (19) | a@b.fr | page.fr")
        b = moteur.lire_fiche("B | EXEMPLE (Enseigne) | SAS | Brive (19) | 111222333 | a@b.fr | https://page | « phrase »")
        self.assertEqual((a["nom"], a["ville"], a["page"]), ("Exemple", "Brive (19)", "page.fr"))
        self.assertEqual((b["nom"], b["siren"], b["mail"], b["page"]), ("EXEMPLE", "111222333", "a@b.fr", "https://page"))
        self.assertIsNone(moteur.lire_fiche("  Objet : rien"))

    def test_jours(self):
        self.assertEqual(moteur.paques(2027), dt.date(2027, 3, 28))
        self.assertTrue(moteur.ouvre(dt.date(2027, 1, 5)))
        for j in ((2027, 1, 1), (2027, 1, 9), (2027, 3, 29), (2027, 5, 6), (2027, 5, 17)):
            self.assertFalse(moteur.ouvre(dt.date(*j)), j)

    def test_dossier_prive(self):
        with mock.patch.object(moteur, "PRIVE", moteur.DEPOT), self.assertRaises(SystemExit):
            moteur.chemin("file.json")


class Sante(unittest.TestCase):
    ligne = "a@b.fr | X (111222333) | lot 20 | 18/12/2026"

    def test_retours(self):
        self.assertEqual(moteur.sante("\n".join([self.ligne] * 20), []), [])
        self.assertTrue(moteur.sante("\n".join([self.ligne] * 17 + [self.ligne + " | ADRESSE INVALIDE"] * 3), []))

    def test_messages(self):
        for m in ({"sujet": "STOP", "de": "x"}, {"sujet": "Re : votre mail", "de": "x", "texte": "Stop svp"}, {"sujet": "Undelivered Mail Returned to Sender", "de": "MAILER-DAEMON"}):
            self.assertTrue(moteur.sante(self.ligne, [m]), m)
        for de in ("X <a@b.fr>", "Autre <accueil@b.fr>"):
            self.assertIn("prospect", moteur.sante(self.ligne, [{"sujet": "Non merci", "de": de, "texte": "Bonjour"}])[0])
        self.assertEqual(moteur.sante("a@orange.fr | X (111222333) | lot 20 | 18/12/2026", [{"sujet": "Bonjour", "de": "z@orange.fr"}]), [])
        self.assertEqual(moteur.sante(self.ligne, [{"sujet": "Oui, je veux voir la maquette", "de": "x", "texte": "oui"}]), [])


class Report(unittest.TestCase):
    def test_premier_jour_libre(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(moteur, "PRIVE", d), mock.patch("builtins.print"), \
                mock.patch.object(moteur.dt, "datetime", wraps=dt.datetime) as h:
            h.now.return_value = dt.datetime(2027, 1, 8, 9, 12, tzinfo=moteur.PARIS)      # vendredi
            moteur.ranger("calendrier.json", {"2027-01-05": 21, "2027-01-08": 22, "2027-01-12": 23})
            moteur.main(["reporter", "--lot", "21"])
            self.assertEqual(moteur.charger("calendrier.json", {}), {"2027-01-08": 22, "2027-01-12": 23, "2027-01-13": 21})


class Envoi(unittest.TestCase):
    jour = dt.date(2027, 1, 5)

    def etat(self, **k):
        return {"21-A": {"auto": {"jour": "2027-01-05", "resultats": [["opposition", "OK", ""]]}, "main": {"jour": "2027-01-05", "page": True, "gmail": True}, **k}}

    def test_refus(self):
        self.assertEqual(moteur.refus("21-A", self.etat(), self.jour, 0), [])
        self.assertTrue(moteur.refus("21-A", {}, self.jour, 0))
        self.assertTrue(moteur.refus("21-A", self.etat(), self.jour, moteur.PAR_JOUR))
        self.assertTrue(moteur.refus("21-A", self.etat(), dt.date(2027, 1, 6), 0), "contrôles de la veille")
        for s in ("envoyé", "en cours", "retiré"):
            self.assertTrue(moteur.refus("21-A", self.etat(statut=s), self.jour, 0), s)
        revoir = {"jour": "2027-01-05", "resultats": [["nom x.fr", "A REVOIR", ""]]}
        self.assertTrue(moteur.refus("21-A", self.etat(auto=revoir), self.jour, 0))
        self.assertEqual(moteur.refus("21-A", self.etat(auto=revoir, main={"jour": "2027-01-05", "page": True, "gmail": True, "revus": ["nom x.fr"]}), self.jour, 0), [])

    def lancer(self, reponses, *options, heure=9, calendrier=21, jour=(2027, 1, 5)):
        """Joue un envoi complet dans un dossier temporaire ; rend (appels au relais, état, liste des contactés)."""
        appels = []
        with tempfile.TemporaryDirectory() as d, mock.patch.object(moteur, "PRIVE", d), mock.patch.object(moteur.time, "sleep"), \
                mock.patch.object(moteur, "relais", side_effect=lambda m, r, c=None: (appels.append(r), reponses.pop(0) if r == "/envoyer" else {"ok": True, "messages": []})[1]), \
                mock.patch.object(moteur.dt, "datetime", wraps=dt.datetime) as h, mock.patch("builtins.print"):
            h.now.return_value = dt.datetime(*jour, heure, 12, tzinfo=moteur.PARIS)
            os.makedirs(os.path.join(d, "prive", "mails"))
            with open(os.path.join(d, "prive", "mails", "DEJA-CONTACTES.txt"), "w") as f:
                f.write("z@z.fr | Z (999999999) | lot 20 | 18/12/2026\n")
            moteur.ranger("file.json", {k: {**FICHE, "lot": 21, "ville": "Brive (19)", "json": "m.json"} for k in ("21-A", "21-B")})
            e = self.etat()
            moteur.ranger("etat.json", {**e, "21-B": json.loads(json.dumps(e["21-A"]))})
            moteur.ranger("calendrier.json", {"2027-01-05": calendrier})
            try:
                moteur.main(["envoyer", "--lot", "21", *options])
            except SystemExit:
                pass
            with open(os.path.join(d, "prive", "mails", "DEJA-CONTACTES.txt")) as f:
                return [a for a in appels if a == "/envoyer"], moteur.charger("etat.json", {}), f.read().splitlines()

    def test_essai_a_blanc(self):
        appels, _, deja = self.lancer([])
        self.assertEqual((appels, len(deja)), ([], 1))

    def test_envoi_reel(self):
        appels, etat, deja = self.lancer([{"ok": True}, {"ok": True}], "--pour-de-vrai")
        self.assertEqual((len(appels), len(deja)), (2, 3))
        self.assertEqual({e["statut"] for e in etat.values()}, {"envoyé"})

    def test_panne_arrete_tout(self):
        appels, etat, deja = self.lancer([{"ok": False, "erreur": "502"}], "--pour-de-vrai")
        self.assertEqual((len(appels), len(deja), etat["21-A"]["statut"], etat["21-B"].get("statut")), (1, 1, "en cours", None))

    def test_mauvais_moment(self):
        for k in (dict(heure=21), dict(calendrier=22), dict(jour=(2027, 1, 9))):
            self.assertEqual(self.lancer([{"ok": True}] * 2, "--pour-de-vrai", **k)[0], [], k)


if __name__ == "__main__":
    unittest.main()
