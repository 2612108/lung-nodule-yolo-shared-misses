# Review — IJCARS, Original article
**"Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography"**

## 1. Recommendation: Major revision (not ready for external review)

The manuscript is unusually honest: it reports a failed primary hypothesis, a pipeline error and its amendments. However, the headline finding ("versions share most misses") cannot be separated from the shared pipeline, the external set is close to uninformative for the type question, and several Abstract/Discussion claims rest on post hoc or single-data-set analyses. No detector outside one library was run.

## 2. Claimed contributions

(i) Eight ultralytics nano YOLO versions, one recipe, 2.5D input, whole-volume FROC on LIDC-IDRI (179 scans, 237 nodules) and NLST-501 (492 scans, 1,612 nodules). (ii) Miss sets overlap (Jaccard 0.61 and 0.79). (iii) Prespecified primary hypothesis (subsolid excess among core misses in both sets) not supported: OR 3.45 (1.39–8.58) and 1.45 (0.48–4.41). (iv) An eight-version ensemble gains about as much as three seeds. (v) A downstream classifier loses little AUC up to 4 mm offset.

## 3. Major concerns (ranked)

**M1. Shared misses are confounded with the shared pipeline; no out-of-family baseline.** All eight models share the library, 2.5D input, labels, the gap-free linking of Algorithm 1 and the hit rule. The authors concede: "Shared errors may come from the shared library, input, linking and labels; we did not test a detector of another family." The linking step already failed once (Amendment 2), and Fig. 5 shows solid nodules ≥20 mm at only about 0.92 sensitivity. The title asks about "lightweight detectors" in general; the data answer only "eight ultralytics nano models behind one linker". Fix: (a) run at least one established 3D detector (e.g., nnDetection or a MONAI RetinaNet LUNA16 baseline) on the same splits and report its overlap with the YOLO core misses; (b) for the 31 and 796 core misses, report how many had any 2D box, i.e., separate network misses from linking/hit-rule/threshold misses; (c) report multi-candidate handling and how NLST "irrelevant findings" were treated.

**M2. The key comparison (version vs. seed diversity) is untested and internally inconsistent.** The primary result gives a between-version Jaccard of "0.61" (kappa 0.70), but the seed analysis says "Different versions at the same seed reached 0.57 (0.66)". Between-seed is 0.63. No CI or test is given for any Jaccard value. The Abstract claim that the ensemble adds "about as much as three seeds of one version" compares 8 models with 3, uses different fusion rules, and is shown only on LIDC-IDRI (Table S3); the NLST seed-merged CPM is absent. Fix: bootstrap CIs for Jaccard and for the version-minus-seed difference; like-for-like comparison (3 versions vs. 3 seeds, same fusion); NLST values; explain 0.61 vs 0.57.

**M3. NLST cannot test the primary hypothesis; "did not replicate" is not justified.** Type is unknown for "1,357 (84.2%)" nodules; the NLST OR rests on 255 nodules with 8 subsolid core misses. The missingness is informative: among known-type nodules solid sensitivity is 0.70–0.79 (Table S1), versus 0.39–0.48 overall, and 750 of 796 core misses have unknown type. The NLST CI (0.48–4.41) contains the LIDC estimate 3.45. A CI containing 1 is not absence of effect; the result is inconclusive, not a failed replication. No power calculation supports the two-set decision rule. Fix: state "inconclusive"; compare known- vs unknown-type nodules (size, reader count); assign type to the unknown nodules (reader texture ratings or a blinded read) or drop NLST from the type endpoint.

**M4. External detection performance is too low to interpret.** NLST sensitivity is "0.39 to 0.48" and CPM ≤0.486; 49.4% of nodules are core misses. The authors write "we did not study why". The reference standard also differs (≥2 readers vs ≥3 of 4). An overlap of 0.79 when half the nodules are missed by everything describes failed transfer or a label mismatch, not version behavior. Fix: sensitivity by size, reader agreement and slice thickness on NLST; repeat with a ≥3-reader reference.

**M5. Post hoc results carry Abstract and Discussion claims.** Kappa and the chance Jaccard are labeled "not in the protocol", yet appear in the Abstract ("chance 0.10; kappa 0.70") and open the Discussion. Reporting is asymmetric: the NLST chance value (0.37) and kappa (0.75) are omitted from the Abstract. "every version detected subsolid nodules less often, as the pooled model confirmed" rests on a post hoc pooled model (OR 0.39; 0.16–0.95; P = 0.039) while the prespecified contrasts were significant in "0 of eight versions"; "confirmed" must go, and the pooled model must cluster by nodule. Only the 6–<10 mm bin is quoted (0.66 vs 0.84); Fig. 5 shows other bins with n = 3 and n = 6.

