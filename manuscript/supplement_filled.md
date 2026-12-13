# Online Resource 1

Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography

**Table S1** Subsolid-minus-solid sensitivity at the operating point, per version (participant bootstrap 95% CI; Holm adjustment over eight versions).

| Version | Test set | Subsolid | Solid | Difference (95% CI) | P | Holm P |
|---|---|---|---|---|---|---|
| YOLOv5n | LIDC-IDRI test | 0.72 | 0.87 | −0.15 (−0.34 to 0.05) | 0.15 | 0.79 |
| YOLOv6n | LIDC-IDRI test | 0.67 | 0.79 | −0.12 (−0.30 to 0.07) | 0.24 | 0.93 |
| YOLOv8n | LIDC-IDRI test | 0.72 | 0.86 | −0.13 (−0.29 to 0.02) | 0.10 | 0.79 |
| YOLOv9t | LIDC-IDRI test | 0.75 | 0.85 | −0.10 (−0.24 to 0.06) | 0.23 | 0.93 |
| YOLOv10n | LIDC-IDRI test | 0.75 | 0.82 | −0.07 (−0.25 to 0.12) | 0.53 | 0.93 |
| YOLO11n | LIDC-IDRI test | 0.72 | 0.87 | −0.14 (−0.31 to 0.03) | 0.099 | 0.79 |
| YOLO12n | LIDC-IDRI test | 0.69 | 0.84 | −0.15 (−0.32 to 0.03) | 0.12 | 0.79 |
| YOLO26n | LIDC-IDRI test | 0.72 | 0.82 | −0.09 (−0.26 to 0.08) | 0.30 | 0.93 |
| YOLOv5n | NLST | 0.67 | 0.79 | −0.12 (−0.31 to 0.06) | 0.21 | 1.00 |
| YOLOv6n | NLST | 0.61 | 0.70 | −0.09 (−0.27 to 0.10) | 0.39 | 1.00 |
| YOLOv8n | NLST | 0.67 | 0.77 | −0.11 (−0.30 to 0.08) | 0.29 | 1.00 |
| YOLOv9t | NLST | 0.75 | 0.77 | −0.02 (−0.20 to 0.15) | 0.87 | 1.00 |
| YOLOv10n | NLST | 0.69 | 0.75 | −0.06 (−0.26 to 0.13) | 0.58 | 1.00 |
| YOLO11n | NLST | 0.81 | 0.79 | 0.02 (−0.17 to 0.19) | 0.77 | 1.00 |
| YOLO12n | NLST | 0.69 | 0.79 | −0.09 (−0.27 to 0.09) | 0.35 | 1.00 |
| YOLO26n | NLST | 0.61 | 0.76 | −0.15 (−0.33 to 0.04) | 0.12 | 0.99 |

NLST: only nodules of known type (36 subsolid, 219 solid).

**Table S2** Sensitivity at 1/8 to 8 false positives per scan (FROC points), competition performance metric (CPM) with 95% CI, and model size.

