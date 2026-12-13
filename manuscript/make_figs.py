"""Bài 13 figures (plan: manuscript/figures_plan.md). Every number comes from results/*.json or the local per-nodule files.
Color figures (user 11/12/2026); each series also has its own marker + line style and bars are hatched, so a grayscale print stays readable. Writes manuscript/figures/Figure_<n>.png (for build_docx.py)
and submission/figures/Fig<n>.eps (line art) or Fig<n>.tif (Fig 2, images, 600 dpi).
Fig 2 uses LIDC-IDRI images (local only, never committed).
usage: CUDA_VISIBLE_DEVICES="" ~/paper_fm/venv/bin/python manuscript/make_figs.py [n ...]"""
import os, sys, json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
H = os.path.expanduser("~/paper13"); R = f"{H}/results"; D = f"{H}/data"
OUTP = f"{H}/manuscript/figures"; OUTS = f"{H}/submission/figures"; os.makedirs(OUTP, exist_ok=True); os.makedirs(OUTS, exist_ok=True)
sys.path.insert(0, f"{H}/src")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.6, "savefig.dpi": 600})
VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]
NAME = {"v5n": "YOLOv5n", "v6n": "YOLOv6n", "v8n": "YOLOv8n", "v9t": "YOLOv9t", "v10n": "YOLOv10n", "11n": "YOLO11n", "12n": "YOLO12n", "26n": "YOLO26n"}
MK = dict(zip(VERS, ["o", "s", "^", "v", "D", "P", "X", "*"])); LS = dict(zip(VERS, ["-", "--", ":", "-."] * 2))
GR = dict(zip(VERS, ["#000000", "#E69F00", "#56B4E9", "#009E73", "#D55E00", "#0072B2", "#CC79A7", "#8C6D31"]))  # Okabe-Ito + brown
C_DATA, C_MODEL, C_PRIM, C_ANAL = "#DCEBF7", "#FCE4C4", "#F8CFCF", "#DDF0DD"
J = lambda n: json.load(open(f"{R}/{n}.json"))


def save(fig, n, raster=False):
    fig.savefig(f"{OUTP}/Figure_{n}.png", dpi=300, bbox_inches="tight", pad_inches=0.12)
    if raster:
        from PIL import Image
        fig.savefig(f"{OUTS}/Fig{n}.png", dpi=600, bbox_inches="tight", pad_inches=0.12)
        Image.open(f"{OUTS}/Fig{n}.png").convert("RGB").save(f"{OUTS}/Fig{n}.tif", compression="tiff_lzw", dpi=(600, 600)); os.remove(f"{OUTS}/Fig{n}.png")
    else:
        fig.savefig(f"{OUTS}/Fig{n}.eps", bbox_inches="tight", pad_inches=0.12)
    plt.close(fig); print("Fig", n)


