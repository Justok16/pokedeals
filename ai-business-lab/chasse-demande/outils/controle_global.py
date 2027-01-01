"""Contrôle de santé du projet en une commande (06/10/2026) : python3 outils/controle_global.py [--json]
Vérifie en moins d'une minute, sans aucun secret : site dig16.fr (pages, en-têtes, adresse officielle), DNSSEC et
messagerie du domaine (DNS en HTTPS), certificat, relais Vercel (cookie), file des résumés. Sortie : une ligne par
contrôle, « OK » ou « ALERTE », et le code de sortie vaut le nombre d'alertes (0 = tout va bien).
Le point automatique de 07:34 et 19:34 UTC le lance et ne signale à l'utilisateur QUE les alertes."""

import datetime
import json
import os
import re
import subprocess
import sys

import requests

SITE = "https://dig16.fr"
PAGES = {
    "/": "https://dig16.fr/",
    "/prestige": "https://dig16.fr/prestige",
    "/mentions-legales": "https://dig16.fr/mentions-legales",
}  # /test-du-pouce/ : contrôlé à part (page en noindex jusqu'à l'ouverture, fonction /api/test-pouce)
ENTETES = [
    "strict-transport-security",
    "content-security-policy",
    "x-frame-options",
    "x-content-type-options",
    "referrer-policy",
]
res = []


def ok(nom, bon, detail="", info=False):
    # 29/12 : « le réseau de cette machine refuse l'adresse » n'est pas une panne du site : NON LU, jamais OK ni ALERTE.
    if not info and not bon and "Tunnel connection failed: 403" in str(detail):
        res.append((nom, None, "adresse refusée par le réseau de cette machine, état inconnu"))
        return
    res.append((nom, True if info else bool(bon), str(detail)[:200]))


def doh(nom, type_):
    try:
        return requests.get(
            "https://dns.google/resolve",
            params={"name": nom, "type": type_},
            timeout=20,
        ).json()
    except Exception as e:
        return {"erreur": str(e)}


for chemin, canon in PAGES.items():
    try:
        r = requests.get(SITE + chemin, timeout=25)
        ok(
            f"page {chemin}",
            r.status_code == 200 and f'rel="canonical" href="{canon}"' in r.text,
            f"HTTP {r.status_code}",
        )
        if chemin == "/":
            manque = [h for h in ENTETES if h not in {k.lower() for k in r.headers}]
            ok("en-têtes de sécurité", not manque, ", ".join(manque) or "5/5")
            ok(  # site ouvert le 09/10/2026 (Kbis) : plus de bandeau ni de « noindex »
                "site ouvert (sans bandeau ni noindex)",
                'class="avis-ouverture"' not in r.text and 'content="noindex"' not in r.text,
                "ouvert le 09/10/2026",
            )
        if chemin == "/mentions-legales":
            ok("mentions légales complètes (RCS)", "RCS Angoul" in r.text and 'class="a-completer"' not in r.text)
    except Exception as e:
        ok(f"page {chemin}", False, str(e))
# Outil en ligne « test du pouce » (09/10) : la fonction Cloudflare doit analyser un site et refuser une adresse interne
try:
    j = requests.get(SITE + "/api/test-pouce", params={"url": "https://dig16.fr"}, timeout=40).json()
    k = requests.get(SITE + "/api/test-pouce", params={"url": "http://127.0.0.1"}, timeout=25).json()
    ok(
        "outil test du pouce",
        j.get("joignable") is True and j.get("adapte_telephone") is True and "erreur" in k,
        f"dig16.fr lu en {j.get('duree_secondes')} s ; adresse interne refusée" if "erreur" in k else str(j)[:80],
    )
except Exception as e:
    ok("outil test du pouce", False, str(e))
try:
    ok(
        "www.dig16.fr",
        requests.get("https://www.dig16.fr", timeout=25).status_code == 200,
    )
except Exception as e:
    ok("www.dig16.fr", False, str(e))
