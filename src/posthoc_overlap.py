"""Bài 13 post hoc analyses (11/12/2026, after mock review r1; NOT prespecified, reported as post hoc). CPU only, existing per-nodule files.
1. Chance-corrected agreement of miss sets: Cohen's kappa per version pair, and the Jaccard expected under independence
   (pa*pb / (pa+pb-pa*pb)) next to the observed Jaccard.
2. Pooled type effect: logistic model of detection ~ subsolid + log diameter + version (fixed effects) over all 8 versions,
   participant-clustered SE (each nodule enters once per version).
3. Core-miss rule sensitivity: primary OR model with core = >=5 and >=7 of 8, and with YOLOv6n excluded (core >= 5 of 7, i.e. 75% rule).
4. False positives per scan at the operating point on both sets (from eval json).
-> results/posthoc_overlap.json
usage: ~/paper_fm/venv/bin/python src/posthoc_overlap.py"""
import os, json, math, itertools, numpy as np, pandas as pd, statsmodels.api as sm
H = os.path.expanduser("~/paper13"); D = f"{H}/data"
VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]
OUT = {"note": "post hoc (after internal mock review), not prespecified"}


def load(set_):
    E = {v: pd.read_csv(f"{D}/eval/{v}_s0.csv").query("set == @set_").reset_index(drop=True) for v in VERS}
    b = E[VERS[0]]
    for v in VERS: assert (E[v][["scan", "row", "col", "z_mm"]].round(4).values == b[["scan", "row", "col", "z_mm"]].round(4).values).all()
    miss = pd.DataFrame({v: ~E[v].detected.astype(bool).values for v in VERS})
    return b, miss


def kappa(a, b):
    a = a.astype(int); b = b.astype(int); po = (a == b).mean(); pa, pb = a.mean(), b.mean()
    pe = pa * pb + (1 - pa) * (1 - pb); return float((po - pe) / (1 - pe)) if pe < 1 else float("nan")


def or_model(base, core):
    known = base.type.isin(["solid", "partsolid", "nonsolid"]).values
    X = sm.add_constant(np.column_stack([base.type.isin(["partsolid", "nonsolid"]).values[known].astype(float), np.log(np.maximum(base.diameter.values[known], 1))]))
    f = sm.GLM(core[known].astype(float), X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds=dict(groups=pd.factorize(base.patient.values[known])[0]))
    return dict(OR=float(np.exp(f.params[1])), ci=[float(np.exp(x)) for x in f.conf_int()[1]], p=float(f.pvalues[1]), n_core=int(core[known].sum()), n=int(known.sum()))


for set_ in ("lidc_test", "nlst501"):
    base, miss = load(set_); R = {}
    pairs = {}
    for a, b in itertools.combinations(VERS, 2):
        ja = float((miss[a] & miss[b]).sum() / max(1, (miss[a] | miss[b]).sum())); pa, pb = miss[a].mean(), miss[b].mean()
        pairs[f"{a}|{b}"] = dict(kappa=kappa(miss[a].values, miss[b].values), jaccard=ja, jaccard_indep=float(pa * pb / (pa + pb - pa * pb)))
    R["pairs"] = pairs
    for k in ("kappa", "jaccard", "jaccard_indep"):
        x = [p[k] for p in pairs.values()]; R[f"{k}_mean"] = float(np.mean(x)); R[f"{k}_range"] = [float(min(x)), float(max(x))]
    R["miss_rate"] = {v: float(miss[v].mean()) for v in VERS}
    # pooled detection model
    known = base.type.isin(["solid", "partsolid", "nonsolid"]).values
    rows = []
    for v in VERS:
        d = base[known].copy(); d["det"] = (~miss[v].values[known]).astype(float); d["ver"] = v; rows.append(d)
    L = pd.concat(rows, ignore_index=True)
    X = pd.get_dummies(L.ver, drop_first=True, dtype=float); X.insert(0, "logd", np.log(L.diameter.values)); X.insert(0, "subsolid", L.type.isin(["partsolid", "nonsolid"]).astype(float).values)
    X = sm.add_constant(X)
    f = sm.GLM(L.det.values, X, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds=dict(groups=pd.factorize(L.patient.values)[0]))
    R["pooled_detection_or_subsolid"] = dict(OR=float(np.exp(f.params["subsolid"])), ci=[float(np.exp(x)) for x in f.conf_int().loc["subsolid"]],
                                             p=float(f.pvalues["subsolid"]), n_nodules=int(known.sum()), n_obs=int(len(L)))
    nm = miss.sum(1).values
    R["core_rule_sensitivity"] = {">=5 of 8": or_model(base, nm >= 5), ">=7 of 8": or_model(base, nm >= 7)}
    m7 = miss[[v for v in VERS if v != "v6n"]].sum(1).values
    R["core_rule_sensitivity"]["without YOLOv6n, >=6 of 7"] = or_model(base, m7 >= math.ceil(0.75 * 7))
    R["fp_per_scan_at_op"] = {v: json.load(open(f"{H}/results/eval_{v}_s0.json"))[set_]["fp_per_scan_at_op"] for v in VERS}
    OUT[set_] = R
json.dump(OUT, open(f"{H}/results/posthoc_overlap.json", "w"), indent=1)
for s in ("lidc_test", "nlst501"):
    r = OUT[s]; print(s, "kappa", round(r["kappa_mean"], 3), r["kappa_range"], "J", round(r["jaccard_mean"], 3), "J_indep", round(r["jaccard_indep_mean"], 3))
    print("  pooled det OR subsolid", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r["pooled_detection_or_subsolid"].items()})
    for k, v in r["core_rule_sensitivity"].items(): print("  core", k, round(v["OR"], 2), [round(x, 2) for x in v["ci"]], round(v["p"], 3), v["n_core"])
    print("  FP/scan", {k: round(v, 2) for k, v in r["fp_per_scan_at_op"].items()})
