#!/bin/sh
# Liens cassés d'un site entier (pages, images, scripts, liens externes). Outil : Linkinator 8.1.0 (MIT, npm, version du
# 29/08/2026, vérifiée le 03/11/2026), installé à la demande dans le scratchpad, version figée. Demande du 03/11 (« TOUT »).
# Usage : sh outils/liens/verifier.sh https://site.fr   → liste les liens en erreur ; code de sortie 1 s'il y en a.
set -e
SITE="$1"; [ -n "$SITE" ] || { echo "usage : verifier.sh https://site"; exit 2; }
T=$(ls -d /tmp/claude-*/*/*/scratchpad 2>/dev/null | head -n 1)/linkinator
mkdir -p "$T"
[ -x "$T/node_modules/.bin/linkinator" ] || (cd "$T" && npm i --no-audit --no-fund linkinator@8.1.0 >/dev/null 2>&1)
"$T/node_modules/.bin/linkinator" "$SITE" --recurse --timeout 15000 --retry --skip "^mailto:|^tel:" --format json > "$T/resultat.json" || true
python3 - "$T/resultat.json" <<'PY'
import json,sys
d=json.load(open(sys.argv[1]))
# 10/12/2026 : 0 (connexion refusée), 403, 405, 429, 5xx = le site refuse souvent les robots ou est en maintenance :
# rangés à part (« à vérifier dans un navigateur »), une seule ligne par adresse ; seuls 404 et 410 comptent comme cassés.
casses=[l for l in d.get("links",[]) if l.get("state")=="BROKEN"]
vrais=[l for l in casses if l.get("status") in (404,410)]
douteux=[l for l in casses if l not in vrais]
print(f"{len(d.get('links',[]))} liens vérifiés, {len(vrais)} cassé(s) (404/410), {len(set(l.get('url') for l in douteux))} adresse(s) à vérifier dans un navigateur")
for l in vrais: print(f"  CASSÉ {l.get('status')}  {l.get('url')}  (sur {l.get('parent')})")
vu=set()
for l in douteux:
    if l.get('url') in vu: continue
    vu.add(l.get('url')); n=sum(1 for x in douteux if x.get('url')==l.get('url'))
    print(f"  À VÉRIFIER {l.get('status')}  {l.get('url')}  ({n} page(s), dont {l.get('parent')})")
sys.exit(1 if vrais else 0)
PY
