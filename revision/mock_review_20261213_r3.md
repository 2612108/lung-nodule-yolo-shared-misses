# Review (round 3, blind) — "Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography"

Target: IJCARS, Original article

## 1. Recommendation: Major revision (borderline reject)

The manuscript is honest and its numbers are internally consistent (I recomputed CPMs, percentages, Wald CIs/P values, Jaccard means, Table 1 sums; no arithmetic errors). However, the primary hypothesis failed, the external "type" analysis rests on 36 subsolid nodules, the audited detectors are weak and all from one library, and the central message ("versions share misses") cannot be separated from "these nodules are hard for any detector" or from seed noise. Without a non-YOLO comparator and a proper description of the NLST reference standard, I would not send it to external reviewers.

## 2. Claimed contributions

(i) Eight nano YOLO versions, one recipe, 2.5D input, whole-volume FROC on LIDC-IDRI (179 scans, 237 nodules) and NLST-501 (492 scans, 1,612 nodules). (ii) Miss sets overlap (Jaccard 0.61 / 0.79); core misses 31 / 796. (iii) Prespecified test of subsolid excess among core misses: OR 3.45 (1.39–8.58) and 1.45 (0.48–4.41); not supported. (iv) Ensemble adds 0.049 / 0.063 CPM, similar to three seeds. (v) A frozen malignancy classifier loses no AUC at detector centers and little for offsets up to 4 mm.

## 3. Major concerns (ranked)

**M1. The NLST reference standard is not characterized and looks like a different target.** "1,357 (84.2%) of unknown type"; sensitivity "0.39 to 0.48" overall, yet Table S1 gives 0.61–0.81 (subsolid) and 0.70–0.79 (solid) for known-type nodules. Core-miss rate is 46/255 (18%) in known-type nodules versus 750/1,357 (55%) in unknown-type ones; 617 nodules are missed by all eight versions and 107 core misses have no candidate at confidence 0.01. Lesions without a linked NLST record are probably small or equivocal (>=2 readers versus >=3 of 4 on LIDC-IDRI). The Jaccard of 0.79 and "796 core misses" may therefore reflect label definition, not shared detector failure. The authors write "we did not study why". Required: NLST size distribution, reader-agreement level, slice thickness/kernel; results restricted to >=3-reader and to >=4 mm or >=6 mm lesions; the rule for 1-reader lesions (ignored or false positive?); Jaccard/kappa separately for known- and unknown-type lesions.

**M2. No detector outside the YOLO/ultralytics family; the title question cannot be answered.** All models share library, loss lineage, 2.5D input, labels, linking and threshold rule. The authors concede "we did not test a detector of another family". Between-version overlap (0.57, kappa 0.66) is barely below between-seed overlap (0.63, kappa 0.72), with no CI on that difference. The finding may be "hard nodules", not "YOLO versions". Add at least one established 3D detector (e.g., nnDetection or a MONAI RetinaNet) trained on the same split, and report its overlap with the YOLO core set, plus a bootstrap CI for version-versus-seed overlap.

**M3. Weak detectors and operating-point dependence.** CPM "0.693 to 0.788" is far below published LUNA16 systems; sensitivity at 8 FP/scan is 0.94–0.97 (Table S2) and "All 31 LIDC-IDRI core misses had a candidate". So "missed" means "ranked below a 1 FP/scan threshold", and test FP rates differ (0.92–1.17). The Discussion sentence "a newer version or an ensemble cannot recover them" is contradicted by the authors' own ensemble gain. Report overlap and core sets at 2, 4 and 8 FP/scan and at matched test FP; include a small/medium model.

**M4. The Conclusion and Discussion lean on non-primary analyses.** The primary test failed; the seed-merged sensitivity analysis also fails on LIDC-IDRI ("2.87 (95% CI 0.96–8.58)"). Yet the Discussion states "every version detected subsolid nodules less often, and a post hoc pooled model supported this" (P = 0.039, post hoc, uncorrected), and the Results quote only the 6–<10 mm bin (0.66 vs 0.84). Fig. 5 shows no deficit at 3–<6 mm (n = 3) and a reversal at >=20 mm (n = 6). Promised size-bin contrasts have no CIs and no NLST counterpart. The decision rule required significance on NLST with 36 subsolid nodules; power was never computed. State all bins with CIs, give a power/minimum detectable OR statement, report beta2, use Firth or exact inference (9 and 8 subsolid events), and drop the directional language.

**M5. The core misses are not described.** The paper asks which nodules are missed but tests one attribute. Provide a table of core misses versus other nodules: diameter, location (juxtapleural/juxtavascular), reader agreement, slice thickness, contrast, and a figure gallery larger than Fig. 2.