def fig1():
    fig, ax = plt.subplots(figsize=(7.0, 5.2)); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    B = {}
    def box(k, x, y, w, h, t, fc="0.93"):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4", fc=fc, ec="0.2", lw=0.7)); ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=6.0)
        B[k] = (x, y, w, h)
    def arr(a, b, sa="b", sb="t"):
        def pt(k, s):
            x, y, w, h = B[k]; return {"b": (x + w / 2, y - 0.4), "t": (x + w / 2, y + h + 0.4), "l": (x - 0.4, y + h / 2), "r": (x + w + 0.4, y + h / 2)}[s]
        ax.annotate("", xy=pt(b, sb), xytext=pt(a, sa), arrowprops=dict(arrowstyle="-|>", lw=0.7, color="0.15", shrinkA=0, shrinkB=0))
    box("lidc", 2, 88, 26, 9, "LIDC-IDRI\n897 scans, thickness ≤ 2.5 mm", C_DATA)
    box("split", 2, 74, 26, 9, "Participant split 70/10/20\n(train / validation / test)")
    box("inp", 2, 60, 26, 9, "2.5D input: z−2, z, z+2 mm\n−1000 to 400 HU, 512 px")
    box("yolo", 2, 46, 26, 9, "8 YOLO versions (nano/tiny)\none training recipe", C_MODEL)
    box("nlst", 36, 46, 24, 9, "NLST (492 scans)\nexternal test", C_DATA)
    box("box2d", 2, 32, 26, 9, "Whole-volume 2D boxes\n(confidence ≥ 0.01)")
    box("link", 2, 18, 26, 9, "3D linking (Algorithm 1)\n→ 3D candidates")
    box("hit", 35, 18, 27, 9, "LUNA16 hit rule; threshold\nat 1 FP/scan on validation")
    box("prim", 68, 32, 30, 9, "Miss-set overlap, core misses\nadjusted OR subsolid (primary)", C_PRIM)
    box("sec", 68, 18, 30, 9, "Sensitivity by type × size\nFROC / CPM, ensemble", C_ANAL)
    box("cnn", 36, 3, 24, 9, "Detector center →\n3D CNN malignancy model", C_MODEL)
    box("e2e", 68, 3, 30, 9, "End-to-end cancer miss rate\nΔAUC detector vs annotated center", C_ANAL)
    box("luna", 68, 60, 30, 9, "LUNA25 annotations\noffsets 2–8 mm × 26 directions", C_DATA)
    box("off", 68, 46, 30, 9, "Offset robustness\nAUC of the CNN vs offset", C_ANAL)
    arr("lidc", "split"); arr("split", "inp"); arr("inp", "yolo"); arr("yolo", "box2d"); arr("box2d", "link")
    arr("nlst", "box2d", "b", "r"); arr("link", "hit", "r", "l"); arr("hit", "prim", "r", "l"); arr("hit", "sec", "r", "l"); arr("hit", "cnn", "b", "t")
    arr("cnn", "e2e", "r", "l"); arr("luna", "off")
    save(fig, 1)


def fig2():
    from evaluate import match
    E = pd.read_csv(f"{H}/results/lidc_test_per_nodule_miss.csv")
    def closest(df):
        return df.iloc[(df.diameter - df.diameter.median()).abs().argsort().iloc[0]]
    pick = [("(a) Solid, detected by all 8", closest(E[(E.type == "solid") & (E.n_versions_missed == 0)])),
            ("(b) Part-solid, core miss", closest(E[(E.type == "partsolid") & (E.core_miss == 1)])),
            ("(c) Nonsolid, core miss", closest(E[(E.type == "nonsolid") & (E.core_miss == 1)]))]
    best = J("secondary2")["best"]; thr = J(f"eval_{best}_s0")["threshold_1fp_val"]
    C, _, _ = match("lidc_test", best, 0); fp = C[(C.hit < 0) & (C.score > thr)]
    f = fp.iloc[(fp.score - fp.score.median()).abs().argsort().iloc[0]]
    fig, axs = plt.subplots(1, 4, figsize=(7.0, 2.0))
    items = [(t, r.scan, r.row, r.col, r.z_mm, r.diameter / 2, None) for t, r in pick] + [(f"(d) False positive, {NAME[best]}", f.scan, f.row, f.col, f.z_mm, None, f.r_px)]
    for ax, (t, scan, row, col, zmm, rad, rpx) in zip(axs, items):
        z = np.load(f"{D}/vol/{scan}.npz"); vol = z["vol"]; sp = float(z["spacing"]); zi = int(round(zmm - float(z["z0"])))
        half = int(round(25 / sp)); r0, c0 = int(round(row)), int(round(col))
        r0 = int(np.clip(r0, half, vol.shape[0] - half)); c0 = int(np.clip(c0, half, vol.shape[1] - half))
        crop = vol[r0 - half:r0 + half, c0 - half:c0 + half, int(np.clip(zi, 0, vol.shape[2] - 1))]
        ax.imshow(crop, cmap="gray", vmin=0, vmax=255); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(t.split(" ")[0], fontsize=7.5, loc="left")
        cy, cx = row - (r0 - half), col - (c0 - half)
        if rad is not None: ax.add_patch(Circle((cx, cy), rad / sp, fill=False, ec="#FFD400", lw=1.0, ls="--"))
        else: ax.add_patch(Rectangle((cx - rpx, cy - rpx), 2 * rpx, 2 * rpx, fill=False, ec="#FF3B30", lw=1.0))
        L = 10 / sp; ax.plot([2 * half - 4 - L, 2 * half - 4], [2 * half - 4] * 2, color="white", lw=1.5); ax.text(2 * half - 4 - L / 2, 2 * half - 7, "10 mm", color="white", ha="center", fontsize=5.5, bbox=dict(boxstyle="round,pad=0.15", fc="black", ec="none", alpha=0.6))
    save(fig, 2, raster=True)


