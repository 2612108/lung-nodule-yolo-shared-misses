"""Bài 13 seed-variability sensitivity analysis (protocol v1 section 3 + Amendment 1). Seeds 1 and 2 are used ONLY here.
For each version with candidate files of seeds 0, 1 and 2 on lidc_val, lidc_test and nlst501:
  - CPM per seed (evaluate.froc) and its SD over seeds;
  - seed-merged candidates (protocol section 3 rule, fuse.py: 5-mm fusion, mean score over seeds, missing = 0) -> operating threshold
    1 FP/scan on lidc_val -> per-nodule detection, written as data/cand/<ver>m3_s0_<set>.csv (local).
When all 8 versions have 3 seeds, the primary analysis (analyze.run_set, same model, core >= 6 of 8) is repeated on the seed-merged
detections and its LIDC odds ratio is reported (sensitivity analysis, not a hypothesis test).
NOTE: run_queue2.sh trains seeds 1-2 but runs detect.py for seed 0 only; seed 1-2 candidates need detect.py runs (GPU) that are not
queued yet. Until then this script writes results/seeds_partial.json with nulls.
usage: CUDA_VISIBLE_DEVICES="" nice -n 10 env PYTHONPATH=~/paper12/pylib ~/paper_fm/venv/bin/python src/seeds.py"""
import os, sys, json, numpy as np, pandas as pd
os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evaluate as EV
from fuse import fuse
H = EV.H; D = EV.D; VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]; SETS = ("lidc_val", "lidc_test", "nlst501")
def has(v, s): return all(os.path.exists(f"{D}/cand/{v}_s{s}_{x}.csv") for x in SETS)
def main():
    ready = [v for v in VERS if all(has(v, s) for s in (0, 1, 2))]
    res = dict(n_versions_3seeds=len(ready), versions_3seeds=ready, per_version={}, or_lidc_merged=None, or_lidc_merged_ci=None, or_nlst_merged=None,
               notes=["Seed merging = protocol section 3 rule (fuse.py). Threshold for merged candidates: 1 FP/scan on lidc_val.",
                      "Seed 1-2 candidate files require detect.py runs for seeds 1 and 2 (not in run_queue2.sh as of 10/12/2026)."])
    E = {}
    for v in ready:
        cpm = {}
        for s in (0, 1, 2):
            C, R, n = EV.match("lidc_test", v, s); cpm[s] = float(np.mean(list(EV.froc(C, R, n).values())))
        mv = f"{v}m3"
        for x in SETS:
            fuse([pd.read_csv(f"{D}/cand/{v}_s{s}_{x}.csv") for s in (0, 1, 2)]).to_csv(f"{D}/cand/{mv}_s0_{x}.csv", index=False)
        Cv, _, nv = EV.match("lidc_val", mv, 0); thr = EV.thr_at(Cv, nv); per = []
        for x in ("lidc_test", "nlst501"):
            C, R, n = EV.match(x, mv, 0); best = C[C.hit >= 0].groupby("hit").score.max().reindex(R.index).fillna(0.0)
            per.append(R.assign(max_score=best.values, detected=best.values > thr, set=x, version=v, seed=-1))
            if x == "lidc_test": cpm_m = float(np.mean(list(EV.froc(C, R, n).values())))
        E[v] = pd.concat(per).reset_index(drop=True)
        res["per_version"][v] = dict(cpm_lidc_by_seed=cpm, cpm_lidc_sd=float(np.std(list(cpm.values()), ddof=1)), cpm_lidc_merged=cpm_m, threshold_merged=thr)
    if len(ready) == len(VERS):
        import analyze as A
        for x, k in (("lidc_test", "or_lidc_merged"), ("nlst501", "or_nlst_merged")):
            po = A.run_set(E, VERS, x, core_k=6)["primary_or_subsolid"]
            res[k] = po.get("OR")
            if x == "lidc_test": res["or_lidc_merged_ci"] = po.get("ci")
    name = "seeds" if len(ready) == len(VERS) else "seeds_partial"
    json.dump(res, open(f"{H}/results/{name}.json", "w"), indent=1); print(name, {k: v for k, v in res.items() if k != "per_version"})
if __name__ == "__main__":
    main()
