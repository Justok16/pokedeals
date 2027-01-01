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
  python3 -I outils/prospects/moteur.py mention --lot 37          ouvre, le matin même, la page citée par chaque mail « mention France Rénov' »
  python3 -I outils/prospects/moteur.py envoyer --lot 21 [--pour-de-vrai]                  essai à blanc sans ce mot
  python3 -I outils/prospects/moteur.py bilan                    compte par lot et avancée de l'objectif
  python3 -I outils/prospects/moteur.py carnet --sortie <hors dépôt>/carnet.html           carnet privé à lire sur téléphone

Un mail ne part que si, LE JOUR MÊME : API officielle lue avec ses deux témoins (active, non opposée), BODACC sans procédure
collective (témoin compris), listes privées vides, adresse valide, texte complet, noms de domaine cités inchangés depuis la
préparation, page et Gmail attestés à la main, jour ouvré, heures de bureau, moins de 10 mails partis, courrier en bonne santé.
Un contrôle non lu vaut un refus. Un mail « mention France Rénov' » (« Oui » du 01/01/2027) ne part que si sa page, rouverte le matin même,
propose toujours les travaux et n'a toujours pas la mention. Un mail « en cours » n'est jamais renvoyé tout seul : on vérifie d'abord la copie dans Gmail,
puis « attester --lettres A --parti » (il est bien parti) ou « --pas-parti » (il peut repartir).
Une seule commande à la fois (verrou). « arreter MOTIF » bloque tout envoi, même entre deux mails ; « reprendre » le lève.
Relecture critique du 29/12/2026 : 14 défauts prouvés puis corrigés, chacun avec son test.
"""
import argparse
import base64
import concurrent.futures as cf
import contextlib
import datetime as dt
import fcntl
import functools
import glob
import hashlib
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
PALIER, NOUVEAU_TEXTE = 40, 21    # bilan du 01/01/2027 : après 40 mails du nouveau texte (lot 21 et suivants) sans réponse intéressée, s'arrêter pour réfléchir
PARIS = zoneinfo.ZoneInfo("Europe/Paris")
print = functools.partial(print, flush=True)      # sortie visible tout de suite, même redirigée vers un fichier
OBLIGATOIRE = ["https://dig16.fr/le-projet/", "défiler avec le pouce", "49 € par mois", "294 €", "690 €", "SIREN 131 256 091 RCS Angoulême", "STOP"]
# Second texte (« Oui », 01/01/2027) : la page du prospect propose des travaux de rénovation sans le message officiel France Rénov'.
# Son lien le fait reconnaître. Il informe, il ne menace jamais ; « Ce matin » doit être vrai.
LIEN_MENTION = "https://dig16.fr/mention-france-renov/"
MENACE = re.compile(r"\bamendes?\b|infraction|sanction|dgccrf|illégal|hors[- ]la[- ]loi|poursuite|\bcontrôle|\brisqu|pénal", re.I)
OUVERTE = re.compile(r"Ce matin, j'ai ouvert votre page (https?://\S+?)\.?\s")
# Adresse connue par le seul annuaire RGE (« oui annuaire », 29/12/2026) : adresse générale, au nom de domaine de l'entreprise, rien d'autre.
GENERALES = {"contact", "info", "infos", "accueil", "secretariat", "bureau", "entreprise"}
RETOUR = re.compile(r"undeliver|delivery (status|failure|has failed)|mail delivery|returned (mail|to sender)|non[- ]?(remis|distribu)|échec de (la )?(remise|distribution)"
                    r"|pas pu être (remis|distribué)|mailer-daemon|postmaster@", re.I)
STOP_ = re.compile(r"\bstop\b|d[ée]s[- ]?(inscri|abonn)|\bretir(er|ez)\b|\bne (plus|pas) (me |nous )?(contacter|écrire|recevoir|solliciter)|unsubscribe", re.I)
# Refus du relais AVANT tout envoi (index.js) : le mail n'est pas parti, il peut repartir. Toute autre erreur reste « en cours ».
REFUS_CERTAIN = re.compile(r"plafond quotidien|JSON invalide|sujet et texte obligatoires|non encore saisi", re.I)
EXTENSIONS = "fr com net org eu pro bzh info shop site paris re online store biz io co app dev alsace corsica nc be ch lu me tv".split()


# ---------- Fichiers privés ----------

def chemin(*bouts):
    c = os.path.join(PRIVE, *bouts)
    if (os.path.realpath(c) + os.sep).startswith(os.path.realpath(DEPOT) + os.sep):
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


@contextlib.contextmanager
def verrou():
    """Une seule commande qui écrit à la fois : sinon un contrôle peut effacer un « envoyé », et un envoi relancé doubler les mails."""
    os.makedirs(chemin("prospection"), exist_ok=True)
    with open(chemin("prospection", ".verrou"), "w", encoding="utf-8") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            sys.exit("Une autre commande du moteur est en cours (un envoi dure environ 7 minutes) : attendre sa fin, ne rien relancer.")
        yield


def exiger_dossier():
    """Dossier vide ou à moitié restauré : on s'arrête au lieu de répondre « rien à envoyer »."""
    manque = [n for n in ("file.json", "calendrier.json", "etat.json") if not os.path.exists(chemin("prospection", n))]
    manque += [n for n in ("DEJA-CONTACTES.txt", "NE-PLUS-CONTACTER.txt") if not (texte_prive(n) or "").strip()]
    if manque:
        sys.exit("ALERTE : " + ", ".join(manque) + " absent(s) : restaurer la DERNIÈRE archive du Drive « Moteur de prospection (PRIVÉ) » avant tout.")


