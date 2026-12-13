# Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography

## Abstract

**Purpose.** In clinical pipelines, a nodule detector selects the regions that a malignancy model later scores. A missed nodule is never scored. We tested whether eight successive versions of lightweight YOLO detectors miss the same lung nodules, and whether subsolid nodules are over-represented among these shared misses.

**Methods.** YOLOv5n to YOLO26n were trained with one fixed recipe on 2.5D slices from {{tr_scans}} LIDC-IDRI scans. Whole-volume detections were linked into 3D candidates and scored with the LUNA16 hit rule at one false positive per scan, set on validation scans. Test sets were {{te_scans}} held-out LIDC-IDRI scans ({{te_ref}} nodules) and {{nl_series}} National Lung Screening Trial (NLST) scans ({{nl_ref}} nodules). Nodules missed by at least six versions formed the core miss set. The primary endpoint was the odds ratio (OR) of subsolid versus solid type among core misses, adjusted for log diameter. Secondary endpoints included sensitivity by type, the competition performance metric (CPM) and the effect of center errors on a malignancy classifier.

**Results.** The mean pairwise Jaccard index of miss sets was {{pj_mean_te}} on LIDC-IDRI (chance {{jind_te}}; kappa {{kap_te}}) and {{pj_mean_nl}} on NLST. Core misses were {{core_te}} and {{core_nl}} nodules. The adjusted OR was {{or_te}} (95% CI {{orci_te}}) and {{or_nl}} ({{orci_nl}}), so the primary hypothesis was {{primary_verdict}}. CPM ranged from {{cpm_min_te}} to {{cpm_max_te}} on LIDC-IDRI and from {{cpm_min_nl}} to {{cpm_max_nl}} on NLST; an eight-version ensemble added {{ens_d_te}} and {{ens_d_nl}}, about as much as three seeds of one version. End to end, the ensemble missed {{e2e_miss_ens}} of NLST cancers, versus {{e2e_miss_best}} for one version.

**Conclusion.** The prespecified hypothesis was {{primary_verdict}}: the subsolid excess on LIDC-IDRI did not replicate on NLST. YOLO versions shared most misses, so ensembles help only in part. Detector-plus-classifier pipelines should report detection by nodule type and test the classifier on detector centers.

**Keywords:** Lung nodule detection; Object detection; Computed tomography; Subsolid nodules; Error analysis; Computer-aided detection

## Introduction

Low-dose computed tomography (CT) screening reduces lung cancer mortality [@nlst]. Most screen-detected nodules are benign, so management depends on size, attenuation and growth [@macmahon]. Deep learning models now estimate nodule malignancy with high discrimination [@ardila; @venk21; @luna25]. Many of them take a nodule location as input [@venk21; @luna25]. In a hospital pipeline, that location usually comes from an automatic detector [@liao; @ardila]. A nodule the detector misses is never scored.

The LUNA16 challenge set a common evaluation on LIDC-IDRI and showed that combined systems beat any single one [@setio; @niemeijer]. Ground-glass nodules are detected less often than solid nodules [@paramasamy], and dedicated subsolid detectors exist [@jacobs14]. Commercial tools miss different nodules than radiologists do [@kondrashova; @watanabe]. Work in this journal has addressed nodule detection with weak or synthetic supervision [@ij_hirsch; @ij_hanaoka], generation of nodule images and findings from LIDC-IDRI annotations [@ij_urata; @ij_nagao] and model ensembles for nodule and lymph node analysis in CT [@ij_rikhari; @ij_olesinski].

Single-stage YOLO detectors are now common for lung nodules because they are light and fast [@teng]. Several studies compared YOLO versions on nodule or tumor CT [@aruk; @resendiz; @huang]. They used 2D slices, mean average precision and one run, and none reported results by nodule type. A recent whole-volume study showed that 2.5D input raised the CPM of YOLO11n and YOLO26n on LUNA16 [@chou]. No study asked whether successive versions fail on the same nodules. If they do, replacing an old detector with a newer one would not recover these nodules.

