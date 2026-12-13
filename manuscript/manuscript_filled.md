# Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography

## Abstract

**Purpose.** In clinical pipelines, a nodule detector selects the regions that a malignancy model later scores. A missed nodule is never scored. We tested whether eight successive versions of lightweight YOLO detectors miss the same lung nodules, and whether subsolid nodules are over-represented among these shared misses.

**Methods.** YOLOv5n to YOLO26n were trained with one fixed recipe on 2.5D slices from 629 LIDC-IDRI scans. Whole-volume detections were linked into 3D candidates and scored with the LUNA16 hit rule at one false positive per scan, set on validation scans. Test sets were 179 held-out LIDC-IDRI scans (237 nodules) and 492 National Lung Screening Trial (NLST) scans (1,612 nodules). Nodules missed by at least six versions formed the core miss set. The primary endpoint was the odds ratio (OR) of subsolid versus solid type among core misses, adjusted for log diameter. Secondary endpoints included sensitivity by type, the competition performance metric (CPM) and the effect of center errors on a malignancy classifier.

**Results.** The mean pairwise Jaccard index of miss sets was 0.61 on LIDC-IDRI (chance 0.10; kappa 0.70) and 0.79 on NLST. Core misses were 31 and 796 nodules. The adjusted OR was 3.45 (95% CI 1.39–8.58) and 1.45 (0.48–4.41), so the primary hypothesis was not supported. CPM ranged from 0.693 to 0.788 on LIDC-IDRI and from 0.428 to 0.486 on NLST; an eight-version ensemble added 0.049 and 0.063, about as much as three seeds of one version. End to end, the ensemble missed 26.6% of NLST cancers, versus 28.2% for one version.

**Conclusion.** The prespecified hypothesis was not supported: the subsolid excess on LIDC-IDRI did not replicate on NLST. YOLO versions shared most misses, so ensembles help only in part. Detector-plus-classifier pipelines should report detection by nodule type and test the classifier on detector centers.

**Keywords:** Lung nodule detection; Object detection; Computed tomography; Subsolid nodules; Error analysis; Computer-aided detection

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [1]. Most screen-detected nodules are benign, so management depends on size, attenuation and growth [2]. Deep learning models now estimate nodule malignancy with high discrimination [3-5]. Many of them take a nodule location as input [4, 5]. In a hospital pipeline, that location usually comes from an automatic detector [3, 6]. A nodule the detector misses is never scored.

The LUNA16 challenge set a common evaluation on LIDC-IDRI and showed that combined systems beat any single one [7, 8]. Ground-glass nodules are detected less often than solid nodules [9], and dedicated subsolid detectors exist [10]. Commercial tools miss different nodules than radiologists do [11, 12]. Work in this journal has addressed nodule detection with weak or synthetic supervision [13, 14], generation of nodule images and findings from LIDC-IDRI annotations [15, 16] and model ensembles for nodule and lymph node analysis in CT [17, 18].

Single-stage YOLO detectors are now common for lung nodules because they are light and fast [19]. Several studies compared YOLO versions on nodule or tumor CT [20-22]. They used 2D slices, mean average precision and one run, and none reported results by nodule type. A recent whole-volume study showed that 2.5D input raised the CPM of YOLO11n and YOLO26n on LUNA16 [23]. No study asked whether successive versions fail on the same nodules. If they do, replacing an old detector with a newer one would not recover these nodules.

This study is an audit, not a new architecture. We trained eight YOLO versions with one recipe and asked three prespecified questions. First, do the versions miss the same nodules, and are subsolid nodules over-represented among the shared misses? Second, is sensitivity lower for subsolid than for solid nodules at equal false positives? Third, how much does a downstream malignancy classifier lose when it receives detector centers rather than radiologist centers?

## Methods

### Protocol and data

The protocol was written and committed to a version-controlled repository before any detector was trained. Two amendments followed, both committed on 10 December 2026. Amendment 1, committed after two training epochs and before any detection output, made seed 0 the primary run for every version. It also fixed the details of the offset analysis, which the protocol listed as a secondary endpoint, before that analysis was run. Amendment 2 disclosed and fixed a coding error in 3D linking (see Protocol deviations).

