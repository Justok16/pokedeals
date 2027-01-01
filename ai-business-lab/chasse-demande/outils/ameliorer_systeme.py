"""Auto-analyse de la conversation (idée du reel Instagram DekBh2BlTi9, 16/10/2026).

Lit l'historique local de la session Claude Code (fichier .jsonl), garde les messages
de l'utilisateur depuis N jours et repère :
- les corrections récurrentes (« encore », « je t'avais demandé », « pourquoi tu »…) ;
- les demandes répétées (mêmes mots-clés revenant souvent) ;
- les appels d'outils restés en attente d'accord (23/10 : cause des « No response requested » insérés par le système
  quand un rappel arrive pendant l'attente) → à ajouter, par leur nom exact, dans permissions.allow de .claude/settings.json.

Le rapport est écrit dans un dossier PRIVÉ (jamais dans le dépôt : il cite les messages).
Usage : python3 ameliorer_systeme.py <historique.jsonl> <dossier_prive> [jours=7]
"""

import collections
import datetime as dt
import json
import re
import sys

# Textes ajoutés par l'application, pas écrits par l'utilisateur (01/01/2027 : comptés à tort comme des consignes redites).
MACHINE = ("Tool loaded.", "This session's worker process was restarted", "Another Claude session sent a message", "[Request interrupted",
           "Continue from where you left off", "Permission granted for this exact call only")
# Pourquoi un appel a été arrêté ou a échoué : le nombre seul ne disait pas quoi réparer.
CAUSES = (
    (r"auto mode classifier\. Reason: \[([^\]]+)\]", "contrôle automatique : {}"),
    (r"safety check, not by the user", "suppression trop large"),
    (r"(secret possible)", "garde-fou des secrets (souvent une empreinte hexadécimale ou un numéro de ligne)"),
    (r"(nom de prospect ou de client possible)", "garde-fou des noms"),
    (r"(Fusion sans la mention CF-Pages-Skip)", "fusion sans la mention CF-Pages-Skip"),
    (r"(Quota \w+)", "{} à vérifier"),
    (r"(hook error)", "autre crochet"),
    (r"(at most \d+ [\w ]+ per call)", "limite par appel : {}"),
    (r"(File does not exist)", "fichier absent (souvent une capture pas encore écrite, ou un chemin relatif)"),
    (r"(timed out|code 124|code 143)", "trop long ou arrêté"),
    (r"(\w+Error)\b", "erreur Python {}"),
    (r"(command not found|No module named)", "outil absent"),
    (r"(DNS resolution failed|ERR_TUNNEL\w*|SSL/TLS)", "site injoignable : {}"),
    (r"(Exit code 1)\b", "code 1 (souvent une recherche sans résultat : pas une panne)"),
)

CORRECTION = re.compile(
    r"\b(toujours pas|pas ça|c'est faux|erreur|tu as oublié|tu n'as pas|pourquoi tu|"
    r"je t'avais|je t'ai déjà|déjà dit|ne marche pas|ne fonctionne pas|pas bon|mauvais|"
    r"anglais|pas centré|chevauch\w*|où est-ce que|bah alors|"
    # Ajout du 03/11/2026 : 4 corrections du jour non vues (mail non montré, prospect fermé, heure fausse, numéro mort).
    r"la moindre des choses|c'est quand même|il est \d{1,2} ?h\d*|me faire lire|pas attribué|"
    r"tu aurais dû|j'aurais dû|tu ne m'as pas|sans me demander|"
    # Ajout du 15/11/2026 : 6 corrections de la semaine non vues par l'outil (seules 2 l'avaient été).
    r"je me répète|encore une fois|comment être sûr|très déçu|pas reçu|obligé de|on ne change pas|"
    r"justement je te demande|il me semble|"
    # Ajout du 29/12/2026 : quatre remarques du mois non vues (qualité jugée loin de l'attente, mémoire, fil perdu).
    r"loin de mes esp\w*|mémoire te fait défaut|houl[àa]|je n'ai pas suivi|je n'ai plus)\b",
    re.I,
)
MOTS_VIDES = set(
    "le la les de des du un une et à a au aux en pour pas que qui je tu il me te se ce ça "
    "est sur dans mon ma mes ton ta tes sont avec par plus ne y on nous vous stp merci oui "
    "non bien si fait faire peux peut c'est j'ai tout".split()
)


