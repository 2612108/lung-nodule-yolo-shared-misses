# Do newer YOLO versions find the lung nodules that older versions miss?

Code, protocol and aggregate results for a prespecified audit of eight YOLO versions (YOLOv5n to YOLO26n) for lung nodule detection on chest CT (LIDC-IDRI, with external testing on NLST).

- `protocol/Protocol_v1.md`: study protocol, committed before any detector was trained, with two dated amendments.
- `src/`: data preparation, training, whole-volume inference, 3D linking, evaluation and statistics.
- `results/`: aggregate result files (JSON) and the per-nodule miss table for the LIDC-IDRI test set.
- `posthoc_20261227/`: plan and code of the analyses added after the first results (updates compared with retraining, stricter reader rule, expected overlap), and the figure code.
- `posthoc_20261228/`: plan and code of the analyses of cancer lesions and of an independent detector, and the current figure code.

No images, model weights or participant-level clinical data are stored here. All data sets are public:
LIDC-IDRI (https://doi.org/10.7937/K9/TCIA.2015.LO9QL9SX), NLST (https://doi.org/10.7937/TCIA.HMQ8-J677),
LIDC-annot-NLST501 (https://doi.org/10.7937/Y2DX-E334), NLST-Sybil (https://doi.org/10.5281/zenodo.15643334),
NLSTSeg (https://doi.org/10.5281/zenodo.17362624) and LUNA25 (https://doi.org/10.5281/zenodo.14223624).

The detectors were trained with ultralytics 8.4.231 (AGPL-3.0).