The development set was LIDC-IDRI [24, 25]. We kept the 897 scans with slice thickness of 2.5 mm or less and read the annotations with pylidc [26]. Reference nodules followed LUNA16: marked by at least three of four readers, with a mean diameter of at least 3 mm [7]. This gave 1,192 nodules in 608 scans. Nodule type came from the median reader texture rating: 1–2 nonsolid, 3–4 part-solid and 5 solid. Part-solid and nonsolid nodules formed the subsolid group. Other findings (fewer than three readers, or smaller than 3 mm) were irrelevant findings. A detection on them counted neither as a hit nor as a false positive. Participants were split at random (seed 13) into training (70%), validation (10%) and test (20%) sets (Table 1). The test set was used once.

The external test set was the LIDC-annot-NLST501 collection: LIDC-style multi-reader annotations of National Lung Screening Trial (NLST) scans [27, 28]. Volumes were available for 492 series from 492 participants. Reference nodules were lesions marked by at least two readers with a diameter of at least 3 mm. Type came from the linked NLST radiologist record. Lesions without a linked record were kept as "type unknown". They entered the overlap analysis but not the type contrasts.

### Detectors and training

We trained the nano (or tiny) model of eight versions in ultralytics 8.4.231 (AGPL-3.0): YOLOv5n, YOLOv6n, YOLOv8n, YOLOv9t [29], YOLOv10n [30], YOLO11n, YOLO12n [31] and YOLO26n. YOLOv5n is the anchor-free ultralytics re-implementation (yolov5nu). All versions started from COCO weights except YOLOv6n, which has no released weights and was trained from scratch. Mamba-YOLO, allowed by the protocol, was not trained.

The input was 2.5D. Each volume was resampled to 1-mm slices along *z* and windowed from −1000 to 400 Hounsfield units. The three channels were the axial slices at *z* − 2, *z* and *z* + 2 mm (512 × 512 pixels). Each box was the union of reader contours of a reference nodule on that slice. Training images were all slices containing a reference nodule plus an equal number of random nodule-free slices. The recipe was fixed before training and was not tuned per version: 100 epochs, image size 512, batch size 32, default augmentation and optimizer (mosaic off in the last 10 epochs), and early stopping with a patience of 30 epochs on the validation metric. Training used one RTX 3060 GPU (12 GB).

### Whole-volume inference and 3D linking

Every slice of every test volume was processed. Boxes with confidence of at least 0.01 were linked across consecutive slices into 3D candidates (Algorithm 1; Fig. 1). A box *b* on slice *z* joined the open track whose last box *a* was on slice *z* − 1 when

@EQ

where ‖·‖ is the in-plane distance in millimeters and *r* is the box half-size. A track ended when no box on the next slice met Eq. (1). The candidate center was the confidence-weighted centroid of its boxes, and its score was the maximum confidence.

### Hit rule and endpoints

A candidate hit reference nodule *j* when its center **c** lay within the nodule radius [7]:

@EQ

where **x**~j~ and *d*~j~ are the nodule center and mean diameter. Each nodule counted as detected at most once. For each version, the operating threshold was the score giving one false positive per scan on the validation scans. The same threshold was applied to both test sets. The free-response receiver operating characteristic (FROC) curve gave the sensitivity *S*(*f*) at *f* false positives per scan, and the CPM averaged it over seven points [7, 8]:

@EQ

*Primary endpoint.* For versions *a* and *b*, let *M*~a~ be the set of reference nodules missed at the operating point. Miss-set overlap was the Jaccard index, and the core miss set *C* contained nodules missed by at least six of the eight versions:

@EQ

The primary statistic was the OR of subsolid versus solid type among core misses, adjusted for size:

@EQ

where *y*~i~ = 1 if nodule *i* is a core miss, *u*~i~ = 1 if it is subsolid and *d*~i~ is its diameter in millimeters. The OR is exp(β~1~). The hypothesis was OR > 1. It was accepted only if the 95% confidence interval (CI) excluded 1 in both test sets. If fewer than 30 subsolid nodules fell in the LIDC-IDRI test set, that analysis would be descriptive only.

