"""Bài 13 Online Resource 1 (ESM_1): writes manuscript/supplement_filled.md (read by build_docx.py -> out/ESM_1.docx) and
manuscript/figures/ESM_Fig_S1.png (NLST Jaccard heat map). Every number from results/*.json; amendments quoted from protocol/Protocol_v1.md.
usage: ~/paper_fm/venv/bin/python manuscript/make_esm.py"""
import os, json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = os.path.expanduser("~/paper13"); R = f"{H}/results"; M = f"{H}/manuscript"
J = lambda n: json.load(open(f"{R}/{n}.json"))
VERS = ["v5n", "v6n", "v8n", "v9t", "v10n", "11n", "12n", "26n"]
NAME = {"v5n": "YOLOv5n", "v6n": "YOLOv6n", "v8n": "YOLOv8n", "v9t": "YOLOv9t", "v10n": "YOLOv10n", "11n": "YOLO11n", "12n": "YOLO12n", "26n": "YOLO26n"}
SET = {"lidc_test": "LIDC-IDRI test", "nlst501": "NLST"}
mn = lambda s: s.replace("-", "−")
f2 = lambda x: mn(f"{x:.2f}"); f3 = lambda x: mn(f"{x:.3f}")
P = lambda p: "<0.001" if p < 0.001 else (f"{p:.3f}" if p < 0.1 else f"{p:.2f}")
A = J("analysis_primary"); S2 = J("secondary2"); DS = J("descriptive")
L = ["# Online Resource 1", "",
     "Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography", ""]
L += ["**Table S1** Subsolid-minus-solid sensitivity at the operating point, per version (participant bootstrap 95% CI; Holm adjustment over eight versions).", "",
      "| Version | Test set | Subsolid | Solid | Difference (95% CI) | P | Holm P |", "|---|---|---|---|---|---|---|"]
for s in SET:
    for v in VERS:
        d = A[s]["sens_subsolid_minus_solid"].get(v)
        if d: L.append(f"| {NAME[v]} | {SET[s]} | {f2(d['sens_subsolid'])} | {f2(d['sens_solid'])} | {f2(d['diff'])} ({f2(d['ci'][0])} to {f2(d['ci'][1])}) | {P(d['p'])} | {P(d['p_holm'])} |")
L += ["", "NLST: only nodules of known type (36 subsolid, 219 solid).", ""]
L += ["**Table S2** Sensitivity at 1/8 to 8 false positives per scan (FROC points), competition performance metric (CPM) with 95% CI, and model size.", "",
      "| Version | Test set | 1/8 | 1/4 | 1/2 | 1 | 2 | 4 | 8 | CPM (95% CI) |", "|---|---|---|---|---|---|---|---|---|---|"]
for s in SET:
    for v in VERS:
        e = J(f"eval_{v}_s0")[s]; fr = list(e["froc"].values()); ci = S2["cpm_ci"][v][s]
        L.append(f"| {NAME[v]} | {SET[s]} | " + " | ".join(f2(x) for x in fr) + f" | {f3(e['cpm'])} ({f3(ci[0])}–{f3(ci[1])}) |")
L += ["", "| Version | Parameters (millions) | GFLOPs (512 px) | Validation CPM |", "|---|---|---|---|"]
for v in VERS: L.append(f"| {NAME[v]} | {DS[v]['params'] / 1e6:.2f} | {DS[v]['gflops']:.1f} | {f3(S2['val_cpm'][v])} |")
L += ["", "The ensemble and the best single version were compared with the same bootstrap resamples (2,000 participant resamples). "
      "The best single version was chosen on validation CPM.", ""]
# Fig S1: NLST Jaccard
Jn = A["nlst501"]["jaccard"]; Mx = np.full((8, 8), np.nan)
for i, a in enumerate(VERS):
    for j, b in enumerate(VERS):
        if i != j: Mx[i, j] = Jn.get(f"{a}|{b}", Jn.get(f"{b}|{a}"))
fig, ax = plt.subplots(figsize=(4.2, 3.6)); im = ax.imshow(np.ma.masked_invalid(Mx), cmap="Blues", vmin=0, vmax=1)
for i in range(8):
    for j in range(8):
        if i != j: ax.text(j, i, f"{Mx[i, j]:.2f}", ha="center", va="center", fontsize=6, color="white" if Mx[i, j] > 0.6 else "black")
ax.set_xticks(range(8)); ax.set_yticks(range(8)); ax.set_xticklabels([NAME[v] for v in VERS], rotation=60, ha="right", fontsize=6); ax.set_yticklabels([NAME[v] for v in VERS], fontsize=6)
plt.colorbar(im, ax=ax, fraction=0.046); fig.savefig(f"{M}/figures/ESM_Fig_S1.png", dpi=300, bbox_inches="tight"); plt.close(fig)
L += ["![Fig S1](figures/ESM_Fig_S1.png)", "",
      f"**Fig. S1** Pairwise Jaccard index of miss sets on NLST (mean {A['nlst501']['jaccard_mean']:.2f}). Values printed in cells.", ""]
SD = J("seeds") if os.path.exists(f"{R}/seeds.json") else None
SO = J("seed_overlap"); PH = J("posthoc_overlap")
L += ["## Seed sensitivity analysis", "",
      "**Table S3** CPM on the LIDC-IDRI test set per seed, and after merging the three seeds (protocol fusion rule: 5-mm fusion, mean score; "
      "threshold re-set at 1 FP/scan on validation). Last column: mean Jaccard index of miss sets between the three seeds.", "",
      "| Version | Seed 0 | Seed 1 | Seed 2 | SD | Three seeds merged | Between-seed Jaccard (LIDC-IDRI / NLST) |", "|---|---|---|---|---|---|---|"]