def inscrire(ligne):
    """Ajoute une ligne à DEJA-CONTACTES.txt, sans jamais la coller à la précédente."""
    c = chemin("prive", "mails", "DEJA-CONTACTES.txt")
    with open(c, "rb") as f:
        fin = f.read()[-1:]
    with open(c, "a", encoding="utf-8") as f:
        f.write(("" if fin in (b"", b"\n") else "\n") + ligne + "\n")
        f.flush()
        os.fsync(f.fileno())


def cachet(fiche):
    """Empreinte de ce qui part vraiment (fichier d'envoi et fiche) : un changement après le contrôle bloque l'envoi."""
    h = hashlib.sha256(json.dumps([fiche[k] for k in ("mail", "siren", "nom", "json")], ensure_ascii=False).encode())
    with open(chemin(fiche["json"]), "rb") as f:
        h.update(f.read())
    return h.hexdigest()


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


def genre(texte):
    """Lequel des deux textes validés : « mention » (01/01/2027) ou « présentation » (29/12/2026)."""
    return "mention" if LIEN_MENTION in texte else "présentation"


def page_ouverte(texte):
    """Adresse de la page que le mail « mention » dit avoir ouverte le matin même."""
    m = OUVERTE.search(texte)
    return m[1] if m else ""


def noms_cites(texte):
    """Noms de domaine écrits dans le constat (avant la présentation), hors adresses email et hors dig16.fr."""
    if genre(texte) == "mention":       # le site du prospect est connu et cité exprès : c'est la page elle-même qui est relue le jour même
        return []
    debut = re.split(r"\n\s*Je (m'appelle|crée|peux)", texte)[0]
    vus = re.findall(r"(?<![@\w.-])((?:[a-z0-9-]+\.)+(?:" + "|".join(EXTENSIONS) + r"))\b(?!@)", debut.lower())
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


def simple(texte):
    return re.sub(r"[^a-z0-9]+", " ", briques.sans_accent(texte)).strip()


def dans_liste(fiche, texte):
    """« BLOQUE » si le SIREN, l'adresse ou le nom de domaine y est, « A REVOIR » si seul le nom y est, sinon « OK »."""
    bas, a = texte.lower(), fiche["mail"].lower()
    dom = a.rpartition("@")[2]
    if fiche["siren"] in re.sub(r"[\s.]", "", bas) or a in bas or (dom not in dns_public.MESSAGERIES and "@" + dom in bas):
        return "BLOQUE"
    nom = re.sub(r"^(sarl|eurl|sasu|sas|ets|entreprise) | (sarl|eurl|sasu|sas)$", "", simple(fiche["nom"]))
    return "A REVOIR" if len(nom) > 5 and f" {nom} " in f" {simple(texte)} " else "OK"


def doublons(cle, file, etat):
    """Autres mails de la file pour la même entreprise (SIREN, adresse ou nom de domaine), sauf ceux retirés."""
    x = file[cle]
    d = lambda y: "" if (m := y["mail"].lower().rpartition("@")[2]) in dns_public.MESSAGERIES else m
    return [k for k, y in file.items() if k != cle and etat.get(k, {}).get("statut") != "retiré"
            and (y["siren"] == x["siren"] or y["mail"].lower() == x["mail"].lower() or (d(x) and d(x) == d(y)))]


def signature_attendue():
    try:
        with open(chemin("prive", "Signature-DIG16.png"), "rb") as f:
            return f.read()
    except FileNotFoundError:
        return b""


def pieces_mauvaises(pieces, signature):
    """Raisons de refuser les pièces jointes : signature absente, vide ou ancienne ; image vide ou illisible."""
    r, contenu = [], {}
    for x in pieces:
        try:
            contenu[x["nom"]] = base64.b64decode(x["base64"], validate=True)
        except (KeyError, ValueError):
            contenu[x["nom"]] = b""
    if "Signature-DIG16.png" not in contenu:
        r.append("Signature-DIG16.png absente")
    elif not signature or contenu["Signature-DIG16.png"] != signature:
        r.append("la signature jointe n'est pas l'image actuelle")
    r += [f"{n} vide ou illisible" for n, c in contenu.items() if len(c) < 1000 or not c.startswith((b"\x89PNG", b"\xff\xd8\xff", b"%PDF"))]
    return r


