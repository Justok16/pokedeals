#!/usr/bin/env python3
"""Veille des jeunes artisans (couvreurs, plombiers, électriciens) pour les 8 sites DIG16.

Source : Bodacc (annonces de création d'entreprise), API publique et gratuite
(bodacc-datadila.opendatasoft.com). Limite : le Bodacc ne publie que les entreprises
inscrites au RCS (sociétés, commerçants) ; les artisans inscrits seulement au registre
des métiers n'y figurent pas.

Usage : python3 veille.py --jours 8 [--sortie liste.tsv]
Sortie : un tableau TSV (une ligne par entreprise) et un résumé texte sur la sortie standard.
Aucun envoi de message : la liste sert à préparer des contacts, validés par l'utilisateur.
"""
import argparse, datetime as dt, json, os, sys, unicodedata, urllib.parse, urllib.request

API = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records"
ICI = os.path.dirname(os.path.abspath(__file__))

# métier -> mots-clés (sans accents, minuscules)
METIERS = {
    "couvreur": ["couverture", "couvreur", "zinguerie", "toiture"],
    "plombier": ["plomberie", "plombier", "installations sanitaires", "chauffagiste", "recherche de fuite"],
    "electricien": ["electricite", "electricien"],
}
# métier -> départements couverts par un site, avec le nom du site
SITES = {
    "couvreur": {"16": "couvreurs-charente.com"},
    "plombier": {"16": "angouleme-plombier.com", "17": "la-rochelle-plombier.com + recherche-fuite-la-rochelle.com",
                 "86": "poitiers-plombier.com + recherche-fuite-poitiers.com", "87": "limoges-plombier.com"},
    "electricien": {"17": "la-rochelle-electricien.com"},
}
# sens sans rapport avec le bâtiment : écarter si aucun mot fort n'est présent
FAUX_AMIS = ["couverture video", "couverture photo", "couverture d'evenement", "couverture evenement",
             "couverture mediatique", "couverture d'assurance", "couverture sociale", "couvertures et linge"]
MOTS_FORTS = ["couvreur", "zinguerie", "couverture zinguerie", "couverture, zinguerie", "toiture", "plomberie",
              "plombier", "chauffagiste", "electricite generale", "electricien", "travaux d'electricite"]
MOTS_RECHERCHE = ["couverture", "couvreur", "toiture", "zinguerie", "plomberie", "plombier", "sanitaire",
                  "chauffagiste", "électricité", "electricite", "électricien", "electricien"]


def sans_accents(t):
    return "".join(c for c in unicodedata.normalize("NFD", t or "") if unicodedata.category(c) != "Mn").lower()


def communes_proches():
    """Ville du site et communes voisines (fichiers villes.json des générateurs), sans accents."""
    noms = {}
    for f in ("../plombier-ville/gabarit/villes.json", "../metier-ville/gabarit/villes.json"):
        try:
            v = json.load(open(os.path.join(ICI, f), encoding="utf-8"))
        except OSError:
            continue
        for ville in v.values():
            dep = str(ville.get("depnum", ""))
            noms.setdefault(dep, set()).add(sans_accents(ville.get("nom", "")))
            for c in ville.get("communes", []):
                noms[dep].add(sans_accents(c.get("nom", "")))
    return noms


def lire(params):
    url = API + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)


def annonces(familles, depuis, extra=""):
    mots = " or ".join(f'search(listeetablissements,"{m}")' for m in MOTS_RECHERCHE)
    fam = ",".join(f'"{f}"' for f in familles)
    where = (f'familleavis in ({fam}) and numerodepartement in ("16","17","86","87") '
             f"and dateparution>=date'{depuis}' and ({mots}){extra}")
    out, offset = [], 0
    while True:
        d = lire({"where": where, "limit": 100, "offset": offset, "order_by": "dateparution desc"})
        out += d.get("results", [])
        offset += 100
        if offset >= d.get("total_count", 0) or offset >= 9900:
            return out


def radiees(sirens):
    """SIREN ayant une annonce de radiation ou de procédure collective (à écarter)."""
    exclus = set()
    liste = sorted(sirens)
    for i in range(0, len(liste), 40):
        bloc = ",".join(f'"{s}"' for s in liste[i:i + 40])
        where = f'familleavis in ("radiation","collective") and registre in ({bloc})'
        offset = 0
        while True:
            d = lire({"where": where, "limit": 100, "offset": offset, "select": "registre"})
            for r in d.get("results", []):
                for s in r.get("registre") or []:
                    exclus.add(s.replace(" ", ""))
            offset += 100
            if offset >= d.get("total_count", 0):
                break
    return exclus


