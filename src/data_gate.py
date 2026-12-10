"""Bài 13 data gate (counts only, no model): LIDC-IDRI scans and LUNA16-style consensus nodules (>=3 of 4 readers, diameter >=3 mm)
by texture consensus (median rating: 1-2 nonsolid/GGO, 3-4 part-solid, 5 solid) and size; NLST LIDC-protocol readings (LIDC-annot-NLST501)
available as full volumes. Writes results/data_gate.json (aggregate only)."""
import json, os, numpy as np, pandas as pd
np.int = int; np.float = float; np.bool = bool  # pylidc 0.2.3 uses removed numpy aliases (local shim, no package change)
import pylidc as pl
from pylidc.utils import consensus
H = os.path.expanduser("~/paper13")
scans = pl.query(pl.Scan).all(); out = dict(lidc_scans=len(scans))
keep = [s for s in scans if s.slice_thickness <= 2.5]; out["lidc_scans_thk_le2.5"] = len(keep)
rows = []
for s in keep:
    for cl in s.cluster_annotations():
        if len(cl) < 3: continue
        d = np.mean([a.diameter for a in cl])
        if d < 3: continue
        tex = float(np.median([a.texture for a in cl])); mal = float(np.median([a.malignancy for a in cl]))
        rows.append(dict(scan=s.id, n=len(cl), d=d, tex=tex, mal=mal))
D = pd.DataFrame(rows)
D["type"] = np.where(D.tex <= 2, "nonsolid", np.where(D.tex <= 4, "partsolid", "solid"))
D["size"] = pd.cut(D.d, [3, 6, 10, 20, 100], right=False, labels=["3-<6", "6-<10", "10-<20", ">=20"])
out["luna16_style_nodules"] = int(len(D)); out["scans_with_nodule"] = int(D.scan.nunique())
out["by_type"] = D.type.value_counts().to_dict(); out["by_size"] = {str(k): int(v) for k, v in D["size"].value_counts().items()}
out["type_x_size"] = {f"{t}|{s}": int(v) for (t, s), v in D.groupby(["type", "size"], observed=True).size().items()}
M = pd.read_csv(os.path.expanduser("~/paper_fm/feats/nlst_meta.csv"))
nl = M[M.source == "lidc_annot_nlst501"]; out["nlst501_lesions"] = int(len(nl)); out["nlst501_series"] = int(nl.series.nunique())
vol = set(f.split(".nii")[0] for f in os.listdir("/media/smart/USB_SSD/nlst/volumes"))
out["nlst501_series_with_volume"] = int(nl.series.isin(vol).sum() and nl[nl.series.isin(vol)].series.nunique())
json.dump(out, open(f"{H}/results/data_gate.json", "w"), indent=1); print(json.dumps(out, indent=1))