def controler(fiche, mail, deja, stop, lire=lire_json, dns=None, adresse=briques.controler_adresse, signature=None):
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
        naf, exclu = " / ".join(briques.codes_naf(o)), briques.secteur_exclu(o)
        r.append(("secteur", "BLOQUE" if exclu else "OK" if naf else "NON LU", exclu or naf))
        restreinte = o.get("statut_diffusion", "O") != "O"
        seule = str(o.get("nature_juridique") or "").startswith("1")
        r.append(("société", "BLOQUE" if restreinte or seule else "OK", "diffusion restreinte" if restreinte else "entreprise individuelle" if seule else ""))
    p = procedure_collective(fiche["siren"], lire)
    r.append(("BODACC", "NON LU" if p is None else "BLOQUE" if p else "OK", ", ".join(p or [])))
    a = fiche["mail"].lower()
    dom = a.rpartition("@")[2]
    for nom, texte in (("déjà contacté", deja), ("ne plus contacter", stop)):
        v = dans_liste(fiche, texte or "")
        if v == "OK" and not re.search(r"\d{9}", re.sub(r"[\s.]", "", texte or "")):
            r.append((nom, "NON LU", "liste privée absente ou vide"))
            continue
        r.append((nom, v, "même nom dans la liste : regarder si c'est la même entreprise" if v == "A REVOIR" else ""))
    v, d = adresse(a)
    r.append(("adresse", {"OK": "OK", "ALERTE": "BLOQUE"}.get(v, "NON LU"), d))
    page = (fiche.get("page") or "").lower()
    lue = re.search(r"\b[a-z0-9-]+\.[a-z]{2,}\b", page.replace(a, "")) or "page facebook" in page
    r.append(("origine", "OK" if lue or page == "annuaire rge seul" else "BLOQUE", "" if lue or page == "annuaire rge seul" else "page où l'adresse est publiée : absente ou pas claire"))
    if not lue:
        if "annuaire officiel" not in mail["texte"].lower():
            r.append(("origine écrite", "BLOQUE", "le mail doit dire que l'adresse vient de l'annuaire officiel"))
        bon = a.partition("@")[0] in GENERALES and dom not in dns_public.MESSAGERIES
        r.append(("adresse générale", "OK" if bon else "BLOQUE", "" if bon else "l'accord du 29/12 ne couvre que contact@, info@, accueil@… au nom de l'entreprise"))
    if [x.lower() for x in mail["a"]] != [a]:
        r.append(("destinataire", "BLOQUE", "le fichier d'envoi n'a pas l'adresse de la fiche"))
    manque = [x for x in OBLIGATOIRE if x not in mail["texte"]] + briques.controler_texte(mail["texte"])
    r.append(("texte", "BLOQUE" if manque else "OK", "manque : " + ", ".join(manque) if manque else ""))
    if not (mail.get("sujet") or "").strip() or re.search(r"[{}]|\bXXX|À COMPLÉTER", mail["texte"] + (mail.get("sujet") or "")):
        r.append(("champs", "BLOQUE", "objet vide, ou champ du modèle non rempli"))
    if genre(mail["texte"]) == "mention":
        trop, sans = MENACE.search(mail["texte"]), not page_ouverte(mail["texte"])
        r.append(("texte mention", "BLOQUE" if trop or sans else "OK", f"mot interdit : {trop[0]}" if trop else "la page ouverte le matin n'est pas citée" if sans else ""))
    mauvaises = pieces_mauvaises(mail.get("pieces", []), signature_attendue() if signature is None else signature)
    r.append(("signature", "BLOQUE" if mauvaises else "OK", " ; ".join(mauvaises)))
    for d, avant in (fiche.get("dns") or {}).items():
        apres = empreinte(d, dns) if avant else None
        verdict = "NON LU" if apres is None else "OK" if apres == avant else "A REVOIR"
        r.append((f"nom {d}", verdict, "a changé depuis la préparation : ouvrir l'adresse" if verdict == "A REVOIR" else "" if avant else "état de départ jamais lu : relancer l'import"))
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
    connues = re.findall(r"[\w.+-]+@[\w.-]+\w", "\n".join(lignes).lower())
    return m[0] in connues or (m[1] not in dns_public.MESSAGERIES and any(c.endswith("@" + m[1]) for c in connues))


def adresse_de(de):
    m = re.search(r"[\w.+-]+@[\w.-]+\w", (de or "").lower())
    return m[0] if m else ""


VIDE = " [texte vide ou trop gros : lire l'original dans la boîte contact@ (Outlook), car la copie Gmail est vide aussi]"


def sante(deja, messages, stop="", connus=(), vus=()):
    """Raisons de tout arrêter (vide = courrier en bonne santé). Tout message pas encore lu arrête, sauf d'un expéditeur
    automatique de la liste privée « expediteurs-connus.txt ». Un STOP marqué « vu » mais jamais inscrit arrête encore."""
    lignes = [x for x in deja.splitlines() if x.count("|") >= 3 and not x.startswith("#")]
    invalides = sum("INVALIDE" in x.upper() for x in lignes[-20:])
    raisons = []
    if invalides > RETOURS_MAX:
        raisons.append(f"{invalides} adresses invalides sur les 20 derniers envois")
    for m in messages:
        objet, de, texte, cle = m.get("sujet") or "", m.get("de") or "", m.get("texte") or "", m.get("cle")
        a = adresse_de(de)
        if a and any(a.endswith(("@" + c, "." + c)) for c in connus):
            continue
        # Le message cité en dessous de la réponse contient NOTRE « répondez STOP » : on ne lit que ce que la personne a écrit.
        ecrit = re.split(r"\n\s*>|\nLe .{5,120} a écrit|\n-{3,}|\n_{5,}|\nDe\s*:|\nFrom:", "\n" + texte)[0]
        arret, retour = bool(STOP_.search(objet) or STOP_.search(ecrit)), bool(RETOUR.search(objet + " " + de))
        if arret and not retour and (not a or a not in stop.lower()):
            raisons.append(f"STOP reçu de {de} : inscrire cette adresse ET celle du prospect dans NE-PLUS-CONTACTER.txt, puis --vu {cle}")
        elif cle in vus:
            continue
        elif retour:
            raisons.append(f"retour d'erreur à traiter : {objet} (--vu {cle} une fois noté INVALIDE)")
        elif prospect(de, lignes):
            raisons.append(f"réponse d'un prospect à lire et à montrer : {objet}{'' if texte.strip() else VIDE} (--vu {cle} ensuite)")
        else:
            raisons.append(f"message à lire (expéditeur inconnu, peut-être un prospect qui répond d'une autre adresse) : {objet or 'sans objet'}{'' if texte.strip() else VIDE} (--vu {cle} ensuite)")
    return raisons


def partis_le(jour, etat):
    """Mails partis ce jour-là, « en cours » compris : un envoi au résultat inconnu compte dans la limite."""
    return sum(e.get("envoye_le") == jour.isoformat() or (e.get("statut") == "en cours" and e.get("tente_le", jour.isoformat()) == jour.isoformat()) for e in etat.values())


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
        for _ in range(40):                      # le relais rend 10 messages à la fois
            r = relais("POST", f"/lire?depuis={d}&dossier={dossier}{suite}")
            if not r.get("ok"):
                return None
            tout += [{**m, "cle": f"{lettre}{m['uid']}"} for m in r["messages"]]
            if len(r["messages"]) < 10:
                break
            suite = f"&avant_uid={min(m['uid'] for m in r['messages'])}"
        else:
            return None                          # plus de 400 messages : pas tout lu, donc rien de sûr
    return tout


