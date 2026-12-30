"""Dessin de la maison en coupe de https://dig16.fr/metiers/ : un plan doré que sept métiers rendent réel, dans l'ordre d'un vrai chantier (30/12/2026).

Tout est dessiné ici (aucune image extérieure). Chaque élément porte --d (quand il arrive, de 0 à 1) ; la page règle --s sur chaque groupe.
Repère : 440 × 400 ; sol à y = 372 ; ordre d'empilement = ordre réel dans le mur (gaines et tuyaux SOUS les plaques).
"""
import math
import random

X0, X1, M = 50, 390, 14                      # murs extérieurs, épaisseur
SOL, H1B, H1H, H2B, H2H = 372, 284, 276, 194, 186   # rez-de-chaussée, dalle, étage, plancher des combles
FX, FY, EY = 220, 76, 198                    # faîtage, égout
SEJ, CUI, CHA, BAIN = (64, 284, 238, 372), (242, 284, 376, 372), (64, 194, 262, 276), (266, 194, 376, 276)
PIECES = dict(sejour=SEJ, cuisine=CUI, chambre=CHA, bain=BAIN)
COUL = dict(sejour="#8ea68c", cuisine="#d3a45c", chambre="#44617c", bain="#c78873")
CLAIRES, SOMBRES = ["#d9caae", "#cdbb97", "#e4d8c0", "#c2b08c", "#d3c2a2"], ["#39332a", "#413a2f", "#463f33", "#352f27"]
OUVERTURES = [(184, 300, 44, 32), (282, 302, 44, 28), (200, 206, 40, 32), (300, 206, 28, 22), (70, 312, 30, 60)]   # fenêtres puis porte
NUIT = "#0f0e0c"
TUILES = ["#b5563a", "#c4643f", "#a94c33", "#ca6f4a"]


