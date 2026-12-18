#!/usr/bin/env bash
# Regenerate the cases and the committed sample scorecards under results/sample/.
set -euo pipefail
cd "$(dirname "$0")/.."
python -m fpa_evals generate
python -m fpa_evals run --model template
python -m fpa_evals run --model sloppy
python -m fpa_evals score --run template --out results/sample/template
python -m fpa_evals score --run sloppy --out results/sample/sloppy
cp runs/sloppy/seeded_errors.yaml results/sample/sloppy/seeded_errors.yaml
