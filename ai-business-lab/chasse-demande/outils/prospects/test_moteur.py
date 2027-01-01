"""Tests du moteur de prospection, sans réseau ni donnée réelle : python3 -m unittest outils/prospects/test_moteur.py"""
import base64
import datetime as dt
import fcntl
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import moteur  # noqa: E402

BON = ("Madame, Monsieur,\n\nVotre adresse email utilise le nom exemple-toit.fr, mais un client qui tape exemple-toit.fr arrive sur une "
       "page vide. Écrire à contact@autre-nom.fr.\n\nJe m'appelle X : https://dig16.fr/le-projet/\nVous faites défiler avec le pouce.\n49 € par mois (294 €) ou 690 €.\n"
       "SIREN 131 256 091 RCS Angoulême\nVotre adresse a été trouvée sur votre page. Supprimée au bout de 3 ans. Vous pouvez accéder à vos "
       "données : répondez STOP. Réclamation possible auprès de la CNIL.")
PAGE = "https://exemple-chauffage.fr/pompe-a-chaleur/"
MENTION = (f"Madame, Monsieur,\n\nCe matin, j'ai ouvert votre page {PAGE}. Elle propose la pose de pompes à chaleur, et je n'y ai pas trouvé le message officiel "
           "France Rénov'. Vérifiez vous-même : https://dig16.fr/mention-france-renov/\n" + BON.split("\n\n", 2)[2])
SIGNATURE = b"\x89PNG" + b"0" * 2000
FICHE = dict(siren="111222333", nom="Exemple", mail="contact@exemple-toit.fr", page="exemple-toit.jimdofree.com", dns={"exemple-toit.fr": {"A": [], "www": [], "MX": ["1 mx."], "TXT": []}})


def mail(**k):
    return {"a": ["contact@exemple-toit.fr"], "sujet": "s", "texte": BON, "pieces": [{"nom": "Signature-DIG16.png", "base64": base64.b64encode(SIGNATURE).decode()}], **k}


def reseau(opp=False, etat="A", collective=(), naf="43.91B", panne=False, **autres):
    def lire(url):
        if panne:
            return None
        if "bodacc" in url:
            return {"results": [{"dateparution": d} for d in collective]}
        return {"results": [{"siren": "111222333", "etat_administratif": etat, "opposition_diffusion_commerciale": opp, "activite_principale": naf, **autres}]}
    return lire


def dns(nom, genre):
    return {"MX": ["1 mx."]}.get(genre, []) if nom == "exemple-toit.fr" else []


AUTRE = "z@z.fr | Zed (999999999) | lot 20 | 18/12/2026\n"


def verdicts(fiche=FICHE, m=None, deja=AUTRE, stop=AUTRE, lire=None, d=dns):
    r = moteur.controler(fiche, m or mail(), deja, stop, lire or reseau(), d, adresse=lambda a: ("OK", ""), signature=SIGNATURE)
    return {n: v for n, v, _ in r}