| Version | Test set | 1/8 | 1/4 | 1/2 | 1 | 2 | 4 | 8 | CPM (95% CI) |
|---|---|---|---|---|---|---|---|---|---|
| YOLOv5n | LIDC-IDRI test | 0.50 | 0.62 | 0.75 | 0.86 | 0.89 | 0.94 | 0.96 | 0.788 (0.740–0.832) |
| YOLOv6n | LIDC-IDRI test | 0.27 | 0.44 | 0.62 | 0.77 | 0.86 | 0.93 | 0.96 | 0.693 (0.646–0.751) |
| YOLOv8n | LIDC-IDRI test | 0.44 | 0.64 | 0.75 | 0.84 | 0.88 | 0.92 | 0.95 | 0.773 (0.711–0.815) |
| YOLOv9t | LIDC-IDRI test | 0.46 | 0.65 | 0.76 | 0.84 | 0.89 | 0.95 | 0.96 | 0.787 (0.740–0.835) |
| YOLOv10n | LIDC-IDRI test | 0.45 | 0.62 | 0.73 | 0.81 | 0.87 | 0.94 | 0.95 | 0.766 (0.705–0.817) |
| YOLO11n | LIDC-IDRI test | 0.46 | 0.65 | 0.73 | 0.83 | 0.89 | 0.92 | 0.94 | 0.773 (0.725–0.828) |
| YOLO12n | LIDC-IDRI test | 0.47 | 0.63 | 0.73 | 0.79 | 0.88 | 0.93 | 0.97 | 0.773 (0.723–0.819) |
| YOLO26n | LIDC-IDRI test | 0.43 | 0.65 | 0.73 | 0.80 | 0.86 | 0.93 | 0.95 | 0.766 (0.706–0.812) |
| YOLOv5n | NLST | 0.18 | 0.28 | 0.38 | 0.50 | 0.60 | 0.69 | 0.76 | 0.486 (0.449–0.524) |
| YOLOv6n | NLST | 0.12 | 0.17 | 0.29 | 0.44 | 0.56 | 0.67 | 0.75 | 0.428 (0.405–0.456) |
| YOLOv8n | NLST | 0.23 | 0.29 | 0.39 | 0.48 | 0.59 | 0.67 | 0.74 | 0.484 (0.449–0.515) |
| YOLOv9t | NLST | 0.18 | 0.30 | 0.39 | 0.50 | 0.59 | 0.68 | 0.76 | 0.485 (0.454–0.519) |
| YOLOv10n | NLST | 0.15 | 0.22 | 0.35 | 0.47 | 0.58 | 0.67 | 0.72 | 0.451 (0.411–0.487) |
| YOLO11n | NLST | 0.16 | 0.26 | 0.40 | 0.50 | 0.59 | 0.68 | 0.74 | 0.475 (0.434–0.518) |
| YOLO12n | NLST | 0.18 | 0.27 | 0.38 | 0.50 | 0.60 | 0.68 | 0.74 | 0.477 (0.434–0.517) |
| YOLO26n | NLST | 0.20 | 0.28 | 0.38 | 0.46 | 0.56 | 0.64 | 0.71 | 0.461 (0.433–0.490) |

| Version | Parameters (millions) | GFLOPs (512 px) | Validation CPM |
|---|---|---|---|
| YOLOv5n | 2.51 | 4.6 | 0.834 |
| YOLOv6n | 4.24 | 7.5 | 0.771 |
| YOLOv8n | 3.01 | 5.2 | 0.860 |
| YOLOv9t | 2.01 | 5.0 | 0.856 |
| YOLOv10n | 2.71 | 5.4 | 0.836 |
| YOLO11n | 2.59 | 4.2 | 0.862 |
| YOLO12n | 2.57 | 4.5 | 0.839 |
| YOLO26n | 2.50 | 3.7 | 0.832 |

The ensemble and the best single version were compared with the same bootstrap resamples (2,000 participant resamples). The best single version was chosen on validation CPM.

![Fig S1](figures/ESM_Fig_S1.png)

**Fig. S1** Pairwise Jaccard index of miss sets on NLST (mean 0.79). Values printed in cells.

## Seed sensitivity analysis

**Table S3** CPM on the LIDC-IDRI test set per seed, and after merging the three seeds (protocol fusion rule: 5-mm fusion, mean score; threshold re-set at 1 FP/scan on validation). Last column: mean Jaccard index of miss sets between the three seeds.

| Version | Seed 0 | Seed 1 | Seed 2 | SD | Three seeds merged | Between-seed Jaccard (LIDC-IDRI / NLST) |
|---|---|---|---|---|---|---|
| YOLOv5n | 0.788 | 0.791 | 0.784 | 0.003 | 0.823 | 0.55 / 0.81 |
| YOLOv6n | 0.693 | 0.734 | 0.742 | 0.027 | 0.773 | 0.65 / 0.86 |
| YOLOv8n | 0.773 | 0.801 | 0.785 | 0.014 | 0.815 | 0.58 / 0.80 |
| YOLOv9t | 0.787 | 0.782 | 0.782 | 0.003 | 0.819 | 0.62 / 0.83 |
| YOLOv10n | 0.766 | 0.793 | 0.779 | 0.014 | 0.814 | 0.63 / 0.81 |
| YOLO11n | 0.773 | 0.776 | 0.783 | 0.005 | 0.819 | 0.63 / 0.81 |
| YOLO12n | 0.773 | 0.765 | 0.773 | 0.005 | 0.800 | 0.70 / 0.81 |
| YOLO26n | 0.766 | 0.759 | 0.753 | 0.007 | 0.796 | 0.70 / 0.82 |