*Secondary endpoints.* (1) Sensitivity at the operating point, subsolid minus solid, per version, overall and within size bins (3–<6, 6–<10, 10–<20 and ≥20 mm). (2) CPM per version, Spearman correlation of per-nodule maximum scores between versions, and the eight-version ensemble (mean score) versus the best single version. (3) End-to-end loss: on an NLST set of 745 cancers and 1,872 benign nodules, a frozen malignancy classifier scored the annotated center and the matched candidate center of the best version (chosen on validation CPM) and of the ensemble. We report the fraction of cancers not detected and the change in area under the receiver operating characteristic curve (AUC) on detected lesions. The practical margin was a ΔAUC of −0.02. (4) Offset robustness: the same classifier rescored LUNA25 annotations with the crop center shifted by 2, 4, 6 and 8 mm along the 26 directions of a 3 × 3 × 3 neighborhood. Model size, computation and inference time are reported descriptively.

The classifier was a compact residual 3D CNN from a separate study (under review). It was trained only on the public LUNA25 set [5, 32, 33] with five participant-level folds and three seeds, and it scores a 32-mm cube at 1-mm spacing. All LUNA25 scores were out-of-fold. The NLST end-to-end set excluded LUNA25 participants. Its cancers came from two public NLST tumor collections [34, 35]. Its benign nodules were all annotated NLST-501 lesions, marked by any number of readers, of participants never diagnosed with cancer; this set is therefore larger than the NLST-501 reference set.

### Statistical analysis

CIs for sensitivity differences came from 10,000 participant-level bootstrap resamples, and CIs for CPM and the ensemble difference from 2,000. Holm's method corrected the eight sensitivity contrasts [36]. The logistic model of Eq. (5) used participant-clustered standard errors [37]. The offset analysis used 2,000 participant-level resamples. The primary analysis used seed 0. Seeds 1 and 2 were trained as time allowed, and they were used only for a sensitivity analysis of seed variation. Analyses used Python 3.12 with PyTorch 2.15, statsmodels 0.15 and SciPy 1.17.

### Protocol deviations

While checking the first evaluation, we saw an implausible sensitivity plateau. Several large nodules had no candidate, although slice-level inference detected them. A coding error discarded a 3D track when the next box appeared more than one slice later. We fixed the error, added a unit test and saved all raw 2D boxes. The candidate files made with the faulty code were set aside, and inference was rerun for all versions. No endpoint, threshold rule, hit rule or model was changed (Amendment 2). The faulty YOLOv8n test output was the only test result seen before the final analysis. Inference time per scan, a descriptive endpoint, was not reported because no timing run under controlled conditions was made; the timings from the shared, low-priority CPU runs were not comparable between versions.

### Use of large language models

Claude (Anthropic) assisted with writing code, running analyses and drafting the text. The authors reviewed all code, numbers and text and take full responsibility for the content.

## Results

### Study sample

The LIDC-IDRI test set had 237 reference nodules in 179 scans: 201 solid, 14 part-solid and 22 nonsolid (Table 1). This gave 36 subsolid nodules (protocol minimum, 30). The NLST set had 1,612 reference nodules: 219 solid, 36 subsolid and 1,357 (84.2%) of unknown type. Fig. 2 shows examples; Table 2 and Fig. 3 give detection results per version.

### Primary endpoint

The mean pairwise Jaccard index of miss sets was 0.61 (range 0.49–0.71) on LIDC-IDRI (Fig. 4) and 0.79 (0.76–0.81) on NLST (Fig. S1 in Online Resource 1). On LIDC-IDRI, 20 nodules were missed by all eight versions and 31 (13.1%) formed the core miss set; 9 of these were subsolid. On NLST, the numbers were 617 and 796 (49.4%), with 8 subsolid. The adjusted OR of subsolid type among core misses was 3.45 (95% CI 1.39–8.58; P = 0.008) on LIDC-IDRI and 1.45 (0.48–4.41; P = 0.51) on NLST (Table 3). The primary hypothesis was therefore not supported.

### Secondary endpoints

At the operating point, sensitivity ranged from 0.77 to 0.85 on LIDC-IDRI with 0.92–1.17 false positives per scan. On NLST it ranged from 0.39 to 0.48 with 0.82–0.93 false positives per scan. The subsolid-minus-solid difference had a Holm-adjusted P below 0.05 in 0 of eight versions on LIDC-IDRI and 0 on NLST (Table 3). Within the 6–<10 mm bin, mean sensitivity over versions was 0.66 for subsolid and 0.84 for solid nodules (Fig. 5).

