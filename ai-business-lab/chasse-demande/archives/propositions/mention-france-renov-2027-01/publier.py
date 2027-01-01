#!/usr/bin/env python3
"""Met /mention-france-renov/ dans site-dig, une fois la page validée par l'utilisateur (01/01/2027).

    python3 publier.py AAAA-MM-JJ      (date du jour de mise en ligne ; sans effet si relancé)

Ensuite : test_pages.py sans ALERTE, pages_markdown.py, sitemap_lastmod.py, guides.py (doit dire « à jour »), essai du test sur la page en ligne, IndexNow.
"""
import glob, os, re, shutil, subprocess, sys

ICI = os.path.dirname(os.path.abspath(__file__))
R = ICI
while not os.path.isdir(os.path.join(R, 'site-dig')):
    R = os.path.dirname(R)
SITE, N, TEXTE = os.path.join(R, 'site-dig'), 'mention-france-renov', 'Mention France Rénov’&nbsp;: testez votre site'
jour = sys.argv[1]
subprocess.run([sys.executable, os.path.join(ICI, 'construire.py'), jour, os.path.join(SITE, N)], check=True)
for f in ('mention.css', 'mention.js'):
    shutil.copyfile(os.path.join(ICI, N, f), os.path.join(SITE, N, f))
shutil.copyfile(os.path.join(ICI, 'images', N + '.jpg'), os.path.join(SITE, 'img', N + '.jpg'))


def changer(chemin, avant, apres, marque=N):
    p = os.path.join(R, chemin)
    t = open(p, encoding='utf-8').read()
    if marque in t:
        return print('déjà fait', chemin)
    if t.count(avant) < 1:
        sys.exit(f'ALERTE : repère introuvable dans {chemin}')
    open(p, 'w', encoding='utf-8').write(t.replace(avant, apres, 1))
    print('fait', chemin)


# lien dans le pied de chaque page, devant celui de la facturation électronique (ou de l'étude, sur les pages qui n'ont pas le premier)
for p in sorted(glob.glob(os.path.join(SITE, '*.html')) + glob.glob(os.path.join(SITE, '*', 'index.html'))):
    t = open(p, encoding='utf-8').read()
    if f'href="/{N}/"' in t or f'/{N}/index.html' in p:
        continue
    pied = re.search(r'<div class="pied-liens">.*?</div>', t, re.S)
    if not pied:
        continue
    repere = next((x for x in ('<a href="/facturation-electronique-artisans/">', '<a href="/etude-sites-artisans-rge-france/">', '<a href="/mentions-legales">') if x in pied.group(0)), None)
    if not repere:
        print('sans repère', os.path.relpath(p, SITE)); continue
    t = t[:pied.start()] + pied.group(0).replace(repere, f'<a href="/{N}/">{TEXTE}</a>{repere}', 1) + t[pied.end():]
    open(p, 'w', encoding='utf-8').write(t); print('lien', os.path.relpath(p, SITE))
# un lien de plus en fin d'article, là où le lecteur est concerné (pages lues par des entreprises du bâtiment)
for p in ('etude-sites-artisans-rge-france', 'etude-sites-artisans-rge-charente', 'site-internet-artisan', 'facturation-electronique-artisans'):
    f = os.path.join(SITE, p, 'index.html'); t = open(f, encoding='utf-8').read()
    blocs = list(re.finditer(r'<div class="liens">.*?</div>', t, re.S))
    if blocs and N not in blocs[-1].group(0):
        i = blocs[-1].end() - len('</div>')
        open(f, 'w', encoding='utf-8').write(t[:i] + f'<a href="/{N}/">Mention France Rénov’ : le test gratuit</a>'.replace(' :', '&nbsp;:') + t[i:]); print('lien en fin d’article', p)
# le pied de la page elle-même est repris du modèle avant l'ajout : pas de lien vers elle-même
changer('site-dig/functions/_middleware.js', '  "/mentions-legales": ', f'  "/{N}/": "/md/{N}.md",\n  "/mentions-legales": ')
changer('site-dig/llms.txt', '- [Mentions légales]', f'- [Mention France Rénov’ obligatoire depuis le 1er octobre 2026 (arrêté du 7 juillet 2026) : test gratuit d’un site, message officiel, code à coller, mesures des imprimés, amende, sources](https://dig16.fr/{N}/)\n- [Mentions légales]')
changer('site-dig/sitemap.xml', '</urlset>', f'  <url><loc>https://dig16.fr/{N}/</loc><lastmod>{jour}</lastmod></url>\n</urlset>')
changer('outils/pages_markdown.py', '    "/etude-sites-artisans-rge-france/": ', f'    "/{N}/": ("{N}/index.html", "md/{N}.md"),\n    "/etude-sites-artisans-rge-france/": ')
p = os.path.join(R, 'outils/test_pages.py'); t = open(p, encoding='utf-8').read()
if N not in t:
    t = t.replace("'/metiers/', ", f"'/metiers/', '/{N}/', ", 1).replace("'site-internet-artisan/index.html', ", f"'site-internet-artisan/index.html', '{N}/index.html', ", 1)
    open(p, 'w', encoding='utf-8').write(t); print('fait outils/test_pages.py')
