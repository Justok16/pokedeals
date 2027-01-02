"""Veille quotidienne sur toutes les sources ajoutées par l'utilisateur (demande du 28/09/2026 :
« tous les sites, les outils, les chaînes que j'ai rajoutés […] vérifier dès qu'il y a du nouveau
et l'apprendre pour t'améliorer au fur et à mesure »).

Usage : python3 veille_sources.py [cookies.txt]      (le relais demande une connexion Vercel : sans cookies, lire les chaînes
                                                      par le connecteur Vercel, puis « --chaines »)
        python3 veille_sources.py --chaines <réponses du connecteur Vercel>   (voie normale depuis le 02/01/2027)
- Chaînes YouTube : chaque dossier connaissances/<chaine>/ qui a un liste-videos.json est relu
  par le relais (/api/chaine) ; les nouvelles vidéos passent en tête de liste. Pour les chaînes
  « triées » (clé "filtre" dans liste-videos.json), seules les nouvelles vidéos dont le titre
  correspond au filtre (et de 3 min ou plus) sont ajoutées à prio.json, la file de résumés.
- Annuaires d'outils (voir SOURCES) : la liste actuelle est comparée à la précédente
  (veille/etat/<source>.json) ; les nouveautés sont écrites dans le rapport du jour.
Rapport : veille/AAAA-MM-JJ.md (à lire au point automatique, puis trier selon
46-apprentissage-continu.md : appliquer ce qui est gratuit, légal et utile).
"""

import datetime
import json
import os
import re
import subprocess
import sys
import urllib.parse

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, ".."))
CONNAISSANCES = os.path.join(RACINE, "connaissances")
VEILLE = os.path.join(RACINE, "veille")
ETAT = os.path.join(VEILLE, "etat")
RELAIS = "https://relais-dig-justok1.vercel.app/api/chaine?chaine="


# Adresses que le réseau de cette machine refuse (réponse 403 du relais au moment d'ouvrir la connexion). 02/01/2027 :
# ces sites étaient notés « site modifié ou bloqué ? » chaque matin depuis le 22/12 au moins, sans que personne agisse.
REFUSES = set()


def telecharger(url, cookies=None, delai=60):
    cmd = ["curl", "-s", "-L", "-m", str(delai), "-A", "Mozilla/5.0", "-w", "%{stderr}%{http_connect}"]
    if cookies:
        cmd += ["-b", cookies]
    for _ in range(
        3
    ):  # certains plans de site arrivent vides une fois sur deux : on réessaie
        fini = subprocess.run(
            cmd + [url], capture_output=True, text=True, errors="ignore"
        )
        sortie = fini.stdout
        if fini.stderr.strip().endswith("403"):
            REFUSES.add(urllib.parse.urlsplit(url).hostname)
            return ""
        if sortie.strip():
            return sortie
    return ""


def secondes(d):
    t = 0
    for x in str(d).split(":"):
        t = t * 60 + int(x or 0)
    return t


# --- Annuaires d'outils : chacun renvoie {identifiant: libellé} -------------------------------
def nosignups():
    d = json.loads(
        telecharger(
            "https://raw.githubusercontent.com/BraveOPotato/FckSignups/refs/heads/main/tools.json"
        )
    )
    return {
        t["id"]: f"{t['name']} — {t.get('description', '')[:100]} ({t['url']})"
        for t in d["tools"]
    }


def futuretools():
    index = telecharger("https://futuretools.io/sitemap.xml")
    outils = {}
    for plan in re.findall(
        r"<loc>(https://futuretools\.io/sitemaps/tools-\d+\.xml)</loc>", index
    ):
        for url in re.findall(r"<loc>([^<]+)</loc>", telecharger(plan)):
            outils[url] = url
    return outils


def free_for_dev():
    texte = telecharger(
        "https://raw.githubusercontent.com/ripienaar/free-for-dev/master/README.md"
    )
    lignes = [l.strip() for l in texte.splitlines() if l.strip().startswith("* [")]
    return {l[:160]: l[:300] for l in lignes}


