#!/usr/bin/env python3
"""Prouve que les tests du moteur servent : chaque protection est retirée une par une, et les tests doivent alors échouer.

  python3 outils/prospects/mutations_moteur.py      (environ 30 secondes, dans un dossier temporaire ; ne modifie rien ici)"""
import concurrent.futures as cf
import os
import shutil
import subprocess
import sys
import tempfile

ICI = os.path.dirname(os.path.abspath(__file__))
M = [  # (protection, texte à remplacer, remplacement)
    ("verrou", "fcntl.LOCK_EX | fcntl.LOCK_NB", "fcntl.LOCK_SH | fcntl.LOCK_NB"),
    ("dossier privé complet", "    if manque:\n        sys.exit(\"ALERTE : \" + ", "    if False:\n        sys.exit(\"ALERTE : \" + "),
    ("saut de ligne de la liste", '"" if fin in (b"", b"\\n") else "\\n"', '""'),
    ("cachet du contrôle", '.get("cachet") != cachet(x)', '.get("cachet") == 0'),
    ("listes relues avant l'envoi", 'if v != "OK" and not (v == "A REVOIR" and nom in acceptes)', "if False"),
    ("journal du relais", "if au_journal is not False", "if False"),
    ("doublon avant l'envoi", "    d = doublons(cle, file, etat)\n    if d:", "    d = doublons(cle, file, etat)\n    if False:"),
    ("arrêt en route", 'return ["arrêt demandé (« reprendre » pour le lever)"]', "return []"),
    ("en cours écrit avant l'envoi", '.update(statut="en cours", tente_le=jour.isoformat())\n        ranger("etat.json", etat)', '.update(statut="en cours", tente_le=jour.isoformat())'),
    ("10 par jour", "if partis >= PAR_JOUR", "if False"),
    ("en cours compté dans la limite", 'e.get("statut") == "en cours" and e.get("tente_le"', 'False and e.get("tente_le"'),
    ("page relue", 'or not main_.get("page")', ""), ("Gmail vérifié", 'or not main_.get("gmail")', ""),
    ("attestation du jour", 'main_.get("jour") != jour.isoformat() or ', ""),
    ("contrôle du jour", 'if auto.get("jour") != jour.isoformat()', "if False"),
    ("seul « A REVOIR » s'accepte", 'not (v == "A REVOIR" and n in acceptes)', "not (n in acceptes)"),
    ("jour ouvré", 'arret = [] if ouvre(jour) else ["jour non ouvré"]', "arret = []"),
    ("calendrier", "if a.lot not in prevu:", "if False:"),
    ("courrier reçu", "sante(deja, recu, stop, expediteurs_connus(), vus)", "[]"),
    ("arrêt respecté", "        if a.pour_de_vrai:\n            sys.exit(1)", "        pass"),
    ("partis inscrits", "    if oublies:", "    if False:"),
    ("STOP reconnu", "if arret and not retour and", "if False and"), ("STOP inscrit", "(not a or a not in stop.lower())", "cle not in vus"),
    ("expéditeur inconnu", '            raisons.append(f"message à lire', '            0 and raisons.append(f"message à lire'),
    ("boîte trop pleine", "            return None                          # plus", "            pass                                 # plus"),
    ("réponse illisible", 'if not rep.get("ok"):', 'if rep.get("ok") is None:'),
    ("un mail parti ne se retire pas", 'if e.get("statut") in ("envoyé", "en cours"):\n                sys.exit', "if False:\n                sys.exit"),
    ("secteur exclu", "briques.secteur_exclu(o)", "None"), ("nouveaux codes 2027", "briques.secteur_exclu(o)", 'briques.secteur_exclu({"activite_principale": o.get("activite_principale")})'),
    ("témoins", "    if not temoins():", "    if False:"),
    ("mail parti jamais recontrôlé", 'lot = {k: x for k, x in lot.items() if etat.get(k, {}).get("statut") not in ("envoyé", "en cours", "retiré")}', "pass"),
    ("opposition", "True: \"BLOQUE\"}.get(opp", "True: \"OK\"}.get(opp"), ("adresse générale", "in GENERALES and", "and"),
    ("origine claire", '"OK" if lue or page == "annuaire rge seul" else "BLOQUE", ""', '"OK", ""'),
    ("signature actuelle", 'contenu["Signature-DIG16.png"] != signature', "False"),
    ("champs non remplis", r"[{}]|\bXXX", r"\bXXX"), ("DNS jamais lu", "empreinte(d, dns) if avant else None", 'empreinte(d, dns) if avant else avant if avant == {} else {}'),
    ("mention relue le matin", 'if genre(m["texte"]) == "mention" and (raison', 'if False and (raison'),
    ("mention du jour", 'if lu.get("jour") != jour or ', "if "), ("bonne page relue", ' or lu.get("page") != page:', ":"), ("« ce matin » vrai", 'if lu.get("heure", 24) >= 12:', "if False:"),
    ("mention apparue", 'return "" if lu.get("verdict") == "absente" else', 'return "" if True else'), ("aucune menace", 'trop, sans = MENACE.search(mail["texte"])', 'trop, sans = None'),
    ("page citée", "if trop or sans", "if trop"), ("palier par texte", 'and file[k]["lot"] not in mention', ""), ("réponse à l'autre texte", "x >= NOUVEAU_TEXTE and x not in mention", "x >= NOUVEAU_TEXTE"),
    ("fiche disparue", "        del file[cle]", "        pass"), ("refus certain", "if REFUS_CERTAIN.search(rep.get(\"erreur\") or \"\")", "if False"),
]


def essai(m):
    nom, a, b = m
    with tempfile.TemporaryDirectory() as racine:
        d = os.path.join(racine, "depot", "a", "b", "outils", "prospects")      # même profondeur que le vrai dépôt
        os.makedirs(d)
        for f in ("moteur.py", "test_moteur.py", "briques.py", "domaines_sans_site.py"):
            shutil.copy(os.path.join(ICI, f), d)
        with open(os.path.join(d, "moteur.py"), encoding="utf-8") as f:
            t = f.read()
        if a not in t:
            return nom, "TEXTE INTROUVABLE (moteur modifié : mettre à jour cette liste)"
        with open(os.path.join(d, "moteur.py"), "w", encoding="utf-8") as f:
            f.write(t.replace(a, b))
        r = subprocess.run([sys.executable, "-m", "unittest", "test_moteur"], cwd=d, capture_output=True, text=True, timeout=120)
        return nom, None if r.returncode else "AUCUN TEST NE LE VOIT"


if __name__ == "__main__":
    temoin = essai(("témoin", "import json", "import json"))[1]
    if not temoin:
        sys.exit("Le moteur intact échoue aussi dans la copie : les résultats ne prouveraient rien.")
    with cf.ThreadPoolExecutor(os.cpu_count() or 2) as ex:
        rates = [(n, r) for n, r in ex.map(essai, M) if r]
    for n, r in rates:
        print("ALERTE", n, ":", r)
    print(f"{len(M) - len(rates)} protections sur {len(M)} prouvées par un test.")
    sys.exit(bool(rates))