CPM ranged from 0.693 to 0.788 on LIDC-IDRI. The Spearman correlation of per-nodule scores between versions ranged from 0.84 to 0.93. The ensemble CPM was 0.823, a difference of 0.049 (95% CI 0.018 to 0.071) from the version with the best validation CPM, YOLO11n. On NLST, the ensemble CPM was 0.538, a difference of 0.063 (95% CI 0.043 to 0.083). Models had 2.0–4.2 million parameters and 3.7–7.5 GFLOPs.

End to end, the best version missed 28.2% of cancers at the operating point and the ensemble 26.6%. On detected lesions, the classifier AUC was 0.93 at annotated centers and 0.93 at detector centers (ΔAUC 0.000; 95% CI −0.002 to 0.003).

The offset analysis used 6,163 LUNA25 nodule annotations (555 malignant); 954 had no type label and entered only the overall analysis. Averaged over directions, the AUC changed by 0.000, −0.003, −0.007 and −0.021 at 2, 4, 6 and 8 mm (Fig. 6); the 95% CI at 8 mm was −0.024 to −0.017. At 8 mm, the worst direction gave an AUC of 0.84. In subsolid nodules (741, 69 malignant), the mean change at 8 mm was −0.019, versus −0.018 in solid nodules.

*Post hoc analyses.* These analyses were not in the protocol. Chance-corrected agreement of miss sets was high: mean Cohen's kappa was 0.70 (range 0.56–0.80) on LIDC-IDRI and 0.75 (0.69–0.78) on NLST. Under independence, the expected Jaccard index would have been 0.10 and 0.37. In a model pooling all eight versions, subsolid nodules had lower odds of detection on LIDC-IDRI (OR 0.39; 95% CI 0.16–0.95; P = 0.039), but not on NLST (OR 0.66; 0.31–1.41). Other core miss rules gave similar ORs (Online Resource 1).

*Seed analysis.* Three seeds of the same version shared their misses with a mean Jaccard index of 0.63 (kappa 0.72) on LIDC-IDRI. Different versions at the same seed reached 0.57 (0.66). On NLST, the values were 0.82 and 0.79. Merging three seeds of one version gave a CPM of 0.773 to 0.823 on LIDC-IDRI, close to the eight-version ensemble (0.823; Table S3 in Online Resource 1). With seed-merged detections, the adjusted OR was 2.87 (95% CI 0.96–8.58) on LIDC-IDRI and 1.34 on NLST.

## Discussion

We asked whether eight YOLO versions trained with one recipe fail on the same nodules. Their miss sets overlapped far more than chance: the mean Jaccard index was 0.61 on LIDC-IDRI against 0.10 expected under independence, and kappa was 0.70. The prespecified hypothesis that subsolid nodules are over-represented among shared misses was not supported.

If versions miss the same nodules, a newer version or an ensemble cannot recover them [7, 38]. 20 LIDC-IDRI nodules were missed by all eight versions. These nodules need another input, such as a dedicated subsolid detector [10] or a second reader. Yet the misses were not identical. Changing the version, however, diversified errors only a little more than changing the random seed, and three seeds of one version matched the eight-version ensemble. The ensemble of all versions raised CPM by 0.049 on LIDC-IDRI and 0.063 on NLST over the version chosen on validation, and it missed fewer cancers end to end (26.6% versus 28.2%). Combining versions is a partial fix only. Shared errors may come from the shared library, input, linking and labels; we did not test a detector of another family.

Earlier YOLO comparisons ranked versions by slice-level mean average precision [20-22]; our CPM values came from whole volumes, as in a recent 2.5D study [23]. Type-stratified detection has been reported for commercial systems, where ground-glass nodules were missed more often [9]. Our type contrasts extend that question to open YOLO detectors.

On LIDC-IDRI, every version detected subsolid nodules less often, as the pooled model confirmed; per-version tests lacked power. On NLST, few nodules had a known type, so the external result is hard to interpret.

In the offset analysis, up to 4 mm, the mean AUC loss was at most 0.003. At 8 mm, the mean change was −0.021, near the −0.02 margin of the end-to-end endpoint, and the worst direction lost more. Missed nodules therefore cost more than center errors.

