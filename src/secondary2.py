"""Bài 13 Secondary 2 (protocol v1 section 4): CPM per version with participant-bootstrap 95% CI, and the ensemble of all versions
(mean score) versus the best single version. Spearman correlation of per-nodule scores (also Secondary 2) is computed in analyze.py.
- CPM = mean sensitivity at 1/8..8 FP/scan, exactly as evaluate.froc(); bootstrap resamples participants (LIDC: patient; NLST: participant),
  each drawn participant contributes all its scans, nodules and false positives; FROC thresholds recomputed per resample.
- Ensemble = fuse.py rule (protocol section 3 seed-merging rule applied to versions: 5-mm fusion, mean score, missing = 0).
- Best single version = highest CPM on lidc_val (validation-chosen, as for Secondary 3); difference ensemble - best with the same
  (paired) resamples.
Runs on any subset of versions; with fewer than 8 the output is results/secondary2_partial.json (final name only for all 8).
usage: CUDA_VISIBLE_DEVICES="" nice -n 10 ~/paper_fm/venv/bin/python src/secondary2.py   (needs scipy: not in ~/paper13/venv)"""
import os, sys, json, numpy as np, pandas as pd
os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import evaluate as EV
from fuse import fuse
H = EV.H; D = EV.D; VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]; NB = 2000; FPS = EV.FPS; SETS = ("lidc_test", "nlst501")

def scans_and_participants(set_):
    if set_.startswith("lidc"):
        S = pd.read_csv(f"{D}/meta/scans.csv"); S = S[S.split == set_.split("_")[1]]; return S.scan.values, S.patient.astype(str).values
    S = pd.read_csv(f"{D}/meta/nlst501_scans.csv"); S = S[S.ok]
    pm = pd.read_csv(f"{D}/meta/nlst501_refs.csv", dtype={"PatientID": str}).groupby("series").PatientID.first()
    return S.series.values, np.array([pm.get(s, s) for s in S.series.values])

def prepared(set_, ver):
    """FP scores and per-nodule best scores with their scan index (scan order of scans_and_participants)."""
    C, R, n = EV.match(set_, ver, 0); scans, _ = scans_and_participants(set_); si = {s: i for i, s in enumerate(scans)}; assert n == len(scans)
    fp = C[C.hit < 0]; o = np.argsort(-fp.score.values)
    best = C[C.hit >= 0].groupby("hit").score.max().reindex(R.index).fillna(-1).values
    return dict(fp=fp.score.values[o], fps=np.array([si[s] for s in fp.scan.values])[o], best=best, ns=np.array([si[s] for s in R.scan.values]))

def cpm_w(p, w):
    """CPM with integer scan weights w (all ones = evaluate.froc)."""
    cum = np.cumsum(w[p["fps"]]); N = w.sum(); wn = w[p["ns"]]; out = []
    for f in FPS:
        i = np.searchsorted(cum, np.floor(f * N), side="right"); thr = p["fp"][i] if i < len(p["fp"]) else 0.0
        out.append((wn * (p["best"] > thr)).sum() / wn.sum())
    return float(np.mean(out))

def main():
    avail = [v for v in VERS if os.path.exists(f"{H}/results/eval_{v}_s0.json") and all(os.path.exists(f"{D}/cand/{v}_s0_{s}.csv") for s in ("lidc_val",) + SETS)]
    assert avail, "no version evaluated yet"
    val = {}
    for v in avail:
        C, R, n = EV.match("lidc_val", v, 0); val[v] = float(np.mean(list(EV.froc(C, R, n).values())))
    best = max(avail, key=val.get); en = f"ens{len(avail)}"
    for s in SETS:
        fuse([pd.read_csv(f"{D}/cand/{v}_s0_{s}.csv") for v in avail]).to_csv(f"{D}/cand/{en}_s0_{s}.csv", index=False)
    res = dict(versions=avail, n_boot=NB, val_cpm=val, best=best, cpm={}, cpm_ci={v: {} for v in avail}, ensemble={},
               notes=["Participant bootstrap, 2,000 resamples, seed 13 (protocol gives no number for Secondary 2).",
                      "Best version chosen on lidc_val CPM (not on test).",
                      "Ensemble = fuse.py: protocol section 3 seed-merging rule (5 mm, mean score over members, missing = 0) applied to versions.",
                      "Holm not applied: the protocol asks for Holm only in Secondary 1 (analyze.py).",
                      f"Ensemble members: {avail}" + ("" if len(avail) == len(VERS) else " (PARTIAL: fewer than 8 versions)")])
    for s in SETS:
        _, part = scans_and_participants(s); up, inv = np.unique(part, return_inverse=True); rng = np.random.RandomState(13)
        W = [np.bincount(rng.choice(len(up), len(up)), minlength=len(up))[inv] for _ in range(NB)]  # scan weights per resample
        P = {v: prepared(s, v) for v in avail + [en]}; one = np.ones(len(part), int)
        boot = {v: np.array([cpm_w(P[v], w) for w in W]) for v in P}
        for v in avail:
            res["cpm_ci"][v][s] = [float(np.percentile(boot[v], 2.5)), float(np.percentile(boot[v], 97.5))]; res["cpm"].setdefault(v, {})[s] = cpm_w(P[v], one)
            assert abs(res["cpm"][v][s] - json.load(open(f"{H}/results/eval_{v}_s0.json"))[s]["cpm"]) < 1e-9, (v, s)
        d = boot[en] - boot[best]; e0 = cpm_w(P[en], one)
        res["ensemble"][s] = dict(cpm=e0, cpm_ci=[float(np.percentile(boot[en], 2.5)), float(np.percentile(boot[en], 97.5))], best=best,
                                  diff_vs_best=e0 - res["cpm"][best][s], ci=[float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))])
        print(s, {v: round(res["cpm"][v][s], 3) for v in avail}, res["ensemble"][s], flush=True)
    name = "secondary2" if len(avail) == len(VERS) else "secondary2_partial"
    json.dump(res, open(f"{H}/results/{name}.json", "w"), indent=1); print("wrote", name)

if __name__ == "__main__":
    main()
