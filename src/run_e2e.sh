#!/bin/bash
# Bài 13 Secondary 3 chain (CPU only, niced): prep volumes, detect for every version with a trained seed-0 model, then analyze.
cd ~/paper13; export CUDA_VISIBLE_DEVICES=""
nice -n 10 ~/paper_fm/venv/bin/python src/end_to_end.py prep > logs/e2e_prep.log 2>&1 || exit 1
for v in v8n 11n 26n v5n v10n 12n v9t v6n; do
  [ -f results/eval_${v}_s0.json ] || continue
  [ -f data/cand/${v}_s0_e2e.csv ] || nice -n 10 venv/bin/python src/end_to_end.py detect $v > logs/e2e_detect_${v}.log 2>&1
done
nice -n 10 ~/paper_fm/venv/bin/python src/end_to_end.py analyze > logs/e2e_analyze.log 2>&1
