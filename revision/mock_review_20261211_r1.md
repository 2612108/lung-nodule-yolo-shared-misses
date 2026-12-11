# Review, round 1 — IJCARS, Original article

**Manuscript:** "Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography"

## 1. Recommendation

**Desk reject in the current form, without external review; resubmission encouraged.** The submission is incomplete: the seed analysis that the text says "is reported in Online Resource 1" is absent, and without it the central overlap result cannot be interpreted. The primary endpoint is underpowered and negative, there is no non-YOLO baseline, and the external data show an unexplained collapse.

## 2. Claimed contributions

- Eight ultralytics nano/tiny YOLO versions trained with one recipe; miss sets overlap (mean Jaccard 0.61 LIDC-IDRI, 0.79 NLST); core misses 31 and 796.
- Primary hypothesis (subsolid over-represented among core misses in both sets) not supported: OR 3.45 (1.39–8.58) and 1.45 (0.48–4.41).
- Ensemble adds 0.049 / 0.063 CPM. A frozen classifier loses no AUC at detector centres (ΔAUC 0.000) and −0.021 at 8-mm synthetic offsets.

## 3. Major concerns (most severe first)

**M1. Promised seed analysis is missing; version overlap cannot be separated from seed noise.** Main text: "The seed sensitivity analysis (seeds 1 and 2) is reported in Online Resource 1." Online Resource 1: "Seeds 1 and 2 were still training when this file was made; results will be added". A Jaccard of 0.61 between versions means nothing without the Jaccard between two seeds of one version. Fix: finish all 24 runs; report within-version versus between-version Jaccard; rebuild the core set per the original seed-merging rule; compare the ensemble with an eight-seed ensemble of one version and one larger model of equal compute.

**M2. Jaccard is not chance-corrected and is not comparable across sets.** With miss rates near 0.18 (LIDC) and 0.55 (NLST), independent misses alone give Jaccard of about 0.10 and 0.38. "0.61 … and 0.79" therefore partly reflects miss prevalence. Fix: report kappa or the Q statistic [24], the expected value under independence, and results for ≥5, ≥7 and 8 of 8, with and without YOLOv6n (trained from scratch, so not "one recipe").

**M3. Shared misses may come from the shared pipeline, not from YOLO.** All versions share the library, data, 2.5D input, linking, centroid rule and labels. Training boxes cover only reference nodules, so nodules marked by one or two readers are background during training; this can suppress subtle lesions in every version. No failure-mode breakdown is given. Fix: for each core miss, state whether there was no 2D box, a low score, or a centre outside d/2; report centre-error distributions (in-plane and z) by type. Run at least one established non-YOLO detector (e.g. a 3D LUNA16-style system) on the same splits. Without it, the title question about "lightweight detectors" is not answered, and CPM of 0.693–0.788 has no anchor.

**M4. NLST results are uninterpretable.** Sensitivity is 0.39–0.48; 796 of 1,612 nodules (49.4%) are core misses and 617 are missed by all. No cause is examined (reference standard ≥2 versus ≥3 readers, size mix, dose, kernel, handling of single-reader marks). FP/scan at the transferred threshold is not reported for NLST, so "at one false positive per scan" is unverified there. Type is unknown for 1,357 (84.2%), and missingness is informative: known-type sensitivity is 0.70–0.79 (solid) and 0.61–0.81 (subsolid) in Table S1, versus 0.39–0.48 overall; core-miss rate is 46/255 (18%) in known-type versus 750/1,357 (55%) in unknown-type nodules. The NLST OR rests on 8 subsolid events. This is absence of evidence. Fix: size and acquisition tables, FP/scan, type labelling of the unknown nodules (reader texture ratings exist in a LIDC-style annotation), and a power statement.

**M5. Underpowered type contrasts are reported as nulls.** "differed after Holm correction in 0 of eight versions" sits beside eight LIDC differences that are all negative (−0.148 to −0.066) with CIs about ±0.19. The eight tests reuse the same 36 subsolid nodules; Holm across them is the wrong tool. Fix: one pooled model (GEE or mixed, nodule and participant clustering) with an effect size and CI; give CIs for the size-bin contrasts (6–<10 mm: 0.66 versus 0.84, n = 12 versus 100). The Conclusion says subsolid nodules do not "dominate"; the hypothesis was over-representation, and the LIDC estimate (9/31 core misses versus 36/237 nodules) points that way.

