#!/usr/bin/env python3
"""Accord de partenariat « recevoir les demandes » : le document à signer par une entreprise partenaire (31/12/2026).

Remplace le texte brut de supports/conditions-partenaires-mise-en-relation.md (qui garde l'analyse juridique et les
points d'attention propres à DIG16). Un document par métier, à la charte DIG16, remplissable au clavier.

Usage : python3 outils/accord_partenaire.py            écrit supports/Dig-Accord-partenaire-<métier>.pdf (modèles vides)
        DIG16_IDENTITE=<json privé> DIG16_SORTIE=<dossier privé> python3 outils/accord_partenaire.py
                                                       version avec les coordonnées de DIG16, hors du dépôt
Le nom, le SIREN et les communes du partenaire se tapent dans le PDF : jamais dans le dépôt.
À signer à distance, avant la première demande PAYANTE ; rien à signer pour la demande offerte.

Textes lus sur Légifrance : code de commerce L441-10 (05/12/2026) et D441-5 ; code des assurances L241-1 et L243-2
(« attestations d'assurance, jointes aux devis et factures », lu le 31/12/2026, version affichée au 29/12/2026) ; code de
la consommation L221-3 (contrats hors établissement seulement), L612-1, L223-1 (version du 11/08/2026, lue le 08/12).
"""
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "marque"))
sys.path.insert(0, ICI)
from charte_documents import FEUILLE, attendre_polices, bandeau  # noqa: E402
from documents_commerciaux import EMETTEUR, PENALITES  # noqa: E402
from pdf_remplissable import rendre_remplissable  # noqa: E402
import identite  # noqa: E402

SUP = os.path.normpath(os.path.join(ICI, "..", "supports"))
CHROME = "/opt/pw-browsers/chromium"

# Ce qui change d'un métier à l'autre. Les prix sont ceux affichés sur les sites (décision du 03/12/2026).
METIERS = {
    "fuite": {
        "nom": "Recherche de fuite", "besoin": "veulent faire rechercher une fuite", "prix": "30 €", "urgence": "40 €",
        "urgence_def": "Urgence : l’eau coule encore quand DIG16 rappelle le particulier. DIG16 l’annonce avant l’envoi et le Partenaire peut la refuser.",
        "assurance": "l’attestation d’assurance de responsabilité civile professionnelle en cours de validité, qui couvre la "
                     "recherche de fuite ;</li><li>s’il réalise aussi des réparations ou des travaux : l’attestation d’assurance "
                     "décennale en cours de validité (code des assurances, L241-1) et le justificatif de la qualification exigée "
                     "pour ce métier",
        "devis": "S’il est soumis à l’assurance décennale, il joint son attestation à ses devis et factures (code des assurances, L243-2).",
    },
}

CSS = """<style>
body{font-size:8.9pt;line-height:1.43}.r{grid-template-columns:39mm 1fr;column-gap:7mm;padding:2.05mm 0 1.75mm}.r>h2{font-size:13pt}.r>div{min-width:0}.deux{margin-bottom:3mm}.sign{margin-top:3mm}.sign div{height:22mm}.r ul{margin:.8mm 0}.r li{margin:.5mm 0}
.saisie{white-space:nowrap;overflow:hidden;color:transparent;border-bottom:.25mm solid #a89f90;height:6mm;line-height:6mm;margin:0 0 .6mm;font-size:9pt}
.lib{font-size:8pt;color:var(--gris);margin:0}
.prix td:first-child{width:62%}
</style>"""


def saisie(n=70):
    return '<div class="saisie">' + "_" * n + "</div>"


def r(titre, corps):
    return f'<section class="r"><h2>{titre}</h2><div>{corps}</div></section>'


