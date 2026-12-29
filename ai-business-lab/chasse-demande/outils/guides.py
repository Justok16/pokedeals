#!/usr/bin/env python3
"""Pages à lire de dig16.fr, édition 2 (29/12/2026) : une seule mise en page pour toutes (`site-dig/moteur/guide.css`).

    python3 outils/guides.py            # convertit les pages encore à l'ancienne mise en page (sans effet sur les autres)
    python3 outils/guides.py --textes <dossier-avant>   # prouve que les textes n'ont pas changé

Ouverture sombre (titre, date, introduction, image propre au sujet), puis lecture sur papier clair avec sommaire.
Les textes ne sont jamais réécrits ici. `etude_rge/page.py` passe aussi par `convertir()`.
"""
import html, os, re, sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site-dig')
V = '20261229'
PAGES = ['site-internet-artisan/index.html', 'creation-site-internet-charente/index.html', 'contrat-site-internet-artisan/index.html',
         'facturation-electronique-artisans/index.html', 'etude-sites-artisans-rge-charente/index.html',
         'etude-sites-artisans-rge-france/index.html', 'mentions-legales.html']
EMBLEME = ('<svg class="logo-embleme" viewBox="20 20 160 160" aria-hidden="true"><rect x="24" y="24" width="152" height="152" rx="30" fill="none" stroke="#c8a46e" stroke-width="2.2"/>'
           '<rect x="31" y="31" width="138" height="138" rx="24" fill="none" stroke="#c8a46e" stroke-width=".8" opacity=".5"/>'
           '<text x="90" y="136" text-anchor="middle" font-family="Instrument Serif,Georgia,serif" font-size="116" fill="#c8a46e">D</text>'
           '<text x="134" y="136" text-anchor="middle" font-family="Instrument Serif,Georgia,serif" font-style="italic" font-size="42" fill="#efe9df">16</text></svg>')
HAUT = ('<header class="haut"><div class="cadre"><a href="/" class="logo">' + EMBLEME + '<span class="logo-mot"><span>DIG<em>16</em></span></span></a>\n'
        '<nav class="menu" aria-label="Menu"><a href="/#demos">Démos</a><a href="/#offres">Offres</a><a href="/prestige">Prestige</a><a href="/le-projet/">Le projet</a>'
        '<a class="cta" href="/#contact">Ma démo gratuite</a></nav></div></header>')
TELS = ('<figure class="telephones">' + ''.join(
    f'<img src="/img/{n}-300.webp" srcset="/img/{n}-300.webp 300w, /img/{n}-470.webp 470w, /img/{n}.webp 560w" sizes="(max-width:860px) 44vw, 236px" width="560" height="1212" alt="{a}"{p}>'
    for n, a, p in (('vitrine-garage2-tel', 'Site de démonstration DIG16 sur téléphone : page d’accueil d’un garage automobile', ' fetchpriority="high"'),
                    ('vitrine-paysagiste2-tel', 'Site de démonstration DIG16 sur téléphone : page d’accueil d’un paysagiste', ''))) + '</figure>')
DATES = ('<div class="dates"><div><b>Recevoir</b><span><time datetime="2026-09-01">Depuis le 1<sup>er</sup>&nbsp;septembre&nbsp;2026</time>toutes les entreprises</span></div>'
         '<div><b>Émettre</b><span><time datetime="2027-09-01">À partir du 1<sup>er</sup>&nbsp;septembre&nbsp;2027</time>petites et moyennes entreprises, micro-entreprises</span></div></div>')


