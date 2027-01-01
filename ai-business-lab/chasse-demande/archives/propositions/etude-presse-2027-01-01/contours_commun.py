"""Projection et outils communs à contours.py et carte_presse.py."""
import math
from shapely.geometry import Polygon, MultiPolygon
# Lambert 93 (conique conforme, paramètres officiels), sphère suffisante pour un dessin
la1, la2, la0, lo0 = map(math.radians, (44, 49, 46.5, 3))
t = lambda p: math.tan(math.pi / 4 + p / 2)
n = math.log(math.cos(la1) / math.cos(la2)) / math.log(t(la2) / t(la1)); F = math.cos(la1) * t(la1) ** n / n; r0 = F / t(la0) ** n
def lambert(x, y, z=None):
    X, Y = [], []
    for lo, la in zip(x, y):
        r = F / t(math.radians(la)) ** n; a = n * (math.radians(lo) - lo0); X.append(r * math.sin(a) * 6371); Y.append(-(r0 - r * math.cos(a)) * 6371)
    return X, Y
def locale(c):  # outre-mer : projection simple à l'échelle de l'île
    def f(x, y, z=None): return [v * math.cos(math.radians(c)) * 111.2 for v in x], [-v * 111.2 for v in y]
    return f
def parts(g): return [g] if isinstance(g, Polygon) else list(g.geoms) if isinstance(g, MultiPolygon) else []
