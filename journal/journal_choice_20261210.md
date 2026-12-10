# Journal choice for bài 13 (8 YOLO versions, shared misses, LIDC -> NLST501)

Date: 10/12/2026. Paper profile: about 4,000-5,000 words, 5-6 figures, multi-version detector benchmark plus failure audit (shared misses, subsolid over-representation, end-to-end and offset cost). There is no new architecture. Protocol with amendments. Code private.

Excluded by instruction: CBM (removed from SCIE), JIIM (group paper just submitted), Medical Physics, JMI, Radiology: AI, Eur Radiol, EJR, Clinical Radiology, BMEL. The J Digital Imaging successor (= JIIM) is also excluded.

Source notes. Elsevier ScienceDirect and Guide-for-Authors pages returned HTTP 403 to WebFetch, and Scimago returned 403 too. For Elsevier titles, the data come from (a) shop.elsevier.com journal pages, which were readable; (b) livewrite.app, a third-party mirror of the Elsevier Guide for Authors and "Insights" page, marked **(mirror)**; and (c) search snippets, marked **(snippet)**. Items marked **(unverified)** come from general Elsevier/publisher policy or from my own knowledge and should be checked on the live guide before submission. The JCR quartile is never read from Clarivate directly. Each quartile below names its source.

---

## 1. Biomedical Signal Processing and Control (BSPC), Elsevier, ISSN 1746-8094

| Item | Finding | Source |
|---|---|---|
| SCIE | Yes, SCIE (Engineering, Biomedical) | peeref.com/journals/1175 **(snippet)** |
| Quartile | JCR Engineering, Biomedical **Q2** (JCR 2023 per Peeref); Scimago Signal Processing **Q1** (SJR 1.336, rank 18) | peeref **(snippet)**; scimagojr category page **(snippet)**. JCR 2025 quartile **unverified**. With IF 5.7 it is probably Q1/Q2 in Eng. Biomed. |
| IF | **5.7** (5-year 5.6) | https://shop.elsevier.com/journals/biomedical-signal-processing-and-control/1746-8094 (read) |
| Model / APC | Hybrid. **Subscription route has no publication fee.** Gold OA APC is USD 2,980 (mirror) or USD 3,470 (snippet of the Elsevier page). | livewrite.app/journals/biomedical-signal-processing-and-control **(mirror)**; sciencedirect open-access-options **(snippet)** |
| Scope fit | The shop page says the journal welcomes "experimental studies, clinical investigations, prototype systems, and **benchmark or dataset papers**". This fits a multi-version benchmark well. Precedent papers: multi-YOLO comparisons in BSPC (wrist 2024, brain MRI 2026). | shop.elsevier.com (read); Crossref |
| Article type / limits | Full Paper about **5,000 words**. Abstract under 250 words, standalone (unstructured). 1-7 keywords. **Highlights 3-5 bullets (85 characters or fewer), separate editable file.** Numbered sections. Figures as separate files. No figure or reference cap stated for Full Papers. Numbered references in square brackets. | (mirror) |
| Review model | Probably single-anonymized | **(unverified)**: could not open the guide; check it |
| Required files | Manuscript, highlights, figures, declaration of competing interest (Elsevier form), CRediT statement. Graphical abstract optional/encouraged. | (mirror) + Elsevier standard **(unverified)** |
| Data/code | Elsevier research-data policy: a data availability statement is required ("data will be made available on request" or a link). Private code is allowed if stated. | Elsevier standard **(unverified)** |
| AI disclosure | AI use in the research design/methods must be described reproducibly in Methods. Elsevier needs a "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process" section before the references if GenAI was used for writing. | (mirror); Elsevier standard **(unverified)** |
| Time | About **10 days to first decision**, 66 days to decision after review, 203 days to acceptance | (mirror of the Elsevier Insights page) |
| Own-journal literature | Very dense. More than 15 lung-nodule detection papers in 2023-2026, many YOLO-based (Section 9). Meeting the 5-citation rule is easy. | Crossref |

## 2. Computerized Medical Imaging and Graphics (CMIG), Elsevier, ISSN 0895-6111 (added candidate)

| Item | Finding | Source |
|---|---|---|
| SCIE / quartile | SCIE; JCR **Q1** Radiology, Nuclear Medicine & Medical Imaging and Q1 Engineering, Biomedical (JCR 2024) | peeref.com/journals/2001 **(snippet)**; JCR 2025 **unverified** |
| IF | **5.5** (5-year 6.2) | https://shop.elsevier.com/journals/computerized-medical-imaging-and-graphics/0895-6111 (read) |
| Model / APC | Hybrid. Subscription route is free. OA APC USD 3,190. | livewrite.app/journals/computerized-medical-imaging-and-graphics **(mirror)** |
| Scope fit | "Emphasizes **algorithmic advances, novel methodologies** and clinically oriented applications". A benchmark/audit with no new method is a **desk-reject risk**. | shop.elsevier.com (read) |
| Limits | Abstract 250 words or fewer. 1-7 keywords. Highlights 3-5. No word or figure cap stated. References are **name-year, alphabetical** (different from BSPC). | (mirror) |
| Review model | Not stated | **(unverified)** |
| Required files / AI | Highlights. GenAI declaration before references if used. Elsevier competing-interest and CRediT. | (mirror) + Elsevier standard |
| Time | About 3 days to first decision (desk), 70 days to decision after review, 145 days to acceptance | (mirror) |
| Own-journal literature | Thin for nodule detection. Crossref finds only 61 hits for "lung nodule detection YOLO" since 2023, mostly classification/segmentation. | Crossref |