class Controles(unittest.TestCase):
    def test_tout_bon(self):
        self.assertEqual(set(verdicts().values()), {"OK"})

    def test_chaque_blocage(self):
        for attendu, nom, k in [("BLOQUE", "opposition", dict(lire=reseau(opp=True))), ("NON LU", "opposition", dict(lire=reseau(opp=None))),
                                ("BLOQUE", "active", dict(lire=reseau(etat="F"))), ("BLOQUE", "BODACC", dict(lire=reseau(collective=["2026-01-01"]))),
                                ("BLOQUE", "secteur", dict(lire=reseau(naf="56.30Z"))), ("BLOQUE", "secteur", dict(lire=reseau(naf="43.32G", activite_principale_naf25="56.30Y"))), ("NON LU", "entreprise", dict(lire=reseau(panne=True))),
                                ("BLOQUE", "déjà contacté", dict(deja="bonjour@exemple-toit.fr | X")), ("BLOQUE", "déjà contacté", dict(deja="X (111 222 333)")),
                                ("NON LU", "ne plus contacter", dict(stop=None)), ("BLOQUE", "destinataire", dict(m=mail(a=["x@y.fr"]))),
                                ("BLOQUE", "texte", dict(m=mail(texte=BON.replace("690 €", "")))), ("BLOQUE", "texte", dict(m=mail(texte=BON.replace("CNIL", "")))),
                                ("BLOQUE", "signature", dict(m=mail(pieces=[]))),
                                ("BLOQUE", "signature", dict(m=mail(pieces=[{"nom": "Signature-DIG16.png", "base64": ""}]))),
                                ("BLOQUE", "signature", dict(m=mail(pieces=[{"nom": "Signature-DIG16.png", "base64": base64.b64encode(b"\x89PNG" + b"1" * 2000).decode()}]))),
                                ("BLOQUE", "signature", dict(m=mail(pieces=mail()["pieces"] + [{"nom": "photo.jpg", "base64": "AAAA"}]))),
                                ("BLOQUE", "champs", dict(m=mail(sujet=" "))), ("BLOQUE", "champs", dict(m=mail(texte=BON + "{DOMAINE}"))),
                                ("NON LU", "secteur", dict(lire=reseau(naf=None))), ("BLOQUE", "société", dict(lire=reseau(nature_juridique="1000"))),
                                ("BLOQUE", "société", dict(lire=reseau(statut_diffusion="P"))),
                                ("BLOQUE", "déjà contacté", dict(deja="X (111\u00a0222\u202f333)")), ("BLOQUE", "ne plus contacter", dict(stop="X 111.222.333")),
                                ("NON LU", "déjà contacté", dict(deja="# Liste\n")), ("NON LU", "ne plus contacter", dict(stop="\n")),
                                ("A REVOIR", "ne plus contacter", dict(fiche={**FICHE, "nom": "SARL Toits d'Été"}, stop="999999999\n30/12 TOITS D'ETE : refus par téléphone")),
                                ("NON LU", "nom exemple-toit.fr", dict(fiche={**FICHE, "dns": {"exemple-toit.fr": None}})),
                                ("A REVOIR", "nom exemple-toit.fr", dict(d=lambda n, g: ["5.5.5.5"] if g == "A" else [])),
                                ("NON LU", "nom exemple-toit.fr", dict(d=lambda n, g: None))]:
            with self.subTest(nom=nom, attendu=attendu):
                self.assertEqual(verdicts(**k)[nom], attendu)

    def test_annuaire_seul(self):
        for a, v in (("contact@exemple-toit.fr", "OK"), ("jean.dupond@exemple-toit.fr", "BLOQUE"), ("contact@orange.fr", "BLOQUE"), ("contact@gmx.com", "BLOQUE"), ("contact@bouyguestelecom.fr", "BLOQUE")):
            f, m = {**FICHE, "mail": a, "page": "annuaire RGE seul"}, mail(a=[a], texte=BON.replace("sur votre page", "dans l'annuaire officiel des artisans RGE"))
            self.assertEqual(verdicts(f, m)["adresse générale"], v, a)
        self.assertNotIn("adresse générale", verdicts())
        self.assertEqual(verdicts({**FICHE, "page": "annuaire RGE seul"})["origine écrite"], "BLOQUE")
        for page, v in (("", "BLOQUE"), ("annuaire RGE", "BLOQUE"), ("Annuaire officiel RGE seul", "BLOQUE"), ("contact@exemple-toit.fr", "BLOQUE"), ("annuaire RGE + page Facebook de l'entreprise", "OK"), ("x.wixsite.com/y", "OK")):
            self.assertEqual(verdicts({**FICHE, "page": page})["origine"], v, page)

    def test_texte_mention(self):
        self.assertEqual(set(verdicts(FICHE | {"dns": {}}, mail(texte=MENTION)).values()), {"OK"})
        for faux in (MENTION + " Vous risquez une amende.", MENTION.replace("Ce matin, j'ai ouvert votre page", "J'ai vu"), MENTION + " La DGCCRF contrôle."):
            self.assertEqual(verdicts(FICHE | {"dns": {}}, mail(texte=faux))["texte mention"], "BLOQUE")
        self.assertNotIn("texte mention", verdicts())
        self.assertEqual((moteur.genre(MENTION), moteur.genre(BON), moteur.page_ouverte(MENTION), moteur.noms_cites(MENTION)), ("mention", "présentation", PAGE, []))

    def test_page_du_matin(self):
        lu = {"jour": "2027-01-12", "heure": 9, "page": PAGE, "verdict": "absente"}
        with mock.patch.object(moteur.dt, "datetime", wraps=dt.datetime) as h:
            h.now.return_value = dt.datetime(2027, 1, 12, 9, 20, tzinfo=moteur.PARIS)
            self.assertEqual(moteur.mention_refusee(lu, PAGE), "")
            for faux, dit in (({}, "pas rouverte"), (lu | {"jour": "2027-01-11"}, "pas rouverte"), (lu | {"page": PAGE + "x"}, "pas rouverte"), (lu | {"heure": 14}, "après midi"),
                              (lu | {"verdict": "presente"}, "a changé"), (lu | {"verdict": "illisible"}, "a changé")):
                self.assertIn(dit, moteur.mention_refusee(faux, PAGE))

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
        self.assertEqual(moteur.noms_cites("Votre site toits.paris et www.toits.info\n\nJe m'appelle X, autre.fr"), ["toits.info", "toits.paris"])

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

    def sante(self, *messages, **k):
        return moteur.sante(self.ligne, [{"cle": "I1", **m} for m in messages], **k)

    def test_messages(self):
        for m in ({"sujet": "Undelivered Mail Returned to Sender", "de": "MAILER-DAEMON"}, {"sujet": "Avis de non-remise", "de": "x@y.fr"}, {"sujet": "Message non distribué", "de": "x@y.fr"}, {"sujet": "?", "de": "postmaster@y.fr"}):
            self.assertIn("retour d'erreur", self.sante(m)[0], m)
        for de in ("X <a@b.fr>", "Autre <accueil@b.fr>"):
            self.assertIn("réponse d'un prospect", self.sante({"sujet": "Non merci", "de": de, "texte": "Bonjour"})[0])
        for m in ({"sujet": "Oui, je veux voir la maquette", "de": "inconnu@z.fr", "texte": "oui"}, {"sujet": "Bonjour", "de": "z@orange.fr"}, {"sujet": "", "de": ""}):
            self.assertIn("message à lire", self.sante(m)[0], m)
            self.assertEqual(self.sante(m, vus={"I1"}), [])

    def test_stop(self):
        for m in ({"sujet": "STOP"}, {"sujet": "Fwd: STOP"}, {"sujet": "Re: RE: stop"}, {"sujet": "Bonjour", "texte": "Bonjour,\nSTOP, merci"}, {"sujet": "x", "texte": "Merci de me retirer de votre liste"},
                  {"sujet": "Désinscription"}, {"sujet": "x", "texte": "Je ne souhaite plus être démarché, veuillez ne plus me contacter"}):
            m = {"de": "Qui <qui@z.fr>", **m}
            self.assertIn("STOP reçu", self.sante(m)[0], m)
            self.assertIn("STOP reçu", self.sante(m, vus={"I1"})[0], "marqué vu mais jamais inscrit")
            self.assertEqual(self.sante(m, vus={"I1"}, stop="30/12 STOP qui@z.fr"), [])
        cite = {"sujet": "Re: votre nom de domaine", "de": "qui@z.fr", "texte": "Oui, montrez-moi.\n\nLe mar. 5 janv. 2027 à 09:12, X a écrit :\n> répondez STOP"}
        self.assertNotIn("STOP reçu", self.sante(cite)[0])

    def test_expediteurs_automatiques(self):
        m = {"sujet": "Publié", "de": "npm <support@npmjs.com>", "texte": "unsubscribe"}
        self.assertEqual(self.sante(m, connus=["npmjs.com"]), [])
        self.assertTrue(self.sante({**m, "de": "x@faux-npmjs.com"}, connus=["npmjs.com"]))

    def test_boite_trop_pleine(self):
        page = {"ok": True, "messages": [{"uid": i} for i in range(10)]}
        with mock.patch.object(moteur, "relais", return_value=page):
            self.assertIsNone(moteur.courrier_recu(dt.date(2027, 1, 5)))
        with mock.patch.object(moteur, "relais", return_value={"ok": False}):
            self.assertIsNone(moteur.courrier_recu(dt.date(2027, 1, 5)))


