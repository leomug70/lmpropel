#!/bin/sh
# Build Cloudflare Pages : copie uniquement le site public dans dist/ (sans les outils internes).
set -e
rm -rf dist && mkdir dist
cp index.html 404.html maintenance.html favicon.svg og-image.png robots.txt dist/
cp *.dc.html dist/
cp -r _runtime assets maquettes dist/
# Outils exclus : admin.html, cockpit.html, croquis.html, devis.html
# Chemins GitHub Pages (/lmpropel/...) -> racine du domaine
sed -i 's#/lmpropel/#/#g' dist/404.html
echo "Build OK : $(find dist -type f | wc -l) fichiers"