## 3. Quantitative Imaging in Medicine and Surgery (QIMS), AME, ISSN 2223-4292

| Item | Finding | Source |
|---|---|---|
| SCIE / quartile | SCIE, Radiology, Nuclear Medicine & Medical Imaging; JCR **Q2** (JCR 2023: JIF rank 80/217) | wos-journal.info, peeref, letpub **(snippet)**; 2025 quartile **unverified** |
| IF | **2.8** (2025 citation year); 2025 CiteScore 3.9 (rank 139/361) | https://qims.amegroups.org/ homepage announcement (read) |
| Model / APC | **Fully OA, no subscription route.** APC **USD 1,900** (valid to 31/12/2026). **Half or full waiver can be requested at initial submission** for authors with limited funding. | https://qims.amegroups.org/pages/view/article-processing-charges (read) |
| Limits | Original Article: **no word limit** (state the word count). Structured abstract (Background/Methods/Results/Conclusions), **200-500 words**. No figure limit (10 "sufficient"). No reference limit. | https://qims.amegroups.org/pages/view/guidelines-for-authors (read) |
| Review model | **Double-blind**, at least 2 reviewers, plus a statistical reviewer if needed | https://qims.amegroups.org/pages/view/peer-review-process (read) |
| Required files | Title page (running title 60 characters or fewer, word/figure/table counts). Anonymized manuscript. Separate figures/tables. **Reporting checklist** (STARD/TRIPOD; CLAIM is not listed but is accepted in practice **(unverified)**). ICMJE COI form for **every author**. Data Sharing Statement form if data are not public (NLST via CDAS is restricted, so needed). | guidelines page (read) |
| AI disclosure | 5W1H disclosure (why, when, where, tool+version, who verified, how incl. prompts). AI cannot be an author. | guidelines page (read) |
| Time | First editorial decision in 3-5 days; external review 1-2 months | peer-review page (read) |
| Own-journal literature | Moderate: DAFNet YOLO 2026, ghost-module lightweight 2023, slice-thickness AI detection 2026, collaborative hybrid detection 2026 (DOIs verified) | Crossref |

## 4. Diagnostics, MDPI, ISSN 2075-4418

| Item | Finding | Source |
|---|---|---|
| SCIE / quartile | SCIE; JCR **Q1**, Medicine, General & Internal (as stated by MDPI) | https://www.mdpi.com/journal/diagnostics (read) |
| IF | **3.8** (year not stated on the page); CiteScore 6.9 | journal home/stats pages (read) |
| Model / APC | **Fully OA, no free route.** APC **CHF 2,600**. IOAP or society discounts only. | https://www.mdpi.com/journal/diagnostics/apc (read) |
| Limits | Article: no word, figure or reference limit. Structured abstract of about 250 words (Background/Objectives, Methods, Results, Conclusions). 3-10 keywords. | https://www.mdpi.com/journal/diagnostics/instructions (read) |
| Review model | **Single-blind**, at least 2 reports. Optional open review. | instructions (read) |
| Required sections | Author Contributions, Funding, IRB Statement, Informed Consent, **Data Availability Statement (mandatory)**, Conflicts of Interest. No highlights. | instructions (read) |
| AI disclosure | Substantive GenAI use is described in Methods plus a fixed Acknowledgments statement. Grammar-only editing need not be declared. | instructions (read) |
| Time | **About 21 days** to first decision (median 20.4 d, H1 2026); 3 days acceptance-to-publication | journal page (read) |
| Note | Hosts the closest prior work (Chou 2026, YOLO11n/26n on LUNA16) and a 2026 YOLOv11 curriculum-learning nodule paper (10.3390/diagnostics16101441). Fit is good, but the APC is high and MDPI carries a reputational risk with some committees. | Crossref |

## 5. Physica Medica (European Journal of Medical Physics), Elsevier/EFOMP, ISSN 1120-1797

