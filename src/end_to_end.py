"""Bài 13 Secondary 3 (protocol v1 section 4, Q3 end-to-end). CPU only.
Set: the NLST independent set of bài 12 = lesions of participants outside LUNA25 with a label (~/paper_fm/feats/nlst_meta.csv,
label >= 0, in_luna25 False). Cancers = label 1 (NLST-Sybil / NLSTSeg tumours; a tumour also read in LIDC-annot-NLST501 was kept once
under that source by nlst_prep.py, label 1). Benign = LIDC-annot-NLST501 nodules of participants never diagnosed with lung cancer (label 0).
Classifier = bài 12 M1 (compact residual 3D CNN, 3 seeds x 5 LUNA25 folds, all 15 averaged, as external_nlst.py / offset_robustness.py),
applied to the 1-mm 64^3 LUNA25-preprocessed blocks (~/paper_fm/feats/nlst_cnn.npy) at
  (a) the annotation centre (central 32^3 crop) and
  (b) the matched candidate centre: the highest-scoring candidate above the version's operating threshold (1 FP/scan on lidc_val)
      whose centre lies within the lesion radius (LUNA16 hit rule, world coordinates); its offset from the annotation, rounded to whole
      1-mm voxels, moves the 32^3 crop inside the block (clipped to +-16 mm; count reported).
for the best version (highest lidc_val CPM) and for the ensemble of versions (fuse.py rule).
Endpoints: fraction of cancers not detected; AUC (a) vs (b) on lesions detected by the detector, paired participant bootstrap.
Stages (separate venvs: SimpleITK lives in ~/paper_fm/venv, ultralytics in ~/paper13/venv):
  CUDA_VISIBLE_DEVICES="" nice -n 10 ~/paper_fm/venv/bin/python src/end_to_end.py prep        -> data/meta/e2e_*.csv, data/vol_e2e/*.npz
  CUDA_VISIBLE_DEVICES="" nice -n 10 venv/bin/python src/end_to_end.py detect <ver>             -> data/cand/<ver>_s0_e2e.csv (resumable)
  CUDA_VISIBLE_DEVICES="" nice -n 10 ~/paper_fm/venv/bin/python src/end_to_end.py analyze     -> results/end_to_end[_partial].json
Detection is needed only for series that are not NLST501 series (NLST501 candidates come from detect.py set nlst501)."""
import os, sys, json, time, numpy as np, pandas as pd
os.environ["CUDA_VISIBLE_DEVICES"] = ""
H = os.path.expanduser("~/paper13"); D = f"{H}/data"; FM = os.path.expanduser("~/paper_fm"); VOL = "/media/smart/USB_SSD/nlst/volumes"
VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]; NB = 2000
sys.path.insert(0, f"{H}/src")

def lesions():
    M = pd.read_csv(f"{FM}/feats/nlst_meta.csv", dtype={"PatientID": str}); M["block_row"] = np.arange(len(M))
    L = M[(M.label >= 0) & (~M.in_luna25.astype(bool))].copy()
    L = L[(L.label == 1) | (L.source == "lidc_annot_nlst501")]
    n501 = set(pd.read_csv(f"{D}/meta/nlst501_scans.csv").query("ok").series)
    L["cand_set"] = np.where(L.series.isin(n501), "nlst501", "e2e"); return L.reset_index(drop=True)

# ---------------- prep (paper_fm venv) ----------------
def _geom_and_vol(args):
    import SimpleITK as sitk
    series, need_vol = args; f = f"{VOL}/{series}.nii.gz"
    if not os.path.exists(f): return dict(series=series, ok=False)
    rd = sitk.ImageFileReader(); rd.SetFileName(f); rd.ReadImageInformation()
    g = dict(series=series, ok=True, ox=rd.GetOrigin()[0], oy=rd.GetOrigin()[1], oz=rd.GetOrigin()[2], sx=rd.GetSpacing()[0], sy=rd.GetSpacing()[1],
             **{f"d{i}": v for i, v in enumerate(rd.GetDirection())})
    out = f"{D}/vol_e2e/{series}.npz"
    if need_vol and not os.path.exists(out):  # identical to prep_nlst501.one(): 1-mm z resampling, lung window, [row, col, z]
        img = sitk.ReadImage(f); a = sitk.GetArrayFromImage(img).astype(np.float32); nz = a.shape[0]
        zs = np.array([img.TransformIndexToPhysicalPoint((0, 0, k))[2] for k in range(nz)]); o = np.argsort(zs); a = a[o]; zs = zs[o]
        z1 = np.arange(zs[0], zs[-1] + 1e-6, 1.0); idx = np.interp(z1, zs, np.arange(nz)); lo = np.floor(idx).astype(int); hi = np.minimum(lo + 1, nz - 1)
        w = (idx - lo)[:, None, None]; vol = np.clip((a[lo] * (1 - w) + a[hi] * w + 1000.0) / 1400.0 * 255.0, 0, 255).astype(np.uint8).transpose(1, 2, 0)
        np.savez_compressed(out, vol=vol, z0=z1[0], spacing=float(img.GetSpacing()[0])); g["z0"] = float(z1[0])
    return g
