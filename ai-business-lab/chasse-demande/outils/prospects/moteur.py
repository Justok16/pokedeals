#!/usr/bin/env python3
"""Moteur de prospection : calendrier, contrôles du jour, envoi et bilan, en une seule commande par étape (29/12/2026).

Sert les objectifs « 200 mails » et « 10 réponses intéressées ». Autorisation permanente de l'utilisateur du 29/12/2026 :
« J'aimerais que tu t'occupes d'envoyer les mails de prospection à toutes les entreprises françaises que tu juges éligibles ».
Elle remplace le « envoie lot N » lot par lot ; elle ne lève AUCUN contrôle, ne permet ni relance, ni nouveau texte, ni nouveau prix.

Tout est privé : le dossier (variable DIG16_PRIVE, hors du dépôt) contient les mails, les listes et l'état. Rien ici.

  python3 -I outils/prospects/moteur.py importer                 lit mails/lotN-prepare-*.md et envoiN/*.json, relève l'état des noms cités
  python3 -I outils/prospects/moteur.py jour                     ce qui part aujourd'hui, avec la consigne du lot
  python3 -I outils/prospects/moteur.py controler --lot 21       contrôles automatiques (valables ce jour-là seulement)
  python3 -I outils/prospects/moteur.py attester --lot 21 --lettres ACD --page --gmail     ce que Claude a vérifié à l'écran
  python3 -I outils/prospects/moteur.py envoyer --lot 21 [--pour-de-vrai]                  essai à blanc sans ce mot
  python3 -I outils/prospects/moteur.py bilan                    compte par lot et avancée de l'objectif
  python3 -I outils/prospects/moteur.py carnet --sortie <hors dépôt>/carnet.html           carnet privé à lire sur téléphone

Un mail ne part que si, LE JOUR MÊME : API officielle lue avec ses deux témoins (active, non opposée), BODACC sans procédure
collective (témoin compris), listes privées vides, adresse valide, texte complet, noms de domaine cités inchangés depuis la
préparation, page et Gmail attestés à la main, jour ouvré, heures de bureau, moins de 10 mails partis, courrier en bonne santé.
Un contrôle non lu vaut un refus. Un mail « en cours » n'est jamais renvoyé tout seul : on vérifie d'abord la copie dans Gmail.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import glob
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import zoneinfo

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import briques  # noqa: E402
import domaines_sans_site as dns_public  # noqa: E402

DEPOT = os.path.normpath(os.path.join(ICI, "..", "..", "..", ".."))
PRIVE = os.environ.get("DIG16_PRIVE", "/tmp/claude-0/s/918619971127/scratchpad")
RELAIS = "https://dig16-courrier.justokseize.workers.dev"
API = "https://recherche-entreprises.api.gouv.fr/search?q="
BODACC = "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/records?"
TEMOIN_OPPOSE, TEMOIN_LIBRE, TEMOIN_COLLECTIVE = "988717096", "812629426", "949537351"
PAR_JOUR = 10                 # au plus, tous lots confondus (le relais refuse au-delà de 30)
RETOURS_MAX = 2               # adresses invalides tolérées sur les 20 derniers envois ; au-delà, tout s'arrête
OBJECTIF, ECHEANCE, PREMIER_LOT = 200, dt.date(2027, 3, 10), 12     # l'objectif est compté depuis le lot 12 (11/12/2026)
PARIS = zoneinfo.ZoneInfo("Europe/Paris")
OBLIGATOIRE = ["https://dig16.fr/le-projet/", "49 € par mois", "294 €", "690 €", "SIREN 131 256 091 RCS Angoulême", "STOP"]
# Adresse connue par le seul annuaire RGE (« oui annuaire », 29/12/2026) : adresse générale, au nom de domaine de l'entreprise, rien d'autre.
GENERALES = {"contact", "info", "infos", "accueil", "secretariat", "bureau", "entreprise"}
RETOUR = re.compile(r"undeliver|delivery (status|failure|has failed)|mail delivery|returned (mail|to sender)|non remis|échec de (la )?remise|mailer-daemon", re.I)


# ---------- Fichiers privés ----------

def chemin(*bouts):
    c = os.path.join(PRIVE, *bouts)
    if (os.path.abspath(c) + os.sep).startswith(DEPOT + os.sep):
        sys.exit("Refusé : données de prospects, le dossier privé doit rester hors du dépôt public.")
    return c


def charger(nom, defaut):
    try:
        with open(chemin("prospection", nom), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return defaut


def ranger(nom, contenu):
    os.makedirs(chemin("prospection"), exist_ok=True)
    cible = chemin("prospection", nom)
    with open(cible + ".tmp", "w", encoding="utf-8") as f:
        json.dump(contenu, f, ensure_ascii=False, indent=1)
    os.replace(cible + ".tmp", cible)


def texte_prive(nom):
    try:
        with open(chemin("prive", "mails", nom), encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None


# ---------- Lecture des lots préparés ----------

def lire_fiche(ligne):
    """« - A | SIREN | nom | ville | email | page » ou l'ancien ordre du lot 21 : on reconnaît chaque champ à sa forme."""
    p = [x.strip() for x in ligne.lstrip("- ").split("|")]
    if len(p) < 5 or not re.fullmatch(r"[A-Z]", p[0]):
        return None
    siren = next((x for x in p if re.fullmatch(r"\d{9}", x)), None)
    mail = next((x for x in p if re.fullmatch(r"[^\s@]+@[^\s@]+\.[a-z]{2,}", x, re.I)), None)
    ville = next((x for x in p if re.search(r"\((\d{2,3}|2[AB])\)$", x)), "")
    if not siren or not mail:
        return None
    nom = p[1] if p[1] != siren else p[2]
    page = p[p.index(mail) + 1] if p.index(mail) + 1 < len(p) else ""
    return dict(lettre=p[0], siren=siren, nom=re.sub(r"\s*\(.*", "", nom), ville=ville, mail=mail, page=page)


