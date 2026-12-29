#!/usr/bin/env python3
"""Prépare l'envoi d'un document à signer (29/12/2026) : lit le dossier du client et écrit les valeurs exactes à donner
au connecteur DocuSeal (send_documents). Rien n'est envoyé ici : l'envoi attend toujours le « oui » de l'utilisateur
pour ce client précis.

Pourquoi : les anciens modèles en ligne (27/10) contenaient des conditions générales périmées. Cet outil refuse de
préparer un envoi si le modèle en ligne n'a pas la même version des CGV que supports/cgv-dig.html, ou s'il manque un champ.

Usage : python3 outils/docuseal_envoi.py --document devis|reception|remise|accord --prestataire <prive/dig16.json>
        --client <prive/client.json> --email <adresse du client> --sortie <fichier privé.json>
        python3 outils/docuseal_envoi.py --verifier     (contrôle des modèles, sans donnée privée)
"""
import argparse
import hashlib
import html
import inspect
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import documents_client as dc
import kit_client as kc

DOSSIER = os.path.join(dc.SUPPORTS, "docuseal")
FICHIERS = {"devis": "devis-et-cgv", "reception": "pv-de-reception", "remise": "remise-des-fichiers", "accord": "accord-site-offert"}


def version_cgv():
    return re.search(r"Version \d+ du [^<.]+", dc.lire(os.path.join(dc.SUPPORTS, "cgv-dig.html"))).group(0)


def empreinte(nom):
    """Résumé du texte lisible des sources d'un document : change dès qu'une phrase change, pas quand le style change."""
    if nom == "accord-site-offert":
        brut = inspect.getsource(dc.accord)
    else:
        sources = {"devis-et-cgv": ["modele-devis.html", "cgv-dig.html"], "pv-de-reception": ["kit-client/pv-reception.html"],
                   "remise-des-fichiers": ["kit-client/remise-fichiers.html"]}[nom]
        brut = " ".join(dc.lire(os.path.join(dc.SUPPORTS, x)) for x in sources)
        brut = re.sub(r"<(style|script|!--).*?(</\1>|-->)", " ", brut, flags=re.DOTALL)
        brut = html.unescape(re.sub(r"<[^>]+>", " ", brut))
    return hashlib.sha256(" ".join(brut.split()).encode()).hexdigest()[:12]


def verifier():
    """Le modèle en ligne, le PDF chargé et les CGV du dépôt doivent être la même version."""
    alertes = []
    champs = json.loads(dc.lire(os.path.join(DOSSIER, "champs.json")))
    modeles = json.loads(dc.lire(os.path.join(DOSSIER, "modeles.json")))
    v = version_cgv()
    if champs["devis-et-cgv"].get("cgv") != v:
        alertes.append(f"PDF à signer : {champs['devis-et-cgv'].get('cgv')} au lieu de {v} ; relancer modeles_docuseal.py --public")
    if modeles["devis-et-cgv"].get("cgv") != v:
        alertes.append(f"modèle DocuSeal en ligne : {modeles['devis-et-cgv'].get('cgv')} au lieu de {v} ; en créer un nouveau (72 § 6)")
    for nom in FICHIERS.values():
        if not modeles.get(nom, {}).get("id"):
            alertes.append(f"{nom} : numéro du modèle en ligne absent de modeles.json")
        elif modeles[nom].get("empreinte") != empreinte(nom):
            alertes.append(f"{nom} : le texte a changé depuis la création du modèle en ligne ; refaire le PDF et le modèle (72 § 6)")
    return alertes