def public_apis():
    # Liste d'API gratuites envoyée par l'utilisateur le 30/09/2026 (une ligne de tableau par API).
    texte = telecharger(
        "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md"
    )
    lignes = [l.strip() for l in texte.splitlines() if l.startswith("| [")]
    return {l[:160]: l[:300] for l in lignes}


def mrfreetools():
    index = telecharger("https://mrfreetools.com/sitemap.xml")
    outils = {}
    for plan in re.findall(
        r"<loc>(https://mrfreetools\.com/tool-sitemap\d*\.xml)</loc>", index
    ):
        for url in re.findall(r"<loc>([^<]+)</loc>", telecharger(plan)):
            outils[url] = url
    return outils


def openalternative():
    return {
        u: u
        for u in re.findall(
            r"<loc>([^<]+)</loc>",
            telecharger("https://openalternative.co/sitemap/tools.xml"),
        )
    }


def gratos():
    # Alternatives gratuites et libres + prompt d'installation (guide envoyé le 01/10/2026).
    return {
        u: u
        for u in re.findall(
            r"<loc>(https://gratos\.app/outils/[^<]+)</loc>",
            telecharger("https://gratos.app/sitemap.xml"),
        )
    }


def deviensdev():
    # Guides gratuits Claude Code / hébergement / freelance (site envoyé le 02/10/2026).
    # Clé = adresse + date de mise à jour : un guide modifié réapparaît comme nouveauté.
    plan = telecharger("https://deviensdev.fr/sitemap-0.xml")
    return {
        u + "#" + d: f"{u} (mis à jour le {d[:10]})"
        for u, d in re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", plan)
    }


def moneyradar():
    # Comparatifs banque, bourse, épargne, banques pro, logiciels de compta (site envoyé le 05/10/2026).
    # Site d'affiliation (liens de parrainage) : tout chiffre est revérifié à la source officielle.
    # Clé = adresse + date de mise à jour, comme deviensdev.
    index = telecharger("https://moneyradar.org/sitemap.xml")
    pages = {}
    for plan in re.findall(r"<loc>([^<]+)</loc>", index):
        for u, d in re.findall(
            r"<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>", telecharger(plan)
        ):
            pages[u + "#" + d] = f"{u} (mis à jour le {d[:10]})"
    return pages


def shipwithjev():
    # Cas d'usage de Jev (TypeSafe) : réalisations et articles (vidéo envoyée le 05/10/2026). Nouveautés = nouvelles pages.
    plan = telecharger("https://www.shipwithjev.com/sitemap.xml")
    return {
        u: u
        for u in re.findall(
            r"<loc>(https://www\.shipwithjev\.com/(?:builds|blog|guides|tools)/[^<]+)</loc>",
            plan,
        )
    }


def skills_sh():
    # Répertoire de skills pour agents IA (vidéo du 05/10/2026) : nouvelles skills publiées.
    index = telecharger("https://www.skills.sh/sitemap.xml")
    out = {}
    for plan in re.findall(
        r"<loc>(https://www\.skills\.sh/sitemap-skills-\d+\.xml)</loc>", index
    ):
        out.update({u: u for u in re.findall(r"<loc>([^<]+)</loc>", telecharger(plan))})
    return out


SOURCES = {
    "nosignups": nosignups,
    "futuretools": futuretools,
    "free-for-dev": free_for_dev,
    "mrfreetools": mrfreetools,
    "openalternative": openalternative,
    "public-apis": public_apis,
    "gratos": gratos,
    "deviensdev": deviensdev,
    "moneyradar": moneyradar,
    "shipwithjev": shipwithjev,
    "skills-sh": skills_sh,
}


