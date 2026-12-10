"""Bài 13 Secondary 4, CI completion (protocol v1 section 4: "dAUC vs 0 mm with participant bootstrap"; Amendment 1 note: 2,000 resamples).
offset_robustness.py gave a bootstrap CI only for the AUC of the direction-averaged score. This script adds the participant-bootstrap
95% CI of the MEAN-OVER-DIRECTIONS dAUC vs 0 mm, per radius and stratum, plus the worst-direction AUC distribution.
offset_robustness.py saved only direction-averaged scores, so per-direction scores are recomputed with its own score_all() (same
classifier, same offsets, deterministic, CPU) and cached in data/offset_scores_dirs.npz (local). Bootstrap seed 13 as in that script.
-> results/offset_ci.json
usage: CUDA_VISIBLE_DEVICES="" nice -n 10 ~/paper_fm/venv/bin/python src/offset_ci.py"""
import os, sys, json, time, numpy as np
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import offset_robustness as O
from scipy.stats import rankdata
H = O.H; NB = 2000; F = f"{H}/data/offset_scores_dirs.npz"
def main():
    if os.path.exists(F):
        Z = np.load(F); S = {r: list(Z[f"r{r}"]) for r in O.RADII}
    else:
        S = {}; t0 = time.time()
        for r in O.RADII:
            S[r] = [O.score_all(o) for o in O.offsets(r)]; print("radius", r, "done", round(time.time() - t0), "s", flush=True)
        np.savez_compressed(F, **{f"r{r}": np.array(S[r]) for r in O.RADII})
    # check: direction-averaged AUC equals the value already reported
    old = json.load(open(f"{H}/results/offset_robustness.json"))
    y, pid, typ = O.y, O.pid, O.typ
    up = np.unique(pid); pidx = {p: np.where(pid == p)[0] for p in up}; rb = np.random.RandomState(13)
    B = [np.concatenate([pidx[p] for p in rb.choice(up, len(up))]) for _ in range(NB)]
    def aucv(yy, M):  # M: (k, n) score matrix -> k AUCs (midranks)
        n1 = yy.sum(); n0 = len(yy) - n1; rk = np.apply_along_axis(rankdata, 1, M)
        return (rk[:, yy == 1].sum(1) - n1 * (n1 + 1) / 2) / (n1 * n0)
    res = {"radii_mm": O.RADII, "n_directions": len(O.DIRS), "n_boot": NB, "strata": {},
           "notes": ["CI = 2.5th/97.5th percentiles of participant-bootstrap (2,000, seed 13) values of mean_d AUC(offset r, direction d) - AUC(0 mm), "
                     "computed on the same resample for all directions.",
                     "Per-direction scores recomputed with offset_robustness.score_all (identical code and checkpoints); the check field compares "
                     "the recomputed mean-direction AUC with results/offset_robustness.json."]}
    for name, mask in (("all", np.ones(len(y), bool)), ("solid", typ == "solid"), ("subsolid", np.isin(typ, ["partsolid", "nonsolid"]))):
        out = {}; S0 = S[0][0]
        for r in O.RADII[1:]:
            M = np.array(S[r]); a = aucv(y[mask], M[:, mask]); base = aucv(y[mask], S0[mask][None])[0]
            db, wb = [], []
            for ib in B:
                ii = ib[mask[ib]]; ab = aucv(y[ii], M[:, ii]); b0 = aucv(y[ii], S0[ii][None])[0]; db.append(ab.mean() - b0); wb.append(ab.min() - b0)
            out[str(r)] = dict(dauc_mean_dir=float(a.mean() - base), dauc_mean_dir_ci=[float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5))],
                               dauc_worst_dir=float(a.min() - base), dauc_worst_dir_ci=[float(np.percentile(wb, 2.5)), float(np.percentile(wb, 97.5))],
                               check_auc_mean_dir_vs_reported=float(a.mean() - old["strata"][name]["by_radius"][str(r)]["auc_mean_dir"]))
            print(name, r, out[str(r)], flush=True)
        res["strata"][name] = dict(n=int(mask.sum()), malignant=int(y[mask].sum()), by_radius=out)
    json.dump(res, open(f"{H}/results/offset_ci.json", "w"), indent=1)
if __name__ == "__main__":
    main()