This study has limitations. First, the LIDC-IDRI test set had only 36 subsolid nodules, so type contrasts have wide CIs. Second, nodule type was unknown for 84.2% of NLST nodules, and LIDC-IDRI type came from reader ratings without pathology. Third, the primary analysis used one seed per version; with seed-merged detections, the LIDC-IDRI CI included 1. Fourth, we tested only nano models with 2.5D input and one untuned recipe, and no detector outside the YOLO family. Fifth, sensitivity on NLST was low for all versions; we did not study why, and type was missing for most NLST nodules. Sixth, a linking error was found after the first evaluation of one version. It was fixed before any primary analysis, and saving raw 2D boxes now makes linking checkable. Seventh, offsets followed fixed directions, whereas real detector errors may be larger along *z*. Finally, the end-to-end and external detection sets came from the same trial.

## Conclusion

The prespecified hypothesis that subsolid nodules are over-represented among shared misses was not supported, because the LIDC-IDRI result did not replicate on NLST. YOLO versions shared most of their misses, almost as much as seeds of one version did, and an ensemble recovered only part of them. A malignancy classifier lost little AUC with center offsets up to 4 mm. Detector-plus-classifier pipelines should report detection by nodule type and test the classifier on detector centers.

## Statements and Declarations

**Funding.** The authors declare that no funds, grants or other support were received during the preparation of this manuscript.

**Competing interests.** The authors have no relevant financial or non-financial interests to disclose.

**Ethics approval.** This retrospective study used only public, de-identified data (LIDC-IDRI, NLST and LUNA25). Institutional review board approval was therefore not required.

**Consent to participate and to publish.** Not applicable.

**Data availability.** LIDC-IDRI: https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX (CC BY 3.0). NLST images: https://doi.org/10.7937/TCIA.HMQ8-J677. LIDC-annot-NLST501: https://doi.org/10.7937/Y2DX-E334. LUNA25: https://doi.org/10.5281/zenodo.14223624 and https://doi.org/10.5281/zenodo.14673658.

**Code availability.** The code, protocol and amendments are in a GitHub repository that will be made public on submission.

**Author contributions.** Both authors designed the study. QTL prepared the data, trained the models, ran the analyses and wrote the first draft. TNN supervised the study and revised the manuscript. Both authors approved the final manuscript.

<!--TABLES-->

**Table 1. Reference nodules by data set and type**

| Set | Scans | Nodules | Solid | Part-solid | Nonsolid | Unknown |
|---|---|---|---|---|---|---|
| LIDC-IDRI training | 629 | 834 | 694 | 75 | 65 | – |
| LIDC-IDRI validation | 89 | 121 | 107 | 13 | 1 | – |
| LIDC-IDRI test | 179 | 237 | 201 | 14 | 22 | – |
| NLST-501 (external) | 492 | 1,612 | 219 | 17 | 19 | 1,357 |

Reference nodule: ≥3 of 4 readers (LIDC-IDRI) or ≥2 readers (NLST-501), diameter ≥3 mm. Median NLST slice thickness 2.0 mm

**Table 2. Detection results per version (seed 0) at one false positive per scan on validation**

| Version | Init | Params (M) | CPM LIDC (95% CI) | Sens LIDC | FP/scan LIDC | CPM NLST | Sens NLST |
|---|---|---|---|---|---|---|---|
| YOLOv5n | COCO | 2.5 | 0.788 (0.74–0.83) | 0.85 | 0.92 | 0.486 | 0.48 |
| YOLOv6n | Scratch | 4.2 | 0.693 (0.65–0.75) | 0.77 | 0.98 | 0.428 | 0.39 |
| YOLOv8n | COCO | 3.0 | 0.773 (0.71–0.81) | 0.84 | 1.06 | 0.484 | 0.47 |
| YOLOv9t | COCO | 2.0 | 0.787 (0.74–0.83) | 0.83 | 0.96 | 0.485 | 0.47 |
| YOLOv10n | COCO | 2.7 | 0.766 (0.71–0.82) | 0.81 | 0.99 | 0.451 | 0.44 |
| YOLO11n | COCO | 2.6 | 0.773 (0.73–0.83) | 0.84 | 1.11 | 0.475 | 0.48 |
| YOLO12n | COCO | 2.6 | 0.773 (0.72–0.82) | 0.82 | 1.17 | 0.477 | 0.48 |
| YOLO26n | COCO | 2.5 | 0.766 (0.71–0.81) | 0.80 | 1.02 | 0.461 | 0.43 |

