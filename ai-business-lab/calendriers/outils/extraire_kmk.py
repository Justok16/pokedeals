#!/usr/bin/env python3
"""Extrait les tableaux officiels « Ferien im Schuljahr » de la KMK (PDF) vers sources/kmk-ferien.json.

    python3 outils/extraire_kmk.py

Outil ponctuel (à relancer si la KMK publie une nouvelle version) : il a besoin de `pdftohtml`
(poppler-utils), qui donne la position et la police de chaque morceau de texte. Le site, lui,
ne lit que le JSON produit (bibliothèque standard seulement).

Méthode : chaque date est rattachée à la ligne du Land la plus proche (verticalement) et à la
colonne dont l'en-tête est le plus proche (horizontalement). La police « italique » (F3) marque,
selon la note de la KMK, les « schul- und unterrichtsfreie Tage » : on garde cette information.
"""
import json, os, re, subprocess, sys
import xml.etree.ElementTree as ET

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(ICI, "..", "sources")
LAENDER = ["Baden-Württemberg", "Bayern", "Berlin", "Brandenburg", "Bremen", "Hamburg", "Hessen",
           "Mecklenburg-Vorpommern", "Niedersachsen", "Nordrhein-Westfalen", "Rheinland-Pfalz", "Saarland",
           "Sachsen", "Sachsen-Anhalt", "Schleswig-Holstein", "Thüringen"]
COLONNES = ["Herbst", "Weihnachten", "Winter", "Ostern/Frühjahr", "Himmelfahrt/Pfingsten", "Sommer"]
DATE = r"\d\d\.\d\d\.?"  # le point final manque parfois dans le PDF (« 07.04 - 17.04. » en 2025/26)


def lire(pdf):
    xml = subprocess.run(["pdftohtml", "-xml", "-i", "-stdout", pdf], capture_output=True, check=True).stdout
    racine = ET.fromstring(xml)
    polices = {f.get("id"): f.get("family") for f in racine.iter("fontspec")}
    morceaux = []
    for t in racine.iter("text"):
        txt = "".join(t.itertext()).strip()
        if txt:
            morceaux.append(dict(txt=txt, top=int(t.get("top")), left=int(t.get("left")), w=int(t.get("width")),
                                 h=int(t.get("height")), italique=polices[t.get("font")].endswith("F3")))
    return morceaux


def extraire(pdf):
    m = lire(pdf)
    titre = next(x["txt"] for x in m if x["txt"].startswith("FERIEN IM SCHULJAHR"))
    a1, a2 = map(int, re.search(r"(\d{4})/(\d{4})", titre).groups())
    stand = re.search(r"Stand:\s*([\d.]+)", " ".join(x["txt"] for x in m)).group(1)
    entetes = {}
    for c in COLONNES:
        x = next(x for x in m if x["txt"].strip() == c)
        entetes[c] = x["left"] + x["w"] / 2
    lignes = {}
    for land in LAENDER:
        x = next(x for x in m if re.match(re.escape(land) + r"(\s*\(\d\))?(\s*²)?$", x["txt"]))
        lignes[land] = x["top"] + x["h"] / 2
    bas = max(lignes.values()) + 20
    haut = min(lignes.values()) - 20
    res = {land: {c: [] for c in COLONNES} for land in LAENDER}
    for x in m:
        if not (haut < x["top"] < bas) or not (re.search(DATE, x["txt"]) or x["txt"] == "--"):
            continue
        if x["left"] < 250:
            continue
        cy, cx = x["top"] + x["h"] / 2, x["left"] + x["w"] / 2
        proches = sorted(lignes, key=lambda l: abs(lignes[l] - cy))
        land = proches[0]
        # Une case peut tenir sur trois lignes (décalage de 14 points) : la ligne du Land voisin doit rester nettement plus loin.
        assert abs(lignes[land] - cy) <= 16 and abs(lignes[proches[1]] - cy) - abs(lignes[land] - cy) >= 6, (pdf, x)
        col = min(entetes, key=lambda c: abs(entetes[c] - cx))
        if x["txt"] == "--":
            continue
        for morceau in re.split(r"\s+und\s+", x["txt"]):
            r = re.fullmatch(r"(%s)(?:\s*-\s*(%s))?" % (DATE, DATE), morceau.strip())
            assert r, (pdf, morceau)
            res[land][col].append(dict(debut=r.group(1), fin=r.group(2) or r.group(1), unterrichtsfrei=x["italique"], _y=cy))
    # Dates en ordre vertical dans chaque case, puis conversion en dates ISO (année selon la colonne et le mois).
    for land in res:
        for col in res[land]:
            cases = sorted(res[land][col], key=lambda e: e.pop("_y"))
            for e in cases:
                for k in ("debut", "fin"):
                    j, mo = int(e[k][:2]), int(e[k][3:5])
                    annee = a1 if (col == "Herbst" or (col == "Weihnachten" and mo >= 8)) else a2
                    e[k] = "%04d-%02d-%02d" % (annee, mo, j)
                assert e["debut"] <= e["fin"], (land, col, e)
            res[land][col] = cases
    return {"schuljahr": "%d/%d" % (a1, a2), "stand": stand, "laender": res}


def main():
    sortie = {}
    for nom in sorted(os.listdir(SOURCES)):
        if nom.startswith("KMK-FER") and nom.endswith(".pdf"):
            d = extraire(os.path.join(SOURCES, nom))
            d["fichier"] = nom
            sortie[d["schuljahr"]] = d
    with open(os.path.join(SOURCES, "kmk-ferien.json"), "w", encoding="utf-8") as f:
        json.dump(sortie, f, ensure_ascii=False, indent=1)
    print("Schuljahre extraits :", ", ".join(sortie))


if __name__ == "__main__":
    sys.exit(main())
