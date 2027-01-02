#!/bin/bash
# Calcule toutes les images (environ 30 min sur 4 coeurs). A lancer dans un dossier de travail : bash tout.sh <dossier de travail>
set -e
ICI="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1/fin"; cd "$1"
[ -x rendu ] || g++ -O3 -march=native -ffast-math -pthread "$ICI/rendu.cpp" -o rendu
for e in 0 1 2 3 4; do python3 "$ICI/maison.py" $e m$e.bin; done
for q in canal mecanique ardoise acier fibro; do python3 "$ICI/echant.py" $q e_$q.bin; done
python3 "$ICI/frise.py" frise.bin
./rendu m0.bin fin/large.ppm 2000 1500 0 0 1 1 140 0
./rendu m0.bin fin/cheminee.ppm 1280 1280 .33 .17 .55 .463333 130 0
./rendu m0.bin fin/faitage.ppm 1280 1280 .53 .26 .75 .553333 130 0
./rendu m0.bin fin/mousse.ppm 1280 1280 .15 .23 .39 .55 130 0
./rendu m0.bin fin/gouttiere.ppm 1280 1280 .47 .43 .71 .75 130 0
for e in 0 1 2 3; do ./rendu m$e.bin fin/couche$e.ppm 1500 907 .42 .26 .85 .6067 130 0; done
./rendu m4.bin fin/neuf.ppm 2000 1500 0 0 1 1 130 1
for q in canal mecanique ardoise acier fibro; do ./rendu e_$q.bin fin/e_$q.ppm 880 660 0 0 1 1 140 0; done
./rendu frise.bin fin/egout.ppm 1810 224 0 0 1 1 160 0
for n in large neuf cheminee faitage mousse gouttiere couche0 couche1 couche2 couche3 e_canal e_mecanique e_ardoise e_acier e_fibro egout; do python3 "$ICI/convertir.py" $n; done
echo fini
