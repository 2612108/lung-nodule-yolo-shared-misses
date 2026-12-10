"""Bài 13 descriptive endpoint (protocol v1 section 4): parameters, GFLOPs and inference time per scan for each version.
Parameters / GFLOPs: the architecture as trained (ultralytics 8.4.231 config, nc = 1), built on CPU; GFLOPs at imgsz 512 (training and
inference size), one 512x512x3 image. Same numbers as model.info() on the trained weights, but computed from the config so that runs/ is
not touched while training is live (a check against best.pt can be added after training).
Inference time per scan on the RTX 3060: the detect logs carry no timing, and no GPU timing job is run now -> sec_per_scan = null.
CPU time per scan from the end-to-end detection logs (src/end_to_end.py, 8 threads, niced) is reported separately when available.
-> results/descriptive.json (all 8 versions) or results/descriptive_partial.json.
usage: CUDA_VISIBLE_DEVICES="" venv/bin/python src/descriptive.py"""
import os, re, json, glob
os.environ["CUDA_VISIBLE_DEVICES"] = ""
import torch
from ultralytics.nn.tasks import DetectionModel
from ultralytics.utils.torch_utils import get_flops
H = os.path.expanduser("~/paper13")
CFG = {"v5n": "yolov5nu.yaml", "v6n": "yolov6n.yaml", "v8n": "yolov8n.yaml", "v9t": "yolov9t.yaml", "v10n": "yolov10n.yaml",
       "11n": "yolo11n.yaml", "12n": "yolo12n.yaml", "26n": "yolo26n.yaml"}
def cpu_time(v):
    f = f"{H}/logs/e2e_detect_{v}.log"
    if not os.path.exists(f): return None
    t = [(int(a), int(b)) for a, b in re.findall(r"^\S+ (\d+) / \d+ (\d+) s$", open(f).read(), re.M)]
    return round(t[-1][1] / t[-1][0], 1) if len(t) > 1 and t[-1][0] > 0 else None
res, notes = {}, ["GFLOPs at 512x512 input (ultralytics get_flops, thop).", "sec_per_scan (GPU) is null: no timing in detect logs; no GPU timing run.",
                  "cpu_sec_per_scan_e2e: wall time per NLST scan of the niced CPU detection in end_to_end.py (8 threads, shared machine); descriptive only."]
for v, c in CFG.items():
    try:
        m = DetectionModel(c, nc=1, verbose=False).eval()
        res[v] = dict(config=c, params=int(sum(p.numel() for p in m.parameters())), gflops=round(float(get_flops(m, imgsz=512)), 2),
                      sec_per_scan=None, cpu_sec_per_scan_e2e=cpu_time(v))
    except Exception as e:
        res[v] = dict(config=c, error=repr(e)[:200])
    print(v, res[v], flush=True)
ok = all("params" in r for r in res.values())
json.dump(dict(res, notes=notes), open(f"{H}/results/{'descriptive' if ok else 'descriptive_partial'}.json", "w"), indent=1)
