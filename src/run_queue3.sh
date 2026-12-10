#!/bin/bash
# Bài 13 queue v3: seed-variability sensitivity (Amendment 1). Waits for run_queue2.sh (which trains seeds 1-2 but only scores
# seed 0), then scores every trained seed-1/2 model on lidc_val, lidc_test, nlst501 and evaluates it. One GPU job at a time.
cd ~/paper13
while pgrep -f "[r]un_queue2.sh" > /dev/null; do sleep 300; done
wait_gpu() { while pgrep -f "src/train_yolo.py|src/detect.py" > /dev/null; do sleep 60; done; }
for s in 1 2; do for v in v8n 11n 26n v5n v10n 12n v9t v6n; do
  [ -f runs/${v}_s${s}/run_info.json ] || continue
  for set in lidc_val lidc_test nlst501; do
    [ -f data/cand/${v}_s${s}_${set}.csv ] && continue
    wait_gpu; venv/bin/python src/detect.py $v $s $set > logs/detect_${v}_s${s}_${set}.log 2>&1
  done
  [ -f results/eval_${v}_s${s}.json ] || venv/bin/python src/evaluate.py $v $s > logs/eval_${v}_s${s}.log 2>&1
done; done