CPM, competition performance metric (mean sensitivity at 1/8–8 false positives per scan); Sens, sensitivity at the operating point

**Table 3. Primary endpoint and subsolid-minus-solid sensitivity**

| Quantity | LIDC-IDRI test | NLST-501 |
|---|---|---|
| Core misses (≥6 of 8 versions), n | 31 | 796 |
| Subsolid / solid among core misses | 9 / 22 | 8 / 38 |
| Adjusted OR, subsolid vs solid (95% CI) | 3.45 (1.39–8.58) | 1.45 (0.48–4.41) |
| Sensitivity difference, range over versions | −0.148 to −0.066 | −0.147 to 0.020 |
| Versions with Holm-adjusted P < 0.05 | 0 | 0 |

OR from Eq. (5), adjusted for log diameter, participant-clustered standard errors. Per-version differences with CIs are in Online Resource 1

**Algorithm 1. Linking 2D boxes into 3D candidates**

| Steps |
|---|
| Input: boxes (z, center, half-size r, confidence) with confidence ≥ 0.01; pixel spacing |
| 1. Sort boxes by slice z; set the open-track list empty |
| 2. For each slice z: close every open track whose last box is not on slice z − 1 (keep it as a candidate) |
| 3. Extend each remaining open track with the nearest unused box on slice z that meets Eq. (1), or close it if none |
| 4. Start a new open track from each unused box on slice z |
| 5. After the last slice, close all open tracks |
| 6. For each track: center = confidence-weighted centroid; score = maximum confidence |
| Output: 3D candidates (center, score, number of slices) |

<!--FIGURES-->

**Fig. 1** Study pipeline. Eight YOLO versions were trained on 2.5D slices with one recipe. Whole-volume 2D boxes were linked into 3D candidates (Algorithm 1) and scored with the LUNA16 hit rule at an operating point set on validation scans. Miss sets fed the overlap analysis; detector centers fed the malignancy classifier

**Fig. 2** Example axial 2.5D inputs from the LIDC-IDRI test set (lung window). (a) Solid nodule detected by all versions. (b, c) Part-solid and nonsolid nodules in the core miss set. (d) A false positive of the version with the best validation CPM. Dashed circles mark reference nodules; squares mark detector candidates. Scale bar, 10 mm. LIDC-IDRI images, CC BY 3.0

**Fig. 3** Free-response receiver operating characteristic curves of the eight versions on (a) the LIDC-IDRI test set and (b) NLST-501. Each version has its own marker. The dotted line marks one false positive per scan

**Fig. 4** Overlap of miss sets at the operating point. (a) Pairwise Jaccard index between versions on the LIDC-IDRI test set. (b) Number of versions that missed each nodule, by nodule type; the shaded area marks the core miss set (≥6 of 8)

**Fig. 5** Sensitivity at the operating point by nodule type and size bin, on the LIDC-IDRI test set. Bars show the mean over versions; points show single versions. Numbers above bars give the nodule count

**Fig. 6** Area under the curve of the malignancy classifier on LUNA25 nodules when the crop center was shifted by 0–8 mm: mean over 26 directions and worst direction, for all, solid and subsolid nodules. The dotted line marks a loss of 0.02 from the AUC at the annotated center (all nodules)

<!--REFERENCES-->

1. National Lung Screening Trial Research Team (2011) Reduced Lung-Cancer Mortality with Low-Dose Computed Tomographic Screening. N Engl J Med 365:395-409. https://doi.org/10.1056/NEJMoa1102873

2. MacMahon H, Naidich DP, Goo JM et al (2017) Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017. Radiology 284:228-243. https://doi.org/10.1148/radiol.2017161659

3. Ardila D, Kiraly AP, Bharadwaj S et al (2019) End-to-end lung cancer screening with three-dimensional deep learning on low-dose chest computed tomography. Nat Med 25:954-961. https://doi.org/10.1038/s41591-019-0447-x

4. Venkadesh KV, Setio AAA, Schreuder A et al (2021) Deep Learning for Malignancy Risk Estimation of Pulmonary Nodules Detected at Low-Dose Screening CT. Radiology 300:438-447. https://doi.org/10.1148/radiol.2021204433

