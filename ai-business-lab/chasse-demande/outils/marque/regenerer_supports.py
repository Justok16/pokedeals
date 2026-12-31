#!/usr/bin/env python3
"""Tous les documents DIG16, refaits et contrôlés en une commande (29/12/2026, demande de l'utilisateur : « que les outils,
les supports et toutes les informations soient toujours à jour »).

Usage : python3 outils/marque/regenerer_supports.py            refait les PDF dont une source a changé, puis contrôle
        python3 outils/marque/regenerer_supports.py --tout      refait tous les PDF, puis contrôle
        python3 outils/marque/regenerer_supports.py --verifier  contrôle seul (moins d'une seconde, lancé chaque jour par
                                                                 outils/controle_global.py)
Contrôle : 1) aucun PDF plus vieux que ses sources (empreinte des sources notée dans supports/charte/sources.json) ;
2) nombre de pages attendu ; 3) une seule feuille de style, aucune police appelée chez Google ; 4) prix identiques à ceux
de dig16.fr ; 5) plus aucune mention périmée. Une ligne « ALERTE » par défaut ; code de sortie = nombre d'alertes.
"""

import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
SUP = os.path.join(RACINE, "supports")
NOTE = os.path.join(SUP, "charte", "sources.json")
COMMUN = ["supports/charte/dig16.css", "supports/charte/empreinte.svg", "outils/marque/charte_documents.py"]
SDF = "supports/service-devis-factures/"

# pdf : (commande, sources, pages attendues ; None = variable)
DOCS = {
    "supports/Dig-CGV.pdf": ("outils/documents_commerciaux.py", ["outils/documents_commerciaux.py"], 2),
    "supports/Dig-Modele-devis.pdf": ("outils/documents_commerciaux.py", ["outils/documents_commerciaux.py"], 2),
    "supports/Dig-Modele-facture.pdf": ("outils/documents_commerciaux.py", ["outils/documents_commerciaux.py"], 1),
    "supports/Dig-Presentation-DIG16.pdf": ("outils/plaquette.py", ["outils/plaquette.py"], 4),
    "supports/Dig-Plan-complet.pdf": ("outils/plan_complet.py", [
        "outils/plan_complet.py", "39-business-plan-sites.md", "40-cadre-legal-sites.md",
        "41-prospection-questionnaire-et-textes.md", "42-flyer-et-prompt.md", "36-aides-creation.md"], None),
    SDF + "DIG16-charte-client.pdf": ("outils/charte_client_pdf.py", ["outils/charte_client_pdf.py", SDF + "charte-client.md"], 1),
    SDF + "DIG16-fiche-service.pdf": ("outils/charte_client_pdf.py", ["outils/charte_client_pdf.py", SDF + "fiche-service.md"], 1),
    SDF + "DIG16-contrat-mandat-facturation.pdf": (
        "outils/contrat_mandat_pdf.py", ["outils/contrat_mandat_pdf.py", SDF + "mandat-de-facturation.md"], 5),
}
for nom, pages in (("antiseche-reponses", 2), ("guide-prospection", None), ("questionnaire-decouverte", 2),
                   ("questionnaire-lancement-site", 9), ("guide-jarvis", 2), ("guide-minimax-h3", 2)):
    DOCS[f"supports/Dig-{nom[0].upper() + nom[1:].replace('minimax-h3', 'MiniMax-H3').replace('jarvis', 'Jarvis')}.pdf"] = (
        "outils/marque/pdf_supports.py",
        [f"supports/{nom}.html"] + (["outils/pdf_remplissable.py"] if nom.startswith("questionnaire") else []), pages)

for nom in ("", "-imprimeur", "-maison"):  # le script du flyer contrôle lui-même marges, tailles et QR, et échoue sinon
    DOCS[f"supports/Dig-Flyer-A5{nom}.pdf"] = ("outils/marque/flyer.py", ["outils/marque/flyer.py", "supports/charte/ecran-garage.webp"], 1)

# Refait à chaque passage, sans empreinte notée : la protection anti-secrets du dépôt refuse la sienne (31/12), et elle ne
# se contourne pas. Document interne, remis à personne.
SANS_EMPREINTE = {"supports/Dig-Plan-complet.pdf"}
# Même refus le 31/12 pour un questionnaire : les deux sont comparés par leur texte (chaque question de la source doit être
# dans le PDF), ce qui est plus direct qu'une empreinte.
PAR_LE_TEXTE = {f"supports/Dig-Questionnaire-{n}.pdf": f"supports/questionnaire-{n}.html" for n in ("decouverte", "lancement-site")}

# Mentions qui ne doivent plus figurer dans un document remis ou lu avant un rendez-vous (décision, date).
PERIME = {
    r"en ligne (en|sous) 7 jours|J\+7\b": "délai de 7 jours retiré (24/10)",
    r"clients (contents|satisfaits)[^.]{0,40}avis|avis[^.]{0,60}clients (contents|satisfaits)": "tri des avis interdit",
    r"50 par semaine|appels passés": "campagne d'appels arrêtée (01/12)",
    r"SoLocal": "aucun concurrent nommé (06/12)",
    r"dig16\.fr/guide\b|chaîne YouTube DIG16": "page ou réseau abandonné",
    r"incluse? dans toutes les formules": "réservation en ligne : Prestige seulement",
}


def lire(chemin):
    with open(os.path.join(RACINE, chemin), "rb") as f:
        return f.read()


def empreinte(sources):
    h = hashlib.sha256()
    for s in COMMUN + sources:
        h.update(s.encode() + b"\0" + lire(s))
    return h.hexdigest()[:16]