This study is an audit, not a new architecture. We trained eight YOLO versions with one recipe and asked three prespecified questions. First, do the versions miss the same nodules, and are subsolid nodules over-represented among the shared misses? Second, is sensitivity lower for subsolid than for solid nodules at equal false positives? Third, how much does a downstream malignancy classifier lose when it receives detector centers rather than radiologist centers?

## Methods

### Protocol and data

The protocol was written and committed to a version-controlled repository before any detector was trained. Two amendments followed, both committed on 10 December 2026. Amendment 1, committed after two training epochs and before any detection output, made seed 0 the primary run for every version. It also fixed the details of the offset analysis, which the protocol listed as a secondary endpoint, before that analysis was run. Amendment 2 disclosed and fixed a coding error in 3D linking (see Protocol deviations).

The development set was LIDC-IDRI [@lidc; @lidcds]. We kept the {{n_scans_all}} scans with slice thickness of 2.5 mm or less and read the annotations with pylidc [@pylidc]. Reference nodules followed LUNA16: marked by at least three of four readers, with a mean diameter of at least 3 mm [@setio]. This gave {{n_ref_all}} nodules in {{n_scans_nod}} scans. Nodule type came from the median reader texture rating: 1–2 nonsolid, 3–4 part-solid and 5 solid. Part-solid and nonsolid nodules formed the subsolid group. Other findings (fewer than three readers, or smaller than 3 mm) were irrelevant findings. A detection on them counted neither as a hit nor as a false positive. Participants were split at random (seed 13) into training (70%), validation (10%) and test (20%) sets (Table 1). The test set was used once.

The external test set was the LIDC-annot-NLST501 collection: LIDC-style multi-reader annotations of National Lung Screening Trial (NLST) scans [@lidcnlst; @nlsttcia]. Volumes were available for {{nl_series}} series from {{nl_part}} participants. Reference nodules were lesions marked by at least two readers with a diameter of at least 3 mm. Type came from the linked NLST radiologist record. Lesions without a linked record were kept as "type unknown". They entered the overlap analysis but not the type contrasts.

### Detectors and training

We trained the nano (or tiny) model of eight versions in ultralytics 8.4.231 (AGPL-3.0): YOLOv5n, YOLOv6n, YOLOv8n, YOLOv9t [@yolov9], YOLOv10n [@yolov10], YOLO11n, YOLO12n [@yolov12] and YOLO26n. YOLOv5n is the anchor-free ultralytics re-implementation (yolov5nu). All versions started from COCO weights except YOLOv6n, which has no released weights and was trained from scratch. Mamba-YOLO, allowed by the protocol, was not trained.

The input was 2.5D. Each volume was resampled to 1-mm slices along *z* and windowed from −1000 to 400 Hounsfield units. The three channels were the axial slices at *z* − 2, *z* and *z* + 2 mm (512 × 512 pixels). Each box was the union of reader contours of a reference nodule on that slice. Training images were all slices containing a reference nodule plus an equal number of random nodule-free slices. The recipe was fixed before training and was not tuned per version: 100 epochs, image size 512, batch size 32, default augmentation and optimizer (mosaic off in the last 10 epochs), and early stopping with a patience of 30 epochs on the validation metric. Training used one RTX 3060 GPU (12 GB).

### Whole-volume inference and 3D linking

Every slice of every test volume was processed. Boxes with confidence of at least 0.01 were linked across consecutive slices into 3D candidates (Algorithm 1; Fig. 1). A box *b* on slice *z* joined the open track whose last box *a* was on slice *z* − 1 when

@EQ

where ‖·‖ is the in-plane distance in millimeters and *r* is the box half-size. A track ended when no box on the next slice met Eq. (1). The candidate center was the confidence-weighted centroid of its boxes, and its score was the maximum confidence.

### Hit rule and endpoints

A candidate hit reference nodule *j* when its center **c** lay within the nodule radius [@setio]:

@EQ

where **x**~j~ and *d*~j~ are the nodule center and mean diameter. Each nodule counted as detected at most once. For each version, the operating threshold was the score giving one false positive per scan on the validation scans. The same threshold was applied to both test sets. The free-response receiver operating characteristic (FROC) curve gave the sensitivity *S*(*f*) at *f* false positives per scan, and the CPM averaged it over seven points [@niemeijer; @setio]:

@EQ

*Primary endpoint.* For versions *a* and *b*, let *M*~a~ be the set of reference nodules missed at the operating point. Miss-set overlap was the Jaccard index, and the core miss set *C* contained nodules missed by at least six of the eight versions:

@EQ

The primary statistic was the OR of subsolid versus solid type among core misses, adjusted for size:

@EQ

where *y*~i~ = 1 if nodule *i* is a core miss, *u*~i~ = 1 if it is subsolid and *d*~i~ is its diameter in millimeters. The OR is exp(β~1~). The hypothesis was OR > 1. It was accepted only if the 95% confidence interval (CI) excluded 1 in both test sets. If fewer than 30 subsolid nodules fell in the LIDC-IDRI test set, that analysis would be descriptive only.

*Secondary endpoints.* (1) Sensitivity at the operating point, subsolid minus solid, per version, overall and within size bins (3–<6, 6–<10, 10–<20 and ≥20 mm). (2) CPM per version, Spearman correlation of per-nodule maximum scores between versions, and the eight-version ensemble (mean score) versus the best single version. (3) End-to-end loss: on an NLST set of {{e2e_nc}} cancers and {{e2e_nb}} benign nodules, a frozen malignancy classifier scored the annotated center and the matched candidate center of the best version (chosen on validation CPM) and of the ensemble. We report the fraction of cancers not detected and the change in area under the receiver operating characteristic curve (AUC) on detected lesions. The practical margin was a ΔAUC of −0.02. (4) Offset robustness: the same classifier rescored LUNA25 annotations with the crop center shifted by 2, 4, 6 and 8 mm along the 26 directions of a 3 × 3 × 3 neighborhood. Model size, computation and inference time are reported descriptively.

The classifier was a compact residual 3D CNN from a separate study (under review). It was trained only on the public LUNA25 set [@luna25img; @luna25ann; @luna25] with five participant-level folds and three seeds, and it scores a 32-mm cube at 1-mm spacing. All LUNA25 scores were out-of-fold. The NLST end-to-end set excluded LUNA25 participants. Its cancers came from two public NLST tumor collections [@sybilds; @nlstseg]. Its benign nodules were all annotated NLST-501 lesions, marked by any number of readers, of participants never diagnosed with cancer; this set is therefore larger than the NLST-501 reference set.

### Statistical analysis

CIs for sensitivity differences came from 10,000 participant-level bootstrap resamples, and CIs for CPM and the ensemble difference from 2,000. Holm's method corrected the eight sensitivity contrasts [@holm]. The logistic model of Eq. (5) used participant-clustered standard errors [@liang]. The offset analysis used 2,000 participant-level resamples. The primary analysis used seed 0. Seeds 1 and 2 were trained as time allowed, and they were used only for a sensitivity analysis of seed variation. Analyses used Python 3.12 with PyTorch 2.15, statsmodels 0.15 and SciPy 1.17.

### Protocol deviations

While checking the first evaluation, we saw an implausible sensitivity plateau. Several large nodules had no candidate, although slice-level inference detected them. A coding error discarded a 3D track when the next box appeared more than one slice later. We fixed the error, added a unit test and saved all raw 2D boxes. The candidate files made with the faulty code were set aside, and inference was rerun for all versions. No endpoint, threshold rule, hit rule or model was changed (Amendment 2). The faulty YOLOv8n test output was the only test result seen before the final analysis. Inference time per scan, a descriptive endpoint, was not reported because no timing run under controlled conditions was made; the timings from the shared, low-priority CPU runs were not comparable between versions.

### Use of large language models

Claude (Anthropic) assisted with writing code, running analyses and drafting the text. The authors reviewed all code, numbers and text and take full responsibility for the content.

## Results

### Study sample

The LIDC-IDRI test set had {{te_ref}} reference nodules in {{te_scans}} scans: {{te_solid}} solid, {{te_ps}} part-solid and {{te_ns}} nonsolid (Table 1). This gave {{te_sub}} subsolid nodules (protocol minimum, 30). The NLST set had {{nl_ref}} reference nodules: {{nl_solid}} solid, {{nl_sub}} subsolid and {{nl_unk}} ({{nl_unk_pct}}) of unknown type. Fig. 2 shows examples; Table 2 and Fig. 3 give detection results per version.