def veille_outils(rapport):
    os.makedirs(ETAT, exist_ok=True)
    refusees = []
    for nom, lire in SOURCES.items():
        avant = len(REFUSES)
        try:
            actuel = lire()
        except Exception as e:
            if len(REFUSES) > avant:
                refusees.append(nom)
                continue
            rapport.append(f"- **{nom}** : lecture impossible ({str(e)[:80]})")
            continue
        if not actuel and len(REFUSES) > avant:
            refusees.append(nom)
            continue
        if not actuel:
            rapport.append(f"- **{nom}** : liste vide (site modifié ou bloqué ?)")
            continue
        chemin = os.path.join(ETAT, nom + ".json")
        ancien = json.load(open(chemin)) if os.path.exists(chemin) else None
        # Mémoire cumulée : un élément déjà vu n'est jamais oublié (une lecture partielle d'un
        # plan de site ne doit pas faire réapparaître des outils anciens comme « nouveaux »).
        json.dump(
            {**actuel, **(ancien or {})},
            open(chemin, "w"),
            ensure_ascii=False,
            separators=(",", ":"),
        )
        if ancien is None:
            rapport.append(
                f"- **{nom}** : premier relevé ({len(actuel)} éléments), rien à comparer"
            )
            continue
        nouveaux = [actuel[k] for k in actuel if k not in ancien]
        rapport.append(f"- **{nom}** : {len(nouveaux)} nouveauté(s) sur {len(actuel)}")
        rapport += [f"  - {n}" for n in nouveaux[:60]]
        if len(nouveaux) > 60:
            rapport.append(
                f"  - … et {len(nouveaux) - 60} autres (voir veille/etat/{nom}.json)"
            )
    if refusees:
        rapport.append(
            f"- NON LU, réseau de cette machine ({len(refusees)}) : {', '.join(refusees)}. À autoriser par une carte "
            f"(update_environment, 20 adresses au plus) : {', '.join(sorted(REFUSES))}"
        )


def liste_deja_lue(chaine, fichiers):
    """Réponse du relais enregistrée par le connecteur Vercel (web_fetch_vercel_url), quand le réseau bloque vercel.app."""
    for chemin in fichiers:
        brut = json.load(open(chemin, encoding="utf-8"))
        donnees = json.loads(brut["text"]) if "text" in brut else brut
        if donnees.get("chaine", "").lower() == chaine.lower() and donnees.get("videos"):
            return donnees["videos"]
    raise LookupError(chaine)


def veille_chaines(cookies, rapport, fichiers=()):
    for nom in sorted(os.listdir(CONNAISSANCES)):
        chemin = os.path.join(CONNAISSANCES, nom, "liste-videos.json")
        if not os.path.exists(chemin):
            continue
        liste = json.load(open(chemin))
        # Décision de l'utilisateur du 11/11/2026 (audit, lot F5) : la veille ne suit plus que les chaînes
        # utiles à DIG16, c'est-à-dire celles qui portent un « filtre » (les chaînes de finance n'en ont pas ;
        # leurs listes restent dans le dépôt, sans être relues).
        if not liste.get("filtre"):
            continue
        try:
            neuve = (
                liste_deja_lue(liste["chaine"], fichiers)
                if fichiers
                else json.loads(telecharger(RELAIS + liste["chaine"], cookies, 150))["videos"]
            )
            if not neuve:
                raise LookupError(liste["chaine"])
        except Exception:
            rapport.append(
                f"- **{nom}** : ALERTE chaîne non lue. Lire {RELAIS}{liste['chaine']} avec le connecteur Vercel "
                "(web_fetch_vercel_url), puis relancer avec « --chaines <fichiers enregistrés> »"
            )
            continue
        connues = {v["id"] for v in liste["videos"]}
        nouvelles = [v for v in neuve if v["id"] not in connues]
        if nouvelles:
            liste["videos"] = nouvelles + liste["videos"]
            liste["nombre"] = len(liste["videos"])
            json.dump(
                liste, open(chemin, "w"), ensure_ascii=False, separators=(",", ":")
            )
        ligne = f"- **{nom}** : {len(nouvelles)} nouvelle(s) vidéo(s)"
        if liste.get("filtre") and nouvelles:
            retenues = [
                v
                for v in nouvelles
                if secondes(v["duree"]) >= liste.get("duree_min", 180)
                and re.search(liste["filtre"], v["titre"], re.I)
            ]
            p = os.path.join(CONNAISSANCES, nom, "prio.json")
            prio = json.load(open(p)) if os.path.exists(p) else {"videos": []}
            deja = {v["id"] for v in prio["videos"]}
            prio["videos"] = [v for v in retenues if v["id"] not in deja] + prio[
                "videos"
            ]
            json.dump(prio, open(p, "w"), ensure_ascii=False, indent=0)
            ligne += f", dont {len(retenues)} ajoutée(s) à la file de résumés"
        rapport.append(ligne)
        rapport += [
            f"  - {v['id']} ({v['duree']}) {v['titre']}" for v in nouvelles[:15]
        ]