**M6. End-to-end analysis is conditioned on detection and partly circular.** ΔAUC is computed "on detected lesions", where the hit rule already forces the center inside the nodule radius; ΔAUC 0.000 is then nearly guaranteed. The −0.02 margin is unjustified. The 26.6% vs 28.2% miss rates have no CI, no paired test and no ensemble false-positive rate. "Missed nodules therefore cost more than center errors" is not shown in a common unit. Fig. 6 shows a subsolid worst-direction AUC near 0.76 (from 0.81) that the text omits. The classifier is "from a separate study (under review)" and cannot be inspected. Fix: pipeline-level AUC/sensitivity with missed cancers counted as failures, CIs for the paired difference, the empirical distribution of detector offsets, and classifier weights.

**M7. Operating point and selection.** Thresholds come from 89 validation scans (121 nodules, one nonsolid); realized test rates are "0.92–1.17" false positives per scan, so miss sets are not compared "at equal false positives". The "best" version is chosen on validation CPM 0.862 vs 0.860 and is mid-table on test (0.773 vs 0.788). Give the ensemble gain against the best test version (0.035) too, and repeat overlap at matched test false-positive rates.

**M8. Prespecification and test-set use are not verifiable.** "The test set was used once" contradicts "The faulty YOLOv8n test output was the only test result seen before the final analysis"; the error was found on test data. The protocol commit date is not given, both amendments are dated 10 December 2026, and the repository "will be made public on submission" but no anonymized link is provided. YOLOv6n was trained from scratch, unlike the rest.

**M9. Numbers to verify.** Table S4 gives identical values for "≥7 of 8" and "without YOLOv6n, ≥6 of 7" on both sets (3.27, 1.16–9.19; 1.07, 0.29–3.89). The primary and seed-merged CIs share the upper bound 8.58. The seed-merged NLST OR (1.34) has no CI. NLST false positives per scan are in the text but not in Table 2.

**M10. Contribution.** Correlated CAD errors and ensemble gains are established [7, 8, 38]. With a negative primary result and no method, the engineering message for IJCARS is thin; inference time, the main argument for nano models, is "not reported".

## 4. Minor concerns

- Abstract is about 290 words (guide: 150–250; note: 200–300). Total about 4,980 words without title page; state the count.
- "Work in this journal has addressed…" [13–18] reads as journal-citation padding; refs 14 (radiographs), 15–16 (generation) and 18 (lymph nodes) are marginal. Ref 36 lacks a DOI.
- Fig. 2: tiny pixelated crops; scale-bar label in (b) unreadable; panel (a) shows no detector square although the caption promises one. Fig. 3: legend covers curves in (b); no ensemble curve. Fig. 4a is a redundant symmetric matrix.
- Sentences over 30 words (recipe sentence, 44 words; end-to-end endpoint, 39). "Yet… however" in consecutive sentences; a sentence starts with "20".
- "Participants were split" but only scan counts are given; "608 scans" vs 897 in Table 1 needs one clarifying phrase.
- Baseline LUNA25 AUC (0.88, Fig. 6) is not in the text and differs from the NLST AUC (0.93) without comment.
- LLM use is declared in Methods (compliant); the stated scope (code, analyses, drafting) raises the bar for independent verification.

## 5. Checklist before external review

1. Add one non-YOLO 3D detector on the same splits; decompose core misses by pipeline stage.
2. CIs and tests for Jaccard, version-vs-seed and ensemble-vs-seed (like-for-like, both data sets); resolve 0.61 vs 0.57.
3. Reframe NLST type result as inconclusive; analyze unknown-type missingness; explain low NLST sensitivity.
4. Move post hoc numbers out of the Abstract or label them; report symmetrically.
5. Pipeline-level end-to-end metric with CIs; justify the margin; release classifier.
6. Matched false-positive analysis; ensemble vs best test version.
7. Verify Table S4 and the 8.58 bounds; add missing CIs.
8. Provide an anonymized repository with protocol timestamps, split IDs, weights; correct "used once".
9. Narrow the title to YOLO; trim journal self-citations; fix Fig. 2 and Fig. 3; shorten Abstract.
