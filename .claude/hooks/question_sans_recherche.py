#!/usr/bin/env python3
"""Crochet Stop : bloque une question posée à l'utilisateur sans avoir cherché d'abord ce qu'il a déjà dit.

Créé le 13/12/2026 après la remarque de l'utilisateur : « tu me dis ça à chaque fois mais il y a toujours un
problème ». Une règle écrite (« chercher avant de demander », CLAUDE.md) ne suffisait pas : ce crochet la rend
automatique. Si la réponse finale demande une décision ou une information à l'utilisateur (« Réponds « … » »,
« Veux-tu… ? », « On … ? », point d'interrogation en fin de message), le tour doit contenir un appel à
`outils/deja_dit.py`. Sinon la fin du tour est refusée.
"""
import json
import re
import sys

OUTIL = "deja_dit.py"


def lire(chemin):
    lignes = []
    try:
        with open(chemin, encoding="utf-8") as f:
            for l in f:
                try:
                    lignes.append(json.loads(l))
                except ValueError:
                    pass
    except OSError:
        pass
    return lignes


def tour_courant(evts):
    # événements depuis le dernier vrai message de l'utilisateur (pas un résultat d'outil)
    debut = 0
    for i, d in enumerate(evts):
        if d.get("type") != "user":
            continue
        c = (d.get("message") or {}).get("content")
        if isinstance(c, str) or (isinstance(c, list) and any(isinstance(x, dict) and x.get("type") == "text" for x in c)):
            debut = i
    return evts[debut:]


def demande_quelque_chose(texte):
    t = re.sub(r"«[^»]*»|`[^`]*`|\"[^\"]*\"", " ", texte or "")
    fin = t.strip()[-400:]
    if re.search(r"\bRéponds\b|\bRépondez\b", texte or ""):
        return True
    return bool(re.search(r"\?\s*$", fin))


def main():
    try:
        e = json.load(sys.stdin)
    except ValueError:
        return
    if e.get("stop_hook_active"):
        return
    evts = lire(e.get("transcript_path", ""))
    texte = e.get("last_assistant_message") or ""
    if not texte:
        for d in reversed(evts):
            if d.get("type") == "assistant":
                c = (d.get("message") or {}).get("content") or []
                m = [x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text"]
                if m:
                    texte = "\n".join(m)
                    break
    if not demande_quelque_chose(texte):
        return
    for d in tour_courant(evts):
        if d.get("type") != "assistant":
            continue
        for x in (d.get("message") or {}).get("content") or []:
            if isinstance(x, dict) and x.get("type") == "tool_use" and OUTIL in json.dumps(x.get("input", {})):
                return
    print(json.dumps({
        "decision": "block",
        "reason": "Tu poses une question à l'utilisateur sans avoir cherché s'il a déjà répondu. Lance d'abord "
                  "`python3 ai-business-lab/chasse-demande/outils/deja_dit.py <mots clés>` (et le Drive « Dig » si "
                  "besoin), cite ce qui est trouvé avec sa date, et ne demande que la décision qui manque vraiment.",
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
