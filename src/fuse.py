"""Bài 13: fusion of 3D candidate lists from several members (seeds of one version, or versions of the ensemble).
Rule written in protocol v1 section 3 for seeds: candidates of different members within 5 mm are fused, score = mean over members,
a member without a candidate contributes 0. Secondary 2 ("ensemble of all versions (mean score)") gives no other rule, so the same
rule is used for the version ensemble (stated in the JSON notes of the scripts that use it).
Greedy, deterministic: all candidates of a scan sorted by score (desc); each unassigned candidate seeds a cluster and takes, from every
OTHER member, the nearest unassigned candidate within 5 mm of the seed (at most one per member). Cluster centre = score-weighted mean
of member centres (consistent with the confidence-weighted centroid of 3D linking). Coordinates: row/col in pixels x spacing, z_mm."""
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
def fuse(frames, radius_mm=5.0):
    """frames: list of candidate DataFrames (columns scan, row, col, z_mm, spacing, score, ...), one per member -> fused DataFrame."""
    K = len(frames); allc = pd.concat([f.assign(_m=i) for i, f in enumerate(frames)], ignore_index=True); out = []
    for scan, g in allc.groupby("scan", sort=False):
        g = g.sort_values("score", ascending=False).reset_index(drop=True); sp = float(g.spacing.iloc[0])
        P = np.c_[g.row.values * sp, g.col.values * sp, g.z_mm.values]; m = g._m.values; s = g.score.values
        used = np.zeros(len(g), bool); tree = cKDTree(P)
        for i in range(len(g)):
            if used[i]: continue
            used[i] = True; mem = [i]; taken = {m[i]}
            nb = sorted(tree.query_ball_point(P[i], radius_mm), key=lambda j: np.linalg.norm(P[j] - P[i]))
            for j in nb:
                if not used[j] and m[j] not in taken: used[j] = True; mem.append(j); taken.add(m[j])
            w = s[mem]; c = (P[mem] * w[:, None]).sum(0) / w.sum()
            out.append(dict(scan=scan, row=c[0] / sp, col=c[1] / sp, z_mm=c[2], spacing=sp, score=float(w.sum() / K), n_members=len(mem)))
    return pd.DataFrame(out)
