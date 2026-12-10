"""Bài 13 Secondary 4 (protocol v1): robustness of the malignancy classifier (bài 12 M1: compact 3D CNN, 3 seeds x 5 participant folds,
trained on LUNA25 only) to errors in the nodule centre. Out-of-fold LUNA25 scores are recomputed with the 32-mm crop centre shifted by
r = 0, 2, 4, 6, 8 mm along each of the 26 directions of the 3x3x3 neighbourhood (offset rounded to whole voxels at 1 mm).
Endpoints: AUC at each radius (mean over directions, and the worst direction), dAUC vs 0 mm with participant bootstrap (2,000);
by nodule type (bài 12 linkage, ~/paper12/data/luna25_type.csv). Runs on CPU. -> results/offset_robustness.json
Per-direction scores are also saved (data/offset_scores_dirs.npz, local) for src/offset_ci.py. 10/12: run block moved under
__main__ so offset_ci.py can import score_all/offsets/auc (no change to the computation).
usage: CUDA_VISIBLE_DEVICES="" ~/paper_fm/venv/bin/python src/offset_robustness.py"""
import os, sys, json, itertools, numpy as np, pandas as pd, torch
H = os.path.expanduser("~/paper13"); EXP = os.path.expanduser("~/paper_pathology/exp")
sys.path.insert(0, os.path.expanduser("~/paper_rating3_mbec/exp")); import run_exps as R
torch.set_num_threads(12); dev = "cpu"
X = np.load(f"{EXP}/luna25_X.npy", mmap_mode="r"); meta = np.load(f"{EXP}/luna25_meta.npz", allow_pickle=True)
y = meta["label"].astype(int); pid = meta["pid"].astype(str)
pats = np.array(sorted(set(meta["pid"]))); rng = np.random.RandomState(42); rng.shuffle(pats); fo = {str(p): i % 5 for i, p in enumerate(pats)}
fid = np.array([fo[p] for p in pid])
T = pd.read_csv(os.path.expanduser("~/paper12/data/luna25_type.csv")); typ = T.type.fillna("unlinked").values
DIRS = [np.array(d) for d in itertools.product((-1, 0, 1), repeat=3) if any(d)]
RADII = [0, 2, 4, 6, 8]
def offsets(r):
    if r == 0: return [np.zeros(3, int)]
    return [np.round(d / np.linalg.norm(d) * r).astype(int) for d in DIRS]
@torch.no_grad()
def score_all(o):
    out = np.zeros(len(y))
    s0 = 16 + o  # 32^3 crop start in the 64^3 block
    for k in range(5):
        te = np.where(fid == k)[0]; ps = []
        for tag in ("cvck", "cv_s1", "cv_s2"):
            m, fwd0 = R.build("resclf"); m.bin_head = torch.nn.Linear(3, 2)
            m.load_state_dict(torch.load(f"{EXP}/ckpt_luna25/{tag}_fold{k}.pt", map_location="cpu")); m.eval(); p = []
            for i in range(0, len(te), 256):
                xb = torch.tensor(np.asarray(X[te[i:i + 256]])[:, s0[0]:s0[0] + 32, s0[1]:s0[1] + 32, s0[2]:s0[2] + 32], dtype=torch.float32).unsqueeze(1)
                p.append(torch.softmax(m.bin_head(fwd0(m, xb)), 1)[:, 1].numpy())
            ps.append(np.concatenate(p))
        out[te] = np.mean(ps, 0)
    return out
def auc(yy, s):
    n1 = yy.sum(); n0 = len(yy) - n1; rk = pd.Series(s).rank().values; return float((rk[yy == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))
def main():
    S = {}
    for r in RADII:
        S[r] = [score_all(o) for o in offsets(r)]; print("radius", r, "done", flush=True)
    np.save(f"{H}/data/offset_scores.npy", np.array([np.mean(S[r], 0) for r in RADII]))  # local only
    np.savez_compressed(f"{H}/data/offset_scores_dirs.npz", **{f"r{r}": np.array(S[r]) for r in RADII})  # local only, per direction
    up = np.unique(pid); pidx = {p: np.where(pid == p)[0] for p in up}; rb = np.random.RandomState(13)
    B = [np.concatenate([pidx[p] for p in rb.choice(up, len(up))]) for _ in range(2000)]
    res = {"radii_mm": RADII, "n_directions": len(DIRS), "strata": {}}
    for name, mask in (("all", np.ones(len(y), bool)), ("solid", typ == "solid"), ("subsolid", np.isin(typ, ["partsolid", "nonsolid"]))):
        out = {}
        for r in RADII:
            a = [auc(y[mask], s[mask]) for s in S[r]]; base = auc(y[mask], S[0][0][mask])
            mean_s = np.mean(S[r], 0)
            db = [auc(y[ib][mask[ib]], mean_s[ib][mask[ib]]) - auc(y[ib][mask[ib]], S[0][0][ib][mask[ib]]) for ib in B]
            out[str(r)] = dict(auc_mean_dir=float(np.mean(a)), auc_worst_dir=float(np.min(a)), auc_of_mean_score=float(auc(y[mask], mean_s[mask])),
                               dauc_mean_dir=float(np.mean(a) - base), dauc_ci_meanscore=[float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5))])
        res["strata"][name] = dict(n=int(mask.sum()), malignant=int(y[mask].sum()), by_radius=out)
    json.dump(res, open(f"{H}/results/offset_robustness.json", "w"), indent=1); print(json.dumps(res["strata"]["all"], indent=1))
if __name__ == "__main__":
    main()