def json_champ(v):
    if not v:
        return {}
    try:
        return json.loads(v) if isinstance(v, str) else v
    except ValueError:
        return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jours", type=int, default=8)
    ap.add_argument("--sortie", default="")
    a = ap.parse_args()
    depuis = (dt.date.today() - dt.timedelta(days=a.jours)).isoformat()
    proches = communes_proches()
    lignes, vus = [], set()
    for r in annonces(["creation"], depuis):
        siren = ((r.get("registre") or [""])[0]).replace(" ", "")
        if not siren or siren in vus:
            continue
        etab = json_champ(r.get("listeetablissements")).get("etablissement") or {}
        if isinstance(etab, list):
            etab = etab[0] if etab else {}
        activite = etab.get("activite", "") or ""
        act = sans_accents(activite)
        dep = str(r.get("numerodepartement", ""))
        if any(f in act for f in FAUX_AMIS) and not any(k in act for k in MOTS_FORTS):
            continue
        metiers = [m for m, mots in METIERS.items() if any(k in act for k in mots) and dep in SITES[m]]
        if not metiers:
            continue
        pers = json_champ(r.get("listepersonnes")).get("personne") or {}
        if isinstance(pers, list):
            pers = pers[0] if pers else {}
        forme = pers.get("formeJuridique", "") or ("entrepreneur individuel" if pers.get("typePersonne") == "pp" else "")
        nom_com = pers.get("nomCommercial", "") or ""
        ville = r.get("ville", "") or ""
        zone = "oui" if sans_accents(ville) in proches.get(dep, set()) or "couvreur" in metiers else "non"
        # tous corps d'état : métier cité parmi beaucoup d'autres
        general = (sum(k in act for k in ("maconnerie", "menuiserie", "peinture", "carrelage", "platrerie")) >= 2
                   or "toutes mains" in act or "multiservice" in act)
        debut = act[:150]
        forte = any(k in debut for m in metiers for k in METIERS[m])
        vus.add(siren)
        lignes.append({
            "date_annonce": r.get("dateparution", ""), "siren": siren, "nom": r.get("commercant", ""),
            "nom_commercial": nom_com, "forme": forme, "commune": ville, "cp": r.get("cp", ""), "dep": dep,
            "metiers": "+".join(metiers), "site": " ; ".join(SITES[m][dep] for m in metiers),
            "zone_du_site": zone, "pertinence": "forte" if forte else "faible", "tous_corps_etat": "oui" if general else "non",
            "activite": " ".join(activite.split())[:300], "lien_bodacc": r.get("url_complete", ""),
        })
    exclus = radiees({l["siren"] for l in lignes}) if lignes else set()
    lignes = [l for l in lignes if l["siren"] not in exclus]
    lignes.sort(key=lambda l: (l["metiers"], l["pertinence"] != "forte", l["tous_corps_etat"], l["zone_du_site"] != "oui", l["date_annonce"]))
    cols = list(lignes[0]) if lignes else ["siren"]
    if a.sortie:
        with open(a.sortie, "w", encoding="utf-8") as f:
            f.write("\t".join(cols) + "\n")
            for l in lignes:
                f.write("\t".join(str(l[c]).replace("\t", " ") for c in cols) + "\n")
    print(f"Veille jeunes artisans – annonces Bodacc de création depuis le {depuis} – {len(lignes)} entreprise(s), "
          f"{len(exclus)} écartée(s) (radiation ou procédure collective).")
    for m in METIERS:
        lot = [l for l in lignes if m in l["metiers"].split("+")]
        print(f"\n== {m.upper()} : {len(lot)} ==")
        for l in lot:
            print(f"- {l['nom']}" + (f" ({l['nom_commercial']})" if l['nom_commercial'] else "") +
                  f" – {l['forme'] or 'forme ?'} – {l['commune']} ({l['cp']}) – annonce du {l['date_annonce']}"
                  f" – SIREN {l['siren']} – zone du site : {l['zone_du_site']} – pertinence : {l['pertinence']}"
                  + (" – tous corps d'état" if l['tous_corps_etat'] == "oui" else "") +
                  f"\n  Activité : {l['activite'][:180]}\n  {l['lien_bodacc']}")


if __name__ == "__main__":
    sys.exit(main())
