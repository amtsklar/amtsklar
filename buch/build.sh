#!/usr/bin/env bash
# Baut EPUB, PDF und Cover für beide Sprachen nach ./fertig
# TEST=1 ./build.sh baut stattdessen Leseexemplare mit Fragebogen nach ./leseexemplar
set -euo pipefail; export LC_ALL=C.UTF-8 LANG=C.UTF-8  # sonst zerlegt pandoc Umlaute im Titel
cd "$(dirname "$0")"; source ./config.sh; OUT=fertig; [ -n "${TEST:-}" ] && OUT=leseexemplar; export TEST="${TEST:-}"; mkdir -p $OUT .tmp
build(){ L=$1; TITEL=$2; UNTER=$3; DATEI=$4; ISBN=$5; TOC=$6; NOTES=$7
  python3 cover.py $L "$AUTOR" .tmp/cover-$L.svg
  node shot.js cover .tmp/cover-$L.svg $OUT/$DATEI-Cover.jpg
  python3 bilder.py $L .tmp/svg/$L; node shot.js bilder .tmp/svg/$L .tmp/bilder/$L; python3 klein.py .tmp/bilder/$L
  python3 manuskript.py $L > .tmp/$L.md
  M=(--metadata title="$TITEL" --metadata subtitle="$UNTER" --metadata author="$AUTOR" --metadata lang="$([ $L = de ] && echo de || echo en-US)")
  [ -n "$ISBN" ] && M+=(--metadata identifier="urn:isbn:$ISBN")
  pandoc .tmp/$L.md -f markdown+smart-implicit_figures --resource-path=.tmp -t epub3 "${M[@]}" --epub-title-page=false --metadata toc-title="$TOC" --toc --toc-depth=1 --split-level=1 --css epub.css --epub-metadata=meta-$L.xml --epub-cover-image=$OUT/$DATEI-Cover.jpg -o $OUT/$DATEI.epub
  printf '<section class="cover"><img alt="Cover" src="%s"></section>' "../$OUT/$DATEI-Cover.jpg" > .tmp/cv-$L.html
  pandoc .tmp/$L.md -s -f markdown-implicit_figures -t html5 "${M[@]}" --metadata toc-title="$TOC" --toc --toc-depth=1 --css ../print.css -B .tmp/cv-$L.html -o .tmp/$L.html
  node shot.js pdf .tmp/$L.html $OUT/$DATEI.pdf
}
build de "Alle Arschlöcher wieder" "Schwierige Verwandte zähmen leicht gemacht" Alle-Arschloecher-wieder "$ISBN_DE" Inhalt Anmerkungen & A=$!
build en "Home for the Assholes" "How to Tame Difficult Relatives, Survive Every Holiday, and Still Get Dessert" Home-for-the-Assholes "$ISBN_EN" Contents Notes & B=$!
wait $A; wait $B
[ -n "${KEEP:-}" ] || rm -rf .tmp; ls -la $OUT
