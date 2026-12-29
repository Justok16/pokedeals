#!/usr/bin/env python3
"""Repérer les entreprises dont l'email porte un nom de domaine qui n'ouvre aucun site (méthode du lot 30, 29/12/2026).

Sert l'objectif « 200 mails » : un artisan qui paie déjà un nom de domaine pour son email, mais sans site derrière, est le
meilleur constat possible (« un client qui tape <domaine> ne trouve aucun site »). Gratuit : DNS public de Google en HTTPS.

Usage : python3 -I outils/prospects/domaines_sans_site.py <entreprises.json> --sortie <hors dépôt>/tri.json
  entreprises.json : liste d'objets avec un champ « email » (export du jeu de données RGE de l'ADEME, filtre
  NOT _exists_:site_internet, 10 000 lignes par lecture) ou {"results": [...]}. Le fichier de sortie se complète si on relance.
Classement : SANS SITE (courrier, mais aucune adresse web), ATTENTE (page d'attente d'un hébergeur : à ouvrir), RENVOI (le nom
renvoie vers une autre adresse), SITE, MORT, INCONNU.
Ensuite, toujours à la main : essayer aussi les noms probables de l'entreprise (7 candidats sur 17 avaient un vrai site le
29/12), trouver l'email publié par l'entreprise elle-même, puis les contrôles du skill lot-prospection.
Aucune donnée de prospect dans le dépôt : la sortie est refusée si elle s'y trouve.
"""

import collections
import concurrent.futures as cf
import json
import os
import re
import sys
import time
import urllib.request

DEPOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
MESSAGERIES = set("""gmail.com googlemail.com orange.fr orange.com wanadoo.fr hotmail.fr hotmail.com yahoo.fr yahoo.com ymail.com free.fr
sfr.fr laposte.net outlook.fr outlook.com live.fr live.com bbox.fr neuf.fr aol.com icloud.com me.com mac.com numericable.fr
club-internet.fr cegetel.net gmx.fr msn.com nordnet.fr aliceadsl.fr 9online.fr 9business.fr tele2.fr dbmail.com protonmail.com
proton.me libertysurf.fr netcourrier.com voila.fr akeonet.com wibox.fr ozone.net dartybox.com noos.fr
gmx.com gmx.net bouyguestelecom.fr bouygtel.fr sosh.fr tutanota.com tuta.com pm.me mailo.com mail.com yahoo.be hotmail.be orange.net nordnet.com""".split())
ATTENTE = {"213.186.33.5": "OVH"}  # adresse des domaines OVH sans hébergement (relevée le 29/12/2026 sur 636 domaines)


def dns(nom, genre):
    """Réponses A (1), MX (15) ou TXT (16) ; None si le service ne répond pas (à ne jamais confondre avec « rien »)."""
    for essai in range(4):
        try:
            with urllib.request.urlopen(f"https://dns.google/resolve?name={nom}&type={genre}", timeout=8) as r:
                j = json.load(r)
            if j["Status"] in (0, 3):
                return [a["data"] for a in j.get("Answer", []) if a["type"] == {"A": 1, "MX": 15, "TXT": 16}[genre]]
        except (OSError, ValueError, KeyError):
            pass
        time.sleep(0.6 + essai)
    return None


def classer(domaine, lire=dns):
    a, w, mx = lire(domaine, "A"), lire("www." + domaine, "A"), lire(domaine, "MX")
    if a is None or w is None or mx is None:
        return "INCONNU"
    ip = a + w
    if ip:
        if not all(x in ATTENTE for x in ip):
            return "SITE"
        # Lot 31 (29/12/2026) : chez OVH, un enregistrement TXT dit ce que montre le nom : « 3|welcome » = page d'accueil d'OVH ;
        # « 2|adresse » ou « 4|adresse » = renvoi vers un autre site (relevé sur 617 noms : 458 pages d’accueil, 78 renvois).
        txt = (lire(domaine, "TXT") or []) + (lire("www." + domaine, "TXT") or [])
        txt = [x.strip('"') for x in txt]
        if any(re.match(r"[24]\|", x) for x in txt):
            return "RENVOI"
        return "ATTENTE " + ATTENTE[ip[0]] + ("" if "3|welcome" in txt else " (à vérifier)")
    return "SANS SITE" if mx else "MORT"


def domaines(lignes):
    """Domaine → SIREN distincts ; écarte les messageries grand public et les domaines partagés (réseaux, comptables)."""
    vus = collections.defaultdict(set)
    for x in lignes:
        dom = str(x.get("email") or "").strip().lower().rpartition("@")[2].strip(". ")
        if re.fullmatch(r"[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}", dom) and dom not in MESSAGERIES:
            vus[dom].add(str(x.get("siret") or x.get("siren") or "")[:9])
    return sorted(d for d, s in vus.items() if len(s) == 1)


def main():
    if len(sys.argv) != 4 or sys.argv[2] != "--sortie":
        sys.exit(__doc__)
    sortie = os.path.abspath(sys.argv[3])
    if (sortie + os.sep).startswith(DEPOT + os.sep):
        sys.exit("Refusé : données de prospects, la sortie doit rester hors du dépôt public.")
    if classer("dig16.fr") != "SITE":
        sys.exit("ALERTE témoin : dig16.fr devrait être classé SITE, ne rien conclure (DNS indisponible ?).")
    with open(sys.argv[1], encoding="utf-8") as f:
        lignes = json.load(f)
    lignes = lignes.get("results", lignes) if isinstance(lignes, dict) else lignes
    tri = {}
    if os.path.exists(sortie):
        with open(sortie, encoding="utf-8") as f:
            tri = json.load(f)
    reste = [d for d in domaines(lignes) if tri.get(d, "INCONNU") == "INCONNU"]
    debut = time.time()
    with cf.ThreadPoolExecutor(20) as ex:
        for n, (d, c) in enumerate(zip(reste, ex.map(classer, reste)), 1):
            tri[d] = c
            if n % 200 == 0 or n == len(reste):
                with open(sortie, "w", encoding="utf-8") as f:
                    json.dump(tri, f, ensure_ascii=False, indent=0)
    print(f"{len(tri)} domaines ({len(reste)} lus en {time.time() - debut:.0f} s) :", dict(collections.Counter(tri.values()).most_common()))


if __name__ == "__main__":
    main()
