# Novelty scan: YOLO-family lung nodule detection on CT (bài 13)

Date: 10/12/2026. Planned paper angles:
(1) many YOLO versions (v5, v8, v9, v10, YOLO11, YOLO12, YOLO26, Mamba-YOLO) under identical data, splits and training;
(2) detection sensitivity by nodule type (solid / part-solid / GGO) and size;
(3) whether versions miss the SAME nodules (miss overlap, confidence correlation);
(4) detector centres fed to a malignancy classifier: end-to-end loss vs radiologist centres, plus classifier robustness to 2-8 mm centre offsets.

Method of this scan: web search (extended), Crossref API look-ups by title and by DOI, PubMed abstracts (E-utilities), GitHub API for licences, and the ultralytics 8.4.231 wheel itself. Semantic Scholar MCP was down. "Verified Y" = DOI resolves on Crossref with the matching title, journal and year. Where a number comes only from a search-engine snippet of the full text, and not from an abstract I read, I say so. This is a scan, not a systematic review: absence of evidence below means "not found by these searches".

---

## Q1. Peer-reviewed YOLO studies for lung nodule (or lung tumour) detection on CT, 2020-2026

| Study | Versions | Dim. | Data | Metric | Stratified? |
|---|---|---|---|---|---|
| Aruk 2025, Bitlis Eren Univ. J. Sci. | v8m, v9m, v10m, v11m (medium only) | 2D | LUNA16 | P, R, F1, mAP50, mAP50-95, speed | No (abstract). Claims "one of the first comprehensive comparisons of the latest YOLO architectures under fair experimental conditions". Result: v8 fast and accurate, v10 best sensitivity, v11 best mAP. |
| Resendiz-Ventura et al. 2026, Diagnostics | v8m, v9c, v10m, v11m, v12m | 2D axial slices | Train: LUNG-PET-CT-DX (5000 slices, 320 pts); external: 700 LIDC slices (70 pts) | P, R, F1, mAP; no FROC/CPM | No size or type stratification. Single run per model, slice-level 70/30 split (patient separation not stated), no CIs. Newer versions did not improve monotonically. |
| Huang, Chung, Xu 2025, Front. Med. | v5, v8, v9, v10, v11 | 2D (inferred) | Lung-PET-CT-Dx, 20,381 images, 4 histology classes (tumour, not nodule screening) | P, R, mAP50, mAP50-95 | No. v8 best (P 90.3%, R 84.9%); v10 worst. |
| Sharma, Pal, Singh 2025, Health Technol. 15:787-800 | Per search snippet: v7, v8, v9, v11 (abstract not read: paywall) | likely 2D | "lung tumour CT" | mAP etc. | Unknown. Treat details as unverified. |
| Chou et al. 2026, Diagnostics 16:3038 | YOLO11n (main), YOLO26n (sensitivity analysis) | 2D vs thin-slab MIP vs adjacent-slice 2.5D | LUNA16 official 10-fold, whole-volume inference (227,225 slices) | CPM / FROC with paired scan-level bootstrap CIs | Size only (<5, 5-10, >10 mm). 2.5D CPM 0.780 vs 2D 0.650. Evaluating only nodule-containing slices inflates CPM by 0.17-0.31. **Closest methodological overlap; the only YOLO26 nodule paper found.** |
| Song et al. 2025, Sensors (YOLOv11-EAR) | v11 + modules; baselines incl. v5, v8 | 2D | LUNA16, LungCT | mAP50 | No |
| Liu et al. 2025, BSPC (Optimized YOLOv11) | v11 + MobileNetV4 | 2D | (not checked) | mAP | Not checked |
| Yin et al. 2026, PeerJ CS (MS-YOLO11) | YOLO11 + attention | 2D | LUNA16 slices | mAP | No (authors note 2D-only limitation) |
| Lan et al. 2026, Sci Rep (WTAM-YOLO) | v11-based; discusses v12 | 2D | (not checked) | mAP50 ~0.91 baseline | No (from search snippet) |
| Tang et al. 2025, BSPC (Lung-YOLO) | custom; baselines v5, v8 | 2D | LUNA16 | mAP (97.9% reported) | No |
| Zhu et al. 2025, QIMS (YOLOv8-BCD) | v8 + modules | 2D | 550 LUNA16 images | mAP50 88.3% | No |
| Teng et al. 2026, BSPC (DSEM-YOLO) | Mamba-based YOLOv12 | 2D | LUNA16, LUNA25 | Precision 94.6 / 90.8%, FPS | No (from portal summary; abstract not on Crossref) |
| Silva et al. 2026, Sensors | YOLOv8x multi-view (axial/coronal/sagittal) | 2.5D/multi-view | LUNA16 | CPM 0.863 | Not checked |
| Guayacán et al. 2026, Netw. Model. Anal. Health Inform. Bioinform. | YOLO + second-order geometry; vs YOLOv5s | 2D | LIDC-IDRI | CPM (low-data regime: 0.202 vs 0.075) | Not checked |
| Wang et al. 2026, BSPC (LungDetectNet) | MedYOLO-based 3D, multi-task (7 attributes incl. malignancy) | 3D | (LIDC likely; not checked) | not checked | Predicts attributes; check whether it reports sensitivity by texture before submission |
| Sobek et al. 2024, J Imaging Inform Med (MedYOLO) | 3D YOLO framework | 3D | general medical | mAP | Not nodule-specific |