def noms_cites(texte):
    """Noms de domaine écrits dans le constat (avant la présentation), hors adresses email et hors dig16.fr."""
    debut = re.split(r"\n\s*Je (m'appelle|crée|peux)", texte)[0]
    vus = re.findall(r"(?<![@\w.-])((?:[a-z0-9-]+\.)+(?:fr|com|net|org|eu|pro|bzh))\b(?!@)", debut.lower())
    return sorted({re.sub(r"^www\.", "", d) for d in vus} - {"dig16.fr", "wix.com", "gmail.fr", "blog.google"} - dns_public.MESSAGERIES)


def empreinte(domaine, lire=None):
    """Ce que le DNS dit d'un nom : adresses, courrier et renvoi. None = illisible (à ne jamais prendre pour « rien »)."""
    lire = lire or dns_public.dns
    r = {"A": lire(domaine, "A"), "www": lire("www." + domaine, "A"), "MX": lire(domaine, "MX"), "TXT": lire(domaine, "TXT")}
    if any(v is None for v in r.values()):
        return None
    r["TXT"] = [t for t in r["TXT"] if re.match(r'"?\d\|', t)]
    return {k: sorted(v) for k, v in r.items()}


# ---------- Contrôles automatiques ----------

def lire_json(url, attendre=1.2):
    for essai in range(6):
        try:
            with urllib.request.urlopen(url, timeout=12) as r:
                return json.load(r)
        except (OSError, ValueError):
            time.sleep(attendre * (1 + essai))
    return None


def fiche_officielle(siren, lire=lire_json):
    r = lire(API + siren)
    if r is None:
        return None
    return next((x for x in r["results"] if x["siren"] == siren), {})


def procedure_collective(siren, lire=lire_json):
    q = urllib.parse.urlencode({"where": f'registre like "{siren}" and familleavis = "collective"', "limit": 5, "order_by": "dateparution desc"})
    r = lire(BODACC + q)
    if r is None:
        return None
    return [e["dateparution"] for e in r["results"]]


def temoins(lire=lire_json):
    """Les trois témoins doivent répondre juste, sinon aucun résultat du jour n'est cru."""
    a, b, c = fiche_officielle(TEMOIN_OPPOSE, lire), fiche_officielle(TEMOIN_LIBRE, lire), procedure_collective(TEMOIN_COLLECTIVE, lire)
    return bool(a) and a.get("opposition_diffusion_commerciale") is True and bool(b) and b.get("opposition_diffusion_commerciale") is False and bool(c)


