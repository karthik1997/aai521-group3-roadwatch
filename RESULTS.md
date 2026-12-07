# RoadWatch — Measured Results

These values come from **Karthik K's uploaded, executed Colab notebook**, not an independently repeated run. Recorded on December 7, 2026 using a Tesla T4, Ultralytics 8.4.230, YOLO11n, 25 training epochs, image size 640, batch 16, learning rate 0.001, seed 521. The trained `best.pt` weights were not supplied.

## Formal 10-class evaluation

| Metric | Validation (548 images) | Test-dev (1,610 images) |
|---|---:|---:|
| Precision | 0.424887 | 0.376400 |
| Recall | 0.308864 | 0.284045 |
| mAP@0.50 | 0.287217 | 0.251360 |
| mAP@0.50:0.95 | 0.160122 | 0.134924 |

Training history: validation mAP@0.50:0.95 increased from **0.0532** at the first logged epoch to **0.1627** at the last logged epoch. Formal validation subsequently reported **0.160122**. These are distinct evaluation contexts.

An optional validation-only inference-resolution check using the **same** weights reported mAP@0.50:0.95 of **0.203489 at 960 px**, compared with **0.160122 at 640 px** (increase **0.043366**). It is not a second training run.

## Fair paired COCO-baseline / fine-tuned comparison

Same 548 validation images, six interoperable category groups, confidence 0.25 and IoU matching threshold 0.50. The six-group comparison excludes 1,577 of 38,759 annotations due to unmatched class mapping. Group-wise F1 and counting MAE are not interchangeable with full ten-class mAP.

| Group | COCO F1 | Fine-tuned F1 | COCO count MAE | Fine-tuned count MAE |
|---|---:|---:|---:|---:|
| Bicycle | 0.003 | 0.117 | 2.345 | 2.022 |
| Bus | 0.234 | 0.449 | 0.407 | 0.332 |
| Car | 0.448 | 0.741 | 18.765 | 6.047 |
| Motorcycle | 0.024 | 0.364 | 8.741 | 5.536 |
| Person | 0.126 | 0.393 | 23.378 | 15.918 |
| Truck | 0.135 | 0.346 | 1.272 | 1.038 |

Largest F1 gain: motorcycle (+0.340). Largest count MAE reduction: car (−12.717 objects per image). Person counting remains the highest count-error category after fine-tuning (15.918/image).

At the recorded threshold, small-object recall of the fine-tuned model was 49.8% for car, 23.1% for person, 21.4% for motorcycle, and 3.2% for bicycle. These results **do not** establish reliable densely crowded scene counting.

## Limitations

- Ten-class scoring uses converted VisDrone label protocol with ignored regions excluded.
- The model is only YOLO11n, trained for 25 epochs; no broad architecture search.
- Dense images can trigger default detection-count limits.
- Small and occluded objects, particularly bicycles, remain difficult.
- No city-held-out or cross-dataset evaluation; no road-user identity tracking across frames.
- Test-dev was evaluated after validation experiments and should not be used for post-hoc tuning.
- The final uploaded notebook's annotation audit may clip invalid coordinates in memory without persisting fixes to disk. Review any label warnings during reproduction.

The GitHub copy of the notebook omits three large embedded PNG outputs to fit upload limits. The full executed original notebook is retained by the student; regenerate the omitted figures by rerunning their cells.
