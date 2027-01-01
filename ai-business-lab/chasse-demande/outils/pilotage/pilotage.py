#!/usr/bin/env python3
"""Poste de pilotage DIG16 : une page privée, refaite en une commande (31/12/2026, demande de l'utilisateur : « que tous les outils
et supports aient une interface ultra premium », « toujours à jour »).

Usage : DIG16_PRIVE=<dossier privé> python3 outils/pilotage/pilotage.py <sortie.html>     (sortie hors du dépôt)
Elle lit : le moteur de prospection (mails partis, prêts, calendrier), prive stats/semaines.json (audience), pilotage/agenda.json
(rendez-vous et départs programmés) et pilotage/liens.json (documents en vigueur). Rien de privé n'est écrit dans le dépôt : le
modèle est public, les données et les liens restent dans le dossier privé (copie dans l'archive Drive du moteur).
Une ligne « ALERTE » = une donnée à rafraîchir avant de publier. Page et version en ligne : prive pilotage/page.json.
Dessin : l'empreinte de la marque, une crête par mail de l'objectif, du centre vers le bord.
"""
import base64
import datetime as dt
import html
import json
import math
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.normpath(os.path.join(ICI, "..", ".."))
DEPOT = os.path.normpath(os.path.join(RACINE, "..", ".."))
sys.path.insert(0, os.path.join(RACINE, "outils", "prospects"))
import moteur  # noqa: E402

e = lambda t: html.escape(str(t), quote=True)  # noqa: E731
POLICES = (("Geist", "300 600", "normal", "04ce1a617b.woff2"), ('"Instrument Serif"', "400", "normal", "d65c264453.woff2"))
MOIS_COURTS = "janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split()


def cretes(partis, prets, total):
    """Crêtes ovales concentriques, coupées en `total` traits : rangés du centre vers le bord, un trait par mail."""
    rangs = next(n for n in range(6, 40) if 1.47 * n * (n + 1) / 2 >= total)
    k = total / (rangs * (rangs + 1) / 2)
    nombres = [max(1, round(k * i)) for i in range(1, rangs + 1)]
    nombres[-1] += total - sum(nombres)
    pas, cx, cy, traits, num = 268 / rangs, 280, 352, [], 0
    for i, nb in enumerate(nombres, 1):
        a, b = i * pas, i * pas * 1.17
        tour, jeu = 2 * math.pi / nb, 13 / a
        for j in range(nb):
            t0 = -math.pi / 2 + i * 2.4 + j * tour
            t1 = t0 + max(tour - jeu, tour * .35)
            pts = []
            for m in range(9):
                t = t0 + (t1 - t0) * m / 8
                onde = 1 + (.016 * math.sin(3 * t + i * .5) + .012 * math.sin(5 * t - i * .3)) * min(1, i / 4)
                y = math.sin(t)
                pts.append((cx + a * onde * math.cos(t), cy + b * onde * y * (1 - .1 * max(0, y) ** 3)))
            sorte = "p" if num < partis else "a" if num < partis + prets else "r"
            traits.append(f'<path class="{sorte}" style="--i:{num}" d="M' + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + '"/>')
            num += 1
    return "".join(traits)


def date_longue(j, majuscule=False):
    return re.sub(r"<[^>]+>", "", moteur.date_longue(j, majuscule)).replace(" ", "\u00a0")


def nb(t):
    """Chiffres en Geist dans un titre : le « 1 » d'Instrument Serif se lit comme un « l » minuscule."""
    return re.sub(r"\d+", lambda m: f'<span class="nb">{m[0]}</span>', str(t))


def jour_court(j):
    return f"{moteur.JOURS[j.weekday()][:3]}. {j.day}{'er' if j.day == 1 else ''} {MOIS_COURTS[j.month - 1]}"