Answers:
- **Multi-version YOLO benchmarks for lung nodules exist** (at least four): Aruk 2025 (v8-v11, LUNA16), Resendiz-Ventura 2026 (v8-v12), Huang 2025 (v5-v11, tumour), Sharma 2025 (v7-v11, tumour). All four are 2D, use mAP rather than FROC/CPM, use a single run, and none stratifies by nodule type or analyses overlap of misses.
- **YOLO11**: many papers. **YOLO12**: Resendiz-Ventura 2026 (benchmark), DSEM-YOLO 2026 (Mamba + v12), plus a chest X-ray v12 paper (not CT). **YOLO26**: only Chou 2026 (YOLO26n as secondary backbone). No paper benchmarks v5 through YOLO26 plus Mamba-YOLO together.
- Almost all YOLO nodule papers are 2D slice detectors with mAP; only Chou 2026 and Silva 2026 report LUNA16 CPM. This makes a CPM-based, patient-level, multi-seed benchmark a real (if modest) methodological improvement.

## Q2. Detection sensitivity by attenuation (solid vs part-solid vs GGO), any detector

| Study | System | Finding (by type) |
|---|---|---|
| Paramasamy et al. 2025, Eur Radiol (epub 2024) | commercial CAD (Qure.ai) | Detection sens.: solid 87.2% (82/94), part-solid 89.4% (42/47), **GGO 59.5% (25/42)**. Texture classification of part-solid only 38.1%. Authors urge reporting all nodule types. (abstract, verified) |
| Li et al. 2019, Thoracic Cancer | commercial DL-CAD vs double reading | Detection by size (≥5 mm 96.5%, <5 mm 84.3%); characterisation of part-solid drops to 55.5% sens. (abstract; this is characterisation, not detection) |
| Xu et al. 2020, Cancer Manag Res | re-trained 3D CNN CAD | Overall 93.1%; per-type solid 92.5%, part-solid 97.1%, GGO 93.9% (per-type numbers from full-text snippet, not re-read) |
| Zheng et al. 2021, Med Phys | multiplanar 2D U-Net + 3D FP reduction, LIDC | 94.2% at 1 FP/scan; small (<6 mm) 93.4%. Per-type detection GGO 90.6%, part-solid 100%, solid 98.2% (per-type numbers from full-text snippet) |
| Watanabe et al. 2026, Jpn J Radiol | 2 commercial AI vs 2 radiologists, 5-mm CT | AI misses driven by multiple nodules, central location, large masses; radiologists' misses driven by GGN. "Distinct weakness profiles." |
| Jacobs et al. 2014, Med Image Anal | dedicated subsolid CAD | Subsolid nodules need dedicated detectors (classical CAD). |
| Chou et al. 2026, Diagnostics | YOLO11n | Size-stratified recall only; no type. |

