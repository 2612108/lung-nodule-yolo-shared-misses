"""Bài 13 post hoc (after mock review r1): miss-set overlap BETWEEN SEEDS of the same version vs BETWEEN VERSIONS at the same seed.
Per-nodule detection at each run's own 1-FP/scan validation threshold (data/eval/<v>_s<k>.csv from evaluate.py). Jaccard and Cohen's kappa.
-> results/seed_overlap.json   usage: ~/paper_fm/venv/bin/python src/seed_overlap.py"""
import os, json, itertools, numpy as np, pandas as pd
H = os.path.expanduser("~/paper13"); D = f"{H}/data"; VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]
def kap(a, b):
    po = (a == b).mean(); pa, pb = a.mean(), b.mean(); pe = pa * pb + (1 - pa) * (1 - pb); return (po - pe) / (1 - pe)
def jac(a, b): return (a & b).sum() / max(1, (a | b).sum())
OUT = {"note": "post hoc; each run uses its own validation threshold"}
for set_ in ("lidc_test", "nlst501"):
    M = {}; key = None
    for v in VERS:
        for s in (0, 1, 2):
            e = pd.read_csv(f"{D}/eval/{v}_s{s}.csv").query("set == @set_").reset_index(drop=True)
            k = e[["scan", "row", "col", "z_mm"]].round(4).values
            if key is None: key = k
            assert (k == key).all(); M[(v, s)] = ~e.detected.astype(bool).values
    ws = [(jac(M[(v, a)], M[(v, b)]), kap(M[(v, a)], M[(v, b)])) for v in VERS for a, b in itertools.combinations((0, 1, 2), 2)]
    bv = [(jac(M[(a, s)], M[(b, s)]), kap(M[(a, s)], M[(b, s)])) for s in (0, 1, 2) for a, b in itertools.combinations(VERS, 2)]
    per_v = {v: float(np.mean([jac(M[(v, a)], M[(v, b)]) for a, b in itertools.combinations((0, 1, 2), 2)])) for v in VERS}
    OUT[set_] = dict(within_version_between_seed=dict(jaccard_mean=float(np.mean([x[0] for x in ws])), jaccard_range=[float(min(x[0] for x in ws)), float(max(x[0] for x in ws))],
                                                        kappa_mean=float(np.mean([x[1] for x in ws])), n_pairs=len(ws)),
                     between_version_same_seed=dict(jaccard_mean=float(np.mean([x[0] for x in bv])), jaccard_range=[float(min(x[0] for x in bv)), float(max(x[0] for x in bv))],
                                                    kappa_mean=float(np.mean([x[1] for x in bv])), n_pairs=len(bv)),
                     within_version_jaccard_by_version=per_v,
                     cpm_by_seed={v: [json.load(open(f"{H}/results/eval_{v}_s{s}.json"))[set_]["cpm"] for s in (0, 1, 2)] for v in VERS})
    r = OUT[set_]; print(set_, "within-version J", round(r["within_version_between_seed"]["jaccard_mean"], 3), "k", round(r["within_version_between_seed"]["kappa_mean"], 3),
                        "| between-version J", round(r["between_version_same_seed"]["jaccard_mean"], 3), "k", round(r["between_version_same_seed"]["kappa_mean"], 3))
json.dump(OUT, open(f"{H}/results/seed_overlap.json", "w"), indent=1)