Eight-version ensemble (seed 0): CPM 0.823. Seed-merged detections in the primary model: OR 2.87 (95% CI 0.96–8.58) on LIDC-IDRI and 1.34 on NLST.

**Table S4** Post hoc: other core miss rules (adjusted OR of subsolid type, 95% CI).

| Core miss rule | LIDC-IDRI test | NLST |
|---|---|---|
| ≥5 of 8 | 2.62 (1.06–6.52) | 1.41 (0.54–3.69) |
| ≥7 of 8 | 3.27 (1.16–9.19) | 1.07 (0.29–3.89) |
| without YOLOv6n, ≥6 of 7 | 3.27 (1.16–9.19) | 1.07 (0.29–3.89) |

Among nodules of known type, the core sets for ≥7 of 8 and for ≥6 of 7 without YOLOv6n were identical on both data sets (27 nodules on LIDC-IDRI, 41 on NLST), so their ORs coincide. Seed-merged OR on NLST: 1.34 (95% CI 0.41–4.33).

**Table S5** Post hoc: description of core misses (missed by ≥6 of 8 versions) and other reference nodules.

| Data set | Group | Nodules | Diameter, median (IQR), mm | Smaller than 6 mm | Core misses |
|---|---|---|---|---|---|
| LIDC-IDRI test | Core misses | 31 | 7.6 (6.1–10.8) | 22.6% | 31 (100.0%) |
| LIDC-IDRI test | Other nodules | 206 | 9.2 (7.2–15.3) | 8.7% | 0 (0.0%) |
| LIDC-IDRI test | Known type | 237 | 9.1 (7.1–15.0) | 10.5% | 31 (13.1%) |
| NLST | Core misses | 796 | 5.0 (4.5–5.9) | 76.1% | 796 (100.0%) |
| NLST | Other nodules | 816 | 6.9 (5.7–9.7) | 30.5% | 0 (0.0%) |
| NLST | Known type | 255 | 8.0 (6.2–13.7) | 22.0% | 46 (18.0%) |
| NLST | Unknown type | 1,357 | 5.6 (4.7–7.0) | 58.9% | 750 (55.3%) |

On NLST, core misses were mostly small lesions without a linked type record. The NLST overlap may therefore partly reflect the reference standard (lesions marked by at least two readers) rather than the detectors.

## Protocol amendments

**Amendment 1 (committed 10 December 2026, 04:57; the heading in the protocol file reads 11 December, a typing error). Written after two epochs of the first run, before any detection output.** Training took about 3.6 min per epoch, so 24 runs would need up to six days. Seed 0 was therefore trained first for all eight versions, and the primary and all secondary analyses use seed 0. Seeds 1 and 2 are trained afterwards and are used only for the seed sensitivity analysis, with the seed-merging rule of the protocol. The training recipe did not change. Data-loader workers were set to 4 (input/output only). The first run was interrupted after 30 epochs by a machine shutdown and was resumed from its last checkpoint with identical settings. Before the offset analysis was run, we specified its classifier (a 3D CNN trained on LUNA25 only, scored out of fold), the offsets (2, 4, 6 and 8 mm along the 26 directions of the 3×3×3 neighborhood) and 2,000 participant bootstrap resamples.

**Amendment 2 (10 December 2026; pipeline error).** In the first evaluation (YOLOv8n, seed 0), sensitivity stayed below 0.5 even at 8 false positives per scan, and 18% of nodules of 20 mm or more had no candidate, although slice-level inference detected them. A coding error in the 3D linking step discarded a track when the next slice with any box came more than one slice later. The error was fixed and unit-tested, and raw 2D boxes are now saved so that linking can be audited. All candidate files made with the faulty code were set aside, and inference was rerun for every version. No endpoint, threshold rule, hit rule, analysis or model changed. The faulty YOLOv8n test numbers were seen before the fix; no decision depended on them.