def expediteurs_connus():
    try:
        with open(chemin("prospection", "expediteurs-connus.txt"), encoding="utf-8") as f:
            return [x.strip().lower() for x in f if x.strip() and not x.startswith("#")]
    except FileNotFoundError:
        return []


def deja_au_journal(sujet):
    """Le relais garde ses 30 dernières actions : preuve d'envoi indépendante de nos fichiers (les objets sont tous différents). None = illisible."""
    j = relais("GET", "/journal")
    return any(x.get("type") == "envoi" and f"« {sujet[:60]} »" in (x.get("detail") or "") for x in j["journal"]) if j.get("ok") else None


def mention_refusee(lu, page):
    """Raison de ne pas envoyer un mail « mention » : page pas rouverte ce matin, message apparu, travaux disparus."""
    jour = dt.datetime.now(PARIS).date().isoformat()
    if lu.get("jour") != jour or lu.get("page") != page:
        return "page du prospect pas rouverte aujourd'hui : lancer « mention »"
    if lu.get("heure", 24) >= 12:
        return "page ouverte après midi alors que le mail dit « ce matin » : recommencer demain matin"
    return "" if lu.get("verdict") == "absente" else f"la page a changé (« {lu.get('verdict')} ») : retirer ce mail"


def verifier_juste_avant(cle, lot, file, etat):
    """Dernier regard, mail par mail : rien n'a changé depuis le contrôle, listes relues, pas d'arrêt demandé."""
    x, r = lot[cle], []
    if os.path.exists(chemin("prospection", "ARRET")):
        return ["arrêt demandé (« reprendre » pour le lever)"]
    if not 8 <= dt.datetime.now(PARIS).hour < 18:
        r.append("hors des heures de bureau")
    try:
        if etat.get(cle, {}).get("auto", {}).get("cachet") != cachet(x):
            r.append("la fiche ou le fichier d'envoi a changé depuis le contrôle : relancer « controler »")
        with open(chemin(x["json"]), encoding="utf-8") as f:
            m = json.load(f)
        if genre(m["texte"]) == "mention" and (raison := mention_refusee(etat.get(cle, {}).get("mention", {}), page_ouverte(m["texte"]))):
            r.append(raison)
        au_journal = deja_au_journal(m["sujet"])
        if au_journal is not False:
            r.append("journal du relais illisible" if au_journal is None else "un mail avec cet objet est déjà parti (journal du relais) : vérifier dans Gmail, puis « attester --parti »")
    except (OSError, ValueError, KeyError):
        r.append("fichier d'envoi illisible")
    acceptes = etat.get(cle, {}).get("main", {}).get("revus", [])
    for nom, liste in (("déjà contacté", "DEJA-CONTACTES.txt"), ("ne plus contacter", "NE-PLUS-CONTACTER.txt")):
        v = dans_liste(x, texte_prive(liste) or "") if texte_prive(liste) else "NON LU"
        if v != "OK" and not (v == "A REVOIR" and nom in acceptes):
            r.append(f"{nom} : {v}")
    d = doublons(cle, file, etat)
    if d:
        r.append("même entreprise que " + ", ".join(d))
    return r


# ---------- Commandes ----------

def fichiers_du_lot(n):
    for d in (f"envoi{n}-maquettes", f"envoi{n}-rgpd", f"envoi{n}"):      # la dernière version validée d'abord
        f = sorted(glob.glob(chemin(d, "[A-Z].json")))
        if f:
            return f
    return []


def cmd_importer(_):
    file, vus, etat, trouves, alertes = charger("file.json", {}), {}, charger("etat.json", {}), set(), 0

    def alerte(*x):
        nonlocal alertes
        alertes += 1
        print("ALERTE", *x)
    executeur = cf.ThreadPoolExecutor(12)
    for f in sorted(glob.glob(chemin("mails", "lot*-prepare-*.md"))):
        n = re.search(r"/lot(\d+)-prepare", f)
        if not n or int(n[1]) < 21:             # les lots 1 à 20 sont partis avant le moteur
            continue
        n = int(n[1])
        with open(f, encoding="utf-8") as h:
            fiches = {x["lettre"]: x for x in map(lire_fiche, h) if x}
        fichiers = fichiers_du_lot(n)
        for l in sorted(set(fiches) - {os.path.basename(g)[0] for g in fichiers}):
            alerte(f"{n}-{l}", ": fiche sans fichier d'envoi")
        for g in fichiers:
            lettre, cle = os.path.basename(g)[0], f"{n}-{os.path.basename(g)[0]}"
            if lettre not in fiches:
                alerte(cle, ": fichier d'envoi sans fiche")
                continue
            with open(g, encoding="utf-8") as h:
                mail = json.load(h)
            x = {**fiches[lettre], "lot": n, "json": os.path.relpath(g, PRIVE), "sujet": mail["sujet"], "texte": genre(mail["texte"])}
            if x["mail"].lower() != mail["a"][0].lower():
                alerte(cle, ": adresse différente entre la fiche et le fichier d'envoi")
            for k in ("mail", "siren"):
                if x[k].lower() in vus:
                    alerte(cle, "doublon avec", vus[x[k].lower()], ": retirer l'un des deux, le contrôle bloque les deux")
                vus[x[k].lower()] = cle
            ancien = file.get(cle, {}).get("dns") or {}
            noms = noms_cites(mail["texte"])
            x["dns"] = dict(zip(noms, executeur.map(lambda d, a=ancien: a.get(d) or empreinte(d), noms)))
            if any(v is None for v in x["dns"].values()):
                alerte(cle, ": nom de domaine illisible, relancer l'import")
            trouves.add(cle)
            if etat.get(cle, {}).get("statut") not in ("envoyé", "en cours"):     # ce qui est parti ne change plus
                file[cle] = x
    for cle in [k for k in file if k not in trouves and etat.get(k, {}).get("statut") not in ("envoyé", "en cours")]:
        alerte(cle, ": fiche ou fichier disparu, enlevé de la file")
        del file[cle]
    ranger("file.json", file)
    print(len(file), "mails en file,", len({x["lot"] for x in file.values()}), "lots,", sum(len(x["dns"]) for x in file.values()), "noms de domaine suivis,", alertes, "alerte(s)")


