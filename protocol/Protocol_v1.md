# Protocol v1 — Shared misses of YOLO detectors for lung nodules, by nodule type, and their downstream cost (bài 13)

Version 1.0, written 2026-12-10, BEFORE any detector is trained or any detection is computed. Only aggregate counts were seen
(results/data_gate.json). Novelty scan: lit/novelty_scan_20261210.md. Later changes go to the amendment log with date and reason.

## 1. Questions
Q1 (primary). Do lightweight YOLO detectors of successive versions miss the SAME lung nodules, and are subsolid nodules over-represented
among the shared misses?
Q2. Is detection sensitivity lower for subsolid (part-solid + ground-glass) than for solid nodules, at equal false positives per scan?
Q3. How much malignancy-classification performance is lost when detector-found centres replace radiologist centres (end-to-end), and how
robust is the classifier to centre offsets of 2-8 mm?
Ranking versions by CPM is reported but is NOT a hypothesis (prior benchmarks exist: Chou 2026, Resendiz-Ventura 2026).

## 2. Data
- Development: LIDC-IDRI (local DICOM, pylidc annotations), scans with slice thickness <= 2.5 mm (897 scans). Reference nodules =
  LUNA16-style consensus: >= 3 of 4 readers, mean diameter >= 3 mm (1,192 nodules in 608 scans; data gate). Nodule type from the median
  reader texture rating: 1-2 ground-glass (nonsolid), 3-4 part-solid, 5 solid. Non-nodules / < 3 mm / 1-2 reader findings are
  "irrelevant findings": detections on them are neither hits nor false positives (LUNA16 rule).
- Split: participant-level, fixed seed 13: 70% train, 10% validation (checkpoint/threshold choice), 20% held-out test. Used once.
- External test: NLST LIDC-annot-NLST501 readings (492 series, full volumes local). Reference = lesions marked by >= 2 readers (merged
  within 10 mm); type from the NLST radiologist record linked by slice (rule of bài 12 link_type.py; unlinked kept as "type unknown").
  NLST images: TCIA (doi:10.7937/TCIA.HMQ8-J677). DLCS is not used (only one subset is local). BVUB data are never used.

## 3. Detectors (all from ultralytics 8.4.231, AGPL-3.0, nano/tiny size, identical recipe)
YOLOv5n, YOLOv6n, YOLOv8n, YOLOv9t, YOLOv10n, YOLO11n, YOLO12n, YOLO26n (8 versions). COCO-pretrained weights where provided,
otherwise from scratch (stated per version). Mamba-YOLO (AGPL-3.0, separate repo) is added only if it builds and trains on the 12-GB GPU
within 1 day with the same recipe; otherwise dropped and reported (no substitute chosen on results).
- Input: 2.5D. Volume resampled to 1 mm along z; RGB channels = axial slices at z-2, z, z+2 mm; lung window -1000..400 HU; 512 x 512
  (native in-plane, padded/resized to 512). Boxes per slice from the consensus contours (union of reader contours on that slice).
- Training images: all slices that contain a reference nodule + an equal number of randomly sampled nodule-free slices (seed 13).
- Recipe (fixed now, not tuned on results): 100 epochs, imgsz 512, batch 32, default ultralytics augmentation without mosaic for the last
  10 epochs (ultralytics default), SGD/auto optimiser default, early stopping patience 30 on validation mAP50. 3 seeds (0, 1, 2).
- Whole-volume inference: every slice; 2D boxes with conf >= 0.01 merged into 3D candidates (boxes on consecutive slices whose centres are
  within max(box radius, 3 mm) are linked); candidate centre = confidence-weighted centroid; score = max confidence. Seeds averaged by
  merging their candidates (candidates of different seeds within 5 mm fused, score = mean over seeds, missing = 0).
- Hit rule: candidate centre within the reference nodule radius (LUNA16). One hit per reference nodule.

## 4. Endpoints
Operating point: score threshold giving 1 false positive per scan on the VALIDATION set (per version); also FROC at 1/8...8 FP/scan.
- Primary (Q1): on the held-out LIDC test and on NLST501 separately: for each pair of versions, Jaccard index of their miss sets at the
  operating point; the "core miss set" = nodules missed by >= 6 of 8 versions. Primary statistic: odds ratio of subsolid (vs solid) type
  among core misses, adjusted for log diameter (logistic model, participant-clustered SE). H1: OR > 1. Claim only if the 95% CI excludes 1
  in BOTH test sets.