Answer: type-stratified detection sensitivity is reported for commercial/academic CAD (GGO is usually the weak class), but **no YOLO-family paper found reports sensitivity by solid/part-solid/GGO**. Practical caution: LUNA16 has few part-solid/GGO nodules (LIDC texture rating 1-5 must be mapped to classes; texture is reader-rated and variable), so per-class CIs will be wide. Consider pre-specifying the mapping and reporting counts.

## Q3. Agreement / overlap of misses between detectors

- Setio et al. 2017 (LUNA16 challenge, Med Image Anal): combining candidate detectors and several DL systems beat any single system, i.e. complementarity exists; also CAD found nodules missed by LIDC readers. No per-nodule "missed by all" analysis of architecture families.
- Jacobs et al. 2016 (Eur Radiol): benchmarked two commercial + one academic CAD on LIDC; best 82% at 3.1 FP/scan; CAD found nodules not marked by four readers. Not a miss-overlap analysis.
- Watanabe 2026 (Jpn J Radiol): shows both AI systems failed on some of the same atypical lesions, but does not quantify overlap.
- Tokur et al. 2026 (Front Med) and Kondrashova et al. 2024 (Sci Rep, HANSE trial): agreement between commercial tools in localisation/size/Lung-RADS (kappa, ICC), not overlap of missed nodules.
- Tri-Reader (arXiv 2601.19380): reports nodules missed by one vs all models (14 missed by all three; mean 7.6 mm). **Preprint, not citable.**

Answer: **no peer-reviewed study found that measures miss overlap or confidence correlation across detector versions/families for lung nodules.** Angle (3) is the most novel part. Tools to cite for the analysis itself (general ML, not searched here in depth): Cohen's kappa / Jaccard on miss sets, error consistency, Q-statistic for ensemble diversity; verify DOIs before citing.

## Q4. End-to-end detection -> malignancy loss; robustness of malignancy classifiers to centre offset

- End-to-end pipelines exist: Liao et al. 2019 (IEEE TNNLS, 3D RPN detector -> top-5 nodules -> leaky noisy-OR; DSB 2017 winner), Ardila et al. 2019 (Nat Med, end-to-end screening), Trajanovski et al. 2021 (CMIG, detector + risk network, NLST/LHMC). Ciompi et al. 2017 (Sci Rep) automated nodule management. None reports, as a primary analysis, the AUC loss of the same classifier when fed detector centres vs radiologist centres.
- Point-driven malignancy models (Venkadesh et al. 2021 Radiology; LUNA25 challenge, Peeters et al. 2026 Radiol AI) take radiologist-given coordinates as input. I did not find a reported sensitivity of their AUC to coordinate error (I did not read full texts; check Venkadesh 2021 supplement before claiming).
- Jitter appears only as training augmentation (e.g. ±2 mm shifts in a 3D Faster R-CNN arXiv preprint, not citable). No peer-reviewed study found that sweeps centre offsets of 2-8 mm and reports a malignancy-AUC degradation curve.
- Zeng et al. 2023 (SPIE Med Imaging, "No nodule left behind") studies label stratification schemes for LIDC malignancy, not localisation.

Answer: **angle (4) appears novel** as a quantified analysis (AUC vs offset; AUC with detector vs given centres). Overlap risk: low-moderate; reviewers will say "trivially expected", so pre-specify a clinically meaningful margin (e.g. ΔAUC ≤ 0.02) and include an offset-trained (jitter-augmented) classifier as a fix.
Design caution (lesson from bài 0): LIDC "malignancy" is radiologist suspicion, not pathology. For the classifier, use LUNA25 (NLST, pathology/follow-up labels) or state clearly that LIDC labels are suspicion. LUNA25 does not annotate every nodule, so detection sensitivity there is only against the annotated nodule set.

