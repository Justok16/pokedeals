"""Rend un PDF remplissable au clavier (demande de l'utilisateur du 28/10 : « taper au clavier dessus pendant l'appel »).

Ajoute un champ texte sur chaque blanc « ____ », une case à cocher sur chaque « ☐ », et une grande zone de saisie
sous chaque étiquette de cadre de notes donnée en option (jusqu'au bas de la page). Avec --lignes : un champ texte
au-dessus de chaque ligne d'écriture tracée (trait horizontal fin de plus de 120 points, ex. anciennes fiches).
Document fait avec la charte (31/12/2026) : ne pas deviner les lignes, les marquer. marquer(html) pose un repère sur chaque
ligne de réponse (class="ln", class="entete") avant l'impression ; rendre_remplissable remplace ensuite chaque repère par un
champ, au bon endroit, avec le texte de la question en infobulle. Contrôle : verifier(pdf, attendus).
Usage : python3 outils/pdf_remplissable.py entree.pdf sortie.pdf [--notes "Étiquette 1" …] [--lignes]
Les fiches et leurs données restent privées : entrée et sortie hors du dépôt.
"""
import argparse
import html as _html
import re

import pymupdf

REPERE = "https://champ.invalid/"      # adresse réservée (RFC 2606) : ne mène nulle part, retirée du PDF final


def marquer(source):
    """Pose un repère sur chaque ligne de réponse d'un document de la charte. Renvoie (html, étiquettes des champs)."""
    noms = []

    def lien(nom, style):
        noms.append(nom)
        return f'<a href="{REPERE}{len(noms) - 1}" style="{style};color:transparent;text-decoration:none">&nbsp;</a>'

    def net(t):
        return re.sub(r"\s+", " ", _html.unescape(re.sub(r"<[^>]+>", "", t))).strip(" :")

    def entete(m):
        def case(c):
            return c.group(0) if "<b>" in c.group(0) else (
                f'<div style="display:flex;gap:2mm"><span>{c.group(1)}</span>{lien(net(c.group(1)), "flex:1")}</div>')
        return m.group(1) + re.sub(r"<div>(.*?)</div>", case, m.group(2), flags=re.S) + "</div>"

    source = re.sub(r'(<div class="entete[^"]*">)((?:<div>.*?</div>)+)</div>', entete, source, flags=re.S)
    question, rang, sortie = "Réponse", 0, []
    for bout in re.split(r'(<div class="t">.*?</div>|<h[23][^>]*>.*?</h[23]>|<div class="ln"></div>)', source, flags=re.S):
        if bout == '<div class="ln"></div>':
            rang += 1
            suite = f" (ligne {rang})" if rang > 1 else ""
            bout = f'<div class="ln">{lien(question + suite, "display:block;height:100%")}</div>'
        elif bout.startswith(('<div class="t">', "<h2", "<h3")):
            question, rang = net(bout), 0
        sortie.append(bout)
    return "".join(sortie), noms


def verifier(pdf, attendus):
    """Lignes d'alerte : champ manquant, hors de la page, ou deux champs l'un sur l'autre."""
    alertes, textes = [], 0
    for num, page in enumerate(pymupdf.open(pdf), 1):
        zones = [(w.field_name, w.rect) for w in page.widgets() or []]
        textes += sum(n.startswith("rep_") for n, _ in zones)
        for i, (n, r) in enumerate(zones):
            if not page.rect.contains(r):
                alertes.append(f"page {num} : {n} sort de la page")
            for m, q in zones[i + 1:]:
                commun = pymupdf.Rect(r) & q
                if not commun.is_empty and commun.width > 2 and commun.height > 2:
                    alertes.append(f"page {num} : {n} et {m} se chevauchent")
        if any(REPERE in (x.get("uri") or "") for x in page.get_links()):
            alertes.append(f"page {num} : repère oublié")
    if textes != attendus:
        alertes.append(f"{textes} lignes à remplir au lieu de {attendus}")
    return alertes


def rendre_remplissable(entree, sortie, notes=(), lignes=False, noms=()):
    d = pymupdf.open(entree)
    n = 0
    for num, page in enumerate(d):
        W, H = page.rect.width, page.rect.height
        for x in [x for x in page.get_links() if (x.get("uri") or "").startswith(REPERE)]:
            i = int(x["uri"][len(REPERE):])
            page.delete_link(x)
            w = pymupdf.Widget()
            w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
            w.field_name = f"rep_{i}"
            w.field_label = noms[i] if i < len(noms) else f"Réponse {i + 1}"
            r = x["from"]
            w.rect = pymupdf.Rect(r.x0, max(r.y0, r.y1 - 14.5), r.x1, r.y1 - .4)
            w.text_fontsize = 0
            page.add_widget(w)
            n += 1
        for x0, y0, x1, y1, mot, *_ in page.get_text("words"):
            w = pymupdf.Widget()
            if "☐" in mot:
                w.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
                w.rect = pymupdf.Rect(x0 - .5, y0 + .5, x0 + (y1 - y0) - .5, y1 + .5)
                w.field_value = False
            elif mot.strip(":.,;)").startswith("___"):
                w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
                w.rect = pymupdf.Rect(x0, y0 - 1.5, x1, y1 + 1)
                w.text_fontsize = 0  # taille automatique
                w.fill_color = (1, 1, 1)
            else:
                continue
            w.field_name = f"champ_{num}_{n}"
            page.add_widget(w)
            n += 1
        if lignes:
            vus = set()
            for dessin in page.get_drawings():
                r = dessin["rect"]
                zone = pymupdf.Rect(r.x0, r.y0 - 15, r.x1, r.y0 - .5)
                if r.width > 120 and r.height < 1.5 and (round(r.x0), round(r.y0)) not in vus:
                    vus.add((round(r.x0), round(r.y0)))
                    if r.y0 > H - 40:
                        continue  # filet du pied de page, pas une ligne de réponse (corrigé le 16/11)
                    mots = page.get_text("words", clip=zone)
                    if mots:
                        # texte d'aide au-dessus de la ligne (16/11) : champ à droite du texte s'il reste assez de place
                        fin = max(m[2] for m in mots) + 6
                        if r.x1 - fin < 90:
                            continue  # ligne déjà remplie ou étiquette au-dessus : on n'y touche pas
                        zone = pymupdf.Rect(fin, r.y0 - 15, r.x1, r.y0 - .5)
                    w = pymupdf.Widget()
                    w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
                    w.field_name = f"ligne_{num}_{n}"
                    w.rect = zone
                    w.text_fontsize = 0
                    page.add_widget(w)
                    n += 1
        for etiquette in notes:
            for r in page.search_for(etiquette):
                w = pymupdf.Widget()
                w.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
                w.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
                w.field_name = f"notes_{num}_{n}"
                w.rect = pymupdf.Rect(r.x0 - 4, r.y1 + 3, W - 46, H - 40)
                w.text_fontsize = 10
                page.add_widget(w)
                n += 1
    d.save(sortie, garbage=3, deflate=True)
    return n


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("entree")
    a.add_argument("sortie")
    a.add_argument("--notes", nargs="*", default=[])
    a.add_argument("--lignes", action="store_true")
    o = a.parse_args()
    print("champs ajoutés :", rendre_remplissable(o.entree, o.sortie, o.notes, o.lignes))