def fig3():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True)
    for ax, s, t in zip(axs, ["lidc_test", "nlst501"], ["(a) LIDC-IDRI test", "(b) NLST"]):
        for v in VERS:
            fr = J(f"eval_{v}_s0")[s]["froc"]; x = [float(k) for k in fr]; y = list(fr.values())
            ax.plot(x, y, ls=LS[v], marker=MK[v], color=GR[v], ms=4, lw=0.9, label=f"{NAME[v]} ({J(f'eval_{v}_s0')[s]['cpm']:.3f})")
        ax.set_xscale("log", base=2); ax.set_xticks([0.125, 0.25, 0.5, 1, 2, 4, 8]); ax.set_xticklabels(["1/8", "1/4", "1/2", "1", "2", "4", "8"])
        ax.axvline(1, color="0.5", ls=":", lw=0.7); ax.set_xlabel("False positives per scan"); ax.set_title(t.split(" ")[0], loc="left"); ax.set_ylim(0, 1); ax.grid(alpha=0.25, lw=0.4)
        ax.legend(fontsize=6.2, title="Version (CPM)", title_fontsize=6.4, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False)
    axs[0].set_ylabel("Sensitivity"); save(fig, 3)


def fig4():
    A = J("analysis_primary")["lidc_test"]; E = pd.read_csv(f"{H}/results/lidc_test_per_nodule_miss.csv")
    M = np.eye(8)
    for i, a in enumerate(VERS):
        for j, b in enumerate(VERS):
            if i != j: M[i, j] = A["jaccard"].get(f"{a}|{b}", A["jaccard"].get(f"{b}|{a}"))
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.0), gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.55))
    np.fill_diagonal(M, np.nan); ax = axs[0]; im = ax.imshow(np.ma.masked_invalid(M), cmap="Blues", vmin=0, vmax=1)
    for i in range(8):
        for j in range(8):
            if i != j: ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=6.3, color="white" if M[i, j] > 0.6 else "black")
    ax.set_xticks(range(8)); ax.set_yticks(range(8)); ax.set_xticklabels([NAME[v] for v in VERS], rotation=60, ha="right", fontsize=6); ax.set_yticklabels([NAME[v] for v in VERS], fontsize=6)
    ax.set_title("(a)", loc="left"); plt.colorbar(im, ax=ax, fraction=0.046)
    ax = axs[1]; k = np.arange(9); bottom = np.zeros(9)
    for t, lab, hatch, fc in [("solid", "Solid", "", "#56B4E9"), ("partsolid", "Part-solid", "////", "#E69F00"), ("nonsolid", "Nonsolid", "....", "#D55E00")]:
        c = np.array([((E.type == t) & (E.n_versions_missed == i)).sum() for i in k]); ax.bar(k, c, bottom=bottom, color=fc, hatch=hatch, ec="0.1", lw=0.5, label=lab); bottom += c
    assert [int(x) for x in bottom] == [A["miss_count_hist"][str(i)] for i in k]
    ax.axvspan(5.5, 8.5, color="#F2F2F2", zorder=0); ax.text(7, bottom.max() * 0.95, "core misses\n(≥ 6 versions)", ha="center", fontsize=6)
    ax.set_xticks(k); ax.set_xlabel("Number of versions that missed the nodule"); ax.set_ylabel("Nodules"); ax.set_title("(b)", loc="left")
    ax.legend(frameon=False, fontsize=6, loc="upper center"); save(fig, 4)


