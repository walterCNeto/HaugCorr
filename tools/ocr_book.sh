#!/bin/bash
PDF="$1"; OUT="$2"; N=$(pdfinfo "$PDF" | awk '/Pages/{print $2}')
ocr_page() { p=$1; [ -s "$OUT/p$(printf %03d $p).txt" ] && return; pdftoppm -f $p -l $p -r 200 -gray -png "$PDF" "$OUT/tmp_$p"; f=$(ls $OUT/tmp_${p}*.png); tesseract "$f" "$OUT/p$(printf %03d $p)" --psm 6 >/dev/null 2>&1; rm -f "$f"; }
export -f ocr_page; export PDF OUT
seq 1 $N | xargs -P 2 -I{} bash -c 'ocr_page {}'
echo DONE > "$OUT/_done"