def controler(fiche, mail, deja, stop, lire=lire_json, dns=None, adresse=briques.controler_adresse):
    """Liste de (contrôle, verdict, détail). Verdicts : OK, BLOQUE (jamais), A REVOIR (à regarder), NON LU (refaire)."""
    r = []
    o = fiche_officielle(fiche["siren"], lire)
    if o is None:
        r.append(("entreprise", "NON LU", "API officielle"))
    elif not o:
        r.append(("entreprise", "BLOQUE", "introuvable dans l'annuaire officiel"))
    else:
        r.append(("active", "OK" if o.get("etat_administratif") == "A" else "BLOQUE", o.get("etat_administratif") or "?"))
        opp = o.get("opposition_diffusion_commerciale")
        r.append(("opposition", {False: "OK", True: "BLOQUE"}.get(opp, "NON LU"), str(opp)))
        naf = o.get("activite_principale") or ""
        exclu = next((v for k, v in briques.NAF_EXCLUS.items() if naf.startswith(k)), None)
        r.append(("secteur", "BLOQUE" if exclu else "OK", exclu or naf))
    p = procedure_collective(fiche["siren"], lire)
    r.append(("BODACC", "NON LU" if p is None else "BLOQUE" if p else "OK", ", ".join(p or [])))
    a = fiche["mail"].lower()
    dom = a.rpartition("@")[2]
    for nom, texte in (("déjà contacté", deja), ("ne plus contacter", stop)):
        if not texte:
            r.append((nom, "NON LU", "liste privée absente"))
            continue
        bas = texte.lower()
        trouve = fiche["siren"] in bas.replace(" ", "") or a in bas or (dom not in dns_public.MESSAGERIES and "@" + dom in bas)
        r.append((nom, "BLOQUE" if trouve else "OK", ""))
    v, d = adresse(a)
    r.append(("adresse", {"OK": "OK", "ALERTE": "BLOQUE"}.get(v, "NON LU"), d))
    if (fiche.get("page") or "").lower().startswith("annuaire rge seul"):
        bon = a.partition("@")[0] in GENERALES and dom not in dns_public.MESSAGERIES
        r.append(("adresse générale", "OK" if bon else "BLOQUE", "" if bon else "l'accord du 29/12 ne couvre que contact@, info@, accueil@… au nom de l'entreprise"))
    if [x.lower() for x in mail["a"]] != [a]:
        r.append(("destinataire", "BLOQUE", "le fichier d'envoi n'a pas l'adresse de la fiche"))
    manque = [x for x in OBLIGATOIRE if x not in mail["texte"]] + briques.controler_texte(mail["texte"])
    r.append(("texte", "BLOQUE" if manque else "OK", "manque : " + ", ".join(manque) if manque else ""))
    noms = [x["nom"] for x in mail.get("pieces", [])]
    r.append(("signature", "OK" if "Signature-DIG16.png" in noms else "BLOQUE", ", ".join(noms)))
    for d, avant in (fiche.get("dns") or {}).items():
        apres = empreinte(d, dns)
        verdict = "NON LU" if apres is None else "OK" if apres == avant else "A REVOIR"
        r.append((f"nom {d}", verdict, "a changé depuis la préparation : ouvrir l'adresse" if verdict == "A REVOIR" else ""))
    return r


# ---------- Jour, santé du courrier, droit d'envoyer ----------

