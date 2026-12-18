#!/usr/bin/env bash
# Build the six PDFs (deck, proposal, AI statement; English and Czech) and copy them to submission/.
# Run from the repo root: bash export/build_pdfs.sh
# The deck needs headless Chrome: CHROME_PATH must point to it (see to_verify.md #2).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
OUT=submission
mkdir -p "$OUT"

PANDOC_OPTS=(--pdf-engine=xelatex --include-in-header=export/header.tex --lua-filter=export/layout.lua
  -V geometry:a4paper,margin=1.7cm,top=1.5cm,bottom=1.7cm -V fontsize=10pt -V linestretch=1.0
  -V mainfont="DejaVu Sans" -V monofont="DejaVu Sans Mono" -V monofontoptions=Scale=0.88
  -V colorlinks=true)

doc() { # src lang out resource_dir
  pandoc "$1" -M lang="$2" --resource-path="$4" "${PANDOC_OPTS[@]}" -o "$3"
  echo "built $3"
}

doc task2_product_proposal/proposal.md    en "$OUT/task2_proposal_en.pdf"     task2_product_proposal
doc task2_product_proposal/proposal_cs.md cs "$OUT/task2_proposal_cs.pdf"     task2_product_proposal
doc AI_statement.md                       en "$OUT/ai_statement_en.pdf"       .
doc AI_statement_cs.md                    cs "$OUT/ai_statement_cs.pdf"       .

: "${CHROME_PATH:?set CHROME_PATH to headless Chrome (to_verify.md #2)}"
for lang in en cs; do
  src=slides.md; [ "$lang" = cs ] && src=slides_cs.md
  npx @marp-team/marp-cli "task1_data_analysis/presentation/$src" --pdf --allow-local-files \
    -o "$OUT/task1_presentation_$lang.pdf" </dev/null
  echo "built $OUT/task1_presentation_$lang.pdf"
done