| Item | Finding | Source |
|---|---|---|
| SCIE / quartile | SCIE, Radiology, Nuclear Medicine & Medical Imaging (JIF 2.7); JCR quartile probably **Q2/Q3** | wos-journal.info **(snippet)**; quartile **unverified** |
| IF | **2.7** (5-year 3.3) | https://shop.elsevier.com/journals/physica-medica/1120-1797 (read) |
| Model / APC | Hybrid OA. Subscription route free. APC about USD 2,780 (OpenAlex estimate) | journalmetrics.org **(snippet)**; **(unverified)** |
| Limits / files | Guide not reachable. Elsevier standard: highlights, GenAI declaration, competing interest, CRediT. | **(unverified)** |
| Review / time | Not found | **(unverified)** |
| Fit | Medical-physics focus. Nodule papers there are mostly phantom/CAD-validation work (e.g., 10.1016/j.ejmp.2024.103344, absolute-ground-truth CAD validation). An 8-YOLO benchmark is marginal for its readers. | Crossref |

## 6. European Journal of Radiology Artificial Intelligence (EJR-AI), Elsevier, ISSN 3050-5771

| Item | Finding | Source |
|---|---|---|
| SCIE | **No, not SCIE yet** (launched 2025; Crossref lists only 15 items for the title so far). It cannot have a JIF. | Crossref journal search; AuntMinnie Europe launch article **(snippet)** |
| Model / APC | Fully OA. APC waiver for all authors **until 30/08/2026 (expired)**. Current APC not found. | AuntMinnie Europe **(snippet)** |
| Scope | Original research only. Accepts on "methodological quality regardless of novelty/trendiness", which would suit an audit. | Elsevier ECR 2025 page **(snippet)** |
| Verdict | **Ineligible** (not SCIE; thesis/committee needs SCIE) |  |

## 7. Physics in Medicine & Biology (PMB), IOP/IPEM, ISSN 0031-9155 (added candidate)

