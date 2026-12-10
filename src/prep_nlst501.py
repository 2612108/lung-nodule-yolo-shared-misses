"""Bài 13 external test set (protocol v1 section 2): NLST LIDC-annot-NLST501 series.
- Volume (local NIfTI from ~/nlst fetch, /media/smart/USB_SSD/nlst/volumes/<series>.nii.gz) resampled along z to 1 mm (linear), lung window
  -1000..400 HU -> uint8, stored as [row, col, z] like the LIDC volumes (prep_lidc.py): data/vol_nlst501/<series>.npz (vol, z0, spacing).
- Reference lesions = LIDC-protocol readings merged across readers (~/nlst/lesions.csv, source lidc_annot_nlst501; n_obj = number of readers);
  reference = n_obj >= 2 and diameter >= 3 mm; others = irrelevant findings (neither hit nor FP).
- Nodule type from the linked NLST radiologist record (~/paper_fm/feats/nlst_brock.csv, matched == True): nonsolid / partsolid / solid;
  unlinked = "unknown" (protocol v1).
Writes data/meta/nlst501_refs.csv and data/meta/nlst501_scans.csv (local, git-ignored); results/nlst501_counts.json (aggregate).
usage: ~/paper_fm/venv/bin/python src/prep_nlst501.py"""
import os, json, numpy as np, pandas as pd, SimpleITK as sitk
from multiprocessing import Pool
H = os.path.expanduser("~/paper13"); D = f"{H}/data"; VOL = "/media/smart/USB_SSD/nlst/volumes"
os.makedirs(f"{D}/vol_nlst501", exist_ok=True); os.makedirs(f"{D}/meta", exist_ok=True)
L = pd.read_csv(os.path.expanduser("~/nlst/lesions.csv"), dtype={"PatientID": str})
L = L[L.source == "lidc_annot_nlst501"].copy()
B = pd.read_csv(os.path.expanduser("~/paper_fm/feats/nlst_brock.csv"))
B = B[B.matched == True].set_index("aid")
def typ(aid):
    if aid not in B.index: return "unknown"
    b = B.loc[aid]; return "nonsolid" if b.nonsolid == 1 else "partsolid" if b.partsolid == 1 else "solid"
L["type"] = [typ(a) for a in L.aid]; L["ref"] = (L.n_obj >= 2) & (L.diam_mm >= 3)
def win(v): return np.clip((v + 1000.0) / 1400.0 * 255.0, 0, 255).astype(np.uint8)
def one(series):
    out = f"{D}/vol_nlst501/{series}.npz"; f = f"{VOL}/{series}.nii.gz"
    if not os.path.exists(f): return dict(series=series, ok=False)
    img = sitk.ReadImage(f); a = sitk.GetArrayFromImage(img).astype(np.float32)  # [k, j, i] = [z, row, col]
    nz = a.shape[0]; zs = np.array([img.TransformIndexToPhysicalPoint((0, 0, k))[2] for k in range(nz)])
    o = np.argsort(zs); a = a[o]; zs = zs[o]
    z1 = np.arange(zs[0], zs[-1] + 1e-6, 1.0); idx = np.interp(z1, zs, np.arange(nz))
    lo = np.floor(idx).astype(int); hi = np.minimum(lo + 1, nz - 1); w = (idx - lo)[:, None, None]
    vol = win(a[lo] * (1 - w) + a[hi] * w).transpose(1, 2, 0)  # -> [row, col, z]
    if not os.path.exists(out): np.savez_compressed(out, vol=vol, z0=z1[0], spacing=float(img.GetSpacing()[0]))
    rows = []
    for _, r in L[L.series == series].iterrows():
        ci = img.TransformPhysicalPointToContinuousIndex((float(r.x), float(r.y), float(r.z)))  # (col, row, k)
        rows.append(dict(aid=r.aid, series=series, PatientID=r.PatientID, row=ci[1], col=ci[0], z_mm=float(r.z), diameter=float(r.diam_mm),
                         n_readers=int(r.n_obj), label=int(r.label), type=r.type, ref=bool(r.ref)))
    return dict(series=series, ok=True, z0=float(z1[0]), n_slices_1mm=len(z1), spacing=float(img.GetSpacing()[0]),
                thickness=float(np.median(np.diff(zs))), rows=rows)
if __name__ == "__main__":
    series = sorted(L.series.unique())
    with Pool(6) as p: res = p.map(one, series, chunksize=4)
    refs = pd.DataFrame([r for x in res if x["ok"] for r in x["rows"]]); refs.to_csv(f"{D}/meta/nlst501_refs.csv", index=False)
    S = pd.DataFrame([{k: v for k, v in x.items() if k != "rows"} for x in res]); S.to_csv(f"{D}/meta/nlst501_scans.csv", index=False)
    R = refs[refs.ref]
    out = dict(series=int(S.ok.sum()), series_missing=int((~S.ok).sum()), participants=int(refs.PatientID.nunique()), lesions=int(len(refs)),
               reference_nodules=int(len(R)), ref_by_type=R.type.value_counts().to_dict(), ref_by_label=R.label.value_counts().to_dict(),
               thickness_median=float(S.thickness.median()))
    json.dump(out, open(f"{H}/results/nlst501_counts.json", "w"), indent=1); print(json.dumps(out, indent=1))
