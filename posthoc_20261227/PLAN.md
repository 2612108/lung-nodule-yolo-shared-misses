# Post hoc analyses of 27 December 2026
The plan was written before these numbers were computed, with all earlier results known. All analyses are descriptive. Threshold: one false positive per scan on the validation set, unless stated. Intervals: bootstrap by patient.
- A. Mean Jaccard index of the 28 pairs of versions with 95% CI: LIDC-IDRI; NLST with at least two readers; at least three readers; at least three readers and 6 mm.
- B. Overlap between versions (same seed) minus overlap between seeds (same version).
- C. A at two and four false positives per scan.
- D. Update from an older to a newer version: missed nodules recovered and found nodules lost, first run.
- E. Shared misses by number of readers and by diameter.

Second part, written after an internal review and before computation:
- F. D over three runs, compared with pairs of runs of the same version.
- G. Mean index per seed.
- H. A and F without YOLOv6n.
- I. Index expected for errors that are independent within strata of size and reader agreement.

Paths in the scripts are absolute and must be changed.

Third part, written after a second internal reading and before computation:
- J. Net change (recovered minus lost) of an update, with and without YOLOv6n.
- K. F with every run set to exactly one false positive per scan on the test set.
- L. Nodules recovered and lost by merging eight versions, and by merging three runs of one version.
- M. Chance-corrected Jaccard index with the expectation of I.
- N. Competition performance metric of the merged runs on NLST.