## Q5. Mamba-based nodule detectors

| Study | Status |
|---|---|
| Wang et al. 2025, "Mamba YOLO: A Simple Baseline for Object Detection with State Space Model", AAAI 39(8), DOI 10.1609/aaai.v39i8.32885 | Published, general (COCO) detector; not nodule-specific. Code HZAI-ZJNU/Mamba-YOLO (AGPL-3.0). |
| Song et al. 2025, "Flexible state space modelling for accurate and efficient 3D lung nodule detection" (FCMamba), Biomed Phys Eng Express 12(1), DOI 10.1088/2057-1976/ae2a37 | Published. 3D, LIDC 10-fold, CPM/FROC, replaces NMS with Hungarian Top Query Matcher; claims balanced performance across sizes. Not YOLO. |
| Teng et al. 2026, DSEM-YOLO (Mamba-based YOLOv12), BSPC, DOI 10.1016/j.bspc.2026.110850 | Published. LUNA16 + LUNA25, precision and FPS. |
| DRMNet (MICCAI 2025, LNCS 15965), DOI 10.1007/978-3-032-04978-0_15 | Domain-generalisation Mamba detector; DOI from search result, NOT checked on Crossref. |
| Mamba nodule detection + FP reduction, IEEE ICCD 2024 | Conference; DOI not checked. |

So Mamba-based nodule detectors are published (FCMamba, DSEM-YOLO). Including the generic Mamba-YOLO (AAAI 2025) as a benchmark arm is new but not a novelty claim by itself. Note: Mamba-YOLO is not in the ultralytics package and needs the separate repo (and mamba-ssm CUDA kernels).

## Q6. Licence and software facts (checked 10/12/2026)

- `ultralytics` pip package: latest 8.4.231, licence **AGPL-3.0** (GitHub ultralytics/ultralytics). Model configs shipped in the wheel: v3, v5, v6, v8, v9, v10, 11, 12, **26**, RT-DETR. **No Mamba-YOLO.** Caution: the ultralytics "yolov5" config is Ultralytics' own re-implementation (anchor-free "v5u" style head, to confirm in docs), not the original anchor-based ultralytics/yolov5 repo (also AGPL-3.0). State which one you used.
- YOLOv9 original repo WongKinYiu/yolov9: **GPL-3.0**. (YOLOv7: GPL-3.0.)
- YOLOv10 original repo THU-MIG/yolov10: **AGPL-3.0**.
- YOLOv12 original repo sunsmarterjie/yolov12: **AGPL-3.0**.
- Mamba-YOLO repo HZAI-ZJNU/Mamba-YOLO: **AGPL-3.0**.
- Implication: AGPL/GPL is fine for academic research and a public code repo, but the released code must stay under a compatible copyleft licence. Fine with "code public on submission" policy.
- Citable method papers: YOLOv9 (ECCV 2024, LNCS, DOI 10.1007/978-3-031-72751-1_1), YOLOv10 (NeurIPS 2024, DOI 10.52202/079017-3429), YOLOv12 (NeurIPS 2025, DOI 10.52202/085713-2627), Mamba YOLO (AAAI 2025). YOLOv5, YOLOv8, YOLO11, YOLO26 have no peer-reviewed paper: cite as software (Ultralytics GitHub / Zenodo software DOI if one exists, check), not arXiv.

---

## Reference table