def lots_du(cal, jour):
    """Lots prévus ce jour-là : un numéro, ou une liste (deux petits lots le même jour, 10 mails au plus en tout)."""
    v = cal.get(jour)
    return [] if v is None else v if isinstance(v, list) else [v]


def departs(cal):
    """(jour, lot) dans l'ordre, un par lot."""
    return [(d, n) for d in sorted(cal) for n in lots_du(cal, d)]


def du_lot(n):
    return {k: x for k, x in charger("file.json", {}).items() if x["lot"] == n}


def en_cours(file, etat):
    """À montrer partout : un « en cours » oublié est un mail peut-être parti, inscrit nulle part."""
    for k, e in etat.items():
        if e.get("statut") == "en cours":
            print(f"À RÉGLER : {k} {file.get(k, {}).get('nom', '')} « en cours » depuis le {e.get('tente_le', '?')} ({e.get('erreur') or 'sans réponse'}) : chercher la copie dans Gmail, puis attester --parti ou --pas-parti")


def palier(file, etat, reponses):
    """Une entreprise écrite ne l'est plus jamais : ne pas user toute la liste avec un texte qui ne donne rien.
    `reponses` : numéros de lot des réponses intéressées. Rend la phrase à afficher, ou rien."""
    mention = {x["lot"] for x in file.values() if x.get("texte") == "mention"}        # autre texte, compté à part (« bilan »)
    n = sum(e.get("statut") == "envoyé" and file.get(k, {}).get("lot", 0) >= NOUVEAU_TEXTE and file[k]["lot"] not in mention for k, e in etat.items())
    if n < PALIER or any(x >= NOUVEAU_TEXTE and x not in mention for x in reponses):
        return ""
    return (f"PALIER ATTEINT : {n} mails du nouveau texte partis, aucune réponse intéressée. Avant le lot suivant : le dire à l'utilisateur, "
            "lui montrer un autre texte ou une autre cible, et garder les mails restants en réserve (« reporter »).")


def lots_interesses():
    lignes = briques.suivi(texte_prive("DEJA-CONTACTES.txt") or "", texte_prive("NE-PLUS-CONTACTER.txt") or "", texte_prive("REPONSES.txt") or "")
    return [int(m[1]) for x in lignes if x["reponse"].startswith("interess") and (m := re.match(r"lot\s*(\d+)", x["lot"], re.I))]


def cmd_jour(a):
    exiger_dossier()
    jour = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(PARIS).date()
    cal, file, etat = charger("calendrier.json", {}), charger("file.json", {}), charger("etat.json", {})
    prevus = lots_du(cal, jour.isoformat()) if ouvre(jour) else []
    if not prevus:
        suite = [x for x in departs(cal) if x[0] > jour.isoformat()]
        print(f"{jour:%d/%m/%Y} : aucun envoi prévu." + (f" Prochain : lot {suite[0][1]} le {suite[0][0]}." if suite else " Calendrier vide : préparer un lot."))
    for n in prevus:
        print(f"{jour:%d/%m/%Y} : LOT {n}" + (f" (texte « mention France Rénov' » : « mention --lot {n} » avant midi)" if any(x.get("texte") == "mention" for x in file.values() if x["lot"] == n) else ""))
        for k, x in file.items():
            if x["lot"] == n:
                print(" ", k, etat.get(k, {}).get("statut", "prêt"), "|", x["nom"], "|", x["ville"], "|", x["mail"], "|", x["page"])
        try:
            with open(chemin("prospection", "consignes", f"{n}.md"), encoding="utf-8") as f:
                print("\nCONSIGNE DU LOT\n" + f.read())
        except FileNotFoundError:
            print("ALERTE : consigne du lot absente")
    en_cours(file, etat)
    if os.path.exists(chemin("prospection", "ARRET")):
        print("ARRÊT DEMANDÉ : aucun envoi tant que « reprendre » n'est pas lancé.")
    if p := palier(file, etat, lots_interesses()):
        print(p)
    for d, m in departs(cal):
        reste = [k for k, x in file.items() if x["lot"] == m and etat.get(k, {}).get("statut", "prêt") == "prêt"]
        if d < jour.isoformat() and reste:
            print(f"EN RETARD : lot {m} du {d}, {len(reste)} mail(s) pas partis ({', '.join(reste)}) : « reporter --lot {m} » ou les retirer.")
    devant = [d for d in cal if d >= jour.isoformat()]
    if len(devant) < 3:
        print(f"À PRÉVOIR : {len(devant)} lot(s) d'avance seulement, préparer le suivant.")


