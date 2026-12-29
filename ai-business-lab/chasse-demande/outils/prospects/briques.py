#!/usr/bin/env python3
"""Les 3 briques de prospection décidées le 11/12/2026 (« oui 3 briques », fiche 77 § 13).

Objectifs à 90 jours servis : n° 2 (200 mails) et n° 3 (10 réponses intéressées).
Cet outil ne contient aucune donnée : les fichiers lus et écrits sont PRIVÉS (scratchpad, Drive « Dig »).

1) Recherche par l'API officielle (1 lecture = 25 entreprises, opposition à la prospection comprise) :
     python3 briques.py url --naf 10.71C --dep 16 [--page 2]
       -> adresse à lire avec Firecrawl (formats ["rawHtml"], maxAge 0, domainTools false) : curl est coupé.
     python3 briques.py trier <resultat.json>... --deja DEJA-CONTACTES.txt --stop NE-PLUS-CONTACTER.txt --sortie candidats.json
       -> garde : active, non opposée, société (pas d'entreprise individuelle), secteur permis, jamais contactée.
2) Contrôle d'une adresse avant l'envoi (forme, faute de frappe connue, domaine qui reçoit du courrier) :
     python3 briques.py adresse <adresse>...        ou        python3 briques.py adresse --json envoi14/D.json
       Limite : une boîte qui n'existe pas sur un domaine valide (cas du 11/12) ne peut pas être vue d'ici
       (le port 25 est fermé) ; seul le retour d'erreur après l'envoi la révèle.
3) Tableau de suivi par texte, par lot et par secteur :
     python3 briques.py suivi DEJA-CONTACTES.txt [--stop NE-PLUS-CONTACTER.txt] [--reponses REPONSES.txt]
       REPONSES.txt (privé, une ligne par réponse) : SIREN | date | interesse / question / refus
4) Date de purge (CNIL, référentiel « gestion des activités commerciales » : un prospect non client se conserve
   3 ans à compter de la collecte ou de son dernier contact ; lu sur cnil.fr le 11/12/2026) :
     python3 briques.py purge DEJA-CONTACTES.txt [--defaut 04/12/2026] [--aujourdhui JJ/MM/AAAA]
       La liste d'opposition (NE-PLUS-CONTACTER.txt) n'est pas purgée : elle sert à respecter les refus.
"""
import argparse
import collections
import html
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request

API = "https://recherche-entreprises.api.gouv.fr/search"

# Secteurs exclus par .claude/CLAUDE.md (codes d'activité de l'INSEE, par préfixe).
NAF_EXCLUS = {
    "56.30": "bar", "47.26": "tabac", "92.": "jeux d'argent", "11.0": "alcool", "47.25": "boissons",
    "86.": "santé", "47.73": "pharmacie", "47.74": "articles médicaux", "75.": "vétérinaire",
    "69.": "profession réglementée (droit, comptabilité)", "68.": "immobilier", "65.": "assurance",
    "66.": "assurance et finance", "64.": "crédit et finance", "46.34": "boissons (gros)", "71.11": "profession réglementée (architecte)",
    "71.12A": "profession réglementée (géomètre)", "25.40Z": "armurerie",
    # Codes de la NAF 2025, en vigueur au 1er janvier 2027 (insee.fr) : relevés le 29/12/2026 dans l'API officielle, 50 entreprises par code.
    "25.30Y": "armurerie", "47.92H": "intermédiaire de commerce (codé tabac jusqu'en 2026)",
}
# Nos métiers : ancien code -> code 2025 (celui de la grande majorité des entreprises relevées).
NAF_2025 = {"43.21A": "43.21G", "43.22A": "43.22G", "43.22B": "43.22H", "43.29A": "43.23Y", "43.31Z": "43.31Y", "43.32A": "43.32G", "43.32B": "43.32H",
            "43.34Z": "43.34G", "43.33Z": "43.33Y", "43.91A": "43.41G", "43.91B": "43.41H", "43.99A": "43.41J", "43.99C": "43.91Y", "41.20A": "41.00G",
            "41.20B": "41.00H", "31.09B": "31.00J", "16.23Z": "16.23Y", "10.71C": "10.71H", "10.71D": "10.71J", "10.13B": "10.13H", "47.22Z": "47.22Y",
            "45.20A": "95.31G", "56.10A": "56.11G", "56.10C": "56.11J"}