def main():
    jour = datetime.date.today().isoformat()
    options = sys.argv[1:]
    if options[:1] in (["-h"], ["--help"]):
        print(__doc__)
        return
    if options[:1] == ["--chaines"]:
        # 01/01/2027 : vercel.app est bloqué par le réseau du conteneur (panne muette depuis le 15/12). Le connecteur
        # Vercel lit le relais ; ce mode range sa réponse et remplace la partie « Chaînes YouTube » du rapport du jour.
        lignes = []
        veille_chaines(None, lignes, options[1:])
        chemin = os.path.join(VEILLE, jour + ".md")
        if os.path.exists(chemin):
            texte = open(chemin, encoding="utf-8").read()
            debut, reste = texte.split("## Chaînes YouTube\n", 1)
            suite = reste[reste.index("## Annuaires d'outils"):]
            open(chemin, "w", encoding="utf-8").write(
                debut + "## Chaînes YouTube\n\n" + "\n".join(lignes) + "\n\n" + suite
            )
        print("\n".join(lignes))
        return
    cookies = options[0] if options else None
    if cookies and not os.path.isfile(cookies):
        sys.exit(f"Fichier de cookies introuvable : {cookies}")
    rapport = [f"# Veille du {jour}", "", "## Chaînes YouTube", ""]
    veille_chaines(cookies, rapport)
    rapport += ["", "## Annuaires d'outils", ""]
    veille_outils(rapport)
    rapport += [
        "",
        "Pages Facebook : connexion obligatoire pour lister les vidéos ; on surveille à la "
        "place la chaîne YouTube du même créateur quand elle existe (ex. reels « gabzermp4 » = "
        "YouTube @gabzer.mp4) ; un lien Facebook isolé se lit via m.facebook.com + /api/avis.",
    ]
    os.makedirs(VEILLE, exist_ok=True)
    # 02/01/2027 : une relance dans la même journée effaçait les nouveautés du premier passage (les annuaires répondent
    # alors « 0 nouveauté »). Le rapport du matin est gardé, la relance est ajoutée à la suite.
    chemin = os.path.join(VEILLE, jour + ".md")
    if os.path.exists(chemin):
        heure = datetime.datetime.now().strftime("%H:%M")
        rapport[0] = f"# Relance de {heure} UTC"
        rapport = [open(chemin, encoding="utf-8").read().rstrip(), "", "---", ""] + rapport
    open(chemin, "w", encoding="utf-8").write("\n".join(rapport) + "\n")
    print("\n".join(rapport))
    # 28/10 : veille des outils retenus (versions, licences, abandon) et des catalogues officiels Claude Code,
    # ajoutée à la fin du même rapport (demande de l'utilisateur : tout garder à jour au fur et à mesure).
    subprocess.run([sys.executable, os.path.join(ICI, "veille_outils.py")], check=False)


if __name__ == "__main__":
    main()