**M6. End-to-end analysis has selection and data inconsistencies.** (a) ΔAUC is computed "on detected lesions" only; the 28.2% of cancers missed do not count. Report pipeline-level AUC/sensitivity with missed lesions scored as negative. (b) Benign nodules are "NLST-501 nodules", yet 1,872 benign exceeds the 1,612 reference nodules. (c) Cancers and benign nodules come from different collections; AUC 0.93 here exceeds 0.88 out-of-fold on LUNA25, which suggests source or size confounding. Give AUC of diameter alone. (d) The −0.02 margin is called "practical" with no justification or protocol date. (e) Number of scans and FP/scan for this set are missing.

**M7. Protocol chronology contradicts itself.** Amendment 1 is dated "11 December 2026" and "before any test or detection result"; Amendment 2 is dated "10 December 2026" and describes test numbers already seen. "The test set was used once" conflicts with "The faulty YOLOv8n test numbers were seen before the fix". The offset analysis was specified in Amendment 1, yet the Introduction calls all questions "prespecified". Seed 0 became primary after training began. Fix: a dated timeline with commit hashes; label the offset analysis as added.

**M8. Offset analysis.** 6,163 nodules, but solid 4,468 + subsolid 741 = 5,209; 954 are unexplained. The text reports only means (−0.019 versus −0.018); Fig. 6 shows worst-direction subsolid AUC falling from about 0.81 to 0.76. The 8-mm CI (−0.024 to −0.017) crosses the margin. State whether diagonal offsets have the nominal magnitude.

**M9. Novelty.** Complementary detector errors and gains from combination are established [7, 8]. Eight nano models from one library with a negative primary result is incremental unless M1–M4 are resolved.

**M10. Reproducibility.** "will be made public on submission": no link, weights, split IDs or candidate files are available to reviewers. Ensemble candidate matching, duplicate hits on one nodule, and non-integer median texture ratings (e.g. 4.5) are undefined. Rating 4 as part-solid needs a sensitivity analysis.

## 4. Minor concerns

- Blinding: "QTL" and "TNN" in Author contributions; "a separate study by the authors (under review)".
- Abstract and Discussion say gains are over "the best version"; it is the validation-selected YOLO11n (0.773). Against the best test version (YOLOv5n, 0.788; NLST 0.486) the gains are 0.035 and 0.052. The Abstract omits the 28.2% missed cancers and the ΔAUC result. Abstract and main Conclusion differ.
- Bootstrap: "10,000" for CPM in the text, "2,000" for the ensemble in Online Resource 1.
- Citation order: Table 3 and Fig. 4 are cited before Table 2 and Fig. 3. Fig. S1 is never cited.
- Figures contain in-panel titles (not allowed). Fig. 2 is pixelated, the scale label in (b) is illegible, and single-channel crops are called "2.5D inputs". Fig. 5: "n=6" is overprinted. Fig. 3 legend is too small.
- Spelling mixes "centre", "tumour", "localisation" with "optimizer". "Participants were split" but units are scans.
- Sentences over 30 words: "Work in this journal…"; secondary endpoint (3).
- References: YOLOv5, v6, v8, 11, 26 and ultralytics are uncited; [19] does not support "now common"; [14] (radiographs), [16], [18] are tangential; title capitalization is inconsistent.
- Total word count not stated. Spearman values have no table.
- LLM use is declared in Methods as required; its scope ("running analyses") makes independent number checks essential.

## 5. Checklist before external review

1. Complete seeds 1–2; within- versus between-version overlap; seed-ensemble and larger-model comparators.
2. Chance-corrected diversity measures; core-set threshold and YOLOv6n sensitivity analyses.
3. One non-YOLO baseline on the same data; failure-mode and centre-error breakdown.
4. Explain the NLST collapse; report NLST FP/scan; reduce unknown type.
5. Pooled type model with CI; reword null statements and "dominate".
6. Pipeline-level end-to-end metric; reconcile 1,872 versus 1,612 and 6,163 versus 5,209; size-only baseline; justify the margin.
7. Fix amendment dates and the "used once" statement.
8. Anonymized repository with code, weights, split IDs, candidates.
9. Remove author initials; fix citation order, figures, spelling, references.