def corps(m):
    champs = "".join(saisie(48) + f'<p class="lib">{t}</p>' for t in ("Entreprise et forme juridique", "Adresse", "SIREN", "Représentée par (nom et qualité)"))
    return "".join([
        bandeau("Sites de mise en relation", "Accord de partenariat", f"{m['nom']}. Sans abonnement, sans durée minimum. À lire à tête reposée, puis à signer avant la première demande payante.", basse=True),
        f'<div class="deux"><div class="cadre"><b>DIG16</b><p>{EMETTEUR}</p></div><div class="cadre"><b>Le Partenaire</b>{champs}</div></div>',
        r("Objet", f"<p>DIG16 transmet au Partenaire des demandes de particuliers qui {m['besoin']}. Elles viennent du site :</p>{saisie()}<p>Secteur du Partenaire (communes) :</p>{saisie()}{saisie()}"),
        r("Demande qualifiée", "<p>Une demande est qualifiée quand les quatre conditions sont réunies :</p><ul><li>DIG16 a rappelé le particulier et son numéro fonctionne ;</li><li>la demande relève du métier du Partenaire ;</li><li>le lieu d’intervention est dans son secteur ;</li><li>le particulier a accepté que sa demande lui soit transmise.</li></ul>"),
        r("Prix", f"<table class=\"prix\"><tr><td>Première demande qualifiée, avant ou après la signature</td><td class=\"n\">offerte</td></tr><tr><td>Chaque demande qualifiée suivante</td><td class=\"n\">{m['prix']}</td></tr><tr><td>Demande urgente</td><td class=\"n\">{m['urgence']}</td></tr></table><p>{m['urgence_def']}</p><p>Aucun abonnement, aucun minimum, aucune commission sur les travaux. TVA non applicable, article 293 B du code général des impôts. DIG16 annonce tout changement de prix par email 30 jours avant ; le Partenaire peut alors arrêter.</p>"),
        r("Contestation", "<p>DIG16 transmet chaque demande par email. Le Partenaire a ensuite 7 jours pour signaler, par email, une demande qui ne remplit pas les quatre conditions, ou une personne restée injoignable malgré ses appels. Elle n’est pas facturée. Une demande qualifiée reste due même si elle n’aboutit pas à des travaux.</p>"),
        r("Paiement", f"<p>Une facture par mois, seulement s’il y a eu des demandes payantes. Elle se règle par virement dans les 30 jours de sa date. Escompte pour paiement anticipé : néant. {PENALITES}</p>"),
        r("Un seul partenaire", "<p>DIG16 ne transmet chaque demande qu’au Partenaire et ne la revend à personne. Le secteur lui est réservé pendant 90 jours à compter de la signature, renouvelés tant que des demandes lui ont été transmises pendant la période écoulée. S’il n’est pas disponible, il le dit dans les 2 jours ouvrés : la demande ne lui est pas facturée et DIG16 peut la proposer à une autre entreprise.</p>"),
        r("Aucun volume promis", "<p>DIG16 ne garantit aucun nombre de demandes. Le Partenaire peut demander à tout moment combien de demandes le site a reçues.</p>"),
        r("Ce que remet le Partenaire", f"<p>Avant la première demande payante, puis à chaque échéance :</p><ul><li>un justificatif d’immatriculation en activité ;</li><li>{m['assurance']} ;</li><li>le nom du médiateur de la consommation que ses clients particuliers peuvent saisir (code de la consommation, L612-1).</li></ul><p>{m['devis']}</p><p>Quand une attestation expire, les transmissions s’arrêtent le jour même et reprennent à réception de la nouvelle. DIG16 prévient le Partenaire 30 jours avant.</p>"),
        r("Le particulier", "<p>Le Partenaire le rappelle dans les 2 jours ouvrés, et le jour même pour une urgence acceptée, y compris pour dire qu’il n’est pas disponible. Il annonce son prix par écrit avant de commencer. Il ne présente jamais DIG16 comme garant de son travail.</p>"),
        r("Données personnelles", "<p>Chaque partie est responsable de son propre traitement. Le Partenaire utilise les coordonnées reçues pour cette seule demande : ni démarchage, ni autre offre, ni transmission à un tiers. Il les supprime quand elles ne sont plus utiles, sauf obligation légale. Un démarchage constaté met fin à l’accord immédiatement.</p>"),
        r("Clarté envers le public", "<p>Le Partenaire accepte que le site indique son nom, sa commune et son SIREN, avec la mention qu’il rémunère DIG16 pour les demandes transmises.</p>"),
        r("Durée", "<p>Le Partenaire arrête quand il veut, par email, avec effet immédiat. DIG16 peut arrêter à la fin d’une période de 90 jours, ou tout de suite si le Partenaire manque à cet accord ou si le site ferme. Les demandes qualifiées déjà transmises restent dues.</p>"),
        r("Désaccord", "<p>Les parties cherchent d’abord une solution amiable par écrit pendant 30 jours, au besoin avec un conciliateur de justice, gratuit. À défaut, le litige est porté devant la juridiction compétente. Droit français.</p>"),
        '<div class="sign"><div>Pour le Partenaire<br>Nom, date et signature</div><div>Pour DIG16<br>Date et signature</div></div>',
    ])


def ecrire():
    from playwright.sync_api import sync_playwright
    ident = identite.charger()
    sortie = identite.sortie(SUP)
    faits = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME)
        for cle, m in METIERS.items():
            tmp = os.path.join(SUP, f"accord-partenaire-{cle}-provisoire.html")
            pdf = os.path.join(sortie, f"Dig-Accord-partenaire-{cle}.pdf")
            html = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>DIG16 — Accord de partenariat, {m["nom"].lower()}</title>{FEUILLE}{CSS}</head><body>{corps(m)}</body></html>'
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(identite.remplir(html, ident))
            try:
                pg = b.new_page()
                pg.goto("file://" + tmp)
                pg.emulate_media(media="print")
                attendre_polices(pg)
                pg.pdf(path=pdf + ".brut", format="A4", print_background=True, prefer_css_page_size=True, tagged=True)
            finally:
                os.remove(tmp)
            rendre_remplissable(pdf + ".brut", pdf)
            os.remove(pdf + ".brut")
            faits.append(pdf)
        b.close()
    return faits


if __name__ == "__main__":
    print("\n".join(ecrire()))