def lire(*bouts, defaut=None):
    try:
        with open(moteur.chemin(*bouts), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        if defaut is None:
            sys.exit(f"Fichier privé absent : {'/'.join(bouts)}")
        return defaut


def pluriel(n, mot):
    return f"{n} {mot}{'s' if n > 1 else ''}"


def agenda(c, ajouts, auj):
    """Départs de mails du calendrier + agenda privé, triés ; le passé disparaît tout seul."""
    lignes = []
    for d in c["cal"]:
        prevus = moteur.lots_du(c["cal"], d)
        reste = sum(x["lot"] in prevus and c["etat"].get(k, {}).get("statut", "prêt") == "prêt" for k, x in c["file"].items())
        if reste and d >= auj.isoformat():
            lignes.append(dict(date=d, heure="09:12", quoi=pluriel(reste, "mail") + " de prospection" + "".join(ajouts.get("lots", {}).get(str(n), "") for n in prevus)))
    lignes += [x for x in ajouts["dates"] if x["date"] >= auj.isoformat()]
    return sorted(lignes, key=lambda x: (x["date"], x.get("heure") or "00:00"))


def ligne(x):
    j = dt.date.fromisoformat(x["date"])
    h = f'{int(x["heure"][:2])} h {x["heure"][3:]}'.replace(" h 00", " h") if x.get("heure") else ""
    return (f'<li><time datetime="{e(x["date"])}"><b>{jour_court(j)}</b>{h}</time>'
            f'<span class="{"moi" if x.get("vous") else ""}">{e(x["quoi"])}</span></li>')


def lien(x, classe=""):
    return f'<a{classe} href="{e(x["url"])}" target="_blank" rel="noopener">'


def bloc_vous(ajouts, auj):
    rdv = sorted((x for x in ajouts.get("vous", []) if x["date"] >= auj.isoformat()), key=lambda x: x["date"])
    # « decisions » : ce qui attend un simple « oui » dans la conversation, sans date (01/01/2027) ; à retirer dès la réponse
    oui = "".join(f'<p><b>Un « oui » attendu dans la conversation :</b> {e(x)}</p>' for x in ajouts.get("decisions", []))
    if not rdv and oui:
        return f'<aside class="vous"><h2>Une réponse attendue</h2>{oui}</aside>'
    if not rdv:
        return '<aside class="vous"><h2>Rien à faire de votre côté</h2><p>Tout ce qui est prévu part tout seul. Si quelque chose vous attend, ce sera écrit ici en premier.</p></aside>'
    x = rdv[0]
    quand = date_longue(dt.date.fromisoformat(x["date"]), True) + (f', {x["heure"]}' if x.get("heure") else "")
    bout = "".join(lien(b, f' class="bouton{" clair" if n else ""}"') + e(b["nom"]) + "</a>" for n, b in enumerate(x.get("boutons", [])))
    suite = "" if len(rdv) == 1 else "<p>Ensuite : " + " ; ".join(f'{date_longue(dt.date.fromisoformat(y["date"]))}, {e(y["titre"])}' for y in rdv[1:]) + ".</p>"
    return (f'<aside class="vous"><p class="quand" style="margin-top:0">À vous, {e(quand[0].lower() + quand[1:])}</p><h2>{nb(e(x["titre"]))}</h2>'
            + "".join(f"<p>{e(t)}</p>" for t in x["texte"]) + oui + f'<div class="bout">{bout}</div>{suite}</aside>')


def graphe(titre, cle, unite, sem):
    vals = [(dt.date.fromisoformat(x["semaine"]), x.get(cle)) for x in sem]
    haut = max(v for _, v in vals if v is not None) or 1
    dire = lambda d, v: f"semaine du {d.day} {moteur.MOIS[d.month - 1]}" + ("" if v is not None else ", pas de relevé")  # noqa: E731
    connus = [v for _, v in vals if v is not None]
    d, v = vals[-1]
    avant = f" ; {connus[-2]} la semaine d'avant" if len(connus) > 1 and v is not None else ""
    barres = "".join(
        f'<button type="button"{"" if n is not None else " class=vide"} style="--h:{0 if n is None else round(100 * n / haut, 1)}%" data-n="{"–" if n is None else n}" data-d="{e(dire(j, n))}" '
        f'aria-label="{e(dire(j, n))} : {"" if n is None else n} {e(unite) if n is not None else ""}"><i></i></button>' for j, n in vals)
    return (f'<div class="g"><h3>{e(titre)}</h3><p class="grand">{"–" if v is None else v}</p><small>{e(dire(d, v) + avant)}</small><div class="barres">{barres}</div>'
            f'<div class="dates"><span>{vals[0][0].day} {MOIS_COURTS[vals[0][0].month - 1]}</span><span>{d.day} {MOIS_COURTS[d.month - 1]}</span></div></div>')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sortie = os.path.abspath(sys.argv[1])
    if (sortie + os.sep).startswith(DEPOT + os.sep):
        sys.exit("Refusé : la page contient des liens privés, elle reste hors du dépôt.")
    moteur.exiger_dossier()
    maint = dt.datetime.now(moteur.PARIS)
    auj = maint.date()
    c, ajouts, liens = moteur.chiffres(), lire("pilotage", "agenda.json"), lire("pilotage", "liens.json")
    sem = lire("stats", "semaines.json")[-10:]
    but = moteur.OBJECTIF
    partis = min(c["envoyes"], but)
    prets = min(c["attente"], but - partis)
    fil = agenda(c, ajouts, auj)
    departs = [x for x in fil if "de prospection" in x["quoi"]]
    vus, reste = fil[:9], fil[9:]
    dit = f"{pluriel(c['envoyes'], 'mail')} {'sont' if c['envoyes'] > 1 else 'est'} déjà partis. "
    if departs:
        dit += f"Prochain départ : <b>{date_longue(dt.date.fromisoformat(departs[0]['date']))}\u00a0à 9\u00a0h\u00a012</b>. Chaque entreprise est recontrôlée le matin même."
    clients = ajouts.get("clients", 0)
    buts = (f"Objectif au {date_longue(moteur.ECHEANCE)} : {but} mails, dix réponses intéressées, un premier client. "
            f"Aujourd'hui : <b>{pluriel(c['interesses'], 'réponse')} intéressée{'s' if c['interesses'] > 1 else ''}</b>, <b>{pluriel(clients, 'client')}</b>.").replace(
        "0 réponse intéressée", "aucune réponse intéressée").replace("0 client", "pas encore de client")
    groupes = "".join(
        f'<div><h3>{e(g["titre"])}</h3>' + "".join(lien(x) + f'<b>{e(x["nom"])}</b>' + (f'<span>{e(x["dit"])}</span>' if x.get("dit") else "") + "</a>" for x in g["liens"]) + "</div>"
        for g in liens)
    ligne_sem = lambda x: "<tr><td>" + f'{(j := dt.date.fromisoformat(x["semaine"])).day} {MOIS_COURTS[j.month - 1]}' + "".join(  # noqa: E731
        f"<td>{'–' if x.get(k) is None else x[k]}" for k in ("site_visiteurs", "google_affichages", "facebook_vues")) + "</tr>"

    def b64(nom):
        with open(os.path.join(RACINE, "site-dig", "moteur", "polices", nom), "rb") as f:
            return base64.b64encode(f.read()).decode()

    champs = {
        "POLICES": "".join(f'@font-face{{font-family:{n};font-weight:{p};font-style:{s};font-display:swap;src:url(data:font/woff2;base64,{b64(f)}) format("woff2")}}' for n, p, s, f in POLICES),
        "MAJ": f"{date_longue(auj)} à {maint.hour}\u00a0h\u00a0{maint.minute:02d}", "ISO": auj.isoformat(),
        "CRETES": cretes(partis, prets, but), "PARTIS": c["envoyes"], "PRETS": c["attente"], "RESTE": but - partis - prets,
        "TITRE": nb(f"{partis + prets} mails sur {but} sont partis ou prêts" if partis + prets < but else f"Les {but} mails sont partis ou prêts"),
        "DIT": dit, "BUTS": buts, "VOUS": bloc_vous(ajouts, auj), "FIL": "".join(map(ligne, vus)),
        "SUITE": f'<details><summary>Voir la suite, jusqu\'au {date_longue(dt.date.fromisoformat(reste[-1]["date"]))}</summary><ol class="fil">{"".join(map(ligne, reste))}</ol></details>' if reste else "",
        "GROUPES": groupes, "AUDIENCE_TITRE": e(ajouts["audience"]["titre"]), "AUDIENCE_NOTE": e(ajouts["audience"]["note"]),
        "GRAPHES": graphe("Visiteurs de dig16.fr", "site_visiteurs", "visiteurs", sem) + graphe("Affichages dans Google", "google_affichages", "affichages", sem)
        + graphe("Vues sur Facebook", "facebook_vues", "vues", sem),
        "TABLEAU": "".join(map(ligne_sem, reversed(sem))),
        "TIERS": "".join(f'<div><dt>{e(x["quoi"])}</dt><dd>{e(x["dit"])}</dd></div>' for x in ajouts["tiers"]),
    }
    with open(os.path.join(ICI, "modele.html"), encoding="utf-8") as f:
        page = f.read()
    page = re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: str(champs[m[1]]), page)
    corps, script = page.split("<body>", 1)[1].split("<script>", 1)
    corps = re.sub(r">[^<]+<", lambda m: re.sub(r"(?<=\w)(?:'|&#x27;)(?=\w)", "\u2019", m[0]), corps)   # apostrophes françaises
    page = page.split("<body>", 1)[0] + "<body>" + corps + "<script>" + script
    for motif in (x["mail"] for x in c["file"].values()):
        if motif.lower() in page.lower():
            sys.exit("Refusé : une adresse de prospect se trouve dans la page.")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"poste de pilotage écrit : {sortie} | {partis} partis, {prets} prêts, {but - partis - prets} à trouver | {len(fil)} dates à venir | {sum(len(g['liens']) for g in liens)} liens")
    age = (auj - dt.date.fromisoformat(sem[-1]["semaine"])).days
    if age > 14:
        print(f"ALERTE : dernière semaine d'audience du {sem[-1]['semaine']} ({age} jours) : recopier les chiffres du lundi dans stats/semaines.json")
    if not any(x["date"] >= auj.isoformat() for x in ajouts["dates"]):
        print("ALERTE : agenda.json n'a plus aucune date à venir : relire les rappels programmés")


if __name__ == "__main__":
    main()
