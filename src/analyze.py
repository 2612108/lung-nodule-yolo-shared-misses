"""Bài 13 analyses (protocol v1 section 4) on seed-0 per-nodule results data/eval/<ver>_s0.csv. Run once, after all 8 versions are evaluated.
Primary (Q1), per test set (lidc_test, nlst501):
  - pairwise Jaccard index of miss sets at each version's operating point (1 FP/scan on lidc_val);
  - core miss set = nodules missed by >= 6 of 8 versions;
  - odds ratio of subsolid (part-solid + nonsolid) vs solid among core misses, adjusted for log diameter
    (logistic regression, participant-clustered SEs). Claim only if the 95% CI excludes 1 in BOTH test sets.
Secondary 1 (Q2): sensitivity subsolid - solid per version, participant bootstrap 95% CI (10,000), Holm over 8 versions; by size bins.
Secondary 2: CPM per version with bootstrap CI; Spearman correlation of per-nodule max scores between versions.
Nodules of unknown type (NLST unlinked) enter the Jaccard / core-miss counts but not the type contrasts.
usage: PYTHONPATH=~/paper12/pylib ~/paper_fm/venv/bin/python src/analyze.py   -> results/analysis_primary.json"""
import os, json, itertools, numpy as np, pandas as pd
import statsmodels.api as sm
from scipy.stats import spearmanr
H = os.path.expanduser("~/paper13"); VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]; NB = 10000
E = {v: pd.read_csv(f"{H}/data/eval/{v}_s0.csv") for v in VERS if os.path.exists(f"{H}/data/eval/{v}_s0.csv")}
assert len(E) == len(VERS), f"missing versions: {set(VERS) - set(E)}"
def holm(ps):
    o = sorted(ps, key=ps.get); out = {}; run = 0
    for r, k in enumerate(o): run = max(run, min(1.0, (len(o) - r) * ps[k])); out[k] = run
    return out
def ci(v): v = np.asarray(v, float); v = v[np.isfinite(v)]; return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
res = {}
for set_ in ("lidc_test", "nlst501"):
    base = E[VERS[0]].query("set == @set_").reset_index(drop=True)
    key = ["scan", "row", "col", "z_mm"]
    det = pd.DataFrame({v: E[v].query("set == @set_").reset_index(drop=True).detected.values for v in VERS})
    score = pd.DataFrame({v: E[v].query("set == @set_").reset_index(drop=True).max_score.values for v in VERS})
    for v in VERS: assert (E[v].query("set == @set_").reset_index(drop=True)[key].values == base[key].values).all(), v
    miss = ~det; R = {"n_nodules": int(len(base)), "by_type": base.type.value_counts().to_dict()}
    R["jaccard"] = {f"{a}|{b}": float((miss[a] & miss[b]).sum() / max(1, (miss[a] | miss[b]).sum())) for a, b in itertools.combinations(VERS, 2)}
    R["jaccard_mean"] = float(np.mean(list(R["jaccard"].values())))
    nmiss = miss.sum(1); core = nmiss >= 6
    R["miss_count_hist"] = {str(k): int((nmiss == k).sum()) for k in range(9)}; R["core_misses"] = int(core.sum())
    R["core_by_type"] = base[core].type.value_counts().to_dict()
    R["spearman_scores"] = {f"{a}|{b}": float(spearmanr(score[a], score[b]).correlation) for a, b in itertools.combinations(VERS, 2)}
    known = base.type.isin(["solid", "partsolid", "nonsolid"]).values
    sub = base.type.isin(["partsolid", "nonsolid"]).values.astype(float)
    X = sm.add_constant(np.column_stack([sub[known], np.log(np.maximum(base.diameter.values[known], 1))]))
    try:
        f = sm.GLM(core.values[known].astype(float), X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds=dict(groups=pd.factorize(base.patient.values[known])[0]))
        R["primary_or_subsolid"] = dict(OR=float(np.exp(f.params[1])), ci=[float(np.exp(x)) for x in f.conf_int()[1]], p=float(f.pvalues[1]),
                                       n=int(known.sum()), n_core=int(core.values[known].sum()))
    except Exception as e:
        R["primary_or_subsolid"] = dict(error=repr(e)[:200])
    # secondary 1 and 2: participant bootstrap
    pats = base.patient.values; up = np.unique(pats); pidx = {p: np.where(pats == p)[0] for p in up}; rng = np.random.RandomState(13)
    S = base.type.values == "solid"; U = sub.astype(bool)
    d0 = {v: det[v].values[U].mean() - det[v].values[S].mean() for v in VERS}; boots = {v: [] for v in VERS}
    for _ in range(NB):
        ib = np.concatenate([pidx[p] for p in rng.choice(up, len(up))]); u = U[ib]; s = S[ib]
        for v in VERS:
            dv = det[v].values[ib]; boots[v].append(dv[u].mean() - dv[s].mean() if u.any() and s.any() else np.nan)
    p2 = {v: float(min(1, 2 * min(np.nanmean(np.array(boots[v]) <= 0), np.nanmean(np.array(boots[v]) >= 0)) + 1 / NB)) for v in VERS}
    R["sens_subsolid_minus_solid"] = {v: dict(diff=float(d0[v]), ci=ci(boots[v]), p=p2[v], sens_subsolid=float(det[v].values[U].mean()),
                                              sens_solid=float(det[v].values[S].mean())) for v in VERS}
    for v, ph in holm(p2).items(): R["sens_subsolid_minus_solid"][v]["p_holm"] = ph
    bins = pd.cut(base.diameter, [3, 6, 10, 20, 1000], right=False, labels=["3-<6", "6-<10", "10-<20", ">=20"])
    R["sens_by_size_type"] = {v: {f"{b}|{t}": [float(det[v][(bins == b).values & (base.type == t).values].mean()) if ((bins == b) & (base.type == t)).any() else None,
                                              int(((bins == b) & (base.type == t)).sum())] for b in bins.cat.categories for t in ("solid", "partsolid", "nonsolid")} for v in VERS}
    res[set_] = R
both = [res[s]["primary_or_subsolid"] for s in ("lidc_test", "nlst501")]
res["primary_claim"] = bool(all("ci" in b and b["ci"][0] > 1 for b in both))
json.dump(res, open(f"{H}/results/analysis_primary.json", "w"), indent=1, default=float); print(json.dumps({k: (v if k == "primary_claim" else v.get("primary_or_subsolid")) for k, v in res.items()}, indent=1))