| Item | Finding | Source |
|---|---|---|
| SCIE / quartile | SCIE; IF **3.4** (2024); quartile Q1/Q2 (Radiology / Eng. Biomed.) | Wikipedia **(snippet)**; quartile **unverified** |
| Model / APC | Hybrid. **Subscription free.** OA APC GBP 2,410 / USD 3,325 (Group B countries USD 675, Group A free; Vietnam's group **unverified**) | https://publishingsupport.iopscience.iop.org/journals/physics-in-medicine-biology/about-physics-medicine-biology/ (read) |
| Limits | Research paper up to 10,000 words and 12 figures. Abstract 300 words or fewer. | about page (read); IOP author guide (read) |
| Review model | **Single- or double-anonymous, author's choice** | about page (read) |
| Time | First decision on average **35 days**; acceptance under 120 days | about page (read) |
| Fit | Wants physics/analysis methods. "Predominantly clinical" papers are unsuitable. A pure detector benchmark without physics content is at risk. | about page (read) |

---

## 8. Comparison

| Journal | SCIE | Q (source) | IF | Free route | Fit for benchmark/audit | First decision |
|---|---|---|---|---|---|---|
| **BSPC** | yes | Q1 SJR; JCR Q2 (2023) | 5.7 | **yes (subscription)** | **High**: benchmark papers explicitly welcome; dense YOLO-nodule literature | ~10 d |
| QIMS | yes | JCR Q2 | 2.8 | waiver request only (USD 1,900) | High (clinical-imaging readers, subsolid angle valued) | 3-5 d desk; 1-2 mo review |
| CMIG | yes | JCR Q1 | 5.5 | yes | Medium-low (wants novel methods) | ~3 d desk; ~70 d |
| PMB | yes | Q1/Q2 (unverified) | 3.4 | yes | Medium-low (wants physics) | ~35 d |
| Diagnostics | yes | JCR Q1 (Gen. Int. Med.) | 3.8 | **no** (CHF 2,600) | High | ~21 d |
| Physica Medica | yes | Q2/Q3 (unverified) | 2.7 | yes | Low-medium | n/a |
| EJR-AI | **no** | none | none | waiver expired | Good scope, ineligible | n/a |

## 9. Top choice BSPC: own-journal papers 2023-2026 (all DOIs checked on api.crossref.org/works/<DOI>; title, journal and year match)

1. Liu Z, et al. Optimized YOLOv11 model for lung nodule detection. *Biomed Signal Process Control* 2025;107:107830. doi:10.1016/j.bspc.2025.107830
2. Tang C, et al. Lung-YOLO: Multiscale feature fusion attention and cross-layer aggregation for lung nodule detection. *Biomed Signal Process Control* 2025;99:106815. doi:10.1016/j.bspc.2024.106815
3. Wu X, et al. YOLO-MSRF for lung nodule detection. *Biomed Signal Process Control* 2024;94:106318. doi:10.1016/j.bspc.2024.106318
4. Meng L, et al. LNDCNN: A lung nodule detection model based on improved YOLOv7. *Biomed Signal Process Control* 2026;112:108754. doi:10.1016/j.bspc.2025.108754
5. Teng J, et al. An enhanced Mamba-based YOLOv12 model featuring dual-stage sparse attention and enhanced interlayer feature correlation for automated lung nodule detection in CT images. *Biomed Signal Process Control* 2026;125:110850. doi:10.1016/j.bspc.2026.110850
6. Han L, et al. FMCS_YOLOV8m: A double-dimension anchor-free pulmonary nodule detection method that fuses multi-scale features. *Biomed Signal Process Control* 2026;118:109797. doi:10.1016/j.bspc.2026.109797
7. Wang S, et al. Controlling false-positives in automatic lung nodule detection by adding 3D cuboid attention to a convolutional neural network. *Biomed Signal Process Control* 2023;85:104946. doi:10.1016/j.bspc.2023.104946
8. Yang D, et al. CCPB-fusion: a multi-model collaborative bounding box fusion framework for lung nodule detection in CT images. *Biomed Signal Process Control* 2026;127:111224. doi:10.1016/j.bspc.2026.111224 (multi-model fusion, which is relevant to the shared-miss argument: fusion cannot recover shared misses)

Extra BSPC precedents for multi-version YOLO comparison papers (useful in the cover letter):
- Ahmed A, et al. Enhancing wrist abnormality detection with YOLO: Analysis of state-of-the-art single-stage detection models. 2024;93:106144. doi:10.1016/j.bspc.2024.106144
- Hammad M, et al. Brain tumor detection in MRI using YOLO architectures. 2026;127:111242. doi:10.1016/j.bspc.2026.111242
- Wang Y, et al. Boosting lung nodule detection by reconstruction-based data augmentation. 2026;126:110992. doi:10.1016/j.bspc.2026.110992

Backup (QIMS) own-journal DOIs, verified: 10.21037/qims-2026-1-0050 (DAFNet YOLO, 2026); 10.21037/qims-21-1182 (lightweight ghost-module detection, 2023); 10.21037/qims-2026-0799 (collaborative hybrid detection, 2026); 10.21037/qims-2026-0880 (slice-thickness reduction and AI nodule detection, 2026).

Only the titles were checked. Cite each paper for what its title/abstract supports. Abstracts are still to be read.

## 10. Ranked recommendation

1. **Biomedical Signal Processing and Control (top choice).** SCIE, IF 5.7, Q1 (SJR) / Q2-or-better (JCR), free subscription route, explicitly welcomes benchmark papers. Its own pages carry many YOLO lung-nodule papers, and the paper's framing ("version upgrades do not fix the same subsolid misses") directly answers that literature. The ~5,000-word Full Paper limit matches. Needs: highlights (3-5, 85 characters or fewer), unstructured abstract under 250 words, numbered refs, GenAI declaration, data statement ("code available on reasonable request"). Risk: a high-volume journal with a fast desk screen. The cover letter must stress the failure-audit novelty, not ranking.
2. **Quantitative Imaging in Medicine and Surgery (fallback 1).** SCIE Q2, IF 2.8, double-blind, clinical-imaging readers who value the subsolid finding. APC USD 1,900, so **request a full waiver at submission** (no-funding policy). Needs the structured 200-500-word abstract, reporting checklist, ICMJE forms per author, and a Data Sharing Statement form (NLST is restricted).
3. **Computerized Medical Imaging and Graphics (fallback 2, stretch).** Q1, IF 5.5, free route. High desk-reject risk because it wants methodological novelty, and it uses name-year references.
4. **Physics in Medicine & Biology.** Free route, author-choice double-anonymous review, but the physics-oriented scope is a poor fit.
5. **Diagnostics.** Fast and good fit, but CHF 2,600 with no free route. Use only if the advisor accepts paying.
6. **Physica Medica.** Free route but weak fit and a lower quartile.
7. EJR-AI is not eligible (not SCIE).

Before submission: open the BSPC Guide for Authors in a browser to confirm the review model, graphical-abstract status and current APC (items marked unverified above), and confirm the JCR 2025 quartile in Clarivate.

## CMPB check (10/12/2026)

**Journal:** Computer Methods and Programs in Biomedicine (Elsevier), ISSN 0169-2607, e-ISSN 1872-7565. Do not confuse it with the sister title *CMPB Update* (ISSN 2666-9900), which is gold OA with an APC and has much weaker metrics.

Elsevier pages (Guide for Authors, Aims & scope, Insights, OA options) all returned HTTP 403 to the fetcher. Items marked "(snippet)" come only from search-result text of those pages or from third-party sites. The guide must be opened in a browser before submission.

| Item | Finding | Source |
|---|---|---|
| SCIE | Yes. Long-standing SCIE title with JIF categories Computer Science, Interdisciplinary Applications / Theory & Methods; Engineering, Biomedical; Medical Informatics (snippet). Confirm in Clarivate MJL. | ivySCI listing, journalmetrics.org (snippet) |
| JIF | **6.4 (JCR 2025, released 2026); 5-year 6.2.** History: 4.8 (2024), 4.9 (2023), 6.1 (2022). | shop.elsevier.com journal page (fetched); bioxbio.com (fetched) |
| JCR quartile | Q1 (Computer Science, Interdisciplinary Applications) (snippet). Quartiles in Engineering, Biomedical and Medical Informatics not confirmed. | ivySCI title, journalmetrics.org (snippet) |
| Scimago | SJR 2024 = 1.130, **Q1** in Computer Science Applications, Health Informatics and Software (snippet) | dijital.selcuk.edu.tr, scijournal (snippet); scimagojr.com returned 403 |
| Publishing model | **Hybrid**: subscription journal with optional paid OA. The standard subscription route has no APC (Elsevier hybrid default; MPDL record "hybrid OA"). | MPDL OA record (snippet); shop.elsevier.com |
| APC (OA only) | **USD 3,320** excl. tax (ScienceDirect journal page, snippet). An older Insights snapshot showed USD 3,180. Not needed if we take the subscription route. | sciencedirect.com (snippet) |
| Article types | Original research manuscript, Review article, Letter to the Editor | scraiber.com (third-party) |
| Word / ref / figure limits | Original research: **body ≤3,500 words** ("Articles should not normally exceed 3500 words excluding abstract of 350 words"); **≤50 references**; no display-item limit stated. Review: 4,000 words. Letter: 1,500 words, 5 refs, 1 display item. | Guide-for-authors snippet + scraiber.com |
| Abstract | **Structured, ≤350 words**: Background and Objective(s) / Methods / Results / Conclusions. Minimize abbreviations and cite no references. | Guide-for-authors snippet |
| Highlights | 3-5 bullets, **≤85 characters each incl. spaces**. The guide says "encouraged", but the EM submission sample lists Highlights as a mandatory upload, so provide them. | Guide snippet; Enago CMPB submission sample |
| Graphical abstract | Not confirmed for CMPB. The Elsevier default is optional/encouraged. Make one anyway (pipeline figure). | unverified |
| Review model | **Single-anonymized**. The editor screens first, then a minimum of two reviewers. No double-blind option, so the manuscript need not be anonymized. | Guide-for-authors snippet; sciscribe.dev |
| Data / code | Elsevier research-data policy applies: a data availability statement is required at submission. CMPB-specific code-sharing wording was not retrieved. Its software-oriented scope means reviewers often ask for code; "code on GitHub at acceptance" fits our repo policy. | unverified for CMPB specifics |
| Generative AI | Elsevier GenAI policy: a "Declaration of generative AI and AI-assisted technologies in the writing process" section before the references (tool, purpose, authors take responsibility). AI used in the research itself belongs in Methods. | elsevier.com GenAI policy (snippet) |
| Speed | Insights: **20 d to first decision** (includes desk decisions), 77 d to decision after review, 141 d to acceptance, 4 d acceptance to online (snippet). Elsevier Journal Finder: 40 d first decision. PubMed median 150-152 d submission to acceptance. | ScienceDirect Insights (snippet); manusights; gradsummit; journalmetrics |

**Aims & scope (quoted):** "Computer Methods and Programs in Biomedicine covers computing methodology and software systems derived from computing science for implementation in all aspects of biomedical research and medical practice." The stated aims: "To encourage the development of formal computing methods, and their application in biomedical research and medical practice" and to "stimulate basic research into application software design; to report the state of research of biomedical information processing projects".
-> The scope does **not** explicitly exclude evaluation/benchmark/audit studies. "Report the state of research of biomedical information processing projects" can cover a systematic failure audit. However, no sentence explicitly welcomes benchmarks, unlike BSPC. The emphasis is on "computing methodology and software", so the cover letter must present the audit protocol (shared-miss analysis, offset-robustness harness, end-to-end cost) as a reusable *computing method/software tool*, not as a ranking of YOLO versions. CMPB has published design-choice / evaluation papers (Kusters 2025 and Guo 2023 below), which are usable precedents.

**CMPB own-journal papers 2023-2026 (each DOI checked on api.crossref.org/works/<DOI>; title, container-title "Computer Methods and Programs in Biomedicine" and year match):**

1. Guo Q, et al. The Gap in the Thickness: Estimating Effectiveness of Pulmonary Nodule Detection in Thick- and Thin-Section CT Images with 3D Deep Neural Networks. *Comput Methods Programs Biomed* 2023;229:107290. doi:10.1016/j.cmpb.2022.107290 (detector **evaluation** study, closest precedent)
2. Nguyen T, et al. MANet: Multi-branch attention auxiliary learning for lung nodule detection and segmentation. 2023;241:107748. doi:10.1016/j.cmpb.2023.107748
3. Huang Y, et al. An improved 3-D attention CNN with hybrid loss and feature fusion for pulmonary nodule classification. 2023;229:107278. doi:10.1016/j.cmpb.2022.107278
4. Liu J, et al. Lung nodule classification using radiomics model trained on degraded SDCT images. 2024;257:108474. doi:10.1016/j.cmpb.2024.108474
5. Tu S, et al. MUSIOMICS: A multi-region radiomics framework that outperforms single-region analysis in classifying malignant pulmonary nodules. 2026;281:109369. doi:10.1016/j.cmpb.2026.109369
6. Cai R, et al. Pulmonary nodule growth prediction with anisotropic reaction-diffusion. 2026;284:109443. doi:10.1016/j.cmpb.2026.109443
7. Baldini C, et al. Improving real-time detection of laryngeal lesions in endoscopic images using a decoupled super-resolution enhanced YOLO. 2025;260:108539. doi:10.1016/j.cmpb.2024.108539 (YOLO in CMPB)
8. Kusters C, et al. Designing a Computer-Aided Detection system for Barrett's neoplasia: Insights in architectural choices, training strategies and inference approaches. 2025;269:108891. doi:10.1016/j.cmpb.2025.108891 (CAD design/evaluation precedent with no new architecture)

Extra (outside the year window; Crossref issued 2027, vol 289): Weishaupt H, et al. Morphometry-based detection of deep learning faults in glomerular segmentation. doi:10.1016/j.cmpb.2026.109692. It is a failure-audit precedent if a 2027 volume citation is acceptable.

Observation: Crossref journal-filtered searches found **no YOLO lung-nodule detection paper in CMPB 2023-2026** (BSPC has 6+). The nodule literature in CMPB is thinner and skewed toward classification and radiomics. That makes the fit weaker than BSPC, but also means less direct competition.

Fit risks for paper 13: (a) the **3,500-word body limit** is tight for 8 detectors x 2 test sets x 4 secondary analyses, so most strata tables would have to go to the supplement; (b) the ≤50-reference cap is fine; (c) the computing-method emphasis creates desk-reject risk for a "failure audit"; (d) single-anonymized review means no blinding work.

**Verdict vs QIMS:**
1. CMPB is stronger on metrics (JIF 6.4, Q1 JCR/SJR vs QIMS JIF ~2.8, Q2) and costs nothing via the subscription route, whereas QIMS needs USD 1,900 or a waiver request.
2. QIMS fits the clinical subsolid-miss message and an audit design better; CMPB wants a "computing method", caps the body at 3,500 words, and has no recent YOLO lung-nodule papers to anchor reviewers.
3. Recommendation: try CMPB before QIMS (free, higher tier, fast 20-40 d first decision) if the manuscript is framed as a reusable audit protocol/tool and trimmed to 3,500 words; keep QIMS (with waiver request) as the next fallback. BSPC remains the first choice.

---

## Alternatives check (10/12/2026, BSPC and CMPB excluded: breast papers pending there)

Scope of this check: IJCARS, QIMS, and Medical Engineering & Physics (MEP). **PMB is excluded because the group already had a desk reject there** (coordinator update, 10/12). Springer pages (link.springer.com/journal/11548/*) return a JavaScript challenge to WebFetch and curl, so the IJCARS guide items come from search snippets, marked **(snippet)**. Clarivate JCR was not opened directly. Quartiles come from Peeref's "JCR 2026" profile (= JCR 2025 data, released 2026). JIF values come from bioxbio "2025 (2026 update)" unless the publisher states them.

### A. International Journal of Computer Assisted Radiology and Surgery (IJCARS), Springer / CARS society, ISSN 1861-6410 (print), 1861-6429 (online)

| Item | Finding | Source |
|---|---|---|
| SCIE | Yes, SCIE (not SSCI) | https://www.peeref.com/journals/8553 (read) |
| JIF | **2.8 (JIF 2025)**. History: 2.3 (2024), 2.3 (2023), 3.0 (2022). The Springer page still shows "2.3 (2024)" **(snippet)**. | https://www.bioxbio.com/journal/INT-J-COMPUT-ASS-RAD (read) |
| JCR quartile | **Surgery Q1; Radiology, Nuclear Medicine & Medical Imaging Q2; Engineering, Biomedical Q3** (JCR 2026 release) | peeref.com/journals/8553 (read); LetPub gives the same pattern **(snippet)** |
| Publishing model | **Hybrid** (Springer Open Choice). **The subscription route has no APC.** | OpenAlex source s181408163 and Univ. Pisa list "hybrid" **(snippet)** |
| APC (OA only) | About **USD 4,390** (OpenAlex estimate, **unverified** on Springer). No journal-specific waiver for hybrid OA; Springer Nature hybrid waivers do not normally apply. This does not matter on the subscription route. | OpenAlex **(snippet)** |
| Article types | Original articles, review articles, short communications, editorials, letters to the editor. A separate category, "Innovative Clinical Investigations" (ICI), covers how IT tools are embedded into clinical practice. | Springer submission guidelines **(snippet)**; https://cars-int.org/cars-journal/journal-of-cars/ (read) |
| Length limits | Original article: **recommended 3,000-5,000 words *including* abstract, references, title page, figure captions and tables**. Short communication: 1,500-3,000 words. No separate figure or reference cap was found. An IPCAI call cites "max 12 pages" for IJCARS-format papers. | Springer submission guidelines **(snippet)**; IPCAI 2023/2025 calls **(snippet)** |
| Abstract | **Structured: Purpose / Methods / Results / Conclusion**, about 200-300 words in the current guide. IPCAI calls cite 250 words or fewer. | Springer guide **(snippet)**; IPCAI 2023 call **(snippet)** |
| Review model | **Unverified.** A SciSpace template page says "double-anonymous"; the MICCAI special issues were double-blind and IPCAI 2024 was single-blind. Prepare an anonymized manuscript plus a separate title page to be safe. | scispace.com IJCARS template **(snippet)**; IJCARS IPCAI 2024 editorial 10.1007/s11548-024-03198-9 **(snippet)** |
| Required files | Springer standard **(unverified for IJCARS)**: title page, manuscript, separate figures, statements on competing interests, ethics (public data), data availability, and an AI-use statement in Methods if applicable. Submission is via Editorial Manager (www.editorialmanager.com/cars). | cars-int.org (read); Springer standard |
| Time to first decision | Springer journal page: **median 7 days submission to first decision** **(snippet)**. LetPub: review 6-12 weeks, "slow" (peeref, read). | springer.com/11548 **(snippet)**; peeref (read) |
| Scope for evaluation/audit | Topic list includes **"CAD for breast, prostate, chest, colon, skeletal, liver, brain, and vascular imaging"** and **"Methods of validation and verification"**. CARS also says the journal publishes "providers' experiences, patient outcomes, economic and ethical considerations, and **scientific/medical validation results**." | springer.com/journal/11548/aims-and-scope **(snippet)**; cars-int.org (read) |

Fit: good. Chest CAD and validation are named in the scope. Main risk: the **5,000-word cap includes references and captions**, so the paper must be cut from about 5,000 body words to about 3,800 body words plus references, with secondary strata moved to the supplement. The surgery/intervention orientation means a CT-screening detector audit is not core, but chest CAD is listed.

### B. Quantitative Imaging in Medicine and Surgery (QIMS), AME, ISSN 2223-4292 (update to Section 3)

| Item | Finding | Source |
|---|---|---|
| SCIE | Yes, SCIE | peeref.com/journals/10437 (read) |
| JIF | **2.8 (2025 citation year)** | https://qims.amegroups.org/announcement/view/10127 (read) |
| JCR quartile | **Radiology, Nuclear Medicine & Medical Imaging Q2** (JCR 2026 release). The AME announcement does not name the quartile. | peeref.com/journals/10437 (read) |
| Model / APC / waiver | Fully OA, **no subscription route**. **USD 1,900**. Half or full waiver can be requested at initial submission. | Section 3 above (APC page read) |
| Article type / limits | Original Article: no word limit. Structured abstract (Background/Methods/Results/Conclusions), 200-500 words. About 10 figures "sufficient". No reference cap. | Section 3 (guidelines read) |
| Review model | Double-blind, at least 2 reviewers, plus a statistical reviewer if needed | Section 3 (peer-review page read) |
| Required files | Title page, anonymized manuscript, separate figures and tables, reporting checklist, ICMJE COI form per author, Data Sharing Statement form (NLST is restricted) | Section 3 (read) |
| Time | First editorial decision in 3-5 days; review 1-2 months | Section 3 (read) |
| Scope for evaluation/audit | No sentence names AI, CAD or evaluation studies. Closest: it publishes "papers on medical physics, **image processing**, or biological studies which have apparent clinical relevance", "encourages authors to look at the medical images from a **quantitative angle**", and "also publishes important topics on imaging-based epidemiology, and **debates on research methodology**." | https://qims.amegroups.org/about (read) |

### C. Medical Engineering & Physics (MEP), IPEM, ISSN 1350-4533 (added candidate)

Publisher note: the IOP support site now lists MEP as "published by IOP Publishing on behalf of IPEM". The Elsevier shop page and an IPEM page still show Elsevier. Before submission, check which submission system is live.

| Item | Finding | Source |
|---|---|---|
| SCIE | Yes, SCIE | peeref.com/journals/5787 (read) |
| JIF | **2.4 (JIF 2025)**; 2.3 (2024). 5-year IF 2.5. | bioxbio MED-ENG-PHYS (read); https://shop.elsevier.com/journals/medical-engineering-and-physics/1350-4533 (read) |
| JCR quartile | **Engineering, Biomedical Q3** (only category) | peeref.com/journals/5787 (read) |
| Model / APC | **Hybrid. The subscription route is free.** Gold OA APC GBP 2,935 / USD 3,670. Group B countries USD 675, Group A free (Vietnam's group unverified). IPEM members get a 25% discount. | https://publishingsupport.iopscience.iop.org/journals/medical-engineering-physics/about-medical-engineering-physics/ (read) |
| Article type / limits | Original research ≤10,000 words (excluding abstract, captions, references), ≤12 figures. Notes ≤3,500 words. Letters ≤2,000 words / 5 figures. | IOP about page (read) |
| Abstract | Length/format not stated on the page (**unverified**) | - |
| Review model | Single- or double-anonymous, **author's choice** | IOP about page (read) |
| Required files | Not listed on the page. IOP standard (**unverified**): manuscript, figures, data availability statement, competing interests. | - |
| Time | First decision not stated. "Accept articles in under 120 days." | IOP about page (read) |
| Scope for evaluation/audit | "provides a forum for the publication of the latest developments in biomedical engineering ... applying physics and engineering principles to medical devices and technology, with the ultimate aim of producing improvements in the quality of health care." "Topics covered include biomechanics, biomaterials, mechanobiology, rehabilitation engineering" and biomedical signal processing. **Imaging, image analysis, AI and CAD are not mentioned.** | shop.elsevier.com (read); IOP about page (read) |

Fit: **poor**. The scope is devices, biomechanics and signal processing; a CT detector audit is off-scope. It also has the lowest quartile (Q3). Not recommended.

### D. PMB

Excluded: the group had an earlier desk reject there.

### E. Comparison

| Journal | SCIE | JIF 2025 | JCR Q (best) | Free route | Scope names CAD/validation | Length fit | First decision |
|---|---|---|---|---|---|---|---|
| **IJCARS** | yes | 2.8 | Q1 Surgery / Q2 Radiology / Q3 BME | **yes** | **yes (chest CAD, validation)** | tight (≤5,000 incl. refs) | ~7 d median |
| QIMS | yes | 2.8 | Q2 Radiology | waiver request only (USD 1,900) | indirect (image processing, methodology) | no limit | 3-5 d desk |
| MEP | yes | 2.4 | Q3 BME | yes | no | ample | n/a |

### F. Best fit = IJCARS: own-journal papers 2023-2026

Each was checked on https://api.crossref.org/works/<DOI> on 10/12/2026: title, container-title "International Journal of Computer Assisted Radiology and Surgery" and year all match. All are journal articles, not preprints.

1. Hirsch et al. Lung nodule detection and segmentation in chest CT from model-generated supervision. *Int J CARS* 2026 (online 04/12/2026, no volume yet). doi:10.1007/s11548-026-03818-6 (closest: CT nodule detection)
2. Hanaoka et al. Detection of pulmonary nodules in chest radiographs: novel cost function for effective network training with purely synthesized datasets. *Int J CARS* 2024;19(10):1991-2000. doi:10.1007/s11548-024-03227-7
3. Urata et al. Generation of chest CT pulmonary nodule images by latent diffusion models using the LIDC-IDRI dataset. *Int J CARS* 2026;21(11):2295-2300. doi:10.1007/s11548-026-03754-5 (uses LIDC-IDRI)
4. Nagao et al. Visual question answering-based image-finding generation for pulmonary nodules on chest CT from structured annotations. *Int J CARS* 2026;21(9):1981-1987. doi:10.1007/s11548-026-03608-0
5. Zhan et al. A semantic fidelity interpretable-assisted decision model for lung nodule classification. *Int J CARS* 2024;19(4):625-633 (online 2023). doi:10.1007/s11548-023-03043-5
6. Rikhari et al. Improving lung nodule segmentation in thoracic CT scans through the ensemble of 3D U-Net models. *Int J CARS* 2024;19(10):2089-2099. doi:10.1007/s11548-024-03222-y (ensemble angle, which relates to shared misses)
7. Wang et al. Multi-scale dense selective network based on border modeling for lung nodule segmentation. *Int J CARS* 2023;18(5):845-853. doi:10.1007/s11548-022-02817-7
8. Olesinski et al. Annotation-efficient deep learning detection and measurement of mediastinal lymph nodes in CT. *Int J CARS* 2026;21(1):103-113 (online 2025). doi:10.1007/s11548-025-03513-y (CT lesion detector)

Observation: IJCARS has **no YOLO lung-nodule paper and no multi-detector benchmark in 2023-2026** (Crossref ISSN-filtered search: 14 hits for "lung nodule" since 2023, mostly segmentation/classification). Citation precedents are thinner than in BSPC/QIMS, and our paper would be the first detector failure audit there. Only first authors and titles were verified; read the abstracts before citing each paper for a specific claim.

### G. Ranked recommendation (among these alternatives)

1. **IJCARS.** SCIE, JIF 2.8, Q1 Surgery / Q2 Radiology, free subscription route, and its scope explicitly lists chest CAD and "methods of validation and verification", which is the best scope match for a detector audit with no new architecture. Fast desk decision (~7 d). Cost: cut to ≤5,000 words *including* references and captions, write a structured Purpose/Methods/Results/Conclusion abstract, and anonymize as a precaution. Confirm the review model and abstract length on the live Springer guide in a browser.
2. **QIMS.** Same JIF (2.8, Q2), the best clinical readership for the subsolid-miss message, no word limit, double-blind, and denser nodule-AI literature. But it is fully OA at USD 1,900, so it is viable only with a full waiver granted at submission (no-funding rule).
3. **MEP.** SCIE but Q3 (JIF 2.4), and the scope (devices, biomechanics, signal processing) does not cover imaging CAD. Not recommended.
4. PMB: excluded (earlier group desk reject).