### Primary endpoint

The mean pairwise Jaccard index of miss sets was {{pj_mean_te}} (range {{pj_min_te}}–{{pj_max_te}}) on LIDC-IDRI (Fig. 4) and {{pj_mean_nl}} ({{pj_min_nl}}–{{pj_max_nl}}) on NLST (Fig. S1 in Online Resource 1). On LIDC-IDRI, {{miss8_te}} nodules were missed by all eight versions and {{core_te}} ({{core_pct_te}}) formed the core miss set; {{core_sub_te}} of these were subsolid. On NLST, the numbers were {{miss8_nl}} and {{core_nl}} ({{core_pct_nl}}), with {{core_sub_nl}} subsolid. The adjusted OR of subsolid type among core misses was {{or_te}} (95% CI {{orci_te}}; P = {{orp_te}}) on LIDC-IDRI and {{or_nl}} ({{orci_nl}}; P = {{orp_nl}}) on NLST (Table 3). The primary hypothesis was therefore {{primary_verdict}}.

### Secondary endpoints

At the operating point, sensitivity ranged from {{sens_min_te}} to {{sens_max_te}} on LIDC-IDRI with {{fp_min_te}}–{{fp_max_te}} false positives per scan. On NLST it ranged from {{sens_min_nl}} to {{sens_max_nl}} with {{fp_min_nl}}–{{fp_max_nl}} false positives per scan. The subsolid-minus-solid difference had a Holm-adjusted P below 0.05 in {{n_sig_te}} of eight versions on LIDC-IDRI and {{n_sig_nl}} on NLST (Table 3). Within the 6–<10 mm bin, mean sensitivity over versions was {{szb_sub_te}} for subsolid and {{szb_sol_te}} for solid nodules (Fig. 5).

CPM ranged from {{cpm_min_te}} to {{cpm_max_te}} on LIDC-IDRI. The Spearman correlation of per-nodule scores between versions ranged from {{sp_min_te}} to {{sp_max_te}}. The ensemble CPM was {{ens_cpm_te}}, a difference of {{ens_d_te}} (95% CI {{ens_dci_te}}) from the version with the best validation CPM, {{best_ver}}. On NLST, the ensemble CPM was {{ens_cpm_nl}}, a difference of {{ens_d_nl}} (95% CI {{ens_dci_nl}}). Models had {{par_min}}–{{par_max}} million parameters and {{gf_min}}–{{gf_max}} GFLOPs.

End to end, the best version missed {{e2e_miss_best}} of cancers at the operating point and the ensemble {{e2e_miss_ens}}. On detected lesions, the classifier AUC was {{e2e_auc_a}} at annotated centers and {{e2e_auc_b}} at detector centers (ΔAUC {{e2e_d}}; 95% CI {{e2e_dci}}).

The offset analysis used {{off_n}} LUNA25 nodule annotations ({{off_mal}} malignant); {{off_n_unk}} had no type label and entered only the overall analysis. Averaged over directions, the AUC changed by {{off_d2}}, {{off_d4}}, {{off_d6}} and {{off_d8}} at 2, 4, 6 and 8 mm (Fig. 6); the 95% CI at 8 mm was {{off_dci8}}. At 8 mm, the worst direction gave an AUC of {{off_w8}}. In subsolid nodules ({{off_n_sub}}, {{off_mal_sub}} malignant), the mean change at 8 mm was {{off_sub_d8}}, versus {{off_sol_d8}} in solid nodules.

*Post hoc analyses.* These analyses were not in the protocol. Chance-corrected agreement of miss sets was high: mean Cohen's kappa was {{kap_te}} (range {{kapr_te}}) on LIDC-IDRI and {{kap_nl}} ({{kapr_nl}}) on NLST. Under independence, the expected Jaccard index would have been {{jind_te}} and {{jind_nl}}. In a model pooling all eight versions, subsolid nodules had lower odds of detection on LIDC-IDRI (OR {{pool_te}}; 95% CI {{poolci_te}}; P = {{poolp_te}}), but not on NLST (OR {{pool_nl}}; {{poolci_nl}}). Other core miss rules gave similar ORs (Online Resource 1).

