#!/usr/bin/env python3
"""Contours fins des départements (IGN Admin Express, Licence Ouverte, via gregoiredavid/france-geojson).
Usage : contours.py <dossier geo> <dossier de sortie>   -> un fichier <code>.json par département, et FR.json :
{"l": largeur, "h": hauteur, "d": tracé, "pas": écart entre deux points, "p": [x1,y1,x2,y2…]}
Cent points exactement, à distance des bords, rangés pour que les premiers soient bien répartis (ce sont eux qui s'allument)."""
import json, math, random, sys, warnings
from pathlib import Path
from shapely.geometry import shape, Polygon, MultiPolygon
from shapely import affinity, contains_xy
from contours_commun import lambert, locale, parts
from shapely.ops import unary_union, transform
warnings.simplefilter('ignore')
G, S = Path(sys.argv[1]), Path(sys.argv[2])
def cent(g, graine):
    """Cent points d'une grille en quinconce, à 0,3 pas des bords. Le pas est d'abord encadré (plus il est petit, plus il y a de points), puis la grille glisse."""
    h = random.Random(graine); g = g.simplify(3).buffer(0); a, b, c, d = g.bounds
    def grille(q, zone, ox, oy):
        X, Y = [], []; k = 0; y = b + oy
        while y < d:
            x = a + ox - (q / 2 if k % 2 else 0)
            while x < c: X.append(x); Y.append(y); x += q
            y += q * .866; k += 1
        return [(x, y) for x, y, v in zip(X, Y, contains_xy(zone, X, Y)) if v]
    bas, haut = math.sqrt(g.area / 100) * .5, math.sqrt(g.area / 100) * 1.4
    for _ in range(12):
        q = (bas + haut) / 2; zone = g.buffer(-.3 * q)
        bas, haut = (q, haut) if zone.area / (.866 * q * q) > 100 else (bas, q)
    for _ in range(3000):
        v = q * (1 + (h.random() - .5) * .05); L = grille(v, zone, h.random() * v, h.random() * v * .866)
        if len(L) == 100: return v, L
    raise SystemExit(f'pas cent points : {graine}')
def ranger(L, graine):
    h = random.Random(graine); L = L[:]; O = [L.pop(h.randrange(len(L)))]
    while L:
        i = max(range(len(L)), key=lambda i: min((o[0] - L[i][0]) ** 2 + (o[1] - L[i][1]) ** 2 for o in O) * (.55 + .45 * h.random())); O.append(L.pop(i))
    return O
def fiche(code, g, tol, mini):
    a, b, c, d = g.bounds; e = 1000 / max(c - a, d - b); g = affinity.affine_transform(g, [e, 0, 0, e, -a * e, -b * e])
    P = sorted(parts(g), key=lambda p: -p.area); P = [p for p in P if p.area >= mini * P[0].area]; s = ''
    for p in P:
        for an in [p.exterior] + [i for i in p.interiors if Polygon(i).area > .004 * P[0].area]:
            q = [(round(x), round(y)) for x, y in Polygon(an).simplify(tol).exterior.coords]
            s += f'M{q[0][0]} {q[0][1]}'; x0, y0 = q[0]
            for x, y in q[1:-1]:
                if (x, y) != (x0, y0): s += f'l{x-x0} {y-y0}'.replace(' -', '-'); x0, y0 = x, y
            s += 'z'
    pas, L = cent(MultiPolygon(P), code); L = ranger(L, code)
    a, b, c, d = MultiPolygon(P).bounds
    j = dict(l=round(c), h=round(d), d=s, pas=round(pas, 1), p=[round(v, 1) for q in L for v in q])
    assert len(j['p']) == 200; (S / f'{code}.json').write_text(json.dumps(j, separators=(',', ':')), encoding='utf-8')
SEULS = set(sys.argv[3:])  # codes à refaire ; vide = tous
S.mkdir(parents=True, exist_ok=True); M = []
for f in json.load(open(G / 'departements.geojson'))['features']:
    g = transform(lambert, shape(f['geometry']).buffer(0)); M.append(g)
    if not SEULS or f['properties']['code'] in SEULS: fiche(f['properties']['code'], g, 1.4, .004)
for c in ('971', '972', '973', '974', '976'):
    if SEULS and c not in SEULS: continue
    j = json.load(open(G / f'{c}.geojson')); g = shape(j.get('geometry') or j['features'][0]['geometry']).buffer(0)
    fiche(c, transform(locale(g.centroid.y), g), 1.4, .01)
if not SEULS or 'FR' in SEULS: fiche('FR', unary_union([m.buffer(.25) for m in M]).buffer(-.25), .9, .0006)
T = [f.stat().st_size for f in S.glob('*.json')]; print(len(T), 'fichiers, de', min(T), 'à', max(T), 'octets')
