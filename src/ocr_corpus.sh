#!/bin/sh
# OCR the image-only papers into corpus/text/.  Skips files already done, so it
# is safe to re-run.  pdftotext returns noise for these; everything else is
# extracted directly by build_corpus.py.
cd "`dirname $0`/.." || exit 1
mkdir -p corpus/text
python3 -c "
import json
print('\n'.join(json.load(open('corpus/filelist.json'))['scan']))" | while read f; do
  out="corpus/text/`echo $f | tr '/' '_' | sed 's/\.pdf$/.txt/'`"
  [ -s "$out" ] && continue
  tmp=`mktemp -d`
  pdftoppm -r 300 -gray -png "$f" "$tmp/p" 2>/dev/null
  for png in "$tmp"/p-*.png; do
    tesseract "$png" stdout --psm 6 2>/dev/null
  done > "$out"
  echo "ocr `wc -c < $out` $out"
  rm -rf "$tmp"
done
echo "OCR DONE"
