#!/usr/bin/env python3
"""Carte de France pour l'impression (fond clair), faite avec le fichier public donnees-departements.csv.
Usage : carte_presse.py <dossier geo> <donnees-departements.csv> <carte.svg>   (puis PNG avec rendre.js)"""
import csv, json, sys, warnings
from pathlib import Path
from shapely import affinity, coverage_simplify
from shapely.geometry import shape
from shapely.ops import transform, unary_union
from contours_commun import lambert, locale, parts
warnings.simplefilter('ignore')
G, C, S = map(Path, sys.argv[1:4])
D = {r['code']: r for r in csv.DictReader(C.open(encoding='utf-8-sig'), delimiter=';')}
NB, FIN = '\u00a0', '\u202f'
nb = lambda x: f'{int(x):,}'.replace(',', FIN)
TEINTES = ['#f0e0bf', '#dcbd86', '#b98f50', '#85602c', '#4a3313']; BORNES = [50, 55, 60, 65]
LEG = ['moins de 50' + NB + '%', '50 à 55' + NB + '%', '55 à 60' + NB + '%', '60 à 65' + NB + '%', '65' + NB + '% et plus']
part = lambda c: 100 * int(D[c]['sans_site_a_eux']) / int(D[c]['etablissements_rge'])
petit = lambda c: int(D[c]['etablissements_rge']) < 100
teinte = lambda c: 'url(#hachures)' if petit(c) else TEINTES[sum(round(part(c), 1) >= b for b in BORNES)]
feats = json.load(open(G / 'departements.geojson'))['features']
codes = [f['properties']['code'] for f in feats]
brut = [transform(lambert, shape(f['geometry']).buffer(0)) for f in feats]
geo = dict(zip(codes, coverage_simplify(brut, .9))); fin = dict(zip(codes, brut)); dom = {}
for c in ('971', '972', '973', '974', '976'):
    j = json.load(open(G / f'{c}.geojson')); g = shape(j.get('geometry') or j['features'][0]['geometry']).buffer(0)
    dom[c] = transform(locale(g.centroid.y), g).simplify(.4 if c != '973' else 2)
def place(gs, x, y, l, h):
    a, b, c, d = unary_union(list(gs)).bounds; e = min(l / (c - a), h / (d - b))
    return [e, 0, 0, e, x + (l - (c - a) * e) / 2 - a * e, y + (h - (d - b) * e) / 2 - b * e]
def trace(g, mini=3):
    P = sorted(parts(g), key=lambda p: -p.area); P = [p for p in P if p.area > mini or p is P[0]]; s = ''
    for p in P:
        for an in [p.exterior, *p.interiors]: s += 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in list(an.coords)[:-1]) + 'z'
    return s
def dep(c, m, g, ep): return f'<path id="dep-{c}" d="{trace(affinity.affine_transform(g, m))}" fill="{teinte(c)}" stroke="#fbf8f1" stroke-width="{ep}" stroke-linejoin="round"><title>{D[c]["departement"]} : {D[c]["part_sans_site_a_eux_pct"]} %</title></path>'
L, H, M = 1500, 1710, 90
SE, SA = "'Instrument Serif',Georgia,serif", "Geist,'Helvetica Neue',Arial,sans-serif"
def txt(x, y, s, t, f=SA, c='#1a1814', p=400, anc='start', extra=''): return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{t}" font-weight="{p}" fill="{c}" text-anchor="{anc}"{extra}>{s}</text>'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}" width="{L}" height="{H}" role="img"><title>Part des professionnels RGE qui n’indiquent aucun site à eux, par département</title>',
     '<defs><pattern id="hachures" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#f3eee2"/><path d="M0 0v7" stroke="#a79a83" stroke-width="1.6"/></pattern></defs>',
     f'<rect width="{L}" height="{H}" fill="#fbf8f1"/>',
     txt(M, 150, f'<tspan font-family="{SA}" font-size="77" letter-spacing="-4">57</tspan> % des professionnels RGE n’indiquent', 88, SE, extra=' letter-spacing="-1"'),
     txt(M, 244, 'aucun site à eux dans l’annuaire officiel', 88, SE, extra=' letter-spacing="-1"'),
     txt(M, 302, f'Part par département. {nb(D["FR"]["sans_site_a_eux"])} établissements sur {nb(D["FR"]["etablissements_rge"])}, données de l’ADEME du 28 décembre 2026.', 27, c='#5c554b')]
m = place(geo.values(), M, 350, 1180, 1090); o.append('<g id="metropole">' + ''.join(dep(c, m, g, 1.5) for c, g in geo.items()) + '</g>')
# loupe : Paris et petite couronne
idf = {c: fin[c] for c in ('75', '92', '93', '94')}; mi = place(idf.values(), 1185, 395, 225, 225)
o.append('<g id="petite-couronne">' + ''.join(dep(c, mi, g, 2) for c, g in idf.items()) + '</g>' + txt(1185, 652, 'Paris et petite couronne', 23, c='#5c554b') + txt(1185, 682, 'Hauts-de-Seine : ' + D['92']['part_sans_site_a_eux_pct'] + NB + '%,', 21, c='#5c554b') + txt(1185, 708, 'la part la plus faible', 21, c='#5c554b'))
p15 = affinity.affine_transform(geo['15'], m).representative_point()
o.append(txt(round(p15.x) - 2, round(p15.y) - 11, 'Cantal', 18, c='#fbf8f1', p=500, anc='middle') + txt(round(p15.x) - 2, round(p15.y) + 9, D['15']['part_sans_site_a_eux_pct'] + NB + '%', 18, c='#fbf8f1', p=600, anc='middle'))
# légende
y = 772; o.append(txt(1185, y, 'Sans site à eux', 26, p=600))
for i, t in enumerate(LEG): o.append(f'<rect x="1185" y="{y+24+i*44}" width="34" height="28" rx="3" fill="{TEINTES[i]}"/>' + txt(1233, y + 47 + i * 44, t, 25))
o.append(f'<rect x="1185" y="{y+24+5*44}" width="34" height="28" rx="3" fill="url(#hachures)"/>' + txt(1233, y + 47 + 5 * 44, 'moins de 100', 25) + txt(1233, y + 77 + 5 * 44, 'établissements', 25))
# outre-mer
nom = {'971': 'Guadeloupe', '972': 'Martinique', '973': 'Guyane', '974': 'La Réunion', '976': 'Mayotte'}
for i, (c, g) in enumerate(dom.items()):
    x = M + i * 172; o.append(f'<g id="om-{c}">' + dep(c, place([g], x + 22, 1455, 100, 88), g, 1.2) + '</g>' + txt(x + 72, 1576, nom[c], 22, c='#5c554b', anc='middle'))
o += [f'<path d="M{M} 1614H{L-M}" stroke="#ddd4c5" stroke-width="1.5"/>',
      txt(M, 1652, 'Étude DIG16, décembre 2026, d’après la « Liste des entreprises RGE » de l’ADEME (Licence Ouverte). Fond de carte : IGN, Admin Express.', 21, c='#5c554b'),
      txt(M, 1682, 'dig16.fr/etude-sites-artisans-rge-france', 21, c='#7a5a2c', p=500), '</svg>']
S.write_text('\n'.join(o), encoding='utf-8')
print(S.stat().st_size, 'octets ; moins de 100 :', [D[c]['departement'] for c in D if c != 'FR' and petit(c)])