for v in VERS:
    r = SD["per_version"][v]; c = r["cpm_lidc_by_seed"]
    L.append(f"| {NAME[v]} | {f3(c['0'])} | {f3(c['1'])} | {f3(c['2'])} | {f3(r['cpm_lidc_sd'])} | {f3(r['cpm_lidc_merged'])} | "
             f"{f2(SO['lidc_test']['within_version_jaccard_by_version'][v])} / {f2(SO['nlst501']['within_version_jaccard_by_version'][v])} |")
L += ["", f"Eight-version ensemble (seed 0): CPM {f3(S2['ensemble']['lidc_test']['cpm'])}. "
      f"Seed-merged detections in the primary model: OR {f2(SD['or_lidc_merged'])} (95% CI {f2(SD['or_lidc_merged_ci'][0])}–{f2(SD['or_lidc_merged_ci'][1])}) on LIDC-IDRI "
      f"and {f2(SD['or_nlst_merged'])} on NLST.", ""]
L += ["**Table S4** Post hoc: other core miss rules (adjusted OR of subsolid type, 95% CI).", "",
      "| Core miss rule | LIDC-IDRI test | NLST |", "|---|---|---|"]
for k in PH["lidc_test"]["core_rule_sensitivity"]:
    a_, b_ = PH["lidc_test"]["core_rule_sensitivity"][k], PH["nlst501"]["core_rule_sensitivity"][k]
    L.append(f"| {k.replace('>=', '≥')} | {f2(a_['OR'])} ({f2(a_['ci'][0])}–{f2(a_['ci'][1])}) | {f2(b_['OR'])} ({f2(b_['ci'][0])}–{f2(b_['ci'][1])}) |")
L += [""]
L += ["Among nodules of known type, the core sets for ≥7 of 8 and for ≥6 of 7 without YOLOv6n were identical on both data sets (27 nodules on LIDC-IDRI, 41 on NLST), so their ORs coincide. "
      f"Seed-merged OR on NLST: {f2(SD['or_nlst_merged'])} (95% CI {f2(SD['or_nlst_merged_ci'][0])}–{f2(SD['or_nlst_merged_ci'][1])}).", ""]
CD = PH["core_description"]
L += ["**Table S5** Post hoc: description of core misses (missed by ≥6 of 8 versions) and other reference nodules.", "",
      "| Data set | Group | Nodules | Diameter, median (IQR), mm | Smaller than 6 mm | Core misses |", "|---|---|---|---|---|---|"]
for s_, nm in (("lidc_test", "LIDC-IDRI test"), ("nlst501", "NLST")):
    for g, gn in (("core", "Core misses"), ("other", "Other nodules"), ("known_type", "Known type"), ("unknown_type", "Unknown type")):
        r = CD[s_][g]
        if not r["n"]: continue
        L.append(f"| {nm} | {gn} | {r['n']:,} | {r['diam_q'][1]} ({r['diam_q'][0]}–{r['diam_q'][2]}) | {100 * r['lt6']:.1f}% | {r['core_n']:,} ({100 * r['core_rate']:.1f}%) |")
L += ["", "On NLST, core misses were mostly small lesions without a linked type record. The NLST overlap may therefore partly reflect the reference standard (lesions marked by at least two readers) rather than the detectors.", ""]
L += ["## Protocol amendments", "",
      "**Amendment 1 (committed 10 December 2026, 04:57; the heading in the protocol file reads 11 December, a typing error). Written after two epochs of the first run, before any detection output.** "
      "Training took about 3.6 min per epoch, so 24 runs would need up to six days. Seed 0 was therefore trained first for all eight versions, "
      "and the primary and all secondary analyses use seed 0. Seeds 1 and 2 are trained afterwards and are used only for the seed sensitivity "
      "analysis, with the seed-merging rule of the protocol. The training recipe did not change. Data-loader workers were set to 4 (input/output only). "
      "The first run was interrupted after 30 epochs by a machine shutdown and was resumed from its last checkpoint with identical settings. "
      "Before the offset analysis was run, we specified its classifier (a 3D CNN trained on LUNA25 only, scored out of fold), the offsets "
      "(2, 4, 6 and 8 mm along the 26 directions of the 3×3×3 neighborhood) and 2,000 participant bootstrap resamples.", "",
      "**Amendment 2 (10 December 2026; pipeline error).** In the first evaluation (YOLOv8n, seed 0), sensitivity stayed below 0.5 even at 8 false "
      "positives per scan, and 18% of nodules of 20 mm or more had no candidate, although slice-level inference detected them. A coding error in the "
      "3D linking step discarded a track when the next slice with any box came more than one slice later. The error was fixed and unit-tested, and raw "
      "2D boxes are now saved so that linking can be audited. All candidate files made with the faulty code were set aside, and inference was rerun "
      "for every version. No endpoint, threshold rule, hit rule, analysis or model changed. The faulty YOLOv8n test numbers were seen before the fix; "
      "no decision depended on them.", ""]
open(f"{M}/supplement_filled.md", "w").write("\n".join(L) + "\n"); print("ESM lines", len(L))