| # | Authors | Year | Title (short) | Journal | DOI | Verified | Key finding |
|---|---|---|---|---|---|---|---|
| 1 | Aruk | 2025 | Performance evaluation of different YOLO models for lung nodule detection | Bitlis Eren Üniv. Fen Bilimleri Derg. | 10.17798/bitlisfen.1780664 | Y | v8m-v11m on LUNA16, mAP; claims first fair comparison |
| 2 | Resendiz-Ventura et al. | 2026 | Anatomical-contextual YOLOv8-YOLOv12 framework for pulmonary nodule detection in CT | Diagnostics | 10.3390/diagnostics16182976 | Y | v8-v12, 2D, anatomical context helps; no monotonic gain with version |
| 3 | Huang, Chung, Xu | 2025 | Deep learning object detection-based early detection of lung cancer | Front Med | 10.3389/fmed.2025.1567119 | Y | v5-v11 on Lung-PET-CT-Dx; v8 best |
| 4 | Sharma, Pal, Singh | 2025 | A comparative analysis of YOLO models for efficient lung tumor detection using CT images | Health Technol | 10.1007/s12553-025-00989-1 | Y (metadata); content unverified | multi-version YOLO, tumour CT |
| 5 | Chou et al. | 2026 | Inter-slice representation outweighs bounding-box supervision extent in lightweight 2.5D pulmonary nodule detection | Diagnostics | 10.3390/diagnostics16183038 | Y | YOLO11n/YOLO26n, LUNA16 CPM 0.78 (2.5D), size-stratified |
| 6 | Song et al. | 2025 | Improved YOLO-based pulmonary nodule detection with Spatial-SE attention and an aspect ratio penalty | Sensors | 10.3390/s25144245 | Y | YOLOv11 variant, mAP |
| 7 | Liu et al. | 2025 | Optimized YOLOv11 model for lung nodule detection | BSPC | 10.1016/j.bspc.2025.107830 | Y | v11 + MobileNetV4 |
| 8 | Yin et al. | 2026 | MS-YOLO11 for pulmonary nodule detection | PeerJ Comput Sci | 10.7717/peerj-cs.3473 | Y | YOLO11 + attention, LUNA16 2D |
| 9 | Lan et al. | 2026 | WTAM-YOLO: a YOLOv11-based method for pulmonary nodule detection | Sci Rep | 10.1038/s41598-026-42029-6 | Y | v11 variant |
| 10 | Tang et al. | 2025 | Lung-YOLO | BSPC | 10.1016/j.bspc.2024.106815 | Y | custom YOLO, LUNA16 mAP |
| 11 | Zhu et al. | 2025 | YOLOv8-BCD | Quant Imaging Med Surg | 10.21037/qims-2025-824 | Y | v8 variant |
| 12 | Teng et al. | 2026 | Enhanced Mamba-based YOLOv12 (DSEM-YOLO) for lung nodule detection | BSPC | 10.1016/j.bspc.2026.110850 | Y | Mamba + v12; LUNA16/LUNA25 |
| 13 | Silva et al. | 2026 | Lung nodule detection and FP reduction using multi-view and background images | Sensors | 10.3390/s26196246 | Y | YOLOv8x multi-view, CPM 0.863 |
| 14 | Guayacán et al. | 2026 | Second-order geometric representations for YOLO-based lung nodule detection | Netw Model Anal Health Inform Bioinform | 10.1007/s13721-026-00840-1 | Y | YOLO, CPM in low-data regime |
| 15 | Wang et al. | 2026 | LungDetectNet: multi-task framework | BSPC | 10.1016/j.bspc.2025.109158 | Y | MedYOLO-based 3D + attributes |
| 16 | Sobek et al. | 2024 | MedYOLO: a medical image object detection framework | J Imaging Inform Med | 10.1007/s10278-024-01138-2 | Y | 3D YOLO framework |
| 17 | Song et al. | 2025 | FCMamba: flexible state space modelling for 3D lung nodule detection | Biomed Phys Eng Express | 10.1088/2057-1976/ae2a37 | Y | Mamba 3D detector, LIDC CPM |
| 18 | Wang et al. | 2025 | Mamba YOLO | Proc AAAI | 10.1609/aaai.v39i8.32885 | Y | generic SSM YOLO |
| 19 | Wang C-Y et al. | 2024 | YOLOv9 | LNCS (ECCV) | 10.1007/978-3-031-72751-1_1 | Y | method |
| 20 | Wang A et al. | 2024 | YOLOv10 | NeurIPS | 10.52202/079017-3429 | Y | method |
| 21 | Tian et al. | 2025 | YOLOv12 | NeurIPS | 10.52202/085713-2627 | Y | method |
| 22 | Setio et al. | 2017 | LUNA16 challenge | Med Image Anal | 10.1016/j.media.2017.06.015 | Y | combining systems beats any single one |
| 23 | Jacobs et al. | 2016 | CAD of pulmonary nodules: comparative study on LIDC/IDRI | Eur Radiol | 10.1007/s00330-015-4030-7 | Y | 3 CAD systems; best 82% @3.1 FP/scan |
| 24 | Jacobs et al. | 2014 | Automatic detection of subsolid nodules | Med Image Anal | 10.1016/j.media.2013.12.001 | Y | dedicated subsolid CAD |
| 25 | Paramasamy et al. | 2025 | Validation of a commercial CAD for lung nodule detection and characterization | Eur Radiol | 10.1007/s00330-024-10969-0 | Y | GGO detection 59.5% vs solid 87.2% |
| 26 | Li et al. | 2019 | DL-CAD vs double reading | Thorac Cancer | 10.1111/1759-7714.12931 | Y | part-solid characterisation 55.5% |
| 27 | Xu et al. | 2020 | Deep learning in CT images: automated pulmonary nodule detection | Cancer Manag Res | 10.2147/CMAR.S239927 | Y | per-type sens. (full-text snippet) |
| 28 | Zheng et al. | 2021 | Multiplanar lung nodule detection | Med Phys | 10.1002/mp.14648 | Y | small-nodule sens. 93.4%; per-type (snippet) |
| 29 | Watanabe et al. | 2026 | Commercial AI vs radiologists for nodule detection | Jpn J Radiol | 10.1007/s11604-026-02029-y | Y | distinct weakness profiles AI vs readers |
| 30 | Tokur et al. | 2026 | Three commercial AI tools for incidental nodules | Front Med | 10.3389/fmed.2026.1806511 | Y | agreement in localisation; malignancy AUC differs |
| 31 | Kondrashova et al. | 2024 | AI software tools in HANSE LCS trial | Sci Rep | 10.1038/s41598-024-78568-z | Y | Lung-RADS disagreement 38% |
| 32 | Hendrix et al. | 2023 | DL detection of benign and malignant nodules in non-screening CT | Commun Med | 10.1038/s43856-023-00388-5 | Y | sens. by nodule class at 1 FP/scan |
| 33 | Liao et al. | 2019 | 3D deep leaky noisy-OR network | IEEE TNNLS | 10.1109/TNNLS.2019.2892409 | Y | end-to-end detector -> cancer |
| 34 | Ardila et al. | 2019 | End-to-end lung cancer screening with 3D DL | Nat Med | 10.1038/s41591-019-0447-x | Y | end-to-end |
| 35 | Trajanovski et al. | 2021 | Radiologist-level cancer risk assessment | Comput Med Imaging Graph | 10.1016/j.compmedimag.2021.101883 | Y | detector + risk net |
| 36 | Ciompi et al. | 2017 | Automatic nodule management with deep learning | Sci Rep | 10.1038/srep46479 | Y | nodule-type classification |
| 37 | Venkadesh et al. | 2021 | DL malignancy risk of screen-detected nodules | Radiology | 10.1148/radiol.2021204433 | Y | coordinate-driven classifier |
| 38 | Peeters et al. | 2026 | LUNA25 challenge | Radiol Artif Intell | 10.1148/ryai.260179 | Y | AI AUC 0.78 vs radiologists 0.70 |
| 39 | Zeng et al. | 2023 | No nodule left behind | Proc SPIE Med Imaging | 10.1117/12.2653633 | Y | LIDC malignancy label stratification |
| - | DRMNet (MICCAI 2025) | 2025 | Domain generalization via distributionally-regularized Mamba | LNCS 15965 | 10.1007/978-3-032-04978-0_15 | N (not checked) | Mamba detector |
| - | Tri-Reader | 2026 | multi-stage nodule annotation pipeline | arXiv 2601.19380 | - | preprint, not citable | miss overlap between 3 models |
| - | CPLOYO | 2025 | YOLOv8 + KAN | arXiv 2503.10045 | - | preprint, not citable | - |
| - | Scale-aware curriculum YOLOv11 | 2025 | - | arXiv 2510.26923 | - | preprint, not citable | - |