def nu(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\xa0', ' ').replace('\u202f', ' ')).strip()


def points(sans, introuvable, reste):
    """Un carré par établissement : on voit la proportion sans lire un pourcentage."""
    total, col, c = sans + introuvable + reste, 25, []
    for i in range(total):
        x, y = i % col * 10, i // col * 10
        cl = 'fill="#c8a46e"' if i < sans else 'fill="#7d6a4b"' if i < sans + introuvable else 'fill="none" stroke="#7d7568" stroke-width=".8"'
        c.append(f'<rect x="{x + .5:g}" y="{y + .5:g}" width="7.6" height="7.6" rx="1" {cl}/>')
    return (f'<figure class="points"><svg viewBox="0 0 {col * 10 - 1} {-(-total // col) * 10}" aria-hidden="true">{"".join(c)}</svg>'
            f'<figcaption><span><i class="p1"></i>{sans} établissements n’indiquent aucun site à eux</span>'
            f'<span><i class="p2"></i>{introuvable} ont un nom de domaine introuvable</span>'
            f'<span><i class="p3"></i>{reste} indiquent un site dont le nom de domaine existe</span></figcaption></figure>')


def prendre(c, motif):
    m = re.search(motif, c, re.S)
    return (m.group(0), c[:m.start()] + c[m.end():]) if m else ('', c)


def corps(c, page):
    """c = contenu de <main> à l'ancienne mise en page ; rend le nouveau."""
    c = re.sub(r'</?article>', '', c).strip()
    photo, c = prendre(c, r'<figure class="bandeau">.*?</figure>')
    fil, c = prendre(c, r'<nav aria-label="Fil d’Ariane".*?</nav>')
    h1, c = prendre(c, r'<h1>.*?</h1>')
    date, c = prendre(c, r'<p class="date">.*?</p>')
    chapo, c = prendre(c, r'<p class="chapo">.*?</p>')
    if page == 'mentions-legales.html':
        date, c = prendre(c, r'<p>Dernière mise à jour.*?</p>')
        date = date.replace('<p>', '<p class="date">')
    avant = c.split('<h2', 1)[0]
    resume, _ = prendre(avant, r'<div class="reponse">.*?</div>')
    chiffres, _ = prendre(avant, r'<div class="chiffres">.*?</div>\s*</div>')
    somm, c = prendre(c, r'<nav class="sommaire".*?</nav>')
    for bloc in (resume, chiffres):
        c = c.replace(bloc, '', 1) if bloc else c
    fil = fil and '<nav class="fil" aria-label="Fil d’Ariane"><a href="/">Accueil</a> › ' + nu(fil).split('›', 1)[1].strip() + '</nav>\n'

    # la carte de France sort du texte : elle prend toute la largeur
    carte, c = prendre(c, r'<h2 id="carte">.*?</figure>') if 'carte-fr' in c else ('', c)
    if carte:
        fig, cote = prendre(carte, r'<figure class="carte-fr">.*?</figure>')
        carte = f'<section class="nuit"><div class="cadre"><div class="cote">\n{cote.strip()}\n</div>\n{fig}</div></section>\n'

    # vraies cases à cocher ; les réponses de DIG16 ne sont pas des cases
    c = re.sub(r'(<h2 id="dig16">.*?)<ul class="verif">', r'\1<ul class="engagements">', c, flags=re.S)
    c = re.sub(r'<ul class="verif">.*?</ul>', lambda m: re.sub(r'<li>(.*?)</li>', r'<li><label><input type="checkbox"><span>\1</span></label></li>', m.group(0), flags=re.S), c, flags=re.S)
    # le « 1 » de la police à empattements se lit « l » : numéros des titres dans l'autre police
    c = re.sub(r'(<h2[^>]*>)(\d+\.)', r'\1<span class="no">\2</span>', c)
    if 'class="retour"' in c:
        c = re.sub(r'<a class="retour" (href="[^"]*")>(.*?)</a>\s*<p[^>]*>(.*?)</p>', r'<div class="appel"><a class="btn" \1>\2</a><p>\3</p></div>', c, flags=re.S)
    # sommaire fabriqué avec les titres quand la page n'en a pas
    if not somm:
        def ancre(m):
            if 'id="' in m.group(1) or nu(m.group(2)) == 'Sources':
                return m.group(0)
            ancre.n += 1
            return f'<h2 id="partie-{ancre.n}"{m.group(1)}>{m.group(2)}</h2>'
        ancre.n = 0
        c = re.sub(r'<h2([^>]*)>(.*?)</h2>', ancre, c, flags=re.S)
        titres = re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', c, re.S)
        somm = '<nav class="sommaire" aria-label="Sommaire">\n<ol>\n' + ''.join(f'<li><a href="#{i}">{re.sub("</?span[^>]*>", "", x)}</a></li>\n' for i, x in titres) + '</ol>\n</nav>'

    titre = f'{fil}{h1}\n{date}'.strip()
    if photo:
        img = re.search(r'<img[^>]*>', photo).group(0)
        img = re.sub(r'sizes="[^"]*"', 'sizes="(max-width:860px) 100vw, 46vw"', img)
        haut = f'<div class="ouverture photo"><div class="cadre">\n{titre}\n{chapo}\n</div>\n<div class="visuel">{img}</div></div>'
    else:
        if page.startswith('creation-site'):
            interieur = f'<div class="deux centre"><div>\n{titre}\n{chapo}\n</div>\n{TELS}</div>\n{chiffres}'
        elif page.startswith('etude-sites-artisans-rge-charente'):
            n = [int(re.search(r'data-label="Nombre">(?:<b>)?(\d+)', l).group(1)) for l in re.findall(r'<tr><td data-label="Mesure">.*?</tr>', c)]
            total, sans, introuvable, reste = n[0], n[4], n[5], n[6]
            assert sans + introuvable + reste == total, n
            interieur = f'<div class="deux centre"><div>\n{titre}\n{chapo}\n</div>\n{points(sans, introuvable, reste)}</div>\n{chiffres}'
        elif chapo:
            interieur = f'<div class="deux"><div>\n{titre}\n</div>\n{chapo}</div>\n' + (chiffres or (DATES if page.startswith('facturation') else ''))
        else:
            interieur = titre
        haut = f'<div class="ouverture"><div class="cadre">{interieur}</div></div>'
    # petit tableau de nombres : il reste un tableau sur téléphone ; les autres deviennent des fiches
    c = re.sub(r'<div class="defile">(?=(.*?)</table>)', lambda m: f'<div class="defile {"court" if "data-label=\"Nombre\"" in m.group(1) else "long"}">', c, flags=re.S)
    resume = resume.replace('class="reponse"', 'class="resume"')
    c = re.sub(r'\n{3,}', '\n\n', c).strip()
    return (f'\n<article>\n{haut}\n{carte}<div class="feuille"><div class="cadre grille{"" if resume else " sans-resume"}">\n'
            + (resume + '\n' if resume else '') + f'{somm}\n<div class="texte">\n{c}\n</div>\n</div></div>\n</article>\n')


def titres(t):
    """Dans un titre, un mot court à trait d'union (« suis-je », « 2026-2027 ») ne se coupe pas en fin de ligne."""
    def mot(k):
        return f'<span class="mot">{k.group(0)}</span>' if len(k.group(0)) < 17 else k.group(0)

    def titre(m):
        morceaux = re.split(r'(<[^>]+>)', m.group(0))
        for i in range(0, len(morceaux), 2):
            if not (i and 'class="mot"' in morceaux[i - 1]):
                morceaux[i] = re.sub(r'(?<![\w-])\w+(?:-\w+){1,3}(?![\w-])', mot, morceaux[i].replace('&#8209;', '-'))
        return ''.join(morceaux)
    return re.sub(r'<h([123])\b[^>]*>.*?</h\1>', titre, t, flags=re.S)


def convertir(t, page):
    if 'moteur/guide.css' in t:
        return t
    t = re.sub(r'<style[^>]*>.*?</style>\s*', '', t, flags=re.S)
    t = re.sub(r'\s*<link rel="stylesheet" href="/moteur/vitrine\.css[^>]*>', '', t)
    t = re.sub(r'(<link rel="stylesheet" href="/moteur/polices/[^>]*>)', rf'\1\n<link rel="stylesheet" href="/moteur/guide.css?v={V}">', t, count=1)
    t = re.sub(r'<header>.*?</header>', lambda _: HAUT, t, count=1, flags=re.S)
    a, b = re.search(r'<main id="contenu"[^>]*>', t), t.index('</main>')
    t = t[:a.start()] + '<main id="contenu">' + corps(t[a.end():b], page) + t[b:]
    return titres(t).replace('<script src="/mesure.js" defer>', f'<script src="/moteur/guide.js?v={V}" defer></script>\n<script src="/mesure.js" defer>', 1)


def mots(t):
    m = t[t.index('<main'):t.index('</main>')]
    m = re.sub(r'<(nav class="sommaire|figcaption|figure class="(?:points|telephones)|div class="dates").*?</(nav|figcaption|figure|div></div)>', ' ', m, flags=re.S)
    return sorted(re.findall(r'\w+', nu(re.sub(r'</?em>|<span class="mot">', '', m))))


if __name__ == '__main__':
    if '--textes' in sys.argv:
        d, faux = sys.argv[-1], 0
        for p in PAGES:
            x, y = (mots(open(os.path.join(r, p), encoding='utf-8').read()) for r in (d, SITE))
            from collections import Counter
            moins, plus = Counter(x) - Counter(y), Counter(y) - Counter(x)
            faux += bool(moins or plus)
            print('OK    ' if not (moins or plus) else 'ALERTE', p, len(x), 'mots', dict(moins) or '', dict(plus) or '')
        sys.exit(bool(faux))
    for p in PAGES:
        f = os.path.join(SITE, p)
        t = open(f, encoding='utf-8').read()
        n = convertir(t, p)
        if n != t:
            open(f, 'w', encoding='utf-8').write(n)
        print('converti' if n != t else 'à jour  ', p, len(n) // 1024, 'Ko')