def codes_naf(e):
    """Codes d'activité d'une entreprise, ancienne et nouvelle nomenclature : l'API donne les deux, on ne sait pas lequel prendra la place de l'autre."""
    return [c for c in (e.get("activite_principale"), e.get("activite_principale_naf25")) if c]


def secteur_exclu(e):
    return next((v for c in codes_naf(e) for k, v in NAF_EXCLUS.items() if c.startswith(k)), None)

FAUTES = {
    "gmial.com": "gmail.com", "gmai.com": "gmail.com", "gmail.fr": "gmail.com", "gamil.com": "gmail.com",
    "hotmial.com": "hotmail.com", "hotmial.fr": "hotmail.fr", "hotmai.fr": "hotmail.fr",
    "orage.fr": "orange.fr", "ornage.fr": "orange.fr", "orange.com": "orange.fr",
    "wanadoo.com": "wanadoo.fr", "wandoo.fr": "wanadoo.fr", "yaho.fr": "yahoo.fr", "yahooo.fr": "yahoo.fr",
    "outlok.fr": "outlook.fr", "outlook.con": "outlook.com", "laposte.com": "laposte.net", "sfr.com": "sfr.fr",
    "free.com": "free.fr",
}
FORME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._%+-]*@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}$")

SECTEURS = [
    ("restauration", r"restau|pizz|brasserie|traiteur|creperie|bistro|table|resto|food|grill|burger|kebab|sushi|pho"),
    ("boulangerie", r"boulang|fournil|pain|patiss"),
    ("boucherie", r"boucher|charcut"),
    ("garage", r"garage|auto|carross|pneu|meca"),
    ("coiffure et beauté", r"coiff|beaute|esthet|barb"),
    ("bâtiment", r"macon|couv|toit|plomb|electri|menuis|peint|charpent|carrel|batiment|renov"),
    ("comptable", r"compta|expert"),
    ("association", r"association|commercants|union"),
]


def sans_accent(texte):
    return "".join(c for c in unicodedata.normalize("NFD", texte.lower()) if unicodedata.category(c) != "Mn")


# ---------- 1. Recherche ----------

def url_recherche(naf, dep, page=1):
    q = {"activite_principale": naf, "departement": dep, "etat_administratif": "A", "per_page": 25, "page": page}
    return API + "?" + urllib.parse.urlencode(q)


def lire_resultat(chemin):
    """Accepte la réponse de l'API, ou le fichier rendu par Firecrawl (clé rawHtml)."""
    d = json.load(open(chemin, encoding="utf-8"))
    if "results" in d:
        return d
    brut = html.unescape(d.get("rawHtml") or d.get("data", {}).get("rawHtml") or "")
    m = re.search(r"\{.*\}", brut, re.S)
    if not m:
        raise ValueError(f"{chemin} : aucune réponse de l'API dedans")
    return json.loads(m.group(0))


def siren_de(texte):
    return set(re.findall(r"(?<!\d)\d{9}(?!\d)", texte.replace(" ", "")) + re.findall(r"(?<!\d)\d{9}(?!\d)", texte))