class Report(unittest.TestCase):
    def test_premier_jour_libre(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(moteur, "PRIVE", d), mock.patch.object(moteur, "print"), \
                mock.patch.object(moteur.dt, "datetime", wraps=dt.datetime) as h:
            h.now.return_value = dt.datetime(2027, 1, 8, 9, 12, tzinfo=moteur.PARIS)      # vendredi
            moteur.ranger("calendrier.json", {"2027-01-05": 21, "2027-01-08": 22, "2027-01-12": 23})
            moteur.ranger("file.json", {"21-A": {**FICHE, "lot": 21}})
            moteur.main(["reporter", "--lot", "21"])
            self.assertEqual(moteur.charger("calendrier.json", {}), {"2027-01-08": 22, "2027-01-12": 23, "2027-01-13": 21})
            with self.assertRaises(SystemExit):
                moteur.main(["reporter", "--lot", "99"])
            h.now.return_value = dt.datetime(2027, 1, 14, 19, 0, tzinfo=moteur.PARIS)      # jeudi soir : pas le jour même
            moteur.main(["reporter", "--lot", "21"])
            self.assertEqual(moteur.charger("calendrier.json", {})["2027-01-15"], 21)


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

    def lancer(self, reponses, *options, heure=9, calendrier=21, jour=(2027, 1, 5), avant=None, pendant=None, recu=(), commandes=None):
        """Joue un envoi complet dans un dossier temporaire, deux entreprises différentes ; rend (envois, état, liste des contactés, textes)."""
        appels, dits = [], []

        def relais(methode, route, corps=None):
            if route == "/envoyer":
                with open(corps, encoding="utf-8") as f:
                    appels.append(json.load(f)["a"][0])
                if pendant:
                    pendant(d)
                return reponses.pop(0)
            return {"ok": True, "messages": [m for m in recu if "INBOX.INBOX" not in route], "journal": self.journal}
        with tempfile.TemporaryDirectory() as d, mock.patch.object(moteur, "PRIVE", d), mock.patch.object(moteur.time, "sleep"), \
                mock.patch.object(moteur, "relais", side_effect=relais), mock.patch.object(moteur.dt, "datetime", wraps=dt.datetime) as h, \
                mock.patch.object(moteur, "print", side_effect=lambda *x: dits.append(" ".join(map(str, x)))):
            h.now.return_value = dt.datetime(*jour, heure, 12, tzinfo=moteur.PARIS)
            os.makedirs(os.path.join(d, "prive", "mails"))
            for nom, texte in (("DEJA-CONTACTES.txt", AUTRE.strip()), ("NE-PLUS-CONTACTER.txt", "Témoin " + moteur.TEMOIN_OPPOSE)):      # sans saut de ligne final, exprès
                with open(os.path.join(d, "prive", "mails", nom), "w", encoding="utf-8") as f:
                    f.write(texte)
            file = {}
            for l, s in (("A", "111222333"), ("B", "444555666")):
                a = f"contact@toit-{l.lower()}.fr"
                file[f"21-{l}"] = {**FICHE, "siren": s, "nom": "Toit " + l * 6, "mail": a, "lot": 21, "ville": "Brive (19)", "json": f"{l}.json"}
                with open(os.path.join(d, f"{l}.json"), "w", encoding="utf-8") as f:
                    json.dump(mail(a=[a], sujet="objet " + l), f)
            moteur.ranger("file.json", file)
            e = self.etat()["21-A"]
            moteur.ranger("etat.json", {k: {**json.loads(json.dumps(e)), "auto": {**e["auto"], "cachet": moteur.cachet(x)}} for k, x in file.items()})
            moteur.ranger("calendrier.json", {"2027-01-05": calendrier})
            if avant:
                avant(d)
            for c in commandes or [["envoyer", "--lot", "21", *options]]:
                try:
                    moteur.main(c)
                except SystemExit as x:
                    dits.append(str(x))
            with open(os.path.join(d, "prive", "mails", "DEJA-CONTACTES.txt"), encoding="utf-8") as f:
                return appels, moteur.charger("etat.json", {}), f.read().splitlines(), "\n".join(dits)

    journal = []
    VRAI = "--pour-de-vrai"

    def bloque(self, attendu=(), **k):
        """Avec ce changement, seuls les mails attendus partent."""
        r = self.lancer([{"ok": True}] * 2, self.VRAI, **k)
        self.assertEqual(r[0], list(attendu), r[3])
        return r

    @staticmethod
    def changer(nom, f):
        def g(_):
            x = moteur.charger(nom, None)
            f(x)
            moteur.ranger(nom, x)
        return g

    @staticmethod
    def ajouter(nom, texte):
        def g(d):
            with open(os.path.join(d, "prive", "mails", nom), "a", encoding="utf-8") as f:
                f.write("\n" + texte)
        return g

    def test_essai_a_blanc(self):
        appels, etat, deja, dits = self.lancer([])
        self.assertEqual((appels, len(deja), dits.count("PARTIRAIT")), ([], 1, 2))
        self.assertFalse(any(e.get("statut") for e in etat.values()))

    def test_envoi_reel(self):
        appels, etat, deja, dits = self.lancer([{"ok": True}, {"ok": True}], self.VRAI)
        self.assertEqual((appels, len(deja)), (["contact@toit-a.fr", "contact@toit-b.fr"], 3))
        self.assertEqual({e["statut"] for e in etat.values()}, {"envoyé"})
        self.assertIn("nouvelle archive", dits)

    def test_relancer_ne_renvoie_rien(self):
        c = ["envoyer", "--lot", "21", self.VRAI]
        self.assertEqual(len(self.lancer([{"ok": True}] * 4, commandes=[c, c])[0]), 2)

    def test_en_cours_ecrit_avant(self):
        vus = []
        self.lancer([{"ok": True}] * 2, self.VRAI, pendant=lambda d: vus.append([e.get("statut") for e in moteur.charger("etat.json", {}).values()]))
        self.assertEqual(vus, [["en cours", None], ["envoyé", "en cours"]])

    def test_panne_arrete_tout(self):
        for rep in ({"ok": False, "erreur": "502"}, {"ok": False, "erreur": "réponse illisible du relais"}):
            appels, etat, deja, _ = self.lancer([rep], self.VRAI)
            self.assertEqual((len(appels), len(deja), etat["21-A"]["statut"], etat["21-B"].get("statut")), (1, 1, "en cours", None))

    def test_regler_en_cours(self):
        c, panne = ["envoyer", "--lot", "21", self.VRAI], [{"ok": False, "erreur": "502"}, {"ok": True}, {"ok": True}]
        a, etat, deja, dits = self.lancer(list(panne), commandes=[c, ["jour"], ["attester", "--lot", "21", "--lettres", "A", "--retirer", "x"], ["attester", "--lot", "21", "--lettres", "A", "--parti"], c])
        self.assertEqual((a, etat["21-A"]["statut"], len(deja)), (["contact@toit-a.fr", "contact@toit-b.fr"], "envoyé", 3))
        self.assertIn("À RÉGLER : 21-A", dits)
        a, etat, deja, _ = self.lancer(list(panne), commandes=[c, ["attester", "--lot", "21", "--lettres", "A", "--pas-parti"], c])
        self.assertEqual((a, len(deja)), (["contact@toit-a.fr", "contact@toit-a.fr", "contact@toit-b.fr"], 3))

    def test_refus_certain_du_relais(self):
        appels, etat, _, dits = self.lancer([{"ok": False, "erreur": "plafond quotidien atteint"}], self.VRAI)
        self.assertEqual((len(appels), etat["21-A"].get("statut")), (1, None))
        self.assertIn("pas parti", dits)

    def test_mauvais_moment(self):
        for k in (dict(heure=21), dict(heure=7), dict(calendrier=22), dict(jour=(2027, 1, 9)), dict(avant=lambda d: moteur.main(["arreter", "demande"]))):
            self.bloque(**k)
        ferie = lambda d: (moteur.ranger("calendrier.json", {"2027-05-06": 21}), self.changer("etat.json", lambda e: [x[c].update(jour="2027-05-06") for x in e.values() for c in ("auto", "main")])(d))
        self.bloque(jour=(2027, 5, 6), avant=ferie)

    def test_arret_en_route(self):
        self.bloque(["contact@toit-a.fr"], pendant=lambda d: moteur.main(["arreter", "demande"]))

    def test_dix_par_jour(self):
        plein = lambda s: self.changer("etat.json", lambda e: e.update({f"20-{i}": s for i in range(9)}))
        self.bloque(["contact@toit-a.fr"], avant=plein({"statut": "envoyé", "envoye_le": "2027-01-05"}))
        self.bloque(["contact@toit-a.fr"], avant=plein({"statut": "en cours", "tente_le": "2027-01-05"}))

    def test_attestations_du_jour(self):
        for c, v in (("page", False), ("gmail", False), ("jour", "2027-01-04")):
            self.bloque(["contact@toit-b.fr"], avant=self.changer("etat.json", lambda e, c=c, v=v: e["21-A"]["main"].update({c: v})))
        self.bloque(["contact@toit-b.fr"], avant=self.changer("etat.json", lambda e: e["21-A"]["auto"].update(jour="2027-01-04")))
        for v in ("BLOQUE", "NON LU"):
            f = lambda e, v=v: (e["21-A"]["auto"].update(resultats=[["opposition", v, ""]]), e["21-A"]["main"].update(revus=["opposition"]))
            self.bloque(["contact@toit-b.fr"], avant=self.changer("etat.json", f))

    def test_change_apres_le_controle(self):
        def autre_mail(d):
            with open(os.path.join(d, "A.json"), "w", encoding="utf-8") as f:
                json.dump(mail(a=["autre@entreprise.fr"], sujet="objet A"), f)
        self.bloque(["contact@toit-b.fr"], avant=autre_mail)
        self.bloque(["contact@toit-b.fr"], avant=self.changer("file.json", lambda f: f["21-A"].update(siren="777888999")))
        self.bloque(["contact@toit-b.fr"], avant=self.ajouter("NE-PLUS-CONTACTER.txt", "30/12 STOP contact@toit-a.fr"))
        self.bloque(["contact@toit-b.fr"], avant=self.ajouter("DEJA-CONTACTES.txt", "x@y.fr | Campagne partenaires (111 222 333) | p | 04/01/2027"))
        self.bloque(["contact@toit-a.fr"], pendant=self.ajouter("NE-PLUS-CONTACTER.txt", "STOP 444555666"))

    def test_deja_au_journal(self):
        with mock.patch.object(self, "journal", [{"type": "envoi", "detail": "1 destinataire(s), objet « objet A »"}]):
            self.bloque(["contact@toit-b.fr"])

    def test_doublon_dans_la_file(self):
        self.bloque(avant=self.changer("file.json", lambda f: f["21-B"].update(siren="111222333")))
        f = {"21-A": FICHE, "22-A": {**FICHE, "siren": "444555666", "mail": "compta@exemple-toit.fr"}, "22-B": {**FICHE, "siren": "777888999", "mail": "x@orange.fr"}, "22-C": {**FICHE, "siren": "222333444", "mail": "y@orange.fr"}}
        self.assertEqual((moteur.doublons("21-A", f, {}), moteur.doublons("22-B", f, {})), (["22-A"], []))
        self.assertEqual(moteur.doublons("21-A", f, {"22-A": {"statut": "retiré"}}), [])

    def test_courrier(self):
        self.bloque(recu=[{"uid": 5, "sujet": "STOP", "de": "x@y.fr", "texte": ""}])
        self.bloque(recu=[{"uid": 5, "trop_gros": True}])
        self.assertEqual(len(self.lancer([{"ok": True}] * 2, self.VRAI, "--vu", "I5", recu=[{"uid": 5, "sujet": "Pub", "de": "x@y.fr", "texte": "a"}])[0]), 2)

    def test_mauvaise_archive(self):
        self.bloque(avant=self.changer("etat.json", lambda e: e["21-A"].update(statut="envoyé", envoye_le="2027-01-04")))
        for nom in ("prospection/file.json", "prospection/etat.json", "prospection/calendrier.json", "prive/mails/DEJA-CONTACTES.txt", "prive/mails/NE-PLUS-CONTACTER.txt"):
            if "DEJA" in nom:
                with self.assertRaises(FileNotFoundError):      # la liste a bien disparu : le test ne peut plus la relire
                    self.lancer([], self.VRAI, avant=lambda d, n=nom: os.remove(os.path.join(d, n)))
                continue
            self.assertIn("restaurer", self.bloque(avant=lambda d, n=nom: os.remove(os.path.join(d, n)))[3])

    def test_une_commande_a_la_fois(self):
        for c in (["envoyer", "--lot", "21", self.VRAI], ["controler", "--lot", "21"], ["importer"], ["reporter", "--lot", "21"], ["attester", "--lot", "21", "--lettres", "A"]):
            def prendre(d):
                self.f = open(os.path.join(d, "prospection", ".verrou"), "w")
                fcntl.flock(self.f, fcntl.LOCK_SH)
            appels, _, _, dits = self.lancer([{"ok": True}] * 2, avant=prendre, commandes=[c])
            self.f.close()
            self.assertEqual(appels, [])
            self.assertIn("Une autre commande", dits)

    def test_mail_mention(self):
        """Il ne part qu'après « mention » le matin même ; un mail dont la page a changé reste là, l'autre part."""
        def texte_mention(d):
            for l in "AB":
                with open(os.path.join(d, f"{l}.json"), "w", encoding="utf-8") as f:
                    json.dump(mail(a=[f"contact@toit-{l.lower()}.fr"], sujet="objet " + l, texte=MENTION), f)
            file = moteur.charger("file.json", {})
            for l, x in zip("AB", file.values()):
                x.update(texte="mention", lettre=l)
            moteur.ranger("file.json", file)
            e = moteur.charger("etat.json", {})
            for k, x in file.items():
                e[k]["auto"]["cachet"] = moteur.cachet(x)
            moteur.ranger("etat.json", e)
        envoi = ["envoyer", "--lot", "21", self.VRAI]
        appels, _, _, dits = self.lancer([], avant=texte_mention, commandes=[envoi])
        self.assertEqual((appels, dits.count("pas rouverte aujourd'hui")), ([], 2), dits)
        pages = {"A": {"verdict": "absente", "travaux": ["isolation"], "courriels": ["contact@toit-a.fr"]}, "B": {"verdict": "presente"}}
        with mock.patch.object(moteur, "lire_pages", return_value=pages) as lire:
            appels, etat, deja, dits = self.lancer([{"ok": True}], avant=texte_mention, commandes=[["mention", "--lot", "21"], envoi])
        self.assertEqual(lire.call_args[0][0], {"A": PAGE, "B": PAGE})
        self.assertEqual((appels, "statut" in etat["21-B"]), (["contact@toit-a.fr"], False), dits)
        self.assertIn("texte mention |", deja[-1])
        self.assertIn("a changé", dits)
        self.assertIn("aucun mail « mention »", self.lancer([], commandes=[["mention", "--lot", "21"]])[3])

    def test_deux_lots_le_meme_jour(self):
        appels, _, _, dits = self.lancer([{"ok": True}] * 2, self.VRAI, calendrier=[24, 21])
        self.assertEqual(len(appels), 2, dits)
        self.assertEqual(self.lancer([], self.VRAI, calendrier=[24, 37])[0], [])
        self.assertEqual((moteur.lots_du({"j": 3}, "j"), moteur.lots_du({"j": [3, 4]}, "j"), moteur.lots_du({}, "j")), ([3], [3, 4], []))
        self.assertEqual(moteur.departs({"2027-01-13": 25, "2027-01-12": [24, 37]}), [("2027-01-12", 24), ("2027-01-12", 37), ("2027-01-13", 25)])
        _, _, _, dits = self.lancer([], calendrier=[21, 37], commandes=[["jour"], ["reporter", "--lot", "21"], ["jour"]])
        self.assertIn("LOT 21", dits)
        self.assertIn("LOT 37", dits)

    def test_controler_puis_envoyer(self):
        """La vraie chaîne : contrôle (réseau simulé), attestation, envoi ; et un contrôle ne touche jamais un mail parti."""
        lire = lambda url: ({"results": []} if "bodacc" in url else {"results": [{"siren": url[-9:], "etat_administratif": "A", "opposition_diffusion_commerciale": False, "activite_principale": "43.91B"}]})
        vrai = moteur.controler

        def controle(f, m, deja, stop):
            return vrai(f, m, deja, stop, lire, dns, adresse=lambda a: ("OK", ""), signature=SIGNATURE)
        suite = [["controler", "--lot", "21"], ["attester", "--lot", "21", "--lettres", "AB", "--page", "--gmail"], ["envoyer", "--lot", "21", self.VRAI], ["controler", "--lot", "21"]]
        with mock.patch.object(moteur, "temoins", return_value=True), mock.patch.object(moteur, "controler", side_effect=controle):
            appels, etat, _, dits = self.lancer([{"ok": True}] * 2, avant=self.changer("etat.json", lambda e: e.clear()), commandes=suite)
        self.assertEqual((len(appels), {e["statut"] for e in etat.values()}), (2, {"envoyé"}), dits)
        self.assertIn("Rien à contrôler", dits)
        with mock.patch.object(moteur, "temoins", return_value=False):
            self.assertIn("témoin", self.lancer([], commandes=[["controler", "--lot", "21"]])[3])

    def test_importer(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(moteur, "PRIVE", d), mock.patch.object(moteur, "empreinte", return_value=None), mock.patch.object(moteur, "print") as dit:
            os.makedirs(os.path.join(d, "mails")); os.makedirs(os.path.join(d, "envoi21"))
            with open(os.path.join(d, "mails", "lot21-prepare-x.md"), "w", encoding="utf-8") as f:
                f.write("- A | 111222333 | Un | Brive (19) | contact@exemple-toit.fr | un.fr\n- B | 444555666 | Deux | Brive (19) | b@deux.fr | deux.fr\n")
            with open(os.path.join(d, "envoi21", "A.json"), "w", encoding="utf-8") as f:
                json.dump(mail(), f)
            moteur.ranger("file.json", {"21-C": {**FICHE, "lot": 21}, "21-D": {**FICHE, "lot": 21}})
            moteur.ranger("etat.json", {"21-D": {"statut": "envoyé"}})
            moteur.main(["importer"])
            file, dits = moteur.charger("file.json", {}), " ".join(str(x) for c in dit.call_args_list for x in c[0])
        self.assertEqual(sorted(file), ["21-A", "21-D"])
        self.assertEqual(file["21-A"]["dns"], {"exemple-toit.fr": None})
        for m in ("21-B : fiche sans fichier", "21-C : fiche ou fichier disparu", "illisible"):
            self.assertIn(m, dits)

    def test_palier_de_reflexion(self):
        file = {f"21-{i}": {"lot": 21} for i in range(45)} | {f"20-{i}": {"lot": 20} for i in range(60)}
        partis = lambda n: {f"21-{i}": {"statut": "envoyé"} for i in range(n)} | {f"20-{i}": {"statut": "envoyé"} for i in range(60)}  # noqa: E731
        self.assertEqual(moteur.palier(file, partis(39), []), "")                       # les anciens lots ne comptent pas
        self.assertIn("40 mails", moteur.palier(file, partis(40), []))
        self.assertIn("PALIER", moteur.palier(file, partis(45), [14]))                  # une réponse à l'ancien texte ne valide pas le nouveau
        self.assertEqual(moteur.palier(file, partis(45), [23]), "")
        self.assertEqual(moteur.palier({}, {}, []), "")
        autre = {k: x | ({"lot": 37, "texte": "mention"} if k in ("21-0", "21-1", "21-2") else {}) for k, x in file.items()}      # texte « mention » : compté à part
        self.assertEqual(moteur.palier(autre, partis(41), []), "")
        self.assertIn("40 mails", moteur.palier(autre, partis(43), [37]))


if __name__ == "__main__":
    unittest.main()