- Secondary 1 (Q2): sensitivity at the operating point, subsolid minus solid, per version, with participant-bootstrap 95% CI (10,000);
  Holm over 8 versions; plus within size bins (3-<6, 6-<10, 10-<20, >= 20 mm).
- Secondary 2: CPM (mean sensitivity at 1/8, 1/4, 1/2, 1, 2, 4, 8 FP/scan) per version with bootstrap CI; Spearman correlation of
  per-nodule max scores between versions; ensemble of all versions (mean score) vs best single version.
- Secondary 3 (Q3, end-to-end): NLST independent set of bài 12 (participants outside LUNA25; cancers = NLST-Sybil/NLSTSeg tumours,
  benign = NLST501 nodules of never-diagnosed participants). The bài 12 M1 3D CNN (frozen, trained on LUNA25 only) is applied at
  (a) annotation centres and (b) the matched candidate centre of the best-CPM version (validation-chosen) and of the 8-version ensemble.
  Endpoints: fraction of cancers not detected at the operating point; AUC (a) vs (b) on lesions detected by the detector, paired
  bootstrap. Practical margin: ΔAUC of -0.02.
- Secondary 4 (Q3, offset robustness): LUNA25 out-of-fold M1 scores recomputed with the crop centre shifted by 2, 4, 6, 8 mm in 26
  fixed random directions (seed 13); ΔAUC vs 0 mm with participant bootstrap; also by nodule type (bài 12 linkage).
- Descriptive: parameters, GFLOPs, inference time per scan on the RTX 3060.

## 5. Stop rules
- If any version fails to train with the fixed recipe (NaN / no convergence), it is reported as failed; the recipe is not tuned per version.
- If fewer than 30 subsolid reference nodules fall in the LIDC test split, the LIDC primary analysis is reported as descriptive only.

## 6. Rules
No images, IDs, per-patient tables or weights in the repository (private until submission). Cite only published works with verified DOIs
(YOLOv5/v8/11/26 as software). One GPU job at a time. Results are written only by scripts; every number in the paper comes from results/*.json.

## Amendment log
(none)

### Amendment 1 — 2026-12-11, run order and seeds (written after 2 epochs of the first run; no test or detection result seen)
- Measured speed: about 3.6 min per epoch (I/O-bound on the 23-GB RAM machine), i.e. up to 6 h per run and up to 6 days for 24 runs.
- Seed 0 is trained first for all 8 versions (order: v8n, 11n, 26n, v5n, v10n, 12n, v9t, v6n). The PRIMARY and all secondary analyses use
  seed 0. Seeds 1 and 2 are then trained in the same order as time allows and are used only for a seed-variability sensitivity analysis
  (the seed-merging rule of section 3 applies there). This replaces "3 seeds" as the primary unit; the recipe itself is unchanged.
- Data-loader workers set to 4 from the second run on (I/O only; no change to model, data or augmentation).
- 2026-12-11 note: the first run (v8n seed 0) was interrupted after 30 epochs for a hardware change (machine shutdown) and is resumed
  from its last checkpoint with identical arguments (ultralytics resume); no setting changed.
- 2026-12-10 clarification of Secondary 4 (before it is run): the classifier is the bài 12 M1 3D CNN (3 seeds x 5 participant folds,
  trained on LUNA25 only, scored out-of-fold); offsets r = 2, 4, 6, 8 mm along the 26 directions of the 3x3x3 neighbourhood, rounded to
  whole voxels; runs on CPU (does not use the GPU). Bootstrap for this secondary endpoint: 2,000 participant resamples.

### Amendment 2 — 2026-12-10, pipeline bug fix (disclosure)
- While checking the first evaluation output (YOLOv8n seed 0: lidc_test CPM 0.41, nlst501 CPM 0.25; per-type sensitivities were also
  printed), sensitivity plateaued below 0.5 even at 8 FP/scan and 18% of nodules >= 20 mm had no candidate. Slice-level inference
  showed these nodules WERE detected (confidence 0.5-0.8). Cause: a coding error in detect.link(): a 3D track whose last box was more
  than one slice before the next slice with any box was discarded instead of being kept. Fixed (tracks are now always kept), unit-tested,
  and raw 2D boxes are now saved so that linking can be audited without re-inference.
- All candidate files made with the faulty code (v8n and 11n) are set aside in data/cand/buggy_linking_20261210/ (not used) and the
  inference is rerun for every version. No endpoint, threshold rule, hit rule, analysis or model was changed. The v8n test numbers
  above were seen before the fix; no decision depended on them. This deviation will be reported in the paper.