---

## Verdict

| Angle | Novel? | Overlap risk |
|---|---|---|
| (1) multi-version YOLO benchmark | **Not novel by itself.** At least 4 multi-version benchmarks exist (Aruk 2025 claims "first fair comparison"; Resendiz-Ventura 2026 v8-v12). | High if framed as "first comparison". Defensible gap: all prior are 2D, mAP-based, single-run, slice-level splits. Gain novelty via LUNA16 official 10-fold patient-level, FROC/CPM with bootstrap CIs, multiple seeds, and the widest version span (v5 -> YOLO26 + Mamba-YOLO). Cite Chou 2026 (2.5D YOLO11/26 CPM) and adopt whole-volume evaluation, or reviewers will flag slice-restricted inflation. |
| (2) sensitivity by type and size | **Type: novel for YOLO family** (none found). Size: already done (Chou 2026). Type analysis exists for commercial CAD (Paramasamy 2025). | Moderate. Small part-solid/GGO counts in LUNA16; texture labels are reader ratings. Report counts and CIs; consider an external set richer in subsolid nodules. |
| (3) miss overlap / confidence correlation across versions | **Novel** (no peer-reviewed study found; only a preprint and LUNA16 complementarity statement). | Low. This should be the main contribution: "are newer YOLOs failing on the same hard nodules?" plus what characteristics the shared misses have (size, type, location, juxtapleural). |
| (4) end-to-end loss + 2-8 mm offset robustness | **Novel as a quantified analysis** (no direct study found). | Low-moderate. Risk of "expected result" critique; pre-specify a ΔAUC margin; include jitter-trained classifier; use pathology-based labels (LUNA25/NLST) not LIDC suspicion. Check Venkadesh 2021 supplement for any localisation-robustness test before claiming "first". |

