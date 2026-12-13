# Cover Letter

Dear Editors,

We submit the original article "Do Lightweight Detectors Miss the Same Lung Nodules? A Prespecified Audit of Eight YOLO Versions on Chest Computed Tomography" for consideration in the International Journal of Computer Assisted Radiology and Surgery.

In clinical pipelines, a nodule detector chooses the regions that a malignancy model later scores. A nodule the detector misses is never scored. Many studies compare YOLO versions for lung nodules, but none asks whether successive versions miss the same nodules. We trained eight YOLO versions (YOLOv5n to YOLO26n) with one fixed recipe and tested them on whole CT volumes from LIDC-IDRI ({{te_ref}} test nodules) and an external NLST set ({{nl_ref}} nodules). The endpoints, the operating point and the statistics were written in a protocol before training. The primary endpoint asks whether subsolid nodules are over-represented among nodules missed by most versions. We also measured how a downstream malignancy classifier responds to center errors of 2–8 mm. The versions shared most of their misses, almost as much as three training seeds of one version, and an ensemble recovered only part of them. The primary hypothesis was not supported, and we report this negative result in full.

The study is an audit, not a new architecture. We report a coding error in 3D linking that we found and fixed before the primary analysis. The paper fits the journal's interest in the validation of computer-assisted radiology tools. It builds on recent work in the journal on nodule detection, LIDC-IDRI annotations and model ensembles in CT.

The manuscript has {{word_total}} words in total. It is not under consideration elsewhere and has not been published. All data are public. Both authors approved the submission. We declare no competing interests and no funding.

Sincerely,

Thanh-Nghia Nguyen, PhD (corresponding author)
Faculty of Electrical and Electronics Engineering, Ho Chi Minh City University of Technology and Engineering (HCM-UTE), Ho Chi Minh City, Vietnam
nghiant@hcmute.edu.vn