def fig5():
    S = J("analysis_primary")["lidc_test"]["sens_by_size_type"]; bins = ["3-<6", "6-<10", "10-<20", ">=20"]
    fig, ax = plt.subplots(figsize=(7.0, 2.8)); w = 0.38
    for gi, (grp, types, hatch, fc) in enumerate([("Solid", ["solid"], "", "#56B4E9"), ("Subsolid", ["partsolid", "nonsolid"], "////", "#E69F00")]):
        means = []; ns = []
        for bi, b in enumerate(bins):
            per = []
            for v in VERS:
                hits = sum(S[v][f"{b}|{t}"][0] * S[v][f"{b}|{t}"][1] for t in types if f"{b}|{t}" in S[v]); n = sum(S[v][f"{b}|{t}"][1] for t in types if f"{b}|{t}" in S[v])
                per.append(hits / n if n else np.nan)
            x = bi + (gi - 0.5) * w; means.append(np.nanmean(per)); ns.append(n)
            for vi, v in enumerate(VERS): ax.plot(x + (vi - 3.5) * 0.035, per[vi], marker=MK[v], color=GR[v], mec="black", mew=0.3, ms=3.5, ls="none", label=NAME[v] if (gi == 0 and bi == 0) else None)
        ax.bar(np.arange(4) + (gi - 0.5) * w, means, w, color=fc, hatch=hatch, ec="0.1", lw=0.5, label=f"{grp} (mean of versions)", zorder=0)
        for bi, n in enumerate(ns): ax.text(bi + (gi - 0.5) * w, 1.07, f"n={n}", ha="center", fontsize=5.8)
    ax.set_xticks(range(4)); ax.set_xticklabels(["3–<6 mm", "6–<10 mm", "10–<20 mm", "≥20 mm"]); ax.set_ylim(0, 1.15); ax.set_ylabel("Sensitivity at 1 FP/scan")
    ax.legend(ncol=5, fontsize=5.6, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12)); ax.grid(axis="y", alpha=0.25, lw=0.4)
    save(fig, 5)


def fig6():
    O = J("offset_robustness"); r = O["radii_mm"]
    fig, ax = plt.subplots(figsize=(6.2, 3.0))
    for s, m, lab, col in [("all", "o", "All", "#000000"), ("solid", "s", "Solid", "#0072B2"), ("subsolid", "^", "Subsolid", "#D55E00")]:
        B = O["strata"][s]["by_radius"]
        ax.plot(r, [B[str(x)]["auc_mean_dir"] for x in r], "-", marker=m, color=col, ms=4, lw=0.9, label=f"{lab}, mean of 26 directions (n = {O['strata'][s]['n']:,})")
        ax.plot(r, [B[str(x)]["auc_worst_dir"] for x in r], "--", marker=m, color=col, alpha=0.75, ms=4, lw=0.9, mfc="white", label=f"{lab}, worst direction")
    a0 = O["strata"]["all"]["by_radius"]["0"]["auc_mean_dir"]; ax.axhline(a0 - 0.02, color="0.3", ls=":", lw=0.8); ax.text(0.1, a0 - 0.019, "AUC(0) − 0.02, all", fontsize=6)
    ax.set_xlabel("Center offset (mm)"); ax.set_ylabel("AUC of the malignancy classifier"); ax.set_xticks(r); ax.grid(alpha=0.25, lw=0.4); ax.legend(fontsize=7, frameon=False, loc="center left", bbox_to_anchor=(1.02, 0.5))
    save(fig, 6)


if __name__ == "__main__":
    F = {1: fig1, 2: fig2, 3: fig3, 4: fig4, 5: fig5, 6: fig6}
    for n in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else F): F[n]()
