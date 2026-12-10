#!/bin/bash
# Bài 13 queue v2 (replaces run_queue.sh): one GPU job at a time. Seed 0 of every version is trained, then immediately scored on
# lidc_val, lidc_test and nlst501 (whole-volume inference) and evaluated; seeds 1-2 are trained afterwards (sensitivity, Amendment 1).
cd ~/paper13
wait_gpu() { while pgrep -f "src/train_yolo.py|src/detect.py" > /dev/null; do sleep 60; done; }
for s in 0 1 2; do for v in v8n 11n 26n v5n v10n 12n v9t v6n; do
  if [ ! -f runs/${v}_s${s}/run_info.json ]; then wait_gpu; venv/bin/python src/train_yolo.py $v $s > logs/train_${v}_s${s}.log 2>&1; fi
  if [ "$s" = 0 ] && [ -f runs/${v}_s0/run_info.json ]; then
    for set in lidc_val lidc_test nlst501; do
      [ -f data/cand/${v}_s0_${set}.csv ] && continue
      [ "$set" = nlst501 ] && ! [ -f data/meta/nlst501_scans.csv ] && continue
      wait_gpu; venv/bin/python src/detect.py $v 0 $set > logs/detect_${v}_${set}.log 2>&1
    done
    [ -f results/eval_${v}_s0.json ] || venv/bin/python src/evaluate.py $v 0 > logs/eval_${v}.log 2>&1
  fi
done; done