def cmd_reporter(a):
    """Déplace un lot au premier jour d'envoi libre (mardi à vendredi ouvré), aujourd'hui compris s'il est libre."""
    cal, maintenant = charger("calendrier.json", {}), dt.datetime.now(PARIS)
    if not du_lot(a.lot):
        sys.exit(f"Lot {a.lot} absent de la file.")
    jour = maintenant.date() + dt.timedelta(maintenant.hour >= 17)      # trop tard pour finir avant 18 h : demain
    cal = {d: r[0] if len(r) == 1 else r for d in cal if (r := [n for n in lots_du(cal, d) if n != a.lot])}
    while not ouvre(jour) or jour.weekday() == 0 or jour.isoformat() in cal:
        jour += dt.timedelta(1)
    cal[jour.isoformat()] = a.lot
    ranger("calendrier.json", dict(sorted(cal.items())))
    print(f"lot {a.lot} : {jour:%d/%m/%Y}")


def cmd_controler(a):
    exiger_dossier()
    deja, stop = texte_prive("DEJA-CONTACTES.txt"), texte_prive("NE-PLUS-CONTACTER.txt")
    if TEMOIN_OPPOSE not in stop:
        sys.exit("ALERTE : le témoin n'est pas dans NE-PLUS-CONTACTER.txt : liste ancienne ou incomplète, restaurer la dernière archive.")
    if not temoins():
        sys.exit("ALERTE : un témoin officiel répond mal ou ne répond pas ; ne rien conclure, recommencer plus tard.")
    etat, jour, file, lot = charger("etat.json", {}), dt.datetime.now(PARIS).date().isoformat(), charger("file.json", {}), du_lot(a.lot)
    if not lot:
        sys.exit(f"Lot {a.lot} absent de la file.")
    lot = {k: x for k, x in lot.items() if etat.get(k, {}).get("statut") not in ("envoyé", "en cours", "retiré")}
    if not lot:
        print("Rien à contrôler : tous les mails de ce lot sont partis, en cours ou retirés.")

    def un(k):
        avant = cachet(lot[k])
        with open(chemin(lot[k]["json"]), encoding="utf-8") as f:
            r = controler(lot[k], json.load(f), deja, stop)
        d = doublons(k, file, etat)
        return k, avant, r + [("doublon", "BLOQUE" if d else "OK", ", ".join(d))]
    with cf.ThreadPoolExecutor(3) as ex:
        for k, avant, r in ex.map(un, lot):
            mauvais = [x for x in r if x[1] != "OK"]
            print(k, lot[k]["nom"], ":", "tout est bon" if not mauvais else " ; ".join(f"{n} {v} {d}".strip() for n, v, d in mauvais))
            etat.setdefault(k, {})["auto"] = {"jour": jour, "resultats": r, "cachet": avant}
    ranger("etat.json", etat)


def lire_pages(pages, html=""):
    """{lettre: adresse} → ce que dit chaque page, ouverte comme sur un téléphone (outils/mention_renov/lire_page.js)."""
    script = os.path.join(ICI, "..", "mention_renov", "lire_page.js")
    c = ["node", script, chemin("prospection", "pages")] + [f"{l}={u}" for l, u in pages.items()] + (["--html", html] if html else [])
    r = subprocess.run(c, capture_output=True, text=True, timeout=60 + 30 * len(pages))
    try:
        return json.loads(r.stdout)
    except ValueError:
        sys.exit("Pages illisibles : " + (r.stderr or "").strip()[-300:])


def cmd_mention(a):
    """Le matin de l'envoi : rouvre la page citée par chaque mail « mention » et note ce qu'elle dit."""
    exiger_dossier()
    etat, maintenant, pages = charger("etat.json", {}), dt.datetime.now(PARIS), {}
    lot = {k: x for k, x in du_lot(a.lot).items() if etat.get(k, {}).get("statut") not in ("envoyé", "en cours", "retiré")}
    for k, x in lot.items():
        with open(chemin(x["json"]), encoding="utf-8") as f:
            if u := page_ouverte(json.load(f)["texte"]):
                pages[x["lettre"]] = u
    if not pages:
        sys.exit(f"Lot {a.lot} : aucun mail « mention » à relire.")
    for l, v in lire_pages(pages, a.html or "").items():
        k = f"{a.lot}-{l}"
        etat.setdefault(k, {})["mention"] = {"jour": maintenant.date().isoformat(), "heure": maintenant.hour, "page": pages[l], "verdict": v["verdict"], "travaux": v.get("travaux", [])}
        adresse = lot[k]["mail"].lower() in v.get("courriels", [])
        print(k, lot[k]["nom"], ":", "ENCORE VRAI" if v["verdict"] == "absente" else f"À RETIRER OU À REVOIR (« {v['verdict']} »)", "| travaux lus :", ", ".join(v.get("travaux", [])) or "aucun",
              "| adresse", "visible" if adresse else "pas sur cette page", "|", v.get("capture") or v.get("erreur", ""))
    ranger("etat.json", etat)
    print("Regarder chaque capture (une bannière peut être une image sans nom) et comparer les travaux cités par le mail, puis « attester --page ».")


def cmd_attester(a):
    etat, jour = charger("etat.json", {}), dt.datetime.now(PARIS).date().isoformat()
    lot = du_lot(a.lot)
    for l in a.lettres.upper():
        k = f"{a.lot}-{l}"
        if k not in lot:
            sys.exit(f"{k} n'est pas dans la file.")
        e = etat.setdefault(k, {})
        if a.parti or a.pas_parti:
            if e.get("statut") != "en cours":
                sys.exit(f"{k} n'est pas « en cours » (statut : {e.get('statut', 'prêt')}).")
            if a.parti:
                noter_envoye(k, lot[k], etat, dt.date.fromisoformat(e.get("tente_le", jour)))
            else:
                for c in ("statut", "tente_le", "erreur"):
                    e.pop(c, None)
            continue
        if a.retirer:
            if e.get("statut") in ("envoyé", "en cours"):
                sys.exit(f"{k} est « {e['statut']} » : on ne retire pas un mail parti ou peut-être parti.")
            e.update(statut="retiré", motif=a.retirer)
            continue
        m = e.get("main", {}) if e.get("main", {}).get("jour") == jour else {"jour": jour}
        m.update({"page": m.get("page") or a.page, "gmail": m.get("gmail") or a.gmail, "revus": sorted(set(m.get("revus", []) + (a.revus or [])))})
        e["main"] = m
    ranger("etat.json", etat)
    print("noté")


