# Post hoc analyses of 28 December 2026
All analyses are descriptive and were added after the earlier results were known. Each part was written down before its own numbers were computed, unless stated. Only stored detections were used. Intervals: bootstrap by participant, 2,000 resamples.
- P. Cancer lesions: 745 annotated lesions on 633 scans of 347 NLST participants (one cancer can be annotated on several scans). Miss rate per version, Jaccard index, lesions missed by all versions, lesions recovered and lost with a newer version and with the merged detector, results per participant and per annotation source.
- Q. Description of the external and cancer cohorts.
- R. Miss rate by diameter. Added after P had shown that lesions missed by all versions were larger. Restricted to the 307 segmented lesions after inspection had shown that diameters derived from bounding boxes were not comparable. No systematic shift or flip of the annotation coordinates was found.
- S. Independent three-dimensional detector (MONAI Model Zoo, lung nodule CT detection 0.6.11, trained on LUNA16) on the external set only, every detector at one false positive per scan on that set.
- T. P without YOLOv6n.
- U. S at equal sensitivity: in each pair, the threshold of the more sensitive detector is raised until both miss the same number of nodules. Written after an internal reading had pointed out that a more sensitive detector shares fewer misses by construction.

Paths in the scripts are absolute and must be changed. Lesion identifiers in the figure code are replaced by placeholders.