5. Peeters D, Obreja B, Antonissen N et al (2026) Benchmarking of AI and Radiologists for Indeterminate Lung Nodule Malignancy Risk Estimation at Screening CT: The LUNA25 Challenge. Radiol Artif Intell 8:e260179. https://doi.org/10.1148/ryai.260179

6. Liao F, Liang M, Li Z et al (2019) Evaluate the Malignancy of Pulmonary Nodules Using the 3-D Deep Leaky Noisy-OR Network. IEEE Trans Neural Netw Learn Syst 30:3484-3495. https://doi.org/10.1109/TNNLS.2019.2892409

7. Setio AAA, Traverso A, de Bel T et al (2017) Validation, comparison, and combination of algorithms for automatic detection of pulmonary nodules in computed tomography images: The LUNA16 challenge. Med Image Anal 42:1-13. https://doi.org/10.1016/j.media.2017.06.015

8. Niemeijer M, Loog M, Abràmoff MD et al (2011) On Combining Computer-Aided Detection Systems. IEEE Trans Med Imaging 30:215-223. https://doi.org/10.1109/TMI.2010.2072789

9. Paramasamy J, Mandal S, Blomjous M et al (2025) Validation of a commercially available CAD-system for lung nodule detection and characterization using CT-scans. Eur Radiol 35:1076-1088. https://doi.org/10.1007/s00330-024-10969-0

10. Jacobs C, van Rikxoort EM, Twellmann T et al (2014) Automatic detection of subsolid pulmonary nodules in thoracic computed tomography images. Med Image Anal 18:374-384. https://doi.org/10.1016/j.media.2013.12.001

11. Kondrashova R, Klimeš F, Kaireit TF et al (2024) Comparison of AI software tools for automated detection, quantification and categorization of pulmonary nodules in the HANSE LCS trial. Sci Rep 14:27809. https://doi.org/10.1038/s41598-024-78568-z

12. Watanabe H, Morisaka H, Aoyagi K et al (2026) Diagnostic performance of commercial AI systems versus participating radiologists for pulmonary nodule detection in routine clinical practice. Jpn J Radiol 44:1779-1790. https://doi.org/10.1007/s11604-026-02029-y

13. Hirsch D, Handels H, Ehrhardt J (2026) Lung nodule detection and segmentation in chest CT from model-generated supervision. Int J Comput Assist Radiol Surg. https://doi.org/10.1007/s11548-026-03818-6

14. Hanaoka S, Nomura Y, Yoshikawa T et al (2024) Detection of pulmonary nodules in chest radiographs: novel cost function for effective network training with purely synthesized datasets. Int J Comput Assist Radiol Surg 19:1991-2000. https://doi.org/10.1007/s11548-024-03227-7

15. Urata K, Nagao M, Teramoto A et al (2026) Generation of chest CT pulmonary nodule images by latent diffusion models using the LIDC-IDRI dataset. Int J Comput Assist Radiol Surg 21:2295-2300. https://doi.org/10.1007/s11548-026-03754-5

16. Nagao M, Urata K, Teramoto A et al (2026) Visual question answering-based image-finding generation for pulmonary nodules on chest CT from structured annotations. Int J Comput Assist Radiol Surg 21:1981-1987. https://doi.org/10.1007/s11548-026-03608-0

17. Rikhari H, Baidya Kayal E, Ganguly S et al (2024) Improving lung nodule segmentation in thoracic CT scans through the ensemble of 3D U-Net models. Int J Comput Assist Radiol Surg 19:2089-2099. https://doi.org/10.1007/s11548-024-03222-y

18. Olesinski A, Lederman R, Azraq Y et al (2026) Annotation-efficient deep learning detection and measurement of mediastinal lymph nodes in CT. Int J Comput Assist Radiol Surg 21:103-113. https://doi.org/10.1007/s11548-025-03513-y

19. Teng J, Lu Q, Zhu S et al (2026) An enhanced Mamba-based YOLOv12 model featuring dual-stage sparse attention and enhanced interlayer feature correlation for automated lung nodule detection in CT images. Biomed Signal Process Control 125:110850. https://doi.org/10.1016/j.bspc.2026.110850

20. Aruk İ (2025) Performance evaluation of different YOLO models for lung nodule detection. Bitlis Eren Üniversitesi Fen Bilimleri Dergisi 14:2694-2711. https://doi.org/10.17798/bitlisfen.1780664