def prep():
    from multiprocessing import Pool
    os.makedirs(f"{D}/vol_e2e", exist_ok=True); L = lesions(); L.to_csv(f"{D}/meta/e2e_lesions.csv", index=False)
    need = L.groupby("series").cand_set.agg(lambda s: (s == "e2e").any())
    with Pool(4) as p: G = p.map(_geom_and_vol, list(need.items()), chunksize=4)
    pd.DataFrame(G).to_csv(f"{D}/meta/e2e_geom.csv", index=False)
    print(len(L), "lesions", L.groupby(["cand_set", "label"]).size().to_dict(), "series to detect", int(need.sum()))

# ---------------- detect (paper13 venv, CPU) ----------------
def detect(ver):
    import torch; torch.set_num_threads(8)
    from ultralytics import YOLO
    from detect import link  # same linking as the main pipeline (bug-fixed version)
    m = YOLO(f"{H}/runs/{ver}_s0/weights/best.pt")
    G = pd.read_csv(f"{D}/meta/e2e_geom.csv"); L = pd.read_csv(f"{D}/meta/e2e_lesions.csv")
    series = sorted(set(L[L.cand_set == "e2e"].series) & set(G[G.ok].series))
    part = f"{D}/cand/{ver}_s0_e2e.part.csv"; out = f"{D}/cand/{ver}_s0_e2e.csv"
    done = set(pd.read_csv(part).scan) if os.path.exists(part) and os.path.getsize(part) > 0 else set()
    done |= set(open(part + ".done").read().split()) if os.path.exists(part + ".done") else set()
    t0 = time.time()
    for si, sid in enumerate(series):
        if sid in done: continue
        z = np.load(f"{D}/vol_e2e/{sid}.npz"); vol = z["vol"]; z0 = float(z["z0"]); sp = float(z["spacing"]); Z = vol.shape[2]; boxes = []
        for b0 in range(0, Z, 32):
            zz = list(range(b0, min(Z, b0 + 32)))
            ims = [np.stack([vol[:, :, int(np.clip(k + o, 0, Z - 1))] for o in (-2, 0, 2)], -1) for k in zz]
            for k, r in zip(zz, m.predict(ims, imgsz=512, conf=0.01, iou=0.5, device="cpu", verbose=False)):
                if r.boxes is None or len(r.boxes) == 0: continue
                for (x1, y1, x2, y2), cf in zip(r.boxes.xyxy.cpu().numpy(), r.boxes.conf.cpu().numpy()):
                    boxes.append([k, (y1 + y2) / 2, (x1 + x2) / 2, max(x2 - x1, y2 - y1) / 2, cf])
        rows = [dict(c, scan=sid, z_mm=z0 + c["zi"], spacing=sp) for c in link(np.array(boxes), sp)]
        if rows: pd.DataFrame(rows).to_csv(part, mode="a", header=not os.path.exists(part) or os.path.getsize(part) == 0, index=False)
        open(part + ".done", "a").write(sid + "\n")
        if si % 20 == 0: print(ver, si, "/", len(series), round(time.time() - t0), "s", flush=True)
    os.replace(part, out); os.remove(part + ".done"); print("wrote", out)

# ---------------- analyze (paper_fm venv, CPU) ----------------
def _world(C, G):
    g = G.set_index("series").loc[C.scan.values]; sp = C.spacing.values
    ix, iy = C.col.values * g.sx.values, C.row.values * g.sy.values  # continuous index (i = col, j = row) x spacing
    wx = g.ox.values + g.d0.values * ix + g.d1.values * iy; wy = g.oy.values + g.d3.values * ix + g.d4.values * iy
    return np.c_[wx, wy, C.z_mm.values]