def paques(an):
    a, b, c = an % 19, an // 100, an % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    x = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * x) // 451
    return dt.date(an, (h + x - 7 * m + 114) // 31, (h + x - 7 * m + 114) % 31 + 1)


def ouvre(jour):
    p = paques(jour.year)
    fixes = {(1, 1), (5, 1), (5, 8), (7, 14), (8, 15), (11, 1), (11, 11), (12, 25)}
    mobiles = {p + dt.timedelta(n) for n in (1, 39, 50)}
    return jour.weekday() < 5 and (jour.month, jour.day) not in fixes and jour not in mobiles


def prospect(de, lignes):
    """Vrai si l'expéditeur est une adresse, ou un nom de domaine à elle, déjà démarchée."""
    m = re.search(r"[\w.+-]+@([\w.-]+)", de.lower())
    if not m:
        return False
    connues = [x.split("|")[0].strip().lower() for x in lignes]
    return m[0] in connues or (m[1] not in dns_public.MESSAGERIES and any(c.endswith("@" + m[1]) for c in connues))


def sante(deja, messages):
    """Rend la liste des raisons de tout arrêter (vide = courrier en bonne santé)."""
    lignes = [x for x in deja.splitlines() if x.count("|") >= 3 and not x.startswith("#")]
    invalides = sum("INVALIDE" in x.upper() for x in lignes[-20:])
    raisons = []
    if invalides > RETOURS_MAX:
        raisons.append(f"{invalides} adresses invalides sur les 20 derniers envois")
    for m in messages:
        objet, de = m.get("sujet") or "", m.get("de") or ""
        if re.match(r"\s*(re\s*:\s*)?stop\b", objet, re.I) or re.match(r"\s*stop\b", (m.get("texte") or ""), re.I):
            raisons.append(f"STOP reçu de {de} : l'inscrire dans NE-PLUS-CONTACTER.txt puis marquer « vu » (--vu {m.get('cle')})")
        elif RETOUR.search(objet + " " + de):
            raisons.append(f"retour d'erreur à traiter : {objet} (--vu {m.get('cle')} une fois noté INVALIDE)")
        elif prospect(de, lignes):
            raisons.append(f"réponse d'un prospect à lire et à montrer : {objet} (--vu {m.get('cle')} ensuite)")
    return raisons


def refus(cle, etat, jour, partis):
    """Raisons de ne pas envoyer ce mail maintenant."""
    e = etat.get(cle, {})
    if e.get("statut") in ("envoyé", "en cours", "retiré"):
        return [f"déjà « {e['statut']} »"]
    r = []
    auto, main_ = e.get("auto", {}), e.get("main", {})
    if auto.get("jour") != jour.isoformat():
        r.append("contrôles automatiques pas faits aujourd'hui")
    acceptes = set(main_.get("revus", [])) if main_.get("jour") == jour.isoformat() else set()
    r += [f"{n} : {v} {d}".strip() for n, v, d in auto.get("resultats", []) if v != "OK" and not (v == "A REVOIR" and n in acceptes)]
    if main_.get("jour") != jour.isoformat() or not main_.get("page"):
        r.append("page du prospect pas relue aujourd'hui")
    if main_.get("jour") != jour.isoformat() or not main_.get("gmail"):
        r.append("Gmail pas vérifié aujourd'hui")
    if partis >= PAR_JOUR:
        r.append(f"{PAR_JOUR} mails déjà partis aujourd'hui")
    return r


def relais(methode, route, corps=None):
    with open(chemin("prive", "courrier-api-cle.txt"), encoding="utf-8") as f:
        cle = f.read().strip()
    cmd = ["curl", "-s", "--max-time", "60", "-X", methode, "-K", "-", RELAIS + route]
    if corps:
        cmd += ["-H", "content-type: application/json", "--data-binary", "@" + corps]
    s = subprocess.run(cmd, input=f'header = "Authorization: Bearer {cle}"\n', capture_output=True, text=True).stdout
    try:
        return json.loads(s)
    except ValueError:
        return {"ok": False, "erreur": "réponse illisible du relais"}


def courrier_recu(depuis):
    mois = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    d, tout = f"{depuis.day}-{mois[depuis.month - 1]}-{depuis.year}", []
    for dossier, lettre in (("INBOX", "I"), ("INBOX.INBOX.Junk", "J")):
        suite = ""
        for _ in range(6):                       # le relais rend 10 messages à la fois
            r = relais("POST", f"/lire?depuis={d}&dossier={dossier}{suite}")
            if not r.get("ok"):
                return None
            tout += [{**m, "cle": f"{lettre}{m['uid']}"} for m in r["messages"]]
            if len(r["messages"]) < 10:
                break
            suite = f"&avant_uid={min(m['uid'] for m in r['messages'])}"
    return tout


# ---------- Commandes ----------

def fichiers_du_lot(n):
    for d in (f"envoi{n}-maquettes", f"envoi{n}-rgpd", f"envoi{n}"):      # la dernière version validée d'abord
        f = sorted(glob.glob(chemin(d, "[A-Z].json")))
        if f:
            return f
    return []


def cmd_importer(_):
    file, vus = charger("file.json", {}), {}
    executeur = cf.ThreadPoolExecutor(12)
    for f in sorted(glob.glob(chemin("mails", "lot*-prepare-*.md"))):
        n = re.search(r"/lot(\d+)-prepare", f)
        if not n or int(n[1]) < 21:             # les lots 1 à 20 sont partis avant le moteur
            continue
        n = int(n[1])
        with open(f, encoding="utf-8") as h:
            fiches = {x["lettre"]: x for x in map(lire_fiche, h) if x}
        for g in fichiers_du_lot(n):
            lettre, cle = os.path.basename(g)[0], f"{n}-{os.path.basename(g)[0]}"
            if lettre not in fiches:
                print("ALERTE", cle, ": fichier d'envoi sans fiche")
                continue
            with open(g, encoding="utf-8") as h:
                mail = json.load(h)
            x = {**fiches[lettre], "lot": n, "json": os.path.relpath(g, PRIVE), "sujet": mail["sujet"]}
            if x["mail"].lower() != mail["a"][0].lower():
                print("ALERTE", cle, ": adresse différente entre la fiche et le fichier d'envoi")
            for k in ("mail", "siren"):
                if x[k].lower() in vus:
                    print("ALERTE", cle, "doublon avec", vus[x[k].lower()])
                vus[x[k].lower()] = cle
            ancien = file.get(cle, {}).get("dns") or {}
            noms = noms_cites(mail["texte"])
            x["dns"] = dict(zip(noms, executeur.map(lambda d, a=ancien: a.get(d) or empreinte(d), noms)))
            if any(v is None for v in x["dns"].values()):
                print("ALERTE", cle, ": nom de domaine illisible, relancer l'import")
                x["dns"] = {d: v for d, v in x["dns"].items() if v is not None}
            file[cle] = x
    ranger("file.json", file)
    print(len(file), "mails en file,", len({x["lot"] for x in file.values()}), "lots,", sum(len(x["dns"]) for x in file.values()), "noms de domaine suivis")


def du_lot(n):
    return {k: x for k, x in charger("file.json", {}).items() if x["lot"] == n}


def cmd_jour(a):
    jour = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(PARIS).date()
    cal, file, etat = charger("calendrier.json", {}), charger("file.json", {}), charger("etat.json", {})
    n = cal.get(jour.isoformat())
    if n is None or not ouvre(jour):
        suite = sorted(d for d in cal if d > jour.isoformat())
        print(f"{jour:%d/%m/%Y} : aucun envoi prévu." + (f" Prochain : lot {cal[suite[0]]} le {suite[0]}." if suite else " Calendrier vide : préparer un lot."))
    else:
        print(f"{jour:%d/%m/%Y} : LOT {n}")
        for k, x in file.items():
            if x["lot"] == n:
                print(" ", k, etat.get(k, {}).get("statut", "prêt"), "|", x["nom"], "|", x["ville"], "|", x["mail"], "|", x["page"])
        try:
            with open(chemin("prospection", "consignes", f"{n}.md"), encoding="utf-8") as f:
                print("\nCONSIGNE DU LOT\n" + f.read())
        except FileNotFoundError:
            print("ALERTE : consigne du lot absente")
    for d, m in sorted(cal.items()):
        reste = [k for k, x in file.items() if x["lot"] == m and etat.get(k, {}).get("statut", "prêt") == "prêt"]
        if d < jour.isoformat() and reste:
            print(f"EN RETARD : lot {m} du {d}, {len(reste)} mail(s) pas partis ({', '.join(reste)}) : « reporter --lot {m} » ou les retirer.")
    devant = [d for d in cal if d >= jour.isoformat()]
    if len(devant) < 3:
        print(f"À PRÉVOIR : {len(devant)} lot(s) d'avance seulement, préparer le suivant.")


def cmd_reporter(a):
    """Déplace un lot au premier jour d'envoi libre (mardi à vendredi ouvré), aujourd'hui compris s'il est libre."""
    cal, jour = charger("calendrier.json", {}), dt.datetime.now(PARIS).date()
    cal = {d: n for d, n in cal.items() if n != a.lot}
    while not ouvre(jour) or jour.weekday() == 0 or jour.isoformat() in cal:
        jour += dt.timedelta(1)
    cal[jour.isoformat()] = a.lot
    ranger("calendrier.json", dict(sorted(cal.items())))
    print(f"lot {a.lot} : {jour:%d/%m/%Y}")


def cmd_controler(a):
    deja, stop = texte_prive("DEJA-CONTACTES.txt"), texte_prive("NE-PLUS-CONTACTER.txt")
    if not temoins():
        sys.exit("ALERTE : un témoin officiel répond mal ou ne répond pas ; ne rien conclure, recommencer plus tard.")
    etat, jour, lot = charger("etat.json", {}), dt.datetime.now(PARIS).date().isoformat(), du_lot(a.lot)

    def un(k):
        with open(chemin(lot[k]["json"]), encoding="utf-8") as f:
            return k, controler(lot[k], json.load(f), deja, stop)
    with cf.ThreadPoolExecutor(3) as ex:
        for k, r in ex.map(un, lot):
            mauvais = [x for x in r if x[1] != "OK"]
            print(k, lot[k]["nom"], ":", "tout est bon" if not mauvais else " ; ".join(f"{n} {v} {d}".strip() for n, v, d in mauvais))
            etat.setdefault(k, {})["auto"] = {"jour": jour, "resultats": r}
    ranger("etat.json", etat)


def cmd_attester(a):
    etat, jour = charger("etat.json", {}), dt.datetime.now(PARIS).date().isoformat()
    for l in a.lettres.upper():
        k = f"{a.lot}-{l}"
        if k not in du_lot(a.lot):
            sys.exit(f"{k} n'est pas dans la file.")
        e = etat.setdefault(k, {})
        if a.retirer:
            e.update(statut="retiré", motif=a.retirer)
            continue
        m = e.get("main", {}) if e.get("main", {}).get("jour") == jour else {"jour": jour}
        m.update({"page": m.get("page") or a.page, "gmail": m.get("gmail") or a.gmail, "revus": sorted(set(m.get("revus", []) + (a.revus or [])))})
        e["main"] = m
    ranger("etat.json", etat)
    print("noté")


def cmd_envoyer(a):
    maintenant = dt.datetime.now(PARIS)
    jour, etat, lot = maintenant.date(), charger("etat.json", {}), du_lot(a.lot)
    deja = texte_prive("DEJA-CONTACTES.txt")
    if not lot or deja is None:
        sys.exit("Lot ou liste privée introuvable : restaurer l'archive du Drive.")
    arret = [] if ouvre(jour) else ["jour non ouvré"]
    if not 8 <= maintenant.hour < 18:
        arret.append("hors des heures de bureau")
    prevu = charger("calendrier.json", {}).get(jour.isoformat())
    if prevu != a.lot:
        arret.append(f"le calendrier prévoit {'le lot ' + str(prevu) if prevu else 'rien'} aujourd'hui")
    vus = set(charger("vus.json", [])) | set(a.vu or [])
    ranger("vus.json", sorted(vus))
    recu = courrier_recu(jour - dt.timedelta(14))
    arret += ["courrier reçu illisible"] if recu is None else sante(deja, [m for m in recu if m.get("cle") not in vus])
    if arret:
        print("ARRÊT :", " ; ".join(arret))
        if a.pour_de_vrai:
            sys.exit(1)
    premier = True
    for k in sorted(lot):
        partis = sum(e.get("envoye_le") == jour.isoformat() for e in etat.values())
        r = refus(k, etat, jour, partis)
        if r:
            print("RETENU", k, lot[k]["nom"], ":", " ; ".join(r))
            continue
        if not a.pour_de_vrai:
            print("PARTIRAIT", k, lot[k]["nom"], lot[k]["mail"])
            continue
        if not premier:
            time.sleep(45)    # un mail toutes les 45 secondes : rythme d'une personne, pas d'un robot (10 mails ≈ 7 min : lancer en arrière-plan)
        premier = False
        etat.setdefault(k, {})["statut"] = "en cours"
        ranger("etat.json", etat)
        rep = relais("POST", "/envoyer", chemin(lot[k]["json"]))
        if not rep.get("ok"):
            etat[k]["erreur"] = rep.get("erreur")
            ranger("etat.json", etat)
            sys.exit(f"ARRÊT sur {k} : {rep.get('erreur')}. Vérifier la copie dans Gmail avant toute nouvelle tentative.")
        etat[k].update(statut="envoyé", envoye_le=jour.isoformat())
        ranger("etat.json", etat)
        with open(chemin("prive", "mails", "DEJA-CONTACTES.txt"), "a", encoding="utf-8") as f:
            f.write(f"{lot[k]['mail']} | {lot[k]['nom']} {lot[k]['ville']} ({lot[k]['siren']}) | lot {a.lot} texte présentation | {jour:%d/%m/%Y}\n")
        print("ENVOYÉ", k, lot[k]["nom"], rep.get("reponse_serveur", "")[:60])


def chiffres():
    file, etat, cal = charger("file.json", {}), charger("etat.json", {}), charger("calendrier.json", {})
    lignes = briques.suivi(texte_prive("DEJA-CONTACTES.txt") or "", texte_prive("NE-PLUS-CONTACTER.txt") or "", texte_prive("REPONSES.txt") or "")
    partis = [x for x in lignes if (m := re.match(r"lot\s*(\d+)", x["lot"], re.I)) and int(m[1]) >= PREMIER_LOT]
    attente = [k for k in file if etat.get(k, {}).get("statut", "prêt") == "prêt"]
    return dict(file=file, etat=etat, cal=cal, envoyes=len(partis), revenus=sum(x["invalide"] for x in partis), attente=len(attente),
                interesses=sum(x["reponse"].startswith("interess") for x in lignes))


def cmd_bilan(_):
    c = chiffres()
    print(f"Partis : {c['envoyes']} ; en attente : {c['attente']} ; total prévu : {c['envoyes'] + c['attente']} / {OBJECTIF} au {ECHEANCE:%d/%m/%Y}")
    print(f"Adresses invalides : {c['revenus']} ; réponses intéressées : {c['interesses']} / 10")
    for d, n in sorted(c["cal"].items()):
        ks = [k for k, x in c["file"].items() if x["lot"] == n]
        print(" ", d, "lot", n, ":", len(ks), "mails,", sum(c["etat"].get(k, {}).get("statut") == "envoyé" for k in ks), "partis")


JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def date_longue(j, majuscule=False):
    n = JOURS[j.weekday()]
    return f'{n.capitalize() if majuscule else n} <span class="nb">{j.day}</span> {MOIS[j.month - 1]}'


def joli(nom):
    """« AU CAFE VAGABOND » → « Au Cafe Vagabond » ; les sigles et les noms déjà soignés restent tels quels."""
    if nom != nom.upper() or len(nom) < 6:
        return nom
    return " ".join(m if "." in m or m in ("SARL", "EURL", "SAS", "SASU") or len(m) < 3 and i else m.capitalize() for i, m in enumerate(nom.split()))


def constat(fichier):
    """Premier paragraphe du mail, celui qui parle du prospect."""
    with open(fichier, encoding="utf-8") as f:
        p = [x.strip() for x in json.load(f)["texte"].split("\n\n")]
    return p[1] if len(p) > 1 else ""


def constats_partis():
    """Adresse email → constat, pour les mails déjà partis dont le fichier d'envoi existe encore."""
    r = {}
    for f in glob.glob(chemin("envoi[0-9]*", "[A-Z].json")):
        try:
            with open(f, encoding="utf-8") as h:
                r[json.load(h)["a"][0].lower()] = constat(f)
        except (KeyError, ValueError, IndexError):
            continue
    return r


def ligne_carnet(nom, ville, point="", etat="", cles=""):
    e = html.escape
    return (f'<li data-k="{e(cles)}"><b>{e(joli(nom))}</b><span>{e(ville)}</span>' + (f"<p>{e(point[:1].upper() + point[1:])}</p>" if point else "")
            + (f"<i>{e(etat)}</i>" if etat else "") + "</li>")


def deja_partis():
    """(date, nom, ville, mention, clés de recherche) pour chaque mail de prospection déjà parti, du plus récent au plus ancien."""
    r = []
    for l in (texte_prive("DEJA-CONTACTES.txt") or "").splitlines():
        p = [x.strip() for x in l.split("|")]
        if l.startswith("#") or len(p) < 4 or not p[2].lower().startswith("lot"):
            continue
        try:
            d = dt.datetime.strptime(p[3][:10], "%d/%m/%Y").date()
        except ValueError:
            continue
        ville = re.search(r"\(?([^()]*?),? \(?(\d{2,3}|2[AB])\)", p[1])
        nom = re.sub(r"\s*\(.*", "", p[1])
        mention = "Adresse invalide : le mail n'est pas arrivé" if "INVALIDE" in l.upper() else ""
        r.append((d, nom, f"{ville[1].strip()} ({ville[2]})" if ville and "(" in ville[0][:1] else "", mention, p[0] + " " + p[1]))
    return sorted(r, key=lambda x: (x[0].toordinal() * -1, x[1].lower()))


def cmd_carnet(a):
    import base64
    sortie = os.path.abspath(a.sortie)
    if (sortie + os.sep).startswith(DEPOT + os.sep):
        sys.exit("Refusé : le carnet contient des prospects, il reste hors du dépôt.")
    with open(os.path.join(ICI, "carnet_modele.html"), encoding="utf-8") as f:
        modele = f.read()
    racine = os.path.normpath(os.path.join(ICI, "..", ".."))

    def b64(*bouts):
        with open(os.path.join(racine, *bouts), "rb") as f:
            return base64.b64encode(f.read()).decode()
    polices = "".join(f'@font-face{{font-family:{n};font-weight:{p};font-style:{s};font-display:swap;src:url(data:font/woff2;base64,{b64("site-dig", "moteur", "polices", f)}) format("woff2")}}'
                      for n, p, s, f in (("Geist", "300 600", "normal", "04ce1a617b.woff2"), ('"Instrument Serif"', "400", "normal", "d65c264453.woff2"),
                                         ('"Instrument Serif"', "400", "italic", "253e49fe39.woff2")))
    c, blocs = chiffres(), []
    a_venir = sorted((dt.date.fromisoformat(d), n) for d, n in c["cal"].items())
    for j, n in a_venir:
        ks = sorted(k for k, x in c["file"].items() if x["lot"] == n and c["etat"].get(k, {}).get("statut", "prêt") != "envoyé")
        if not ks:
            continue
        lignes = "".join(ligne_carnet(x["nom"], x["ville"], constat(chemin(x["json"])), {"retiré": "Ne partira pas", "en cours": "Envoi à vérifier"}.get(c["etat"].get(k, {}).get("statut"), ""),
                                      x["mail"] + " " + x["siren"] + " " + x["sujet"]) for k in ks for x in [c["file"][k]])
        blocs.append((j, len(ks), f'<section class="jour"><header><h2>{date_longue(j, True)}</h2><small>{len(ks)} mails à 9 h 12</small></header><ul class="gens">{lignes}</ul></section>'))
    deja, groupes, dits = deja_partis(), {}, constats_partis()
    for d, *x in deja:
        groupes.setdefault(d, []).append(ligne_carnet(x[0], x[1], dits.get(x[3].split(" ")[0].lower(), ""), x[2], x[3]))
    partis = "".join(f'<section class="jour"><header><h3>{date_longue(d, True)}</h3><small>{len(g)} mails partis</small></header><ul class="gens">{"".join(g)}</ul></section>' for d, g in groupes.items())
    total = c["envoyes"] + c["attente"]
    prochain = f"Prochain départ : <b>{date_longue(blocs[0][0])}</b>, {blocs[0][1]} mails. Chaque entreprise est recontrôlée le matin même." if blocs else "Aucun départ prévu."
    for cle, val in {"POLICES": polices, "EMPREINTE": "data:image/svg+xml;base64," + b64("supports", "charte", "empreinte.svg"), "PROCHAIN": prochain,
                     "PARTIS": c["envoyes"], "ATTENTE": c["attente"], "TOTAL": total, "OBJECTIF": OBJECTIF, "RESTE": max(0, OBJECTIF - total),
                     "P_PARTIS": round(100 * min(c["envoyes"], OBJECTIF) / OBJECTIF, 1), "P_ATTENTE": round(100 * min(c["attente"], max(0, OBJECTIF - c["envoyes"])) / OBJECTIF, 1),
                     "MAJ": dt.datetime.now(PARIS).strftime("%d/%m/%Y"), "JOURS": "\n".join(b for _, _, b in blocs), "DEJA": f'<div class="partis">{partis}</div>' if partis else ""}.items():
        modele = modele.replace("{{" + cle + "}}", str(val))
    if re.search(r"\{\{[A-Z_]+\}\}", modele):
        sys.exit("Champ non rempli dans le modèle du carnet.")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(modele)
    print("carnet écrit :", sortie, "|", len(blocs), "départs à venir,", len(deja), "mails partis")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="commande", required=True)
    s.add_parser("importer").set_defaults(f=cmd_importer)
    j = s.add_parser("jour"); j.add_argument("--date"); j.set_defaults(f=cmd_jour)
    q = s.add_parser("reporter"); q.add_argument("--lot", type=int, required=True); q.set_defaults(f=cmd_reporter)
    c = s.add_parser("controler"); c.add_argument("--lot", type=int, required=True); c.set_defaults(f=cmd_controler)
    t = s.add_parser("attester"); t.add_argument("--lot", type=int, required=True); t.add_argument("--lettres", required=True)
    t.add_argument("--page", action="store_true"); t.add_argument("--gmail", action="store_true")
    t.add_argument("--revus", nargs="*", help="contrôles « A REVOIR » regardés et acceptés, par leur nom exact")
    t.add_argument("--retirer", metavar="MOTIF"); t.set_defaults(f=cmd_attester)
    v = s.add_parser("envoyer"); v.add_argument("--lot", type=int, required=True); v.add_argument("--pour-de-vrai", action="store_true")
    v.add_argument("--vu", nargs="*", help="messages reçus déjà traités (I123 = boîte, J45 = indésirables)"); v.set_defaults(f=cmd_envoyer)
    s.add_parser("bilan").set_defaults(f=cmd_bilan)
    k = s.add_parser("carnet"); k.add_argument("--sortie", required=True); k.set_defaults(f=cmd_carnet)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
