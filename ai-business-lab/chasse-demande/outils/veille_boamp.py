#!/usr/bin/env python3
"""Veille BOAMP (07/12/2026, demande de l'utilisateur « fais tout » sur les pistes de visibilité, fiche 75).

Interroge l'API publique du BOAMP (opendatasoft de la DILA, sans compte ni clé) et liste les NOUVEAUX avis de marchés
publics portant sur un site internet, dans la Charente et les départements voisins. Les avis déjà vus sont gardés dans
veille/etat/boamp.json. Rappel : depuis le 01/04/2026, un acheteur public peut commander sans publicité ni mise en
concurrence sous 60 000 € HT (décret 2025-1386) : beaucoup de petites communes ne publient donc rien ; cette veille
ne voit que les avis publiés.

Usage : python3 outils/veille_boamp.py [--jours 30] [--tout]
"""
import argparse, datetime, json, os, urllib.parse, urllib.request

API = "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records"
DEPARTEMENTS = ["16", "17", "79", "86", "87", "24"]
MOTS = ["site internet", "site web", "sites internet", "sites web"]
ETAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "veille", "etat", "boamp.json")


def chercher(jours):
    depuis = (datetime.date.today() - datetime.timedelta(days=jours)).isoformat()
    mots = " or ".join(f'search(objet,"{m}")' for m in MOTS)
    deps = " or ".join(f'code_departement="{d}"' for d in DEPARTEMENTS)
    where = f"({mots}) and ({deps}) and dateparution>=date'{depuis}'"
    q = urllib.parse.urlencode({"where": where, "order_by": "dateparution desc", "limit": 100,
                                "select": "idweb,objet,nomacheteur,dateparution,datelimitereponse,code_departement,url_avis"})
    with urllib.request.urlopen(f"{API}?{q}", timeout=60) as r:
        res = json.load(r).get("results", [])
    # garde-fou contre les faux positifs (« création … sur le site de … ») : « internet » ou « web » doit figurer dans l'objet
    return [x for x in res if any(m in x["objet"].lower() for m in ("internet", " web", "web "))]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--jours", type=int, default=30)
    a.add_argument("--tout", action="store_true", help="afficher aussi les avis déjà vus")
    o = a.parse_args()
    vus = set(json.load(open(ETAT))) if os.path.exists(ETAT) else set()
    res = chercher(o.jours)
    nouveaux = [r for r in res if r["idweb"] not in vus]
    for r in (res if o.tout else nouveaux):
        lim = (r.get("datelimitereponse") or "")[:10] or "non précisée"
        print(f"- {r['dateparution']} | {r['nomacheteur']} ({','.join(r.get('code_departement') or [])}) | {r['objet'][:140]} "
              f"| réponse avant : {lim} | https://www.boamp.fr/pages/avis/?q=idweb:{r['idweb']}")
    os.makedirs(os.path.dirname(ETAT), exist_ok=True)
    json.dump(sorted(vus | {r["idweb"] for r in res}), open(ETAT, "w"), indent=0)
    print(f"{len(nouveaux)} nouvel(s) avis sur {len(res)} trouvés ({o.jours} derniers jours, départements {', '.join(DEPARTEMENTS)}).")


if __name__ == "__main__":
    main()
