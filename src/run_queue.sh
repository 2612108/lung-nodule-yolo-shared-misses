#!/bin/bash
# Bài 13 Amendment 1 queue: seed 0 for all versions, then seeds 1 and 2; one GPU job at a time; skips finished runs.
cd ~/paper13
for s in 0 1 2; do for v in v8n 11n 26n v5n v10n 12n v9t v6n; do
  [ -f runs/${v}_s${s}/run_info.json ] && continue
  while pgrep -f "src/train_yolo.py" > /dev/null; do sleep 60; done
  venv/bin/python src/train_yolo.py $v $s > logs/train_${v}_s${s}.log 2>&1
done; done