def trier(resultats, texte_deja="", texte_stop=""):
    """Rend (gardées, compteur des raisons d'écart)."""
    connus = siren_de(texte_deja) | siren_de(texte_stop)
    noms = sans_accent(texte_deja + "\n" + texte_stop)
    gardees, ecarts, vus = [], collections.Counter(), set()
    for e in resultats:
        siren = e.get("siren", "")
        naf = e.get("activite_principale") or ""
        nom = e.get("nom_complet") or e.get("nom_raison_sociale") or ""
        opposition = e.get("opposition_diffusion_commerciale")
        if siren in vus:
            raison = "doublon"
        elif e.get("etat_administratif") != "A":
            raison = "fermée"
        elif opposition is not False:
            raison = "opposée à la prospection" if opposition else "opposition inconnue"
        elif e.get("statut_diffusion", "O") != "O":
            raison = "diffusion restreinte"
        elif str(e.get("nature_juridique", "")).startswith("1"):
            raison = "entreprise individuelle"
        elif secteur_exclu(e):
            raison = "secteur exclu"
        elif siren in connus or (len(nom) > 5 and sans_accent(nom) in noms):
            raison = "déjà contactée ou à ne plus contacter"
        else:
            raison = None
        vus.add(siren)
        if raison:
            ecarts[raison] += 1
            continue
        siege = e.get("siege") or {}
        gardees.append({
            "siren": siren, "nom": nom, "naf": naf, "creation": e.get("date_creation"),
            "forme": e.get("nature_juridique"), "commune": siege.get("libelle_commune"),
            "code_postal": siege.get("code_postal"), "enseignes": siege.get("liste_enseignes"),
            "dirigeants": [f"{d.get('prenoms', '')} {d.get('nom', '')}".strip() for d in e.get("dirigeants", [])
                           if d.get("type_dirigeant") == "personne physique"],
            "opposition_lue": False,
        })
    return gardees, ecarts


# ---------- 2. Adresse ----------

def mx_du_domaine(domaine, lire=None):
    """Liste des serveurs de courrier du domaine (DNS par HTTPS). None = lecture impossible."""
    lire = lire or _lire_dns
    try:
        rep = lire(domaine, "MX")
    except Exception:
        return None
    if rep.get("Status") == 3:
        return []
    mx = [a["data"].split()[-1] for a in rep.get("Answer", []) if a.get("type") == 15]
    return [m for m in mx if m != "."]


# Deux serveurs DNS publics au même format JSON : si le premier est coupé (relais réseau,
# constaté le 16/12/2026 pour cloudflare-dns.com), le second prend le relais.
SERVEURS_DNS = ("https://cloudflare-dns.com/dns-query?", "https://dns.google/resolve?")