ds = doh("dig16.fr", "DS")
a = doh("dig16.fr", "A")
ok(
    "DNSSEC (enregistrement DS)",
    bool(ds.get("Answer")),
    "présent" if ds.get("Answer") else "absent",
)
ok("DNSSEC validé (AD)", a.get("AD") is True, f"AD={a.get('AD')}")
mx = doh("dig16.fr", "MX")
ok(
    "messagerie (3 serveurs MX)",
    len(mx.get("Answer", [])) == 3,
    f"{len(mx.get('Answer', []))} serveurs",
)
txt = doh("dig16.fr", "TXT")
ok("SPF présent", any("v=spf1" in x.get("data", "") for x in txt.get("Answer", [])))
dm = doh("_dmarc.dig16.fr", "TXT")
ok("DMARC présent", any("v=DMARC1" in x.get("data", "") for x in dm.get("Answer", [])))
# Certificat : lu dans le registre public Certificate Transparency (crt.sh).
# Une connexion directe passe par le relais réseau de l'environnement, qui
# présente SON propre certificat (constaté le 10/10/2026) : la date lue
# n'était pas celle de dig16.fr.
SOURCES_CERT = (
    # (adresse, champ de la date de fin) ; crt.sh est souvent surchargé (11/10/2026) → Cert Spotter en secours
    ("https://crt.sh/?q=dig16.fr&output=json&exclude=expired", "not_after"),
    ("https://api.certspotter.com/v1/issuances?domain=dig16.fr&include_subdomains=false", "not_after"),
)
fins, erreurs = [], []
for adresse, champ in SOURCES_CERT:
    try:
        certs = requests.get(adresse, headers={"User-Agent": "controle-dig16"}, timeout=60).json()
        fins = [datetime.datetime.fromisoformat(c[champ].replace("Z", "")) for c in certs]
        if fins:
            break
    except Exception as e:
        erreurs.append(str(e))
if fins:
    jours = (max(fins) - datetime.datetime.now(datetime.UTC).replace(tzinfo=None)).days
    ok("certificat HTTPS (registre public)", jours > 14, f"le plus récent expire dans {jours} jours")
else:
    ok("certificat HTTPS (registre public)", False, "registres injoignables : " + " ; ".join(x[-160:] for x in erreurs))
try:
    cj = "/tmp/cj.txt"
    age = (
        (datetime.datetime.now().timestamp() - os.path.getmtime(cj)) / 3600
        if os.path.exists(cj)
        else 999
    )
    lu = subprocess.run(
        [
            "curl",
            "-sS",
            "-o",
            "/dev/null",
            "-m",
            "30",
            "-w",
            "%{http_code}",
            "-b",
            cj,
            "https://relais-dig-justok1.vercel.app/api/video?liste=1",
        ],
        capture_output=True,
        text=True,
    )
    code = lu.stdout
    ok(
        "relais Vercel (cookie)",
        code == "200" and age < 23,
        "Tunnel connection failed: 403" if code == "000" and "CONNECT tunnel failed, response 403" in lu.stderr else f"HTTP {code}, cookie vieux de {age:.0f} h (à renouveler au-delà de 22 h)",
    )
except Exception as e:
    ok("relais Vercel (cookie)", False, str(e))
# 08/12 : prix aux artisans affichés sur les 8 sites de mise en relation = décision du 03/12
# (supports/conditions-partenaires-mise-en-relation.md). Leçon du 08/12 : un rapport a écrit « 30 € » pour les 8 sites
# alors que la page couvreurs affiche 50 €. Chaque page est lue ; tout écart est une ALERTE.
PRIX_PARTENAIRES = {
    "couvreurs-charente.com/couvreur-partenaire": 50,
    "angouleme-plombier.com/plombier-partenaire": 30,
    "limoges-plombier.com/plombier-partenaire": 30,
    "poitiers-plombier.com/plombier-partenaire": 30,
    "la-rochelle-plombier.com/plombier-partenaire": 30,
    "la-rochelle-electricien.com/electricien-partenaire": 30,
    "recherche-fuite-la-rochelle.com/recherche-fuite-partenaire": 30,
    "recherche-fuite-poitiers.com/recherche-fuite-partenaire": 30,
}
for page, attendu in PRIX_PARTENAIRES.items():
    try:
        txt = requests.get("https://" + page, timeout=20).text.replace(" ", " ").replace("&nbsp;", " ")
        lus = sorted({int(x) for x in re.findall(r"puis (\d+) €", txt)})
        ok(f"prix partenaire {page.split('/')[0]}", lus == [attendu], f"lu {lus}, attendu [{attendu}] (décision du 03/12)")
    except Exception as e:
        ok(f"prix partenaire {page.split('/')[0]}", False, str(e))
