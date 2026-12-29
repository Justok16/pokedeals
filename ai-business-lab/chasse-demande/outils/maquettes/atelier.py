#!/usr/bin/env python3
"""Atelier de maquettes DIG16 : d'une fiche (JSON) à une page d'accueil haut de gamme, propre au métier.

  python3 -I atelier.py metiers                              métiers disponibles et leur signature
  python3 -I atelier.py fiche SIREN METIER > fiche.json       préremplit nom, ville, adresse, année (registre officiel)
  python3 -I atelier.py faire fiche.json DOSSIER              fabrique la page, EFFETS.md et QUALITE.md
  puis : node outils/controle_site.js DOSSIER                 sans ALERTE, puis captures regardées
  python3 -I atelier.py seul DOSSIER page.html                tout en un fichier, qui s'ouvre partout (à montrer à l'utilisateur)
  python3 -I atelier.py seul DOSSIER page.html --en-ligne     pour le lien privé dig16.fr/m/ (lettres servies par /m/polices/)

Fiches de vrais prospects : dossier privé, JAMAIS dans ce dépôt (les exemples ici portent des noms inventés).
Rien d'inventé : une prestation non prouvée porte "a_confirmer": true et s'affiche « À confirmer ensemble »."""
import base64
import importlib
import json
import os
import re
import sys
import urllib.request

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ICI, os.path.join(ICI, "metiers")]
METIERS = ["platrerie", "chauffage", "electricite", "peinture", "maconnerie", "toiture", "menuiserie"]
NAF = {"43.31Y": "platrerie", "43.23Y": "platrerie", "43.22G": "chauffage", "43.22H": "chauffage", "43.21G": "electricite", "43.34G": "peinture", "43.91Y": "maconnerie", "41.00G": "maconnerie", "41.00H": "maconnerie",      # NAF 2025, au 01/01/2027
       "43.41G": "toiture", "43.41H": "toiture", "43.32G": "menuiserie", "43.32H": "menuiserie", "31.00J": "menuiserie", "16.23Y": "menuiserie",
       "43.31Z": "platrerie", "43.29A": "platrerie", "43.22A": "chauffage", "43.22B": "chauffage", "43.21A": "electricite", "43.34Z": "peinture", "43.99C": "maconnerie", "41.20A": "maconnerie", "41.20B": "maconnerie", "43.91A": "toiture", "43.91B": "toiture", "43.32A": "menuiserie", "43.32B": "menuiserie", "31.09B": "menuiserie"}
# Décisions du catalogue d'effets, prises une fois pour l'atelier (29/12/2026) ; un effet ajouté depuis au catalogue reste vide, donc à regarder.
UNE = "écarté : une seule signature forte par page"
EFFETS = {
    "Titre qui se révèle": UNE, "Texte qui se « brouille »": UNE, "Fond animé doux": UNE, "Cartes qui s'empilent": UNE, "Texte qui se transforme": UNE,
    "Fonds WebGL": "écarté : trop lourd pour un artisan, téléphone d’abord", "Carrousel en 3D": "écarté : pas de photos réelles à y mettre",
    "Avant / après": "écarté : aucune photo avant/après réelle, ne rien inventer (à proposer dès que le client en donne)",
    "Images qui se dévoilent": "retenu : blocs et photos qui montent en douceur à l’arrivée", "Parallaxe": UNE,
    "Bouton « magnétique »": "écarté : sans intérêt au doigt, visiteurs surtout sur téléphone", "Bordure qui s'éclaire": "écarté : effet de souris seulement",
    "Défilement d'un bandeau": UNE, "Transition entre pages": "écarté : une seule page", "Vidéo pilotée": "écarté : aucune vidéo du client",
    "Film de lancement": "écarté : maquette, pas encore de client", "Éléments d'interface": "écarté : commandes dessinées pour le métier, pas de pièces toutes prêtes",
    "Objet 3D du métier": "écarté : la signature dessinée suffit, une seule par page"}
OBLIGATOIRES = ["metier", "nom", "ville", "dept", "tel", "mail", "chapo", "description", "services", "zone_texte", "source"]


DEPTS = """Ain Aisne Allier Alpes-de-Haute-Provence Hautes-Alpes Alpes-Maritimes Ardèche Ardennes Ariège Aube Aude Aveyron Bouches-du-Rhône Calvados Cantal Charente Charente-Maritime Cher Corrèze Corse
Côte-d’Or Côtes-d’Armor Creuse Dordogne Doubs Drôme Eure Eure-et-Loir Finistère Gard Haute-Garonne Gers Gironde Hérault Ille-et-Vilaine Indre Indre-et-Loire Isère Jura Landes Loir-et-Cher Loire Haute-Loire Loire-Atlantique
Loiret Lot Lot-et-Garonne Lozère Maine-et-Loire Manche Marne Haute-Marne Mayenne Meurthe-et-Moselle Meuse Morbihan Moselle Nièvre Nord Oise Orne Pas-de-Calais Puy-de-Dôme Pyrénées-Atlantiques Hautes-Pyrénées
Pyrénées-Orientales Bas-Rhin Haut-Rhin Rhône Haute-Saône Saône-et-Loire Sarthe Savoie Haute-Savoie Paris Seine-Maritime Seine-et-Marne Yvelines Deux-Sèvres Somme Tarn Tarn-et-Garonne Var Vaucluse Vendée Vienne Haute-Vienne
Vosges Yonne Territoire_de_Belfort Essonne Hauts-de-Seine Seine-Saint-Denis Val-de-Marne Val-d’Oise""".split()
PETITS = {"de", "du", "des", "la", "le", "les", "sur", "sous", "en", "et", "d", "l", "aux", "à", "lès", "lez"}