Overall: the paper is publishable if framed as **"error-consistency and downstream impact of YOLO versions"** (angles 3+4 main, 2 secondary, 1 as the controlled setting), not as "which YOLO is best". Lung-only, so it counts for the thesis.

### Candidate journals (verify current indexing and APC on the journal site before choosing)

| Journal | Index / model | Reason |
|---|---|---|
| Biomedical Signal Processing and Control (Elsevier) | SCIE; hybrid (subscription route, no APC) | Publishes most YOLO-nodule papers (Lung-YOLO, Optimized YOLOv11, DSEM-YOLO, LungDetectNet), so ≥5 own-journal refs are easy; no-fee route fits "no funding". |
| Journal of Imaging Informatics in Medicine (Springer, ex-J Digit Imaging) | SCIE; hybrid (no-APC route) | Published MedYOLO; welcomes benchmark/reproducibility and pipeline-impact studies with clinical framing. |
| Quantitative Imaging in Medicine and Surgery (AME) | SCIE; gold OA with APC | Publishes YOLO-nodule detection (YOLOv8-BCD, DAFNet); fast review; APC needed, so only if fee is acceptable. |
| Diagnostics (MDPI) | SCIE; gold OA with APC | Two direct predecessors (Resendiz-Ventura 2026, Chou 2026) published there, so the "extension" fits, but APC and overlap mean reviewers will compare closely. |

Fallback with no APC but lower tier: Biomedical Physics & Engineering Express (IOP; Scopus/ESCI; gold OA with APC, check waivers) published FCMamba.
