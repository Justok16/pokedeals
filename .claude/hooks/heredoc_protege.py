#!/usr/bin/env python3
"""Bloque un heredoc non protégé (<<EOF sans guillemets) dont le texte contient un accent grave ou $( (27/10/2026).

Leçon du 27/10 : avec <<EOF, le shell exécute ce qui est entre accents graves, et le texte du résumé d'une vidéo a
perdu ses noms de fichiers. Un mot comme `rm` aurait pu s'exécuter. Il faut écrire <<'EOF'.
Crochet PreToolUse (Bash) : lit la commande sur l'entrée standard (JSON), répond « deny » avec la raison.
"""

import json
import re
import sys

try:
    commande = json.load(sys.stdin).get("tool_input", {}).get("command", "")
except (ValueError, AttributeError):
    sys.exit(0)

# D'abord, retirer le texte des heredocs protégés (<<'X' ou <<"X") : il peut citer « <<EOF » sans danger.
def sans_proteges(texte):
    while True:
        m = re.search(r"<<-?\s*(['\"])([A-Za-z_][A-Za-z0-9_]*)\1", texte)
        if not m:
            return texte
        fin = re.search(rf"^\s*{m.group(2)}\s*$", texte[m.end():], re.M)
        texte = texte[: m.start()] + (texte[m.end() + fin.end():] if fin else "")


commande = sans_proteges(commande)

# 29/12/2026 : une fusion automatique (« Merge branch … ») sans la mention CF-Pages-Skip, puis envoyée, a mis dig16.fr
# en ligne sans que ce soit voulu. Fusion + envoi : le message de la fusion doit porter la mention, ou EN_LIGNE=1 si la
# mise en ligne est décidée.
if (re.search(r"\bgit\b[^\n;&|]*\bpush\b", commande) and "EN_LIGNE=1" not in commande
        and any("CF-Pages-Skip" not in m and "--ff-only" not in m
                for m in re.findall(r"\bgit\b[^\n;&|]*\bmerge\b[^\n;&|]*", commande))):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            "Fusion sans la mention CF-Pages-Skip suivie d'un envoi : dig16.fr serait mis en ligne (incident du 29/12). "
            "Écrire : git merge -q -m 'Fusion [CF-Pages-Skip]' FETCH_HEAD ; ou EN_LIGNE=1 si l'utilisateur a accepté la mise en ligne."
        ),
    }}, ensure_ascii=False))
    sys.exit(0)

# <<EOF, <<-EOF, << EOF : délimiteur nu (sans ' ni ") ; le corps va jusqu'à la ligne qui ne contient que ce mot.
for m in re.finditer(r"<<-?\s*([A-Za-z_][A-Za-z0-9_]*)\b", commande):
    mot = m.group(1)
    fin = re.search(rf"^\s*{mot}\s*$", commande[m.end():], re.M)
    corps = commande[m.end(): m.end() + fin.start()] if fin else commande[m.end():]
    if "`" in corps or "$(" in corps:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                f"Heredoc non protégé (<<{mot}) avec un accent grave ou $( dans le texte : le shell l'exécuterait "
                f"(leçon du 27/10). Écrire <<'{mot}' et passer les variables par l'environnement ou un fichier."
            ),
        }}, ensure_ascii=False))
        sys.exit(0)
sys.exit(0)