def messages(fichier, depuis):
    for ligne in open(fichier, errors="ignore"):
        try:
            d = json.loads(ligne)
        except ValueError:
            continue
        if d.get("type") != "user":
            continue
        c = d.get("message", {}).get("content")
        if isinstance(c, list):
            c = " ".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")
        if not isinstance(c, str):
            continue
        # 29/12/2026 : rappels du système joints au message et notes techniques (« [Image: … », « Tool loaded. ») ne sont pas de lui.
        c = re.sub(r"<system-reminder.*?</system-reminder[^>]*>", "", c, flags=re.S)
        c = re.sub(r"^\[Image: original [^\]]*\]", "", c.strip()).strip()
        if c.startswith(MACHINE):
            continue
        # On écarte les messages du système, les résumés automatiques et les rappels programmés.
        if not c or c.startswith("<") or "SYSTEM NOTIFICATION" in c or c.startswith("This session is being continued"):
            continue
        if c.startswith(("Rappel", "Point autonome", "Relevé du courrier", "Bilan mensuel", "Stop hook feedback")):
            continue
        date = d.get("timestamp", "")[:10]
        if date >= depuis:
            yield date, c


def attentes_accord(fichier, depuis):
    """Outils dont l'appel est resté sans accord jusqu'à l'arrivée du message suivant."""
    appels, bloques = {}, collections.Counter()
    with open(fichier, errors="ignore") as f:
        lignes = f.readlines()
    for ligne in lignes:
        try:
            d = json.loads(ligne)
        except ValueError:
            continue
        c = (d.get("message") or {}).get("content")
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get("type") == "tool_use":
                appels[x.get("id")] = x.get("name")
            elif (x.get("type") == "tool_result" and x.get("is_error") and d.get("timestamp", "")[:10] >= depuis
                  and "approval request was still unanswered" in json.dumps(x.get("content"), ensure_ascii=False)):
                bloques[appels.get(x.get("tool_use_id"), "?")] += 1
    return bloques


def cause(texte):
    for motif, nom in CAUSES:
        m = re.search(motif, texte)
        if m:
            return nom.format(m.group(1) if m.groups() else "")
    return "autre : " + re.sub(r"\s+", " ", texte)[:80]


def erreurs_outils(fichier, depuis):
    """15/11/2026 (idée du skill « ameliore-systeme » de Melvynx, lu à la source, non installé) : compter par outil
    les appels qui ont échoué, et à part les refus d'une protection ou d'un crochet : là où le travail a buté."""
    appels, erreurs, refus = {}, collections.Counter(), collections.Counter()
    pourquoi = collections.Counter()
    for ligne in open(fichier, errors="ignore"):
        try:
            d = json.loads(ligne)
        except ValueError:
            continue
        c = (d.get("message") or {}).get("content")
        if not isinstance(c, list):
            continue
        for x in c:
            if not isinstance(x, dict):
                continue
            if x.get("type") == "tool_use":
                appels[x.get("id")] = x.get("name")
            elif x.get("type") == "tool_result" and x.get("is_error") and d.get("timestamp", "")[:10] >= depuis:  # sans « is_error » : un résultat qui cite ces mots
                nom = appels.get(x.get("tool_use_id"), "?")
                texte = json.dumps(x.get("content"), ensure_ascii=False).replace("\\n", "\n")
                if "denied by the Claude Code auto mode classifier" in texte or "hook error" in texte:
                    refus[nom] += 1
                    pourquoi[cause(texte)] += 1
                else:
                    erreurs[nom] += 1
                    pourquoi[cause(texte)] += 1
    return erreurs, refus, pourquoi