**M6. End-to-end and offset analyses are weak or circular.** (a) Delta AUC "0.000; 95% CI −0.002 to 0.003" is conditional on a hit, and the hit rule bounds the offset by d/2; the result is near-tautological. Report the observed offset distribution (in-plane and z) by size. (b) The 8-mm offsets exceed what a hit allows for nodules under 16 mm; "Missed nodules therefore cost more than center errors" follows by construction. (c) The margin "−0.02" has no justification. (d) Cancers and benign lesions come from different collections; AUC 0.93 on NLST versus about 0.88 on LUNA25 (Fig. 6; never stated in the text) suggests source or size confounding. Give a size-only baseline AUC. (e) "26.6% versus 28.2%" has no CI, no ensemble FP rate, no ensemble Delta AUC (promised), and the number of scans is missing. (f) The classifier is "from a separate study (under review)" and is neither described nor available.

**M7. Ensemble claims.** The gain is against YOLO11n (best validation CPM, 0.773); against the best test version (YOLOv5n 0.788 / 0.486) it is 0.035 / 0.052. "three seeds of one version matched the eight-version ensemble" holds for one of eight versions (range 0.773–0.823) and only on LIDC-IDRI; the Abstract implies both sets. Seed merging uses "5-mm fusion"; the ensemble rule is only "mean score". Seed-0 YOLOv6n (0.693) is an outlier against its own seeds (0.734, 0.742) and was trained from scratch; it drives the stated range.

**M8. "Prespecified" is not independently verifiable.** The protocol sits in the authors' own repository; both amendments carry the same date, Amendment 1 came after training started, and the ESM admits a wrong date in the heading. Give the date/hash of the original commit and a third-party timestamp, or soften the title.

**M9. Unexplained identity in Table S4.** NLST ORs for ">=7 of 8" and "without YOLOv6n, >=6 of 7" are both "1.07 (0.29–3.89)"; the footnote explains the identity only for LIDC-IDRI. Confirm.

## 4. Minor concerns

- Scope: an audit without a new method or clinical data; make the computer-assisted intervention relevance explicit.
- Length: about 4,960 words for a 3,000–5,000 limit; no total word count stated. Abstract about 296 words (guide: 150–250, "about 200–300").
- Figures must be "within the body of the text"; all are at the end. Page 12 is half empty. Table 2 wraps CIs onto a second line and breaks "YOLOv10 / n". Stray numbered empty lines (328, 342) and bunched line numbers around tables.
- Panel titles inside Figs. 2–4 ("Do not include titles ... within your illustrations"). Fig. 2 crops are pixelated, panel (b) has a different noise level/window, and the lesion is barely visible. Fig. 4a cell values and Fig. 6 legend are too small at final size; Fig. 5 markers overlap. Fig. 1 box colors are unexplained. Algorithm 1 is set as an unnumbered table.
- Eq. (1) has a redundant nested max and italic "mm"; c is bold in the text but not in Eq. (2). Are diagonal offsets 8 mm in norm or per axis?
- Naming varies: "LIDC-annot-NLST501", "NLST-501", "NLST"; "ground-glass" versus "nonsolid".
- Two between-version Jaccard values (0.61 seed 0; 0.57 mean of seeds) need one clear label each. No CI for any Jaccard or kappa.
- Sentences over 30 words: training recipe (34), secondary endpoint 3 (39), endpoint 4 (33), pooled model (31).
- References: [13–18] are loosely related (chest radiographs, image generation, lymph nodes) and read as journal-citation padding; [19] is a single method paper cited for a general claim; [29] author "Mark Liao HY" is malformed; [20] journal not abbreviated. No error-consistency literature beyond [38].
- LLM use is declared in Methods (compliant); state who verified the statistics independently.
- US English is consistent; no blinding breach found.

## 5. Checklist before external review

1. Characterize NLST lesions (size, readers, type missingness) and add restricted analyses (M1).
2. Add one non-YOLO 3D detector on the same split; CI for version-versus-seed overlap (M2).
3. Overlap at several and at matched FP rates (M3).
4. Rewrite Discussion/Conclusion on primary results; all size bins with CIs; power statement; penalized model (M4).
5. Descriptive table and gallery of core misses (M5).
6. Observed offset distribution; justify margin; size baseline; CIs and ensemble Delta AUC; describe/release classifier (M6).
7. Correct ensemble comparisons in Abstract and Discussion; NLST seed-merged CPM (M7).
8. Verifiable protocol timestamp; resolve Table S4 (M8, M9).
9. Release split IDs, weights, thresholds; fix layout, figures, word count.
