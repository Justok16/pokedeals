#!/usr/bin/env python3
"""Verrou du 06/12/2026 (« parfait et irréprochable » pour chaque fabrication de site) : refuse la publication
d'un site (outil Artifact) tant que `node ai-business-lab/chasse-demande/outils/controle_site.js <dossier>` n'a pas
écrit une preuve CONTROLE-SITE.json à jour (même empreinte que les fichiers actuels).
Un « site » = dossier de la page publiée contenant au moins 2 pages .html, ou index.html + style.css."""
import hashlib, json, os, re, sys

try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
ti = d.get("tool_input") or {}
if (ti.get("action") or "publish") != "publish" or ti.get("asset"):
    sys.exit(0)
fp = ti.get("file_path")
racine = ti.get("root")
if not fp:
    sys.exit(0)
dossier = os.path.abspath(racine) if racine else os.path.dirname(os.path.abspath(fp))
if not os.path.isdir(dossier):
    sys.exit(0)
noms = os.listdir(dossier)
pages = [n for n in noms if n.endswith(".html")]
if not (len(pages) >= 2 or ("index.html" in noms and "style.css" in noms)):
    sys.exit(0)

EXT = re.compile(r"\.(html|css|js|webp|avif|jpg|jpeg|png|svg|woff2)$", re.I)


def empreinte(base):
    h = hashlib.sha256()
    tous = []

    def marche(x):
        for f in sorted(os.listdir(x)):
            p = os.path.join(x, f)
            if os.path.isdir(p):
                marche(p)
            elif f != "CONTROLE-SITE.json" and EXT.search(f):
                tous.append(p)

    marche(base)
    for p in tous:
        h.update(os.path.relpath(p, base).encode())
        with open(p, "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()


cmd = f"node \"$CLAUDE_PROJECT_DIR\"/ai-business-lab/chasse-demande/outils/controle_site.js {dossier}"
if ti.get("edits"):
    print(f"Site : pas de modification directe à la publication (le contrôle ne la verrait pas). Modifier les fichiers, relancer : {cmd}, puis publier.", file=sys.stderr)
    sys.exit(2)
preuve = os.path.join(dossier, "CONTROLE-SITE.json")
if not os.path.exists(preuve):
    print(f"Publication refusée : site jamais contrôlé. Lancer : {cmd} (zéro ALERTE, fiches EFFETS.md et QUALITE.md remplies), puis publier.", file=sys.stderr)
    sys.exit(2)
try:
    ok = json.load(open(preuve)).get("empreinte") == empreinte(dossier)
except Exception:
    ok = False
if not ok:
    print(f"Publication refusée : le site a changé depuis le dernier contrôle. Relancer : {cmd}", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