def repetitions(msgs):
    """Messages que l'utilisateur a dû redire presque mot pour mot (même début sur 60 caractères, 2 fois ou plus)."""
    vus = collections.defaultdict(list)
    for d, t in msgs:
        cle = re.sub(r"\W+", " ", t.lower())[-60:] if len(t) > 80 else ""
        if cle:
            vus[cle].append((d, t))
    return [v for v in vus.values() if len(v) >= 2]


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    fichier, sortie = sys.argv[1], sys.argv[2]
    jours = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    depuis = (dt.date.today() - dt.timedelta(days=jours)).isoformat()
    msgs = list(messages(fichier, depuis))
    corrections = [(d, t) for d, t in msgs if CORRECTION.search(t) and len(t) < 1500]  # 600 avant le 29/12 : une remarque de 737 signes était passée
    mots = collections.Counter()
    for t in {re.sub(r"\W+", " ", t.lower())[:60]: t for _, t in msgs}.values():  # une phrase redite compte une fois
        if "/" in t[:200] and "image" in t.lower():
            continue  # captures d'écran : seul le chemin du fichier, sans intérêt
        for m in set(re.findall(r"[a-zà-ÿ]{5,}", t.lower())):
            if m not in MOTS_VIDES:
                mots[m] += 1
    rapport = [
        f"# Auto-analyse du {dt.date.today().isoformat()} (derniers {jours} jours)",
        "",
        f"Messages de l'utilisateur : {len(msgs)} ; corrections repérées : {len(corrections)}.",
        "",
        "## Corrections (à transformer en règle ou en outil si elles se répètent)",
    ]
    groupes = collections.defaultdict(list)  # une même phrase redite compte une ligne, avec son nombre de fois
    for d, t in corrections:
        groupes[re.sub(r"\W+", " ", t.lower())[:60]].append((d, t))
    rapport += [f"- {v[0][0]}" + (f" → {v[-1][0]}, {len(v)} fois" if len(v) > 1 else "") + f" : {v[-1][1][:300]}"
                for v in groupes.values()] or ["- aucune"]
    bloques = attentes_accord(fichier, depuis)
    rapport += ["", "## Outils restés en attente d'accord (à autoriser par leur nom exact dans .claude/settings.json)"]
    rapport += [f"- {n} : {k} fois" for n, k in bloques.most_common()] or ["- aucun"]
    rep = repetitions(msgs)
    rapport += ["", "## Consignes redites presque mot pour mot (signe qu'elles n'ont pas été appliquées du premier coup)"]
    rapport += [f"- {len(v)} fois ({v[0][0]} → {v[-1][0]}) : …{v[-1][1][-220:]}" for v in rep] or ["- aucune"]
    erreurs, refus, pourquoi = erreurs_outils(fichier, depuis)
    rapport += ["", "## Outils qui ont le plus échoué (à fiabiliser ou à remplacer)"]
    rapport += [f"- {n} : {k} échec(s)" for n, k in erreurs.most_common(10)] or ["- aucun"]
    rapport += ["", "## Refus d'une protection ou d'un crochet (ne pas contourner : demander la phrase d'autorisation)"]
    rapport += [f"- {n} : {k} refus" for n, k in refus.most_common(10)] or ["- aucun"]
    rapport += ["", "## Pourquoi (échecs et refus réunis) : une cause qui revient 3 fois se répare à la source"]
    rapport += [f"- {n} : {k}" for n, k in pourquoi.most_common(16)] or ["- rien"]
    rapport += ["", "## Sujets les plus fréquents (mots présents dans le plus de messages)"]
    rapport += [f"- {m} : {n}" for m, n in mots.most_common(25)]
    nom = f"{sortie}/auto-analyse-{dt.date.today().isoformat()}.md"
    with open(nom, "w") as f:
        f.write("\n".join(rapport) + "\n")
    print(nom, len(msgs), len(corrections))


if __name__ == "__main__":
    main()