def noter_envoye(k, x, etat, jour):
    """D'abord la liste des contactés (la protection), ensuite l'état."""
    if x["mail"].lower() not in (texte_prive("DEJA-CONTACTES.txt") or "").lower():
        inscrire(f"{x['mail']} | {x['nom']} {x['ville']} ({x['siren']}) | lot {x['lot']} texte {x.get('texte', 'présentation')} | {jour:%d/%m/%Y}")
    etat[k].update(statut="envoyé", envoye_le=jour.isoformat())
    etat[k].pop("erreur", None)
    ranger("etat.json", etat)


def cmd_arreter(a):
    with open(chemin("prospection", "ARRET"), "w", encoding="utf-8") as f:
        f.write(f"{dt.datetime.now(PARIS):%d/%m/%Y %H:%M} {a.motif}\n")
    print("Arrêt noté : plus aucun mail ne part, même si un envoi est en route.")


def cmd_reprendre(_):
    if os.path.exists(chemin("prospection", "ARRET")):
        os.remove(chemin("prospection", "ARRET"))
    print("Arrêt levé.")


def cmd_envoyer(a):
    exiger_dossier()
    maintenant = dt.datetime.now(PARIS)
    jour, etat, file, lot = maintenant.date(), charger("etat.json", {}), charger("file.json", {}), du_lot(a.lot)
    deja, stop = texte_prive("DEJA-CONTACTES.txt"), texte_prive("NE-PLUS-CONTACTER.txt")
    if not lot:
        sys.exit(f"Lot {a.lot} absent de la file.")
    arret = [] if ouvre(jour) else ["jour non ouvré"]
    if os.path.exists(chemin("prospection", "ARRET")):
        arret.append("arrêt demandé (« reprendre » pour le lever)")
    if not 8 <= maintenant.hour < 18:
        arret.append("hors des heures de bureau")
    prevu = lots_du(charger("calendrier.json", {}), jour.isoformat())
    if a.lot not in prevu:
        arret.append(f"le calendrier prévoit {'le lot ' + ' et '.join(map(str, prevu)) if prevu else 'rien'} aujourd'hui")
    oublies = [k for k, e in etat.items() if e.get("statut") == "envoyé" and k in file and file[k]["mail"].lower() not in deja.lower()]
    if oublies:
        arret.append(f"{', '.join(oublies)} : partis mais absents de DEJA-CONTACTES.txt (mauvaise archive ?)")
    vus = set(charger("vus.json", [])) | set(a.vu or [])
    ranger("vus.json", sorted(vus))
    recu = courrier_recu(jour - dt.timedelta(14))
    arret += ["courrier reçu illisible"] if recu is None else sante(deja, recu, stop, expediteurs_connus(), vus)
    if arret:
        print("ARRÊT :", " ; ".join(arret))
        if a.pour_de_vrai:
            sys.exit(1)
    envoyes = retenus = 0
    for k in sorted(lot):
        r = refus(k, etat, jour, partis_le(jour, etat))
        if a.pour_de_vrai and envoyes and not r:
            time.sleep(45)    # un mail toutes les 45 secondes : rythme d'une personne, pas d'un robot (10 mails ≈ 7 min : lancer en arrière-plan)
        r = r or verifier_juste_avant(k, lot, file, etat)
        if r:
            retenus += not r[0].startswith("déjà « ")
            print("RETENU", k, lot[k]["nom"], ":", " ; ".join(r))
            continue
        if not a.pour_de_vrai:
            print("PARTIRAIT", k, lot[k]["nom"], lot[k]["mail"])
            continue
        etat.setdefault(k, {}).update(statut="en cours", tente_le=jour.isoformat())
        ranger("etat.json", etat)
        rep = relais("POST", "/envoyer", chemin(lot[k]["json"]))
        if not rep.get("ok"):
            if REFUS_CERTAIN.search(rep.get("erreur") or ""):
                for c in ("statut", "tente_le"):
                    etat[k].pop(c, None)
                ranger("etat.json", etat)
                sys.exit(f"ARRÊT sur {k}, pas parti : {rep['erreur']}.")
            etat[k]["erreur"] = rep.get("erreur")
            ranger("etat.json", etat)
            sys.exit(f"ARRÊT sur {k} : {rep.get('erreur')}. Chercher la copie dans Gmail, puis « attester --lettres {k[-1]} --parti » ou « --pas-parti ».")
        noter_envoye(k, lot[k], etat, jour)
        envoyes += 1
        print("ENVOYÉ", k, lot[k]["nom"], rep.get("reponse_serveur", "")[:60])
    if envoyes:
        print(f"{envoyes} partis, {retenus} retenus. À FAIRE MAINTENANT : vérifier les copies dans Gmail, puis nouvelle archive au Drive (sans elle, une restauration renverrait ce lot).")
    elif a.pour_de_vrai:
        sys.exit("Aucun mail parti.")