*Seed analysis.* Three seeds of the same version shared their misses with a mean Jaccard index of {{sw_j_te}} (kappa {{sw_k_te}}) on LIDC-IDRI. Different versions at the same seed reached {{bv_j_te}} ({{bv_k_te}}). On NLST, the values were {{sw_j_nl}} and {{bv_j_nl}}. Merging three seeds of one version gave a CPM of {{sm_min}} to {{sm_max}} on LIDC-IDRI, close to the eight-version ensemble ({{ens_cpm_te}}; Table S3 in Online Resource 1). With seed-merged detections, the adjusted OR was {{seed_or_te}} on LIDC-IDRI and {{seed_or_nl}} on NLST.

## Discussion

We asked whether eight YOLO versions trained with one recipe fail on the same nodules. Their miss sets overlapped far more than chance: the mean Jaccard index was {{pj_mean_te}} on LIDC-IDRI against {{jind_te}} expected under independence, and kappa was {{kap_te}}. The prespecified hypothesis that subsolid nodules are over-represented among shared misses was {{primary_verdict}}.

If versions miss the same nodules, a newer version or an ensemble cannot recover them [@kuncheva; @setio]. {{miss8_te}} LIDC-IDRI nodules were missed by all eight versions. These nodules need another input, such as a dedicated subsolid detector [@jacobs14] or a second reader. Yet the misses were not identical. Changing the version, however, diversified errors only a little more than changing the random seed, and three seeds of one version matched the eight-version ensemble. The ensemble of all versions raised CPM by {{ens_d_te}} on LIDC-IDRI and {{ens_d_nl}} on NLST over the version chosen on validation, and it missed fewer cancers end to end ({{e2e_miss_ens}} versus {{e2e_miss_best}}). Combining versions is a partial fix only. Shared errors may come from the shared library, input, linking and labels; we did not test a detector of another family.

Earlier YOLO comparisons ranked versions by slice-level mean average precision [@aruk; @resendiz; @huang]; our CPM values came from whole volumes, as in a recent 2.5D study [@chou]. Type-stratified detection has been reported for commercial systems, where ground-glass nodules were missed more often [@paramasamy]. Our type contrasts extend that question to open YOLO detectors.

On LIDC-IDRI, every version detected subsolid nodules less often, as the pooled model confirmed; per-version tests lacked power. On NLST, few nodules had a known type, so the external result is hard to interpret.

In the offset analysis, up to 4 mm, the mean AUC loss was at most {{off_loss4}}. At 8 mm, the mean change was {{off_d8}}, near the −0.02 margin of the end-to-end endpoint, and the worst direction lost more. Missed nodules therefore cost more than center errors.

This study has limitations. First, the LIDC-IDRI test set had only {{te_sub}} subsolid nodules, so type contrasts have wide CIs. Second, nodule type was unknown for {{nl_unk_pct}} of NLST nodules, and LIDC-IDRI type came from reader ratings without pathology. Third, the primary analysis used one seed per version; with seed-merged detections, the LIDC-IDRI CI included 1. Fourth, we tested only nano models with 2.5D input and one untuned recipe, and no detector outside the YOLO family. Fifth, sensitivity on NLST was low for all versions; we did not study why, and type was missing for most NLST nodules. Sixth, a linking error was found after the first evaluation of one version. It was fixed before any primary analysis, and saving raw 2D boxes now makes linking checkable. Seventh, offsets followed fixed directions, whereas real detector errors may be larger along *z*. Finally, the end-to-end and external detection sets came from the same trial.

## Conclusion

