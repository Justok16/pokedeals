#!/usr/bin/env python3
"""Fabrique la page d'étude avec la scène « cent lumières » et le bloc presse.
Usage : construire.py <page d'origine> <dossier de sortie>   (ne touche jamais à site-dig/ tout seul)"""
import re, shutil, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
src, sortie = Path(sys.argv[1]), Path(sys.argv[2])
t = src.read_text(encoding='utf-8')
if 'id="lumieres"' in t: sys.exit('page déjà transformée')

def un(t, a, b):
    if t.count(a) != 1: sys.exit(f'repère absent ou multiple ({t.count(a)}) : {a[:70]}')
    return t.replace(a, b)

options = re.search(r'<select id="dep">(.*?)</select>', t, re.S)[1]
SCENE = f'''<section class="nuit lumieres" aria-labelledby="lu-titre"><div class="cadre scene"><div class="t">
<h2 id="lu-titre"><span id="lu-ou">En France,</span> <span class="nb" id="lu-nb">57</span> professionnels RGE sur <span class="nb">100</span> n’indiquent aucun site à eux</h2>
<p class="detail" id="lu-detail" aria-live="polite">33&nbsp;665 établissements sur 58&nbsp;730, soit 57,3&nbsp;%.</p>
<p class="legende2"><span><i class="a"></i>un site à soi</span><span><i class="b"></i>aucun site indiqué</span></p>
<p class="place">Un point pour un professionnel sur cent. Sa place ne correspond à aucune adresse.</p>
</div><div class="g"><div class="choix"><label for="dep2">Voir votre département</label><select id="dep2">{options}</select></div>
<div class="gestes"><button type="button" id="lu-image">Enregistrer l’image</button><button type="button" id="lu-partage" hidden>Partager</button></div>
<p class="dit" id="lu-dit" role="status"></p>
</div><svg id="lumieres" role="img" aria-label="En France : sur cent points, 43 sont allumés." viewBox="0 0 1000 1000"></svg></div></section>
'''
t = un(t, '<div class="feuille"><div class="cadre grille">', SCENE + '<div class="feuille"><div class="cadre grille">')

PRESSE = '''<h2 id="presse">Journalistes, organismes&nbsp;: reprenez la carte</h2>
<p>La carte, les chiffres et l’image de chaque département sont libres de reprise, y compris dans un journal imprimé, avec la mention «&nbsp;Étude DIG16, décembre 2026, d’après les données ouvertes de l’ADEME&nbsp;».</p>
<div class="presse-dl"><a href="/etude-sites-artisans-rge-france/carte-rge-france.png" download>La carte de France<span>PNG, 3000 pixels</span></a>
<a href="/etude-sites-artisans-rge-france/carte-rge-france.pdf" download>La carte pour l’impression<span>PDF vectoriel</span></a>
<a href="/etude-sites-artisans-rge-france/donnees-departements.csv" download>Les chiffres par département<span>CSV</span></a>
<a href="#lu-titre">L’image de votre département<span>à choisir plus haut</span></a></div>
<p>Une question, un chiffre à vérifier&nbsp;? <a href="mailto:contact@dig16.fr">contact@dig16.fr</a>. Fond de carte&nbsp;: IGN, Admin Express (Licence Ouverte).</p>

'''
t = un(t, '<h2 id="questions">', PRESSE + '<h2 id="questions">')
t = un(t, '<li><a href="#questions">Questions fréquentes</a></li>', '<li><a href="#presse">Reprendre la carte</a></li>\n<li><a href="#questions">Questions fréquentes</a></li>')

# Précisions attendues par un journaliste : qui est compté, et pourquoi d'autres études donnent plus de sites
AFNIC = '''<h2 id="afnic">Beaucoup d’artisans ont un site. L’annuaire ne le montre pas</h2>
<p>Selon une étude de l’<a href="https://www.afnic.fr/observatoire-ressources/actualites/les-professionnels-du-btp-font-preuve-dune-grande-maturite-quant-a-leur-presence-en-ligne/" rel="noopener">Afnic</a> parue en mars 2025, 79&nbsp;% des 1&nbsp;001 professionnels du bâtiment interrogés ont un site. Les deux chiffres ne se contredisent pas. L’Afnic demande aux professionnels s’ils ont un site&nbsp;; nous regardons ce que voit un particulier dans l’annuaire officiel. Entre les deux, il y a les sites que personne n’a déclarés&nbsp;: une ligne à compléter, et le client les trouve.</p>

'''
t = un(t, '<h2 id="verifier">', AFNIC + '<h2 id="verifier">')
t = un(t, 'La liste comprend aussi des bureaux d’études, des architectes et des agences de grands groupes.',
       'La liste comprend aussi des bureaux d’études, 4&nbsp;558 architectes et des agences de grands groupes. Ils ne gonflent pas le résultat&nbsp;: sans les architectes, la part monte à 58,3&nbsp;%, et à environ 60&nbsp;% pour les seules entreprises de travaux (comptage du 1er janvier 2027).')
m = re.search(r'<script>\(function\(\)\{var D=(\{.*?\});var s=document\.getElementById.*?</script>', t, re.S)
if not m: sys.exit('données introuvables')
t = t.replace(m[0], f'<script>window.ETUDE_RGE={m[1]}</script>\n<script src="/etude-sites-artisans-rge-france/etude.js?v=20270101" defer></script>')
t = un(t, '<link rel="stylesheet" href="/moteur/guide.css?v=20261229">', '<link rel="stylesheet" href="/moteur/guide.css?v=20261229">\n<link rel="stylesheet" href="/etude-sites-artisans-rge-france/etude.css?v=20270101">')
sortie.mkdir(parents=True, exist_ok=True)
(sortie / 'index.html').write_text(t, encoding='utf-8')
for f in ('etude.js', 'etude.css'): shutil.copy(ICI / f, sortie / f)
shutil.copytree(ICI / 'contours', sortie / 'contours', dirs_exist_ok=True)
print('ok', len(t))