def chiffres():
    file, etat, cal = charger("file.json", {}), charger("etat.json", {}), charger("calendrier.json", {})
    lignes = briques.suivi(texte_prive("DEJA-CONTACTES.txt") or "", texte_prive("NE-PLUS-CONTACTER.txt") or "", texte_prive("REPONSES.txt") or "")
    partis = [x for x in lignes if (m := re.match(r"lot\s*(\d+)", x["lot"], re.I)) and int(m[1]) >= PREMIER_LOT]
    attente = [k for k in file if etat.get(k, {}).get("statut", "prêt") == "prêt"]
    return dict(file=file, etat=etat, cal=cal, envoyes=len(partis), revenus=sum(x["invalide"] for x in partis), attente=len(attente),
                interesses=sum(x["reponse"].startswith("interess") for x in lignes), lignes=lignes)


def cmd_bilan(_):
    exiger_dossier()
    c = chiffres()
    en_cours(c["file"], c["etat"])
    print(f"Partis : {c['envoyes']} ; en attente : {c['attente']} ; total prévu : {c['envoyes'] + c['attente']} / {OBJECTIF} au {ECHEANCE:%d/%m/%Y}")
    print(f"Adresses invalides : {c['revenus']} ; réponses intéressées : {c['interesses']} / 10")
    if p := palier(c["file"], c["etat"], lots_interesses()):
        print(p)
    if m := [x for x in c["lignes"] if x["texte"] == "texte mention"]:
        print(f"Texte « mention France Rénov' » : {len(m)} partis ; réponses intéressées : {sum(x['reponse'].startswith('interess') for x in m)}")
    for d, n in departs(c["cal"]):
        ks = [k for k, x in c["file"].items() if x["lot"] == n]
        print(" ", d, "lot", n, ":", len(ks), "mails,", sum(c["etat"].get(k, {}).get("statut") == "envoyé" for k in ks), "partis")


JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def date_longue(j, majuscule=False):
    n = JOURS[j.weekday()]
    return f'{n.capitalize() if majuscule else n} <span class="nb">{j.day}</span> {MOIS[j.month - 1]}'


def joli(nom):
    """« AU FOURNIL EXEMPLE » → « Au Fournil Exemple » ; les sigles et les noms déjà soignés restent tels quels."""
    if nom != nom.upper() or len(nom) < 6:
        return nom
    return " ".join(m if "." in m or m in ("SARL", "EURL", "SAS", "SASU") or len(m) < 3 and i else m.capitalize() for i, m in enumerate(nom.split()))


def constat(fichier):
    """Premier paragraphe du mail, celui qui parle du prospect."""
    with open(fichier, encoding="utf-8") as f:
        p = [x.strip() for x in json.load(f)["texte"].split("\n\n")]
    # espaces insécables : sinon le carnet commence une ligne par « : »
    return re.sub(r" ([:;!?»])", "\u00a0\\1", p[1]).replace("« ", "«\u00a0") if len(p) > 1 else ""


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


def en_pdf(page, pdf):
    """Carnet en PDF A4 : sur Drive, un fichier de page web s'ouvre en code, un PDF s'ouvre d'un geste (31/12)."""
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        nav = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        pg = nav.new_page(viewport={"width": 794, "height": 1123})
        pg.goto("file://" + page)
        pg.emulate_media(media="screen")
        pg.evaluate("document.fonts.ready.then(() => 1)")
        pg.add_style_tag(content="@page{size:A4;margin:14mm 0}@page:first{margin-top:0}.cherche{display:none!important}.tete{padding-bottom:40px!important}"
                         "ul.gens li,.jour header{break-inside:avoid}.jour header{break-after:avoid;position:static!important}html{background:#f8f4ec}")
        pg.pdf(path=pdf, format="A4", print_background=True)
        nav.close()


def cmd_carnet(a):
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
    for d in sorted(c["cal"]):
        j, prevus = dt.date.fromisoformat(d), lots_du(c["cal"], d)
        ks = sorted(k for k, x in c["file"].items() if x["lot"] in prevus and c["etat"].get(k, {}).get("statut", "prêt") != "envoyé")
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
    page = sortie + ".html" if sortie.endswith(".pdf") else sortie
    with open(page, "w", encoding="utf-8") as f:
        f.write(modele)
    if page != sortie:
        en_pdf(page, sortie)
        os.remove(page)
    print("carnet écrit :", sortie, "|", len(blocs), "départs à venir,", len(deja), "mails partis en tout, dont", c["envoyes"], "comptés dans l'objectif")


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
    t.add_argument("--parti", action="store_true", help="un mail « en cours » est bien parti (copie vue dans Gmail)")
    t.add_argument("--pas-parti", action="store_true", help="un mail « en cours » n'est pas parti (rien dans Gmail ni au journal du relais)")
    t.add_argument("--retirer", metavar="MOTIF"); t.set_defaults(f=cmd_attester)
    m = s.add_parser("mention"); m.add_argument("--lot", type=int, required=True)
    m.add_argument("--html", help="dossier de pages déjà enregistrées (A.html…), si le réseau refuse le site"); m.set_defaults(f=cmd_mention)
    v = s.add_parser("envoyer"); v.add_argument("--lot", type=int, required=True); v.add_argument("--pour-de-vrai", action="store_true")
    v.add_argument("--vu", nargs="*", action="extend", help="messages reçus déjà traités (I123 = boîte, J45 = indésirables)"); v.set_defaults(f=cmd_envoyer)
    x = s.add_parser("arreter"); x.add_argument("motif"); x.set_defaults(f=cmd_arreter)
    s.add_parser("reprendre").set_defaults(f=cmd_reprendre)
    s.add_parser("bilan").set_defaults(f=cmd_bilan)
    k = s.add_parser("carnet"); k.add_argument("--sortie", required=True); k.set_defaults(f=cmd_carnet)
    a = p.parse_args(argv)
    with verrou() if a.commande in ("importer", "reporter", "controler", "mention", "attester", "envoyer") else contextlib.nullcontext():
        a.f(a)


if __name__ == "__main__":
    main()