The prespecified hypothesis that subsolid nodules are over-represented among shared misses was {{primary_verdict}}, because the LIDC-IDRI result did not replicate on NLST. YOLO versions shared most of their misses, almost as much as seeds of one version did, and an ensemble recovered only part of them. A malignancy classifier lost little AUC with center offsets up to 4 mm. Detector-plus-classifier pipelines should report detection by nodule type and test the classifier on detector centers.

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
| LIDC-IDRI training | {{tr_scans}} | {{tr_ref}} | {{tr_solid}} | {{tr_ps}} | {{tr_ns}} | – |
| LIDC-IDRI validation | {{va_scans}} | {{va_ref}} | {{va_solid}} | {{va_ps}} | {{va_ns}} | – |
| LIDC-IDRI test | {{te_scans}} | {{te_ref}} | {{te_solid}} | {{te_ps}} | {{te_ns}} | – |
| NLST-501 (external) | {{nl_series}} | {{nl_ref}} | {{nl_solid}} | {{nl_ps}} | {{nl_ns}} | {{nl_unk}} |

Reference nodule: ≥3 of 4 readers (LIDC-IDRI) or ≥2 readers (NLST-501), diameter ≥3 mm. Median NLST slice thickness {{nl_thk}} mm

**Table 2. Detection results per version (seed 0) at one false positive per scan on validation**

| Version | Init | Params (M) | CPM LIDC (95% CI) | Sens LIDC | FP/scan LIDC | CPM NLST | Sens NLST |
|---|---|---|---|---|---|---|---|
| YOLOv5n | COCO | {{v5_par}} | {{v5_cpm_te}} ({{v5_cpmci_te}}) | {{v5_sens_te}} | {{v5_fp_te}} | {{v5_cpm_nl}} | {{v5_sens_nl}} |
| YOLOv6n | Scratch | {{v6_par}} | {{v6_cpm_te}} ({{v6_cpmci_te}}) | {{v6_sens_te}} | {{v6_fp_te}} | {{v6_cpm_nl}} | {{v6_sens_nl}} |
| YOLOv8n | COCO | {{v8_par}} | {{v8_cpm_te}} ({{v8_cpmci_te}}) | {{v8_sens_te}} | {{v8_fp_te}} | {{v8_cpm_nl}} | {{v8_sens_nl}} |
| YOLOv9t | COCO | {{v9_par}} | {{v9_cpm_te}} ({{v9_cpmci_te}}) | {{v9_sens_te}} | {{v9_fp_te}} | {{v9_cpm_nl}} | {{v9_sens_nl}} |
| YOLOv10n | COCO | {{v10_par}} | {{v10_cpm_te}} ({{v10_cpmci_te}}) | {{v10_sens_te}} | {{v10_fp_te}} | {{v10_cpm_nl}} | {{v10_sens_nl}} |
| YOLO11n | COCO | {{v11_par}} | {{v11_cpm_te}} ({{v11_cpmci_te}}) | {{v11_sens_te}} | {{v11_fp_te}} | {{v11_cpm_nl}} | {{v11_sens_nl}} |
| YOLO12n | COCO | {{v12_par}} | {{v12_cpm_te}} ({{v12_cpmci_te}}) | {{v12_sens_te}} | {{v12_fp_te}} | {{v12_cpm_nl}} | {{v12_sens_nl}} |
| YOLO26n | COCO | {{v26_par}} | {{v26_cpm_te}} ({{v26_cpmci_te}}) | {{v26_sens_te}} | {{v26_fp_te}} | {{v26_cpm_nl}} | {{v26_sens_nl}} |

CPM, competition performance metric (mean sensitivity at 1/8–8 false positives per scan); Sens, sensitivity at the operating point

**Table 3. Primary endpoint and subsolid-minus-solid sensitivity**

| Quantity | LIDC-IDRI test | NLST-501 |
|---|---|---|
| Core misses (≥6 of 8 versions), n | {{core_te}} | {{core_nl}} |
| Subsolid / solid among core misses | {{core_sub_te}} / {{core_sol_te}} | {{core_sub_nl}} / {{core_sol_nl}} |
| Adjusted OR, subsolid vs solid (95% CI) | {{or_te}} ({{orci_te}}) | {{or_nl}} ({{orci_nl}}) |
| Sensitivity difference, range over versions | {{dsub_min_te}} to {{dsub_max_te}} | {{dsub_min_nl}} to {{dsub_max_nl}} |
| Versions with Holm-adjusted P < 0.05 | {{n_sig_te}} | {{n_sig_nl}} |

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

<!--REFLIST-->