21. Resendiz-Ventura D, Márquez-Olivera M, Hernández-Herrera V et al (2026) Anatomical-Contextual YOLOv8–YOLOv12 Framework for Pulmonary Nodule Detection in CT: Multi-Organ Learning and Cross-Dataset Validation. Diagnostics 16:2976. https://doi.org/10.3390/diagnostics16182976

22. Huang KY, Chung CL, Xu JL (2025) Deep learning object detection-based early detection of lung cancer. Front Med 12:1567119. https://doi.org/10.3389/fmed.2025.1567119

23. Chou LF, Peng BR, Chien SW et al (2026) Inter-Slice Representation Outweighs Bounding-Box Supervision Extent in Lightweight 2.5D Pulmonary Nodule Detection: A Whole-Volume Benchmark on LUNA16. Diagnostics 16:3038. https://doi.org/10.3390/diagnostics16183038

24. Armato SG, McLennan G, Bidaut L et al (2011) The Lung Image Database Consortium (LIDC) and Image Database Resource Initiative (IDRI): A Completed Reference Database of Lung Nodules on CT Scans. Med Phys 38:915-931. https://doi.org/10.1118/1.3528204

25. Armato SG III, McLennan G, Bidaut L et al (2015) Data From LIDC-IDRI [Data set]. The Cancer Imaging Archive. https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX

26. Hancock MC, Magnan JF (2016) Lung nodule malignancy classification using only radiologist-quantified image features as inputs to statistical learning algorithms: probing the Lung Image Database Consortium dataset with two statistical learning methods. J Med Imaging 3:044504. https://doi.org/10.1117/1.JMI.3.4.044504

27. Renoust B, Baudot P, Voyton CM et al (2026) LIDC-IDRI-like Multi-Reader annotations of lung nodules on NLST CT scans (LIDC-annot-NLST501) [Data set]. The Cancer Imaging Archive. https://doi.org/10.7937/Y2DX-E334

28. National Lung Screening Trial Research Team (2013) National Lung Screening Trial (NLST) [Data set]. The Cancer Imaging Archive. https://doi.org/10.7937/TCIA.HMQ8-J677

29. Wang CY, Yeh IH, Mark Liao HY (2024) YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information. In: Computer Vision – ECCV 2024. Lecture Notes in Computer Science. Springer, Cham, pp 1-21. https://doi.org/10.1007/978-3-031-72751-1_1

30. Wang A, Chen H, Liu L et al (2024) YOLOv10: Real-Time End-to-End Object Detection. In: Advances in Neural Information Processing Systems 37, pp 107984-108011. https://doi.org/10.52202/079017-3429

31. Tian Y, Ye Q, Doermann D (2025) YOLOv12: Attention-Centric Real-Time Object Detectors. In: Advances in Neural Information Processing Systems 38, pp 87151-87175. https://doi.org/10.52202/085713-2627

32. Peeters D, Obreja B, Antonissen N et al (2025) The LUNA25 Challenge: Public Training and Development set - Imaging Data [Data set]. Zenodo. https://doi.org/10.5281/zenodo.14223624

33. Peeters D, Obreja B, Antonissen N et al (2025) The LUNA25 Challenge: Public Training and Development set - Annotation Data [Data set]. Zenodo. https://doi.org/10.5281/zenodo.14673658

34. Krishnaswamy D, Clunie DA, Fedorov A (2025) NLST-Sybil: Expert annotations of tumor regions in the NLST CT images [Data set]. Zenodo. https://doi.org/10.5281/zenodo.15643334

35. Krishnaswamy D, Clunie DA, Fedorov A (2025) NLSTSeg: Expert lesion segmentations and radiomics features for NLST CT images [Data set]. Zenodo. https://doi.org/10.5281/zenodo.17362624

36. Holm S (1979) A simple sequentially rejective multiple test procedure. Scand J Stat 6:65-70

37. Liang KY, Zeger SL (1986) Longitudinal data analysis using generalized linear models. Biometrika 73:13-22. https://doi.org/10.1093/biomet/73.1.13

38. Kuncheva LI, Whitaker CJ (2003) Measures of Diversity in Classifier Ensembles and Their Relationship with the Ensemble Accuracy. Mach Learn 51:181-207. https://doi.org/10.1023/A:1022859003006