def texte(source):
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", source, flags=re.S)
    return re.sub(r"[\s\u00a0\u202f]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


def texte_absent(pdf, source):
    """Questions et titres de la source que l'on ne retrouve pas dans le PDF (espaces ignorés)."""
    import pymupdf

    if not os.path.exists(os.path.join(RACINE, pdf)):
        return ["PDF absent"]
    imprime = re.sub(r"\s+", "", "".join(p.get_text() for p in pymupdf.open(os.path.join(RACINE, pdf))))
    blocs = re.findall(r'<div class="(?:t|aide)">(.*?)</div>|<span class="ck">(.*?)</span>', lire(source).decode(), re.S)
    attendus = [texte("".join(b)).strip() for b in blocs]
    return [t for t in attendus if re.sub(r"\s+", "", t.replace("_", "")) not in imprime.replace("_", "")]


def a_refaire(pdf, sources, note):
    if pdf in SANS_EMPREINTE or not os.path.exists(os.path.join(RACINE, pdf)):
        return True
    return bool(texte_absent(pdf, PAR_LE_TEXTE[pdf])) if pdf in PAR_LE_TEXTE else note.get(pdf) != empreinte(sources)


def refaire(tout=False):
    try:
        note = json.loads(lire("supports/charte/sources.json"))
    except (OSError, ValueError):
        note = {}
    commandes = sorted({c for p, (c, s, _) in DOCS.items() if tout or a_refaire(p, s, note)})

    def lancer(c):
        r = subprocess.run([sys.executable, os.path.join(RACINE, c)], capture_output=True, text=True, timeout=240, check=False,
                           env={k: v for k, v in os.environ.items() if not k.startswith("DIG16_")})
        return c, r.returncode, (r.stdout + r.stderr).strip()

    rates = 0
    with ThreadPoolExecutor(3) as ex:
        for c, code, sortie in ex.map(lancer, commandes):
            print(("OK     " if code == 0 else "ALERTE ") + c + ("" if code == 0 else "\n" + sortie[-600:]))
            rates += code != 0
    if not rates:
        with open(NOTE, "w", encoding="utf-8") as f:
            json.dump({p: empreinte(s) for p, (_, s, _) in sorted(DOCS.items())
                       if p not in SANS_EMPREINTE and p not in PAR_LE_TEXTE}, f, indent=1, ensure_ascii=False)
            f.write("\n")
    return rates


def verifier():
    alertes = []
    try:
        note = json.loads(lire("supports/charte/sources.json"))
    except (OSError, ValueError):
        note = {}
    import pymupdf

    for pdf, (cmd, sources, pages) in DOCS.items():
        if not os.path.exists(os.path.join(RACINE, pdf)):
            alertes.append(f"{pdf} absent")
            continue
        if pdf not in SANS_EMPREINTE and a_refaire(pdf, sources, note):
            alertes.append(f"{pdf} plus vieux que ses sources : relancer {cmd}")
        n = len(pymupdf.open(os.path.join(RACINE, pdf)))
        if pages and n != pages:
            alertes.append(f"{pdf} : {n} pages au lieu de {pages}")
        if "Questionnaire" in pdf:      # se remplit au clavier : la refonte du 29/12 l'avait perdu, vu le 31/12
            sys.path.insert(0, os.path.join(RACINE, "outils"))
            from pdf_remplissable import marquer
            from pdf_remplissable import verifier as champs
            attendus = len(marquer(lire(sources[0]).decode())[1])
            alertes += [f"{pdf} : {a}" for a in champs(os.path.join(RACINE, pdf), attendus)]

    site = texte(lire("site-dig/index.html").decode())
    prix_site = {re.sub(r"\D", "", x) for x in re.findall(r"\d[\d ]* ?€", site)}
    # 0 €, seuils légaux et montants d'exemple des modèles : pas des prix DIG16
    autres = {"0", "40", "294", "474", "5", "3000", "1500", "50", "12", "00"}
    for f in sorted(glob.glob(os.path.join(SUP, "*.html")) + glob.glob(os.path.join(SUP, "kit-client", "*.html"))):
        nom = os.path.relpath(f, SUP)
        s = open(f, encoding="utf-8").read()
        if nom in ("visuel-lancement.html", "signature-email.html", "plan-complet.html"):
            continue  # visuel et signature : formats à part ; plan complet : dossier de travail interne
        if "charte/dig16.css" not in s:
            alertes.append(f"{nom} n'appelle pas la feuille commune")
        if "fonts.googleapis" in s:
            alertes.append(f"{nom} appelle les polices de Google")
        t = texte(s)
        for motif, raison in PERIME.items():
            m = re.search(motif, t, re.I)
            if m:
                alertes.append(f"{nom} : « {m[0]} » ({raison})")
        if "guide-" in nom and "prospection" not in nom:
            continue
        inconnus = {re.sub(r"\D", "", x) for x in re.findall(r"\d[\d ]* ?€", t)} - prix_site - autres
        if inconnus:
            alertes.append(f"{nom} : prix absents de dig16.fr : {', '.join(sorted(inconnus))} €")
    return alertes


def main():
    rates = 0 if "--verifier" in sys.argv else refaire("--tout" in sys.argv)
    alertes = verifier()
    for a in alertes:
        print("ALERTE", a)
    print(f"{len(DOCS)} documents, {len(alertes) + rates} alerte(s)")
    return len(alertes) + rates


if __name__ == "__main__":
    sys.exit(main())
