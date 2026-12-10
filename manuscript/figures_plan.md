# Bài 13 figure plan (IJCARS)

Rules: every number from results/*.json or local per-nodule files written by the analysis scripts; grayscale-readable (each version or
series has its own marker shape and line style, bars hatched; check a grayscale render before delivery); IJCARS file names Fig1.eps /
Fig2.tif ... (vector EPS for line art, TIFF >= 300 dpi for images, >= 600 dpi for combination); a PNG copy at
manuscript/figures/Figure_<n>.png for build_docx.py. Script: manuscript/make_figs.py (to write; one function per figure).
Dataset images (Fig 2) are never committed (.gitignore *.png / *.tif); only the script is.

Marker map for the 8 versions (used in Figs 3, 5): v5n circle, v6n square, v8n triangle-up, v9t triangle-down, v10n diamond,
11n plus-filled, 12n x-filled, 26n star; line styles cycle solid / dashed / dotted / dash-dot.

| Fig | Content | Source | Status |
|---|---|---|---|
| 1 | Pipeline / architecture flowchart. Boxes: LIDC-IDRI (897 scans, thickness <= 2.5 mm) -> participant split 70/10/20 (seed 13) -> 2.5D input (z-2, z, z+2 mm; -1000..400 HU; 512 px) -> 8 YOLO versions, one recipe -> whole-volume 2D boxes (conf >= 0.01) -> 3D linking (Algorithm 1, Eq. 1) -> candidates -> LUNA16 hit rule (Eq. 2), irrelevant findings excluded -> operating point 1 FP/scan on validation -> per-nodule hit/miss -> (a) miss-set overlap, core misses, adjusted OR (primary, Eqs. 4-5); (b) sensitivity by type x size; (c) FROC/CPM (Eq. 3). Side branch: NLST-501 (external test) joins at inference. Second branch: detector centre -> 3D CNN malignancy classifier (LUNA25-trained) -> end-to-end AUC; LUNA25 offsets 2-8 mm x 26 directions -> AUC curve. **Every box connected by an arrow; no floating box.** Draw with matplotlib patches (vector PDF/EPS), grayscale fills only. | protocol, src | to draw |
| 2 | Example 2.5D inputs from the LIDC-IDRI test set: (a) solid nodule detected by all 8 versions; (b) part-solid and (c) nonsolid core-miss nodules; (d) a false positive of the best version. Circle = reference nodule (radius = d/2), square = candidate box; scale bar 10 mm; lung window. Selection rule (prespecified here, no cherry-picking): per panel, the nodule of that category whose diameter is closest to the category median. Credit line "LIDC-IDRI, CC BY 3.0". | data/eval, data/cand (local) | after analyze.py |
| 3 | FROC curves (sensitivity vs FP/scan, log2 x axis 1/8..8) for the 8 versions; (a) LIDC-IDRI test, (b) NLST-501; dotted vertical line at 1 FP/scan. | data/eval + evaluate.py FROC (export curve points to results/froc_curves.json) | after all 8 evals |
| 4 | (a) 8 x 8 heat map of pairwise Jaccard indices of miss sets (LIDC test; NLST as panel or ESM), values printed in cells, grayscale colormap; (b) histogram of "number of versions missing the nodule" (0..8) stacked by type (solid / part-solid / nonsolid / unknown, hatched), core region (>= 6) shaded. UpSet plot of the 8 miss sets as an ESM alternative. | results/analysis_primary.json (jaccard, miss_count_hist; add counts by type) | after analyze.py |
| 5 | Sensitivity at the operating point by type x size bin (3-<6, 6-<10, 10-<20, >=20 mm), LIDC test: grouped hatched bars = mean over versions; markers = single versions; n above bars. | analysis_primary.json sens_by_size_type | after analyze.py |
| 6 | Offset robustness: AUC vs offset radius 0-8 mm; mean over 26 directions (solid line) and worst direction (dashed), for all / solid / subsolid (markers circle / square / triangle); dashed horizontal at AUC(0) - 0.02. | results/offset_robustness.json | data ready |

Algorithm box: Algorithm 1 (2D -> 3D linking) is typeset as a one-column table in manuscript_src.md (after the tables), matching
detect.link(). Online Resource 1 (ESM_1.pdf): per-version subsolid-minus-solid sensitivity with 95% CI and Holm P (both test sets),
per-version FROC values, NLST-501 Jaccard heat map, seed-sensitivity results, protocol amendments 1-2.
