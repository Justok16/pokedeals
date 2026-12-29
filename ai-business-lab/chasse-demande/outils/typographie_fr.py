#!/usr/bin/env python3
"""Typographie française des pages de dig16.fr (29/12/2026) : ne touche que les textes visibles (ni balises, ni scripts).

    python3 outils/typographie_fr.py             # signale (code 1 s'il reste une faute)
    python3 outils/typographie_fr.py --corriger  # corrige

Apostrophe courbe entre deux lettres ; espace insécable à l'intérieur des guillemets et devant : ; ? ! % € ; « e-mail » jamais coupé.
"""
import glob, os, re, sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site-dig')
N = '(?:\u00a0|\u202f|&nbsp;|&#160;|&#8239;)'
REGLES = [
    ('apostrophe droite', re.compile(r"(?<=[A-Za-zÀ-ÿœ])'(?=[A-Za-zÀ-ÿœ«])"), '’'),
    ('guillemet ouvrant collé', re.compile(rf'«(?!{N}|\s)'), '«&nbsp;'),
    ('guillemet ouvrant, espace simple', re.compile(r'«[ \n]'), '«&nbsp;'),
    ('guillemet fermant collé', re.compile(rf'(?<!\u00a0)(?<!\u202f)(?<!&nbsp;)(?<![\s>«])»'), '&nbsp;»'),
    ('guillemet fermant, espace simple', re.compile(r'(?<=\S) »'), '&nbsp;»'),
    ('espace simple devant : ; ? !', re.compile(r'(?<=[\wÀ-ÿ)»%€]) (?=[:;?!](?:\s|$|<))'), '&nbsp;'),
    ('espace simple devant % ou €', re.compile(r'(?<=\d) (?=[%€])'), '&nbsp;'),
]
HORS = re.compile(r'(<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<!--.*?-->|<[^>]+>)', re.S)


def passer(t, corriger):
    morceaux, vus = HORS.split(t), []
    dans_corps = False
    for i, m in enumerate(morceaux):
        if m.startswith('<body'):
            dans_corps = True
        if i % 2 or not dans_corps:
            continue
        for nom, motif, par in REGLES:
            for k in motif.finditer(m):
                vus.append((nom, m[max(0, k.start() - 18):k.end() + 18].replace('\n', ' ')))
            if corriger:
                m = motif.sub(par, m)
        morceaux[i] = m
    return ''.join(morceaux), vus


if __name__ == '__main__':
    corriger, reste = '--corriger' in sys.argv, 0
    pages = [p for p in glob.glob(SITE + '/*.html') + glob.glob(SITE + '/*/index.html') if '/demos/' not in p]
    for p in sorted(pages):
        t = open(p, encoding='utf-8').read()
        n, vus = passer(t, corriger)
        if corriger and n != t:
            open(p, 'w', encoding='utf-8').write(n)
            vus = passer(n, False)[1]
        reste += len(vus)
        print('OK    ' if not vus else 'ALERTE', os.path.relpath(p, SITE), len(vus) or '', vus[:4] or '')
    sys.exit(bool(reste))