def analyze():
    import torch; torch.set_num_threads(8)
    import evaluate as EV; from fuse import fuse
    sys.path.insert(0, os.path.expanduser("~/paper_rating3_mbec/exp")); import run_exps as R
    EXP = os.path.expanduser("~/paper_pathology/exp")
    L = pd.read_csv(f"{D}/meta/e2e_lesions.csv", dtype={"PatientID": str}); G = pd.read_csv(f"{D}/meta/e2e_geom.csv"); G = G[G.ok]
    notes = ["Set = bài 12 NLST independent set without its type-linkage restriction (type is not needed here); benign = label 0 (never diagnosed).",
             "Hit rule in world coordinates: candidate centre within diam/2 of the annotation; matched candidate = highest score above threshold.",
             "Block centre equals the annotation point up to block-cutting rounding (<= ~1 mm); identical for (a) and (b).",
             "Offsets beyond +-16 mm per axis are clipped to stay inside the 64-mm block (n_clipped).",
             "Paired participant bootstrap, 2,000 resamples, seed 13 (protocol gives no number; 2,000 as for Secondary 4).",
             "Best version = highest CPM on lidc_val; ensemble = fuse.py (5-mm fusion, mean score, missing = 0), threshold 1 FP/scan on lidc_val."]
    # geometry check on NLST501 reference lesions (row/col were computed from world by prep_nlst501.py)
    Rf = pd.read_csv(f"{D}/meta/nlst501_refs.csv", dtype={"PatientID": str}).merge(pd.read_csv(f"{D}/meta/nlst501_scans.csv")[["series", "spacing"]], on="series")
    Rf = Rf[Rf.series.isin(G.series)].head(500); M0 = pd.read_csv(f"{FM}/feats/nlst_meta.csv").set_index("aid")
    wchk = _world(Rf.rename(columns={"series": "scan"}), G); geo_err = float(np.abs(wchk[:, :2] - M0.loc[Rf.aid, ["x", "y"]].values).max())
    avail = [v for v in VERS if os.path.exists(f"{H}/results/eval_{v}_s0.json") and all(os.path.exists(f"{D}/cand/{v}_s0_{s}.csv") for s in ("lidc_val", "nlst501", "e2e"))]
    if not avail: print("no version ready"); return
    def cands(v):
        C = pd.concat([pd.read_csv(f"{D}/cand/{v}_s0_nlst501.csv"), pd.read_csv(f"{D}/cand/{v}_s0_e2e.csv")]); C = C[C.scan.isin(set(L.series))]
        return C.reset_index(drop=True)
    def val_cpm(v):
        C, Rr, n = EV.match("lidc_val", v, 0); return float(np.mean(list(EV.froc(C, Rr, n).values())))
    CPMV = {v: val_cpm(v) for v in avail}; best = max(avail, key=CPMV.get)
    # ensemble of the available versions
    en = f"ens{len(avail)}"
    for s in ("lidc_val", "nlst501", "e2e"):
        fuse([pd.read_csv(f"{D}/cand/{v}_s0_{s}.csv") for v in avail]).to_csv(f"{D}/cand/{en}_s0_{s}.csv", index=False)
    Ce, _, nve = EV.match("lidc_val", en, 0); thr_en = EV.thr_at(Ce, nve)
    TH = {v: json.load(open(f"{H}/results/eval_{v}_s0.json"))["threshold_1fp_val"] for v in avail}; TH[en] = thr_en
    P = np.c_[L.x.values, L.y.values, L.z.values]; rad = L.diam_mm.values / 2
    def match_lesions(v):
        C = cands(v); C = C[C.score > TH[v]].reset_index(drop=True); W = _world(C, G); hit = np.zeros(len(L), bool); off = np.zeros((len(L), 3))
        for sid, idx in L.groupby("series").groups.items():
            ci = np.where(C.scan.values == sid)[0]
            if not len(ci): continue
            for i in idx:
                d = np.linalg.norm(W[ci] - P[i], axis=1); ok = ci[d <= rad[i]]
                if len(ok): j = ok[np.argmax(C.score.values[ok])]; hit[i] = True; off[i] = W[j] - P[i]
        return hit, off
    X = np.load(f"{FM}/feats/nlst_cnn.npy", mmap_mode="r"); MODELS = []
    for tag in ("cvck", "cv_s1", "cv_s2"):
        for k in range(5):
            m, fwd0 = R.build("resclf"); m.bin_head = torch.nn.Linear(3, 2); m.load_state_dict(torch.load(f"{EXP}/ckpt_luna25/{tag}_fold{k}.pt", map_location="cpu")); m.eval(); MODELS.append((m, fwd0))
    @torch.no_grad()
    def score(rows, offs):  # offs: (n, 3) voxel offsets in block order (z, y, x)
        out = np.zeros(len(rows))
        for i in range(0, len(rows), 128):
            blk = np.asarray(X[rows[i:i + 128]]).astype(np.float32); o = offs[i:i + 128]
            xb = torch.tensor(np.stack([b[16 + a[0]:48 + a[0], 16 + a[1]:48 + a[1], 16 + a[2]:48 + a[2]] for b, a in zip(blk, o)])).unsqueeze(1)
            out[i:i + 128] = np.mean([torch.softmax(m.bin_head(f(m, xb)), 1)[:, 1].numpy() for m, f in MODELS], 0)
        return out
    rows = L.block_row.values; y = L.label.values.astype(int); pid = L.PatientID.values
    sa = score(rows, np.zeros((len(L), 3), int))
    ref = f"{os.path.expanduser('~/paper12')}/results/preds/ext_M1_CNN.npy"
    chk = float(np.abs(sa - np.load(ref)[rows]).max()) if os.path.exists(ref) else None
    def auc(yy, s):
        n1 = yy.sum(); n0 = len(yy) - n1; rk = pd.Series(s).rank().values; return float((rk[yy == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)) if n1 and n0 else None
    up = np.unique(pid); pidx = {p: np.where(pid == p)[0] for p in up}; rb = np.random.RandomState(13)
    B = [np.concatenate([pidx[p] for p in rb.choice(up, len(up))]) for _ in range(NB)]
    def endpoint(v):
        hit, off = match_lesions(v); o = np.round(off[:, [2, 1, 0]]).astype(int)  # world (x, y, z) -> block (z, y, x); identity direction
        ncl = int((np.abs(o[hit]) > 16).any(1).sum()); o = np.clip(o, -16, 16); sb = sa.copy(); sb[hit] = score(rows[hit], o[hit])
        db = [auc(y[ib][hit[ib]], sb[ib][hit[ib]]) - auc(y[ib][hit[ib]], sa[ib][hit[ib]]) for ib in B]; db = [x for x in db if x is not None and np.isfinite(x)]
        a_, b_ = auc(y[hit], sa[hit]), auc(y[hit], sb[hit])
        return dict(threshold=TH[v], miss_cancer=float(1 - hit[y == 1].mean()), n_cancer_detected=int(hit[y == 1].sum()), n_benign_detected=int(hit[y == 0].sum()),
                    auc_a=a_, auc_b=b_, dauc=b_ - a_, dauc_ci=[float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5))],
                    median_offset_mm=float(np.median(np.linalg.norm(off[hit], axis=1))), n_clipped=ncl)
    per = {v: endpoint(v) for v in avail}; ens = endpoint(en); b = per[best]
    res = dict(n_cancer=int((y == 1).sum()), n_benign=int((y == 0).sum()), n_participants=int(len(up)), versions=avail, best=best, val_cpm=CPMV,
               miss_best=b["miss_cancer"], miss_ens=ens["miss_cancer"], auc_a=b["auc_a"], auc_b=b["auc_b"], dauc=b["dauc"], dauc_ci=b["dauc_ci"],
               auc_a_all_lesions=auc(y, sa), per_version=per, ensemble=dict(ens, members=avail), margin=-0.02,
               checks=dict(max_abs_diff_vs_bai12_ext_M1=chk, geometry_max_xy_error_mm=geo_err), notes=notes)
    name = "end_to_end" if len(avail) == len(VERS) else "end_to_end_partial"
    json.dump(res, open(f"{H}/results/{name}.json", "w"), indent=1); print(json.dumps({k: v for k, v in res.items() if k != "per_version"}, indent=1))

if __name__ == "__main__":
    st = sys.argv[1]
    if st == "prep": prep()
    elif st == "detect": detect(sys.argv[2])
    elif st == "analyze": analyze()