def r(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def rect(x, y, w, h, f, rx=0, plus=""):
    return f'<rect x="{r(x)}" y="{r(y)}" width="{r(w)}" height="{r(h)}"{f" rx={chr(34)}{r(rx)}{chr(34)}" if rx else ""} fill="{f}"{plus}/>'


def g(d, corps, cl="e", v=None):
    return f'<g class="{cl}" style="--d:{d:.3f}{f";--v:{v}" if v else ""}">{corps}</g>'


def plan():
    """Le trait de l'architecte : ce qu'on voit avant le premier geste."""
    p = [f"M{X0} {SOL}V{EY-6}M{X1} {SOL}V{EY-6}M{X0+M} {SOL}V{H2B}M{X1-M} {SOL}V{H2B}", f"M34 {EY}L{FX} {FY}L406 {EY}",
         f"M{X0} {H1B}H{X1}M{X0} {H1H}H{X1}M{X0} {H2B}H{X1}M{X0} {H2H}H{X1}", f"M238 {H1B}V{SOL}M242 {H1B}V{SOL}M262 {H2B}V{H1H}M266 {H2B}V{H1H}",
         "M72 372V314H98V372M184 300H228V332H184ZM282 302H326V330H282ZM200 206H240V238H200ZM300 206H328V228H300Z",
         "M104 372h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.8h8.5v-9.6", f"M4 {SOL}H436"]
    cotes = f'<path d="M{X0} 386V394M{X1} 386V394M{X0} 390H{X1}M420 {SOL}H428M420 {FY}H428M424 {FY}V{SOL}" stroke-width=".6" opacity=".7"/>'
    return f'<g class="plan" fill="none" stroke="#c8a46e" stroke-width=".9"><path d="{"".join(p)}"/><circle cx="{FX}" cy="146" r="12"/>{cotes}</g>'


def murs(a):
    """Maçon : trente rangs, du sol au pignon ; pierres claires dans l'épaisseur du mur, mur du fond dans l'ombre."""
    n, s = 30, []
    pas = (SOL - 82) / n
    for i in range(n):
        bas, haut = SOL - i * pas, SOL - (i + 1) * pas
        c, h = [], pas - .7
        if haut > H2H - 1:
            g0, d0 = X0 + M, X1 - M
            for x in (X0, X1 - M):
                k = a.uniform(5, 9) if i % 2 else M
                c.append(rect(x, haut, k - .6 if k < M else M, h, a.choice(CLAIRES), 1.4) + (rect(x + k, haut, M - k, h, a.choice(CLAIRES), 1.4) if k < M else ""))
        else:                                       # le pignon suit la pente du toit
            q = (EY - bas) / (EY - FY) * (FX - 34)
            g0, d0 = max(X0 + 2, 34 + q + 9), min(X1 - 2, 406 - q - 9)
            if d0 - g0 < 6:
                continue
        x = g0
        while x < d0 - .5:
            w = min(a.uniform(13, 27), d0 - x)
            if d0 - x - w < 6:
                w = d0 - x
            c.append(rect(x, haut, w - .7, h, a.choice(SOMBRES), .8))
            x += w
        for bas_dalle, h_dalle, trou in ((H1H, 8, (104, 172)), (H2H, 8, None)):
            if haut <= bas_dalle + 8 < bas + .01:
                z = [(X0, X1)] if not trou else [(X0, trou[0]), (trou[1], X1)]
                c += [rect(u, bas_dalle, v - u, h_dalle, "#8b8478") + rect(u, bas_dalle, v - u, 1.6, "#a49c8e") for u, v in z]
        s.append(g(i / n * .9, "".join(c)))
    for x, y, w, h in OUVERTURES:                   # le maçon réserve les ouvertures : linteau au-dessus, vide jusqu'au menuisier
        base = min(y + h, SOL)
        s.append(g(max(0, (SOL - base) / pas / n * .9 - .005), rect(x - 1.5, y - 1.5, w + 3, base - y + 1.5, NUIT), "e", 40))
        s.append(g((SOL - y) / pas / n * .9, rect(x - 7, y - 8.5, w + 14, 7.4, "#c9bb9d", .8), "e", 14))
    s.append(g((SOL - 158) / pas / n * .9, f'<circle cx="{FX}" cy="146" r="13.2" fill="{NUIT}" stroke="#a89a7e" stroke-width="3.4"/>', "e", 14))
    chem = "".join(rect(296 + (k % 2) * 1.2, 126 - k * 7.4, 18 - (k % 2) * 2.4, 6.8, a.choice(CLAIRES), 1) for k in range(8))
    return rect(X0 - 6, SOL, M + 12, 13, "#6c665c", 1) + rect(X1 - M - 6, SOL, M + 12, 13, "#6c665c", 1), "".join(s), g(.86, chem)


def toit():
    """Couvreur : la charpente se lève, les tuiles montent de l'égout au faîtage, le zinc finit."""
    b = f'M46 {H2H-2}H394M40 {EY-4}L{FX} {FY+5}L400 {EY-4}M{FX} {FY+6}V{H2H-2}M{FX} {H2H-4}L142 128M{FX} {H2H-4}L298 128M130 136V{H2H-4}M310 136V{H2H-4}'
    bois = f'<path class="trait" pathLength="1" d="{b}" stroke="#8d6337" stroke-width="7" style="--d:0;--v:2.4"/><path class="trait" pathLength="1" d="{b}" stroke="#d3a366" stroke-width="4.4" style="--d:0;--v:2.4"/>'
    L, ang, a = math.hypot(FX - 34, EY - FY), math.degrees(math.atan2(EY - FY, FX - 34)), random.Random(4)
    n, t = 19, ""
    for sens in (1, -1):
        rang = "".join(g(.42 + k / n * .4, f'<path d="M{r(k*L/n-1.5)} 1.5V-4.6q{r(L/n*.55)} -4.4 {r(L/n+3)} -1.4V1.5Z" fill="{a.choice(TUILES)}"/>', "e tuile", 9) for k in range(n))
        depart = f"translate(34 {EY-5}) rotate({-ang:.2f})" if sens == 1 else f"translate(406 {EY-5}) scale(-1 1) rotate({-ang:.2f})"
        t += f'<g transform="{depart}">{rang}</g>'
    zinc = g(.86, f'<path d="M{FX-17} {FY+5.5}L{FX-1.5} {FY-8.4}Q{FX} {FY-9.6} {FX+1.5} {FY-8.4}L{FX+17} {FY+5.5}L{FX+13} {FY+9.6}L{FX} {FY-1.6}L{FX-13} {FY+9.6}Z" fill="#c4ced1"/>'
             f'<path d="M22 {EY-6}h15a7.5 7.5 0 0 1-15 0ZM403 {EY-6}h15a7.5 7.5 0 0 1-15 0Z" fill="#aab6ba"/>'
             f'<path d="M30 {EY+1}V{EY+8}L44 {EY+22}V{SOL-2}" fill="none" stroke="#aab6ba" stroke-width="4"/>' + rect(293, 70.4, 24, 4, "#c4ced1", 1), "e", 8)
    return bois, t, zinc


def fenetre(x, y, w, h, d):
    m = 'fill="none" stroke="#f1ebe0"'
    return g(d, rect(x, y, w, h, "#1b2831") + f'<path class="lune" d="M{x+3} {y+h-3}L{r(x+w*.55)} {y+3}H{r(x+w*.75)}L{r(x+w*.2)} {y+h-3}Z" fill="#5d7f92" opacity=".45"/>'
             + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {m} stroke-width="3"/><path d="M{r(x+w/2)} {y}v{h}" {m} stroke-width="2.4"/>' + rect(x - 3, y + h + .8, w + 6, 2.8, "#d9cfbf", .8), "e pose", 5)


def menuiseries():
    f = fenetre(184, 300, 44, 32, .02) + fenetre(282, 302, 44, 28, .12) + fenetre(200, 206, 40, 32, .22) + fenetre(300, 206, 28, 22, .32)
    oeil = g(.4, f'<circle cx="{FX}" cy="146" r="12" fill="#1b2831" stroke="#f1ebe0" stroke-width="3"/><path d="M{FX-12} 146h24M{FX} 134v24" stroke="#f1ebe0" stroke-width="1.8"/>', "e pose", 5)
    porte = g(.48, rect(70, 312, 30, 60, "#f1ebe0", 1) + rect(73, 315, 24, 57, "#2f5f54") + rect(77, 320, 16, 18, "#3d7568", 1) + rect(77, 343, 16, 23, "#3d7568", 1) + '<circle cx="93.6" cy="343" r="1.5" fill="#e6c88f"/>', "e pose", 5)
    m = ""
    for k in range(9):
        m += g(.6 + k * .036, rect(104 + k * 7.6, SOL - 9.8 * (k + 1), 9.6, 2.6, "#e0b67c", .6) + rect(104 + k * 7.6, SOL - 9.8 * (k + 1) + 2.6, 1.9, 7.2, "#b98a50"), "e", 9)
    limon = '<path class="trait" pathLength="1" d="M105 373L174 283" stroke="#9a6d3b" stroke-width="3.4" style="--d:.56;--v:4"/>'
    garde = g(.93, '<path d="M172 276V252H262M184 276V252M196 276V252" fill="none" stroke="#e0b67c" stroke-width="2"/>'.replace("H262M184 276V252M196 276V252", "") + '<path d="M104 252H172M104 276V252M121 276V252M138 276V252M155 276V252" fill="none" stroke="#e0b67c" stroke-width="2"/>', "e", 12)
    return f + porte, limon + m + garde, oeil


def reseaux():
    """Électricien et chauffagiste : ce qui passe dans les murs, dessiné pièce par pièce."""
    gaine = lambda d, dep, v=3.2: f'<path class="trait" pathLength="1" d="{d}" stroke="#2f6fd0" stroke-width="3" style="--d:{dep};--v:{v}"/><path class="trait fin" pathLength="1" d="{d}" stroke="#7fb0f5" stroke-width="1" style="--d:{dep};--v:{v}"/>'
    elec = gaine("M252 306V290H309V292", .06) + gaine("M250 306V288H150V294", .1) + gaine("M248 306V200H214V204", .2) + gaine("M248 306V200H350V204", .28) + gaine("M252 326V362H262", .1) + gaine("M248 326V360H176", .14)
    tableau = g(0, rect(245, 304, 14, 24, "#e9edf0", 1.6) + "".join(rect(247 + (k % 3) * 3.5, 308 + (k // 3) * 8, 2.6, 5, c, .5) for k, c in enumerate(["#2f6fd0", "#2b3339", "#2b3339", "#2b3339", "#2b3339", "#d6483a"])), "e pose", 9)
    prises = "".join(g(d, rect(x, y, 6, 6, "#eef1f3", 1.4) + f'<circle cx="{x+3}" cy="{y+3}" r="1.5" fill="#2b3339"/>', "e", 9) for x, y, d in ((262, 359, .34), (172, 357, .36)))
    lampes, halos = "", ""
    for nom, x, y, d in (("cuisine", 309, H1B, .46), ("sejour", 150, H1B, .56), ("chambre", 214, H2B, .66), ("bain", 350, H2B, .76)):
        lampes += g(d - .06, f'<path d="M{x} {y}v13" stroke="#cfc8bb" stroke-width="1.2"/>' + rect(x - 2.2, y + 12, 4.4, 4, "#2b3339", 1) + f'<circle cx="{x}" cy="{y+19}" r="4" fill="#ffe2a0"/>', "e", 9)
        a, b, c, e = PIECES[nom]
        halos += f'<g class="halo" clip-path="url(#p-{nom})" style="--d:{d};--v:9"><circle cx="{x}" cy="{y+20}" r="104" fill="url(#chaud)"/></g>'
    tube = lambda d, c, dep, v=2.6: f'<path class="trait" pathLength="1" d="{d}" stroke="{c}" stroke-width="2.6" style="--d:{dep};--v:{v}"/>'
    chaud, froid = "#d9713c", "#5b93b8"
    eau = (tube("M398 352H364V330", chaud, .14, 5) + tube("M398 358H370V330", froid, .16, 5) + tube("M356 366H224V356", chaud, .3) + tube("M356 369H186V356", froid, .33)
           + tube("M360 318V246H242V262", chaud, .42) + tube("M364 318V249H202V262", froid, .45) + tube("M296 246V256", chaud, .56, 9) + tube("M280 249V256", froid, .58, 9))
    pac = g(0, rect(396, 338, 38, 34, "#e6e3dc", 3) + '<circle cx="410" cy="355" r="11.5" fill="#2a2f32"/><g class="helice"><path d="M410 355c-2-5-1-9 2-10 2 3 1 7-2 10c5-2 9-1 10 2-3 2-7 1-10-2c2 5 1 9-2 10-2-3-1-7 2-10c-5 2-9 1-10-2 3-2 7-1 10 2Z" fill="#9aa5a9"/></g>'
            + rect(425, 344, 5, 1.6, "#a9a59c") + rect(425, 348, 5, 1.6, "#a9a59c") + rect(425, 352, 5, 1.6, "#a9a59c"), "e pose", 6)
    ballon = g(.2, rect(352, 316, 20, 54, "#eceae4", 6) + rect(356, 332, 12, 5, "#c9c5bb", 1.4) + '<circle cx="362" cy="346" r="2" fill="#d9713c"/>', "e pose", 7)
    radia, blancs = "", ""
    for x, y, n, d in ((186, 340, 7, .5), (202, 246, 7, .64), (276, 254, 4, .74)):
        lames = "".join(rect(x + k * 5.8, y, 4.6, 18, "#f0ece3", 1.6) for k in range(n))
        chaudes = "".join(rect(x + k * 5.8, y, 4.6, 18, "#e8854f", 1.6) for k in range(n))
        blancs += lames
        radia += g(d - .1, lames, "e", 8) + f'<g class="voile" style="--d:{d+.05:.2f};--v:4">{chaudes}</g>'
    tiede = "".join(f'<g class="voile tiede" style="--d:{d};--v:3">{rect(a, b, c-a, e-b, "#d9713c")}</g>' for (a, b, c, e), d in ((SEJ, .55), (CUI, .45), (CHA, .68), (BAIN, .76)))
    return elec, tableau + prises, lampes, halos, eau, pac + ballon, radia, tiede, blancs


def plaques():
    """Plaquiste : l'isolant dans les combles et contre les murs, puis les plaques (vertes dans la salle de bains), puis l'enduit."""
    s, ordre = "", 0
    laine = f'<path d="M{X0+6} {H2H-1}' + "".join("q4.4 -15 8.8 0" for _ in range(37)) + 'Z" fill="#e0b84e"/><path d="M' + f'{X0+6} {H2H-4}' + "".join("q4.4 -10 8.8 0" for _ in range(37)) + '" fill="none" stroke="#b98f2c" stroke-width="1"/>'
    s += g(0, laine, "e", 5)
    for k, (a, b, c, e) in enumerate(PIECES.values()):       # ossature métallique et laine, pièce par pièce
        n = round((c - a) / 17)
        p = (c - a) / n
        l = rect(a, b, c - a, e - b, "url(#laine)")
        m = "".join(rect(min(c - 2.6, a + i * p), b, 2.6, e - b, "#aeb8bb") for i in range(n + 1)) + rect(a, b, c - a, 2.4, "#c3ccce") + rect(a, e - 2.4, c - a, 2.4, "#c3ccce")
        s += g(.05 + k * .05, l, "e", 9) + g(.03 + k * .05, m, "e", 14)
    total = 6 + 5 + 7 + 4
    for nom, n in (("sejour", 6), ("cuisine", 5), ("chambre", 7), ("bain", 4)):
        a, b, c, e = PIECES[nom]
        w, f = (c - a) / n, "#a9c6a4" if nom == "bain" else "#d6d2c9"
        s += f'<g clip-path="url(#p-{nom})">'          # une plaque qui monte ne dépasse jamais de sa pièce
        for k in range(n):
            vis = "".join(f'<circle cx="{r(a+k*w+u*w)}" cy="{r(b+v*(e-b))}" r=".8" fill="#8f8a80"/>' for u in (.14, .86) for v in (.12, .5, .88))
            s += g(.3 + ordre / total * .44, rect(a + k * w + .4, b, w - .8, e - b, f) + vis, "e monte", 7)
            ordre += 1
        s += "</g>"
    enduit = "".join(f'<g class="voile" style="--d:{.8 + k*.04:.2f};--v:7">{rect(a, b, c-a, e-b, "#ece8df")}</g>' for k, (a, b, c, e) in enumerate(PIECES.values()))
    return s + enduit + g(.86, rect(104, H1H, 68, 8, "#ece8df"), "voile", 7)


def peinture():
    s = ""
    for k, nom in enumerate(("sejour", "cuisine", "chambre", "bain")):
        a, b, c, e = PIECES[nom]
        s += (f'<g clip-path="url(#p-{nom})"><g class="bande" style="--d:{.02 + k*.22:.2f};--v:4.4;--l:{c-a}px">{rect(a, b, c-a, e-b, COUL[nom])}</g>'
              f'<g class="rouleau" style="--d:{.02 + k*.22:.2f};--v:4.4;--l:{c-a}px"><path d="M{a+3} {b+34}h9v18h-6v20" fill="none" stroke="#d8d3c8" stroke-width="2"/>{rect(a-2, b+10, 8, 40, "#f3efe6", 3)}{rect(a+3.6, b+70, 5, 14, "#2b3339", 2)}</g></g>')
    s += g(.2, rect(104, H1H, 68, 8, COUL["sejour"]), "voile", 7)
    sols = g(.9, rect(64, SOL - 3, 174, 3, "#b98a50") + rect(242, SOL - 3, 134, 3, "#d8d0c0") + rect(172, H1H - 3, 90, 3, "#b98a50") + rect(64, H1H - 3, 40, 3, "#b98a50") + rect(266, H1H - 3, 110, 3, "#d8d0c0"), "e", 9)
    return s + sols


def meubles():
    iv, bo, nu = "#efe8da", "#a9773f", "#26313a"
    canape = rect(178, 346, 56, 18, iv, 5) + rect(174, 350, 9, 17, "#ddd3c0", 4) + rect(229, 350, 9, 17, "#ddd3c0", 4) + rect(184, 340, 20, 14, "#b5563a", 3) + rect(182, 367, 3, 5, nu) + rect(228, 367, 3, 5, nu)
    cuisine = rect(262, 342, 86, 27, iv, 1.5) + rect(259, 339, 92, 4, bo, 1) + "".join(rect(265 + k * 21, 346, 18, 20, "#ddd3c0", 1) for k in range(4)) + '<path d="M300 339v-9q0-5 5-5t5 5v2" fill="none" stroke="#c4ced1" stroke-width="2.2"/>' + rect(331, 327, 9, 12, "#b5563a", 1.6) + '<path d="M335.5 327c-6-6-5-11-5-11 5 2 5 6 5 8 0-3 1-8 6-9 0 6-3 9-6 12Z" fill="#4f7a56"/>'
    lit = rect(196, 258, 60, 14, iv, 3) + rect(196, 254, 14, 9, "#fbf7ee", 3) + rect(211, 256, 45, 13, "#cf9d52", 3) + rect(192, 246, 5, 27, bo, 1.5) + rect(250, 270, 3, 4, bo) + rect(199, 270, 3, 4, bo)
    armoire = rect(68, 224, 30, 50, bo, 1.5) + rect(70, 226, 12.4, 45, "#c08d52", 1) + rect(83.6, 226, 12.4, 45, "#c08d52", 1) + '<circle cx="80.6" cy="250" r="1" fill="#2b3339"/><circle cx="85.4" cy="250" r="1" fill="#2b3339"/>'
    bain = '<path d="M312 256h60v5q0 13-13 13h-34q-13 0-13-13Z" fill="#fbf7ee"/>' + rect(309, 253.5, 66, 3.6, "#fff", 1.8) + '<path d="M368 253v-7q0-4-4-4h-3" fill="none" stroke="#c4ced1" stroke-width="2"/>'
    cadre = rect(120, 212, 34, 24, "#efe8da", .6) + rect(123, 215, 28, 18, "#26313a") + '<path d="M123 233l9-10 6 6 5-4 8 8Z" fill="#cf9d52"/><circle cx="144" cy="220" r="2" fill="#efe8da"/>'
    plante = rect(166, 358, 11, 14, "#b5563a", 2) + '<path d="M171 358c-9-8-9-20-9-20 8 3 9 11 9 16 0-6 1-16 9-20 1 10-3 18-9 24Z" fill="#4f7a56"/>'
    l = [(canape, .04), (cuisine, .14), (lit, .24), (armoire, .3), (bain, .38), (cadre, .46), (plante, .52)]
    return "".join(g(d, x, "e pose", 7) for x, d in l)


def dehors():
    a = random.Random(9)
    # pas d'étoile derrière les textes (au-dessus de la maison sur téléphone, à gauche sur ordinateur)
    pts = [(a.uniform(-60, 500), a.uniform(-55, 80)) for _ in range(26)] + [(a.uniform(440, 720), a.uniform(-230, 250)) for _ in range(26)]
    et = "".join(f'<circle cx="{r(x)}" cy="{r(y)}" r="{r(a.choice([.6, .8, 1.2]))}" fill="#efe9df" opacity="{a.choice([.3, .5, .75])}"/>' for x, y in pts)
    sol = rect(-900, SOL, 2300, 900, "#1a1713") + rect(-900, SOL, 2300, 1.4, "#3b3429")
    lune = '<path d="M352 22a15 15 0 1 0 12 22 12.5 12.5 0 0 1-12-22Z" fill="#efe2c4"/>'
    return et, lune, sol


def svg():
    a = random.Random(16)
    fond, rangs, chem = murs(a)
    bois, tuiles, zinc = toit()
    f, esc, oeil = menuiseries()
    elec, tab, lampes, halos, eau, appareils, radia, tiede, blancs = reseaux()
    et, lune, sol = dehors()
    clips = "".join(f'<clipPath id="p-{n}"><rect x="{x}" y="{y}" width="{u-x}" height="{v-y}"/></clipPath>' for n, (x, y, u, v) in PIECES.items())
    cloisons = rect(238, H1B, 4, SOL - H1B, "#c9c3b6") + rect(262, H2B, 4, H1H - H2B, "#c9c3b6")
    return f'''<svg class="maison-svg" viewBox="0 0 440 400" preserveAspectRatio="xMidYMax meet" role="img" aria-label="Une maison en coupe. D’abord un plan, puis les murs, le toit, les fenêtres, l’électricité, le chauffage, les plaques et la peinture."><defs>{clips}
<pattern id="laine" width="16" height="13" patternUnits="userSpaceOnUse"><path d="M0 0h16v13H0Z" fill="#d9b254"/><path d="M0 8q4-5 8 0t8 0" fill="none" stroke="#b98f2c"/></pattern><radialGradient id="chaud"><stop offset="0" stop-color="#ffdf9b" stop-opacity=".78"/><stop offset=".45" stop-color="#ffc463" stop-opacity=".3"/><stop offset="1" stop-color="#ffb84d" stop-opacity="0"/></radialGradient></defs>
<g id="camera"><g data-g="8" class="ciel">{et}{lune}</g>{sol}{plan()}
<g data-g="1">{g(0, fond, "e", 20)}{chem}{rangs}</g>
<g data-g="4">{elec}</g><g data-g="5">{eau}</g><g data-g="6">{plaques()}{g(.62, cloisons, "e monte", 7)}</g><g data-g="7">{peinture()}</g>
<g data-g="3">{oeil}</g><g data-g="2">{bois}</g><g data-g="3">{f}{esc}</g><g data-g="4">{tab}{lampes}</g><g data-g="5">{tiede}{appareils}{radia}</g><g data-g="8">{g(0, blancs, "voile", 5)}{meubles()}</g>
<g data-g="4" class="lumieres">{halos}</g><g data-g="2">{tuiles}{zinc}</g></g></svg>'''


if __name__ == "__main__":
    s = svg()
    print(len(s) // 1024, "Ko,", s.count("<rect") + s.count("<path") + s.count("<circle"), "formes")