# 13/12 : un commit a publié Feriado reconstruit par ses tests avec l'adresse « exemple.com » (canonical, og:url et
# sitemap faux sur 326 fichiers). Pour les 12 domaines : l'accueil doit avoir un canonical sur son propre domaine et le
# sitemap ne doit citer que lui. Tout écart est une ALERTE.
DOMAINES = ["dig16.fr", "feriado.app", "syllabeo.com", "matcalcs.com", "couvreurs-charente.com", "angouleme-plombier.com",
            "la-rochelle-plombier.com", "poitiers-plombier.com", "limoges-plombier.com", "la-rochelle-electricien.com",
            "recherche-fuite-la-rochelle.com", "recherche-fuite-poitiers.com"]
for dom in DOMAINES:
    try:
        acc = requests.get(f"https://{dom}/", timeout=20).text
        can = re.search(r'rel="canonical" href="https?://([^/"]+)', acc)
        sm = requests.get(f"https://{dom}/sitemap.xml", timeout=30).text
        hotes = set(re.findall(r"<loc>https?://([^/<]+)", sm))
        bon = (can is None or can.group(1) in (dom, "www." + dom)) and hotes and hotes <= {dom, "www." + dom}
        ok(f"adresse propre {dom} (canonical + sitemap)", bon,
           f"canonical {can.group(1) if can else 'aucun'}, sitemap {sorted(hotes)[:3]}")
    except Exception as e:
        ok(f"adresse propre {dom} (canonical + sitemap)", False, str(e))
# 10/11 : contrôle « file des résumés finance » retiré (vidéos finance arrêtées le 01/11 à la demande de l'utilisateur).

# 22/10 : la marque doit être bien dite dans toutes les vidéos parlées du site (cache : seules les nouvelles sont écoutées)
v = subprocess.run(
    [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "controle_voix_videos.py")],
    capture_output=True,
    text=True,
    timeout=900,
    check=False,
)
mal = [ligne.split("|")[0].replace("mal dite", "").strip() for ligne in v.stdout.splitlines() if ligne.startswith("mal dite")]
ok("marque « dig16 » bien dite dans les vidéos du site", v.returncode == 0, ", ".join(mal) or v.stderr[-120:])

# 26/10 : la carte du dossier (CARTE.md) doit suivre les fiches et outils ajoutés
c = subprocess.run(
    [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "carte.py"), "--verifier"],
    capture_output=True,
    text=True,
    timeout=60,
    check=False,
)
ok("carte du dossier (CARTE.md) à jour", c.returncode == 0, c.stdout.strip()[:120])

# 17/11 : une dépendance manquante casse un outil sans bruit (transcription de secours, 17/11)
c = subprocess.run(
    [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "verifier_dependances.py")],
    capture_output=True,
    text=True,
    timeout=120,
    check=False,
)
ok("dépendances Python des outils installées", c.returncode == 0, c.stdout.strip().splitlines()[-1][:160] if c.stdout.strip() else "")

# 29/12 : un document plus vieux que ses sources, un prix différent du site ou une mention périmée se voit le jour même
c = subprocess.run(
    [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "marque", "regenerer_supports.py"), "--verifier"],
    capture_output=True,
    text=True,
    timeout=120,
    check=False,
)
ok("documents DIG16 à jour (PDF, prix, mentions)", c.returncode == 0, " ; ".join(x[7:] for x in c.stdout.splitlines() if x.startswith("ALERTE")) or c.stderr[-160:])

# 29/12 : les modèles de signature en ligne portaient encore les conditions d'octobre ; tout écart de texte alerte désormais
c = subprocess.run(
    [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "docuseal_envoi.py"), "--verifier"],
    capture_output=True,
    text=True,
    timeout=60,
    check=False,
)
ok("modèles de signature en ligne = textes actuels", c.returncode == 0, (c.stdout + c.stderr).strip()[-300:])

alertes = [r for r in res if r[1] is False]
non_lus = [r for r in res if r[1] is None]
if "--json" in sys.argv:
    print(
        json.dumps(
            [{"controle": a, "ok": b, "detail": c} for a, b, c in res],
            ensure_ascii=False,
            indent=1,
        )
    )
else:
    for nom, bon, detail in res:
        print(
            ("NON LU " if bon is None else "OK     " if bon else "ALERTE ") + nom + (f" : {detail}" if detail else "")
        )
    print(f"\n{len(res) - len(alertes) - len(non_lus)}/{len(res)} contrôles OK, {len(alertes)} alerte(s), {len(non_lus)} non lu(s)")
sys.exit(len(alertes))