def departement(cp):
    n = 20 if cp[:2] in ("2A", "2B") else int(cp[:2]) if cp[:2].isdigit() else 0
    return DEPTS[n - 1].replace("_", " ") if 1 <= n <= len(DEPTS) else "À COMPLÉTER"


def casse(texte):
    """« SAINT-ETIENNE-SUR-USSON » -> « Saint-Etienne-sur-Usson » (les accents se remettent à la main)."""
    m = re.split(r"([\s'’-]+)", (texte or "").lower())
    return "".join(x if i and x in PETITS else x[:1].upper() + x[1:] for i, x in enumerate(m))


def verifier(F):
    m = [c for c in OBLIGATOIRES if not F.get(c)]
    m += [f"{k} contient « {v} »" for k, v in F.items() if isinstance(v, str) and "À COMPLÉTER" in v]
    if F.get("metier") not in METIERS:
        m.append("metier inconnu")
    if not 3 <= len(F.get("services") or []) <= 7:
        m.append("il faut 3 à 7 prestations")
    if m:
        sys.exit("FICHE INCOMPLÈTE : " + " ; ".join(m))


def fiches(d, F, M):
    ancien = {n: open(os.path.join(d, n), encoding="utf-8").read() for n in ("EFFETS.md", "QUALITE.md") if os.path.exists(os.path.join(d, n))}
    if "EFFETS.md" not in ancien:
        import subprocess
        subprocess.run([sys.executable, os.path.join(ICI, "..", "fiche_effets.py"), "creer", d, F["nom"]], check=True, capture_output=True)
        with open(os.path.join(d, "EFFETS.md"), encoding="utf-8") as f:
            lignes = f.read().split("\n")
        choix = {**EFFETS, "Effet « waouh » propre au métier": "retenu : " + M.SIGNATURE}
        for i, l in enumerate(lignes):
            v = next((v for k, v in choix.items() if l.startswith("| " + k)), None)
            if v and l.rstrip().endswith("|  |"):
                lignes[i] = l.rstrip()[:-4] + f"| {v} |"
        with open(os.path.join(d, "EFFETS.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lignes))
    if "QUALITE.md" not in ancien:
        illus = "photos du client" if F.get("photos") else "aucune : illustrations signalées « à remplacer par vos chantiers »"
        L = [("Démo Prestige relue et comparée côte à côte (captures téléphone + ordinateur) : ce qui est au niveau, ce qui a été relevé", ""),
             ("Aspect « fait par l'IA » évité : ce qui rend ce site propre au client", ""),
             ("Menu téléphone, barre d'appel", "Testés par controle_site.js à 5 largeurs ; pas de formulaire (téléphone et e-mail directs)"),
             ("Logo et photos du client utilisés (sinon : pourquoi)", f"Nom en typographie ; {illus}"),
             ("Signature propre au métier (un seul effet fort)", M.SIGNATURE),
             ("Textes : rien d'inventé, chaque fait a sa source", ""),
             ("Prestations « à confirmer ensemble »", ", ".join(s["titre"] for s in F["services"] if s.get("a_confirmer")) or "aucune"),
             ("Ce qui manque encore", M.MANQUE),
             ("Mentions légales, décennale, confidentialité", "À compléter avec le client avant mise en ligne (écrit en pied de page)"),
             ("Relecture finale « est-ce le mieux que je puisse faire, et est-ce fini ? »", "")]
        open(os.path.join(d, "QUALITE.md"), "w", encoding="utf-8").write("# Fiche qualité du site (à remplir AVANT de montrer)\n\nChaque ligne vide bloque la publication.\n\n| Point | Réponse |\n|---|---|\n" + "".join(f"| {a} | {b} |\n" for a, b in L))


def faire(chemin, d):
    F = json.load(open(chemin, encoding="utf-8"))
    verifier(F)
    os.makedirs(d, exist_ok=True)
    M = importlib.import_module(F["metier"])
    M.faire(d, F)
    fiches(d, F, M)
    print(f"{F['metier']} : {d}/index.html | {sum(os.path.getsize(os.path.join(d, f)) for f in os.listdir(d)) // 1024} Ko au total")


def seul(d, sortie, en_ligne=False):
    """Une page unique : styles, programme et photos dedans. Le lecteur privé (site-dig/m/) refuse les lettres intégrées : elles viennent alors de /m/polices/."""
    def lire(n):
        with open(os.path.join(d, n), encoding="utf-8") as f:
            return f.read()

    def data(n):
        if en_ligne and n.endswith(".woff2"):
            if not os.path.exists(os.path.join(ICI, "..", "..", "site-dig", "m", "polices", n)):
                sys.exit(f"{n} manque dans site-dig/m/polices/")
            return "/m/polices/" + n
        with open(os.path.join(d, n), "rb") as f:
            return f"data:{'font/woff2' if n.endswith('.woff2') else 'image/' + n.rsplit('.', 1)[1].replace('jpg', 'jpeg')};base64," + base64.b64encode(f.read()).decode()
    h, css = lire("index.html"), re.sub(r"url\(([\w-]+\.\w+)\)", lambda m: f"url({data(m[1])})", lire("style.css"))
    h = re.sub(r' srcset="[^"]*"| sizes="[^"]*"', "", h)
    h = re.sub(r'(<img [^>]*src=")([\w-]+\.\w+)"', lambda m: m[1] + data(m[2]) + '"', h)
    noms = sorted(set(re.findall(r"url\(([\w-]+\.\w+)\)", h)))      # une image de fond utilisée plusieurs fois n'est écrite qu'une fois
    css += ":root{" + "".join(f"--f{i}:url({data(n)});" for i, n in enumerate(noms)) + "}"
    h = re.sub(r"url\(([\w-]+\.\w+)\)", lambda m: f"var(--f{noms.index(m[1])})", h)
    svg = sorted(set(re.findall(r'<image href="([\w-]+\.\w+)"', h)))      # de même dans les dessins
    h = re.sub(r'<image href="([\w-]+\.\w+)"', r'<image data-i="\1"', h)
    if svg:
        h = h.replace("</body>", "<script>{const I=" + json.dumps({n: data(n) for n in svg}) + ";document.querySelectorAll('[data-i]').forEach(e=>e.setAttribute('href',I[e.dataset.i]))}</script></body>")
    h = h.replace('<link rel="stylesheet" href="style.css">', "<style>" + css + "</style>").replace('<script src="site.js" defer></script>', "<script>" + lire("site.js") + "</script>")
    reste = re.findall(r"""(?:src|href)="(?!#|tel:|mailto:|data:|https?:)[^"]*"|url\((?!data:|/m/polices/|#)[^)]*\)""", h)
    if reste:
        sys.exit(f"Fichiers non intégrés : {reste[:3]}")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(h)
    print(f"{sortie} | {len(h.encode()) // 1024} Ko")


def fiche(siren, metier=None):
    u = "https://recherche-entreprises.api.gouv.fr/search?q=" + re.sub(r"\D", "", siren)
    r = [x for x in json.load(urllib.request.urlopen(u, timeout=25))["results"] if x["siren"] == re.sub(r"\D", "", siren)]
    if not r:
        sys.exit("SIREN introuvable dans le registre")
    e, s = r[0], r[0]["siege"]
    ville = casse(s.get("libelle_commune"))
    print(json.dumps({"_lisez_moi": f"Prérempli depuis l'API officielle ; état {e['etat_administratif']}, opposition commerciale : {e.get('opposition_diffusion_commerciale')}. Relire la casse et les accents du nom, de la rue et de la ville.",
                      "metier": metier or next((NAF[c] for c in (e.get("activite_principale"), e.get("activite_principale_naf25")) if c in NAF), "À COMPLÉTER"), "nom": e["nom_raison_sociale"] or e["nom_complet"], "ville": ville, "dept": departement(s.get("code_postal") or ""), "tel": "À COMPLÉTER", "mail": "À COMPLÉTER",
                      "adresse": f"{(s.get('numero_voie') or '')} {(s.get('type_voie') or '').lower()} {casse(s.get('libelle_voie'))}<br>{s.get('code_postal') or ''} {ville}".strip(), "depuis": int((e.get("date_creation") or "0")[:4]) or None,
                      "chapo": "À COMPLÉTER", "description": "À COMPLÉTER", "services": [], "zone": [], "zone_texte": "À COMPLÉTER", "source": "du registre des entreprises et de l’annuaire officiel des artisans RGE"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["metiers"]:
        for m in METIERS:
            print(f"{m:12} {importlib.import_module(m).SIGNATURE}")
    elif a[:1] == ["fiche"] and len(a) in (2, 3):
        fiche(*a[1:])
    elif a[:1] == ["faire"] and len(a) == 3:
        faire(*a[1:])
    elif a[:1] == ["seul"] and len(a) in (3, 4) and a[3:] in ([], ["--en-ligne"]):
        seul(a[1], a[2], bool(a[3:]))
    else:
        sys.exit(__doc__)
