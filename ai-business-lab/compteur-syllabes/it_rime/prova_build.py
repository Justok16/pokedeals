#!/usr/bin/env python3
"""Costruisce le pagine del rimario in una cartella di prova (non in ../site) per i controlli nel browser.

    python3 it_rime/prova_build.py /percorso/cartella [BASE]

Copia anche le pagine italiane già pubblicate (da ../site/it) per poter seguire i collegamenti interni.
"""
import sys, os, shutil
QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
dest = os.path.abspath(sys.argv[1])
BASE = (sys.argv[2] if len(sys.argv) > 2 else "https://syllabeo.com").rstrip("/")
sys.path.insert(0, RADICE); sys.path.insert(0, QUI)
css = open(os.path.join(RADICE, "gabarit", "style.css"), encoding="utf-8").read()
sorgente = open(os.path.join(RADICE, "build.py"), encoding="utf-8").read()
inizio = sorgente.index('css += """') + len('css += """')
css += sorgente[inizio:sorgente.index('"""', inizio)]                  # lo stesso CSS aggiunto da build.py
favicon = open(os.path.join(RADICE, "gabarit", "favicon.html"), encoding="utf-8").read()
os.makedirs(os.path.join(dest, "site"), exist_ok=True)
os.makedirs(os.path.join(dest, "site", "it"), exist_ok=True)
for nome in ("it.html", "it/contatore-di-sillabe.html", "it/note-legali.html"):   # pagine vicine, solo per i collegamenti
    origine = os.path.join(RADICE, "site", nome)
    if os.path.isfile(origine):
        shutil.copyfile(origine, os.path.join(dest, "site", nome))
os.chdir(dest)
import build_rime
urls = build_rime.construire(BASE, css, favicon)
print(len(urls), "pagine scritte in", os.path.join(dest, "site"))