def valeurs(document, P, C, D):
    qui = f"{P['nom']} EI — « DIG16 »"
    siren = f"SIREN {P['siren']} — RCS Angoulême"
    client = [C["denomination"], C["adresse"], "SIREN " + C["siren"]]
    if C.get("dirigeant") and "individuel" not in C.get("forme", ""):
        client.insert(1, "Représentée par " + C["dirigeant"])
    bloc_client = "\n".join(client)
    commun = {"Nom et date DIG16": f"{P['nom']}\nle {D['date']}"}
    if document == "accord":
        return {**commun, "Prestataire": f"{P['nom']}, entrepreneur individuel, nom commercial DIG16\n{siren}\n{P['adresse']}",
                "Date de version": D["date"],
                "Bénéficiaire": f"{C['dirigeant']}, {C.get('forme', '')}, nom commercial {C['nom_commercial']}\nSIREN {C['siren']}\n{C['adresse']}",
                "Pages du site": D.get("pages_site", ""), "Adresse provisoire": D.get("adresse_provisoire", ""),
                "Origine du logo": D.get("logo_origine", "")}
    v = {**commun, "Prestataire": f"{qui}\n{P['adresse']}\n{siren}", "Client": bloc_client}
    if document == "devis":
        prix = dc.euros(D["prix"]) + (" par mois" if D["prix"] in (49, 79, 199) else " en une fois")
        particulier = D.get("conditions_particulieres") or "Aucune."
        if D.get("offert"):
            particulier = (f"Site offert : remise de 100 % sur la formule {D['formule']}. Aucun paiement, aucun abonnement, aucun engagement de "
                           "durée. L’accord de réalisation gracieuse prévaut sur ce devis et sur les conditions générales de vente.")
        coord = f"{qui}, {P['adresse']}"
        return {**v, "Numéro du devis": D["numero_devis"], "Date du devis": D["date"],
                "Formule retenue": f"{D['formule']}, {prix}" + (", option hébergement et suivi à 15 € par mois" if D.get("option_suivi") else ""),
                "Mise en ligne prévue": D["mise_en_ligne"], "Prix total engagement": dc.total_engagement(D).split(" (")[0],
                "Conditions particulières": particulier,
                "Prestataire pour la rétractation": f"{coord}, {P['telephone']}, contact@dig16.fr",
                "Destinataire du formulaire": f"{coord}, contact@dig16.fr :",
                "Prestataire des CGV": f"{coord}, {siren}, {P['telephone']} · contact@dig16.fr."}
    v["Référence"] = f"{C['nom_commercial']}, devis n° {D['numero_devis']}"
    v["Adresse du site"] = D.get("adresse_site", "")
    if document == "reception":
        pages = D.get("pages") or [{"page": "Ensemble du site", "contenu": D.get("pages_site", "")}]
        return {**v, "Pages livrées": " · ".join(f"{p['page']} : {p['contenu']}".rstrip(" :") for p in pages), "Paiement": kc.paiement_reception(D)}
    return {**v, "Date de remise": D.get("date_remise", ""), "Droits": kc.droits_remis(D)}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--verifier", action="store_true")
    a.add_argument("--document", choices=list(FICHIERS))
    for nom in ("prestataire", "client", "email", "sortie"):
        a.add_argument("--" + nom)
    o = a.parse_args()
    alertes = verifier()
    if alertes:
        sys.exit("ALERTE signature : " + " | ".join(alertes))
    if o.verifier:
        print("Modèles de signature : à jour,", version_cgv())
        return
    if not all((o.document, o.prestataire, o.client, o.email, o.sortie)):
        sys.exit("--document, --prestataire, --client, --email et --sortie sont obligatoires")
    sortie = os.path.abspath(o.sortie)
    if sortie.startswith(dc.DEPOT):
        sys.exit("Refusé : le fichier de sortie doit être hors du dépôt public (données privées).")
    if not re.fullmatch(r"[^\s<>@,;]+@[^\s<>@,;]+\.[a-z]{2,}", o.email, re.I):
        sys.exit("adresse email invalide")
    dossier = json.loads(dc.lire(o.client))
    nom_fichier = FICHIERS[o.document]
    v = valeurs(o.document, json.loads(dc.lire(o.prestataire)), dossier["client"], dossier["dossier"])
    attendus = json.loads(dc.lire(os.path.join(DOSSIER, "champs.json")))[nom_fichier]["a_pre_remplir"]
    vides = [n for n in attendus if not str(v.get(n, "")).strip()]
    inconnus = [n for n in v if n not in attendus]
    if vides or inconnus:
        sys.exit(f"ALERTE signature : champs vides {vides}, champs inconnus {inconnus}")
    modele = json.loads(dc.lire(os.path.join(DOSSIER, "modeles.json")))[nom_fichier]["id"]
    envoi = {"template_id": modele, "submitters": [{"email": o.email, "name": dossier["client"].get("dirigeant") or dossier["client"]["denomination"],
                                                    "fields": [{"name": n, "value": v[n]} for n in attendus]}]}
    with open(sortie, "w", encoding="utf-8") as f:
        json.dump(envoi, f, ensure_ascii=False, indent=1)
    print(f"prêt : {len(attendus)} champs remplis, modèle {modele}. À montrer à l’utilisateur ; envoyer seulement après son accord.")


if __name__ == "__main__":
    main()