def _lire_dns(domaine, genre):
    erreur = None
    for base in SERVEURS_DNS:
        u = base + urllib.parse.urlencode({"name": domaine, "type": genre})
        req = urllib.request.Request(u, headers={"accept": "application/dns-json"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.load(r)
        except Exception as e:  # serveur suivant
            erreur = e
    raise erreur


def controler_adresse(adresse, lire=None):
    """Rend (verdict, explication). verdict : 'OK', 'ALERTE' (ne pas envoyer) ou 'INCONNU' (à refaire)."""
    a = adresse.strip()
    if not FORME.match(a) or ".." in a:
        return "ALERTE", "forme invalide"
    domaine = a.rsplit("@", 1)[1].lower()
    if domaine in FAUTES:
        return "ALERTE", f"faute de frappe probable : {domaine} au lieu de {FAUTES[domaine]}"
    mx = mx_du_domaine(domaine, lire)
    if mx is None:
        return "INCONNU", "DNS illisible, à refaire"
    if not mx:
        return "ALERTE", f"le domaine {domaine} ne reçoit pas de courrier"
    return "OK", f"{domaine} reçoit du courrier ({len(mx)} serveur(s)) ; l'existence de la boîte n'est pas vérifiable d'ici"


INFO_RGPD = {"origine de l'adresse": r"adresse .{0,60}(trouvee|vient de|publiee)", "durée": r"\b(3|trois) ans",
             "droits": r"(acceder|acces)", "opposition": r"\bstop\b", "CNIL": r"\bcnil\b"}


def controler_texte(texte):
    """Information due dès le premier mail (RGPD art. 14, fiche 41 § 7). Rend la liste de ce qui manque (leçon du 22/12)."""
    t = re.sub(r"\s+", " ", sans_accent(texte))
    return [nom for nom, motif in INFO_RGPD.items() if not re.search(motif, t)]


# ---------- 3. Suivi ----------

def secteur_devine(description):
    d = sans_accent(description)
    for nom, motif in SECTEURS:
        if re.search(motif, d):
            return nom
    return "autre"


def texte_du_lot(lot):
    t = re.sub(r"^lot\s*\d+\s*", "", lot.strip(), flags=re.I).strip()
    return t or "premier texte"


def suivi(texte_deja, texte_stop="", texte_reponses=""):
    stops = {s for ligne in texte_stop.splitlines() if "STOP" in ligne.upper() for s in siren_de(ligne)}
    reponses = {}
    for ligne in texte_reponses.splitlines():
        p = [x.strip() for x in ligne.split("|")]
        if len(p) >= 3 and re.fullmatch(r"\d{9}", p[0]):
            reponses[p[0]] = sans_accent(p[2])
    lignes = []
    for ligne in texte_deja.splitlines():
        p = [x.strip() for x in ligne.split("|")]
        if ligne.startswith("#") or len(p) < 4:
            continue
        sirens = siren_de(p[1])
        siren = next(iter(sirens), "")
        lignes.append({
            "lot": re.match(r"(lot\s*\d+)?", p[2], re.I).group(0) or p[2], "texte": texte_du_lot(p[2]),
            "secteur": secteur_devine(p[1]), "date": p[3],
            "invalide": any("INVALIDE" in x.upper() or "REBOND" in x.upper() for x in p[4:]),
            "stop": siren in stops, "reponse": reponses.get(siren, ""),
        })
    return lignes


def tableau(lignes, cle):
    groupes = collections.OrderedDict()
    for l in lignes:
        g = groupes.setdefault(l[cle], collections.Counter())
        g["envoyés"] += 1
        g["revenus"] += l["invalide"]
        g["STOP"] += l["stop"]
        g["intéressés"] += l["reponse"].startswith("interess")
        g["autres réponses"] += bool(l["reponse"]) and not l["reponse"].startswith("interess")
    tetes = ["envoyés", "revenus", "STOP", "intéressés", "autres réponses"]
    sortie = [f"| {cle} | " + " | ".join(tetes) + " |", "|---|" + "---|" * len(tetes)]
    for nom, g in groupes.items():
        sortie.append(f"| {nom} | " + " | ".join(str(g[t]) for t in tetes) + " |")
    return "\n".join(sortie)


def purge(texte_deja, defaut, aujourdhui):
    """Rend (nombre de lignes, lignes à purger, première date de purge). Date d'une ligne = 4e colonne, sinon `defaut`."""
    import datetime

    def date(t):
        j, m, a = (int(x) for x in t.strip().split("/"))
        return datetime.date(a, m, j)

    def plus_3_ans(d):
        try:
            return d.replace(year=d.year + 3)
        except ValueError:                      # 29 février
            return d.replace(year=d.year + 3, day=28)

    jour, a_purger, echeances = date(aujourdhui), [], []
    for n, ligne in enumerate(texte_deja.splitlines(), 1):
        if not ligne.strip() or ligne.startswith("#"):
            continue
        p = [x.strip() for x in ligne.split("|")]
        try:
            d = date(p[3]) if len(p) >= 4 else date(defaut)
        except (ValueError, IndexError):
            d = date(defaut)
        fin = plus_3_ans(d)
        echeances.append(fin)
        if fin <= jour:
            a_purger.append(n)
    return len(echeances), a_purger, (min(echeances) if echeances else None)


def poser_signature(mail, image):
    """Met l'image de signature actuelle dans un mail préparé ; rend « à jour », « remplacée » ou « absente ».
    Seule la pièce « Signature-DIG16.png » change (29/12 : sept lots préparés portaient l'ancienne image)."""
    import base64
    voulu = base64.b64encode(image).decode()
    pieces = [p for p in mail.get("pieces") or [] if p.get("nom") == "Signature-DIG16.png"]
    if len(pieces) != 1:
        return "absente"
    if pieces[0]["base64"] == voulu:
        return "à jour"
    pieces[0]["base64"] = voulu
    return "remplacée"


def lire(chemin):
    return open(chemin, encoding="utf-8").read() if chemin else ""


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="commande", required=True)
    u = s.add_parser("url"); u.add_argument("--naf", required=True); u.add_argument("--dep", required=True)
    u.add_argument("--page", type=int, default=1)
    t = s.add_parser("trier"); t.add_argument("fichiers", nargs="+"); t.add_argument("--deja", required=True)
    t.add_argument("--stop", required=True); t.add_argument("--sortie", required=True)
    a = s.add_parser("adresse"); a.add_argument("adresses", nargs="*"); a.add_argument("--json", action="append", default=[])
    v = s.add_parser("suivi"); v.add_argument("deja"); v.add_argument("--stop"); v.add_argument("--reponses")
    i = s.add_parser("signature"); i.add_argument("fichiers", nargs="+"); i.add_argument("--image", required=True)
    g = s.add_parser("purge"); g.add_argument("deja"); g.add_argument("--defaut", default="04/12/2026")
    g.add_argument("--aujourdhui")
    o = p.parse_args(argv)

    if o.commande == "url":
        print(url_recherche(o.naf, o.dep, o.page))
        if o.naf in NAF_2025:
            print(f"Depuis le 01/01/2027, si cette adresse ne rend rien : {url_recherche(NAF_2025[o.naf], o.dep, o.page)}", file=sys.stderr)
    elif o.commande == "trier":
        resultats, total = [], 0
        for f in o.fichiers:
            d = lire_resultat(f)
            total = max(total, d.get("total_results", 0))
            resultats += d["results"]
        gardees, ecarts = trier(resultats, lire(o.deja), lire(o.stop))
        json.dump(gardees, open(o.sortie, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{len(resultats)} lues (sur {total} au total), {len(gardees)} gardées -> {o.sortie}")
        for raison, n in ecarts.most_common():
            print(f"  écartées, {raison} : {n}")
    elif o.commande == "adresse":
        adresses = list(o.adresses)
        pire = 0
        for f in o.json:
            d = json.load(open(f, encoding="utf-8"))
            adresses += d.get("a", [])
            manque = controler_texte(d.get("texte", ""))
            if manque:
                pire = 2
                print("ALERTE texte : information RGPD absente du mail (" + ", ".join(manque) + ") ; ne pas envoyer")
        for i, adr in enumerate(adresses, 1):
            verdict, pourquoi = controler_adresse(adr)
            pire = max(pire, {"OK": 0, "INCONNU": 1, "ALERTE": 2}[verdict])
            print(f"{verdict} adresse n° {i} : {pourquoi}")       # jamais l'adresse elle-même
        return pire
    elif o.commande == "signature":
        with open(o.image, "rb") as h:
            image = h.read()
        if not image.startswith(b"\x89PNG"):
            print("ALERTE : l'image de signature n'est pas un PNG")
            return 2
        bilan = collections.Counter()
        for f in o.fichiers:
            with open(f, encoding="utf-8") as h:
                d = json.load(h)
            etat = poser_signature(d, image)
            bilan[etat] += 1
            if etat == "remplacée":
                with open(f, "w", encoding="utf-8") as h:
                    json.dump(d, h, ensure_ascii=False)
        print("image de signature : " + ", ".join(f"{n} {k}" for k, n in bilan.items()))
        return 2 if bilan["absente"] else 0
    elif o.commande == "purge":
        import datetime
        jour = o.aujourdhui or datetime.date.today().strftime("%d/%m/%Y")
        total, a_purger, premiere = purge(lire(o.deja), o.defaut, jour)
        print(f"{total} contacts ; {len(a_purger)} à purger au {jour} (lignes {a_purger[:20]})")
        if premiere:
            print(f"première date de purge : {premiere.strftime('%d/%m/%Y')}")
        return 2 if a_purger else 0
    else:
        lignes = suivi(lire(o.deja), lire(o.stop), lire(o.reponses))
        print(f"{len(lignes)} mails suivis\n")
        for cle in ("texte", "secteur", "lot"):
            print(tableau(lignes, cle) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
