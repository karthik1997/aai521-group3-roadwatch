# VisDrone2019-DET dataset

Official dataset source: https://github.com/VisDrone/VisDrone-Dataset

| Official split | Images in recorded run | Labeled boxes |
|---|---:|---:|
| Train | 6,471 | 343,205 |
| Validation | 548 | 38,759 |
| Test-dev | 1,610 | 75,102 |

These counts are extracted from the uploaded executed notebook; the packaging process did not redownload or independently audit the dataset.

The ten native classes are **pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor**. The two human categories are distinct in VisDrone. Ultralytics converts source image-space annotations to YOLO-format normalized coordinates, excluding ignored regions under its conversion protocol.

The notebook reported that 47.62% of training boxes and 54.92% of validation boxes have both width and height under 32 original-image pixels. Small objects, dense scenes, lighting changes and occlusions affect recall.

Do not include original images, trained weights or personal/proprietary data in public git commits without confirming redistribution rights. Training and inference obtain the dataset from the official source.

**Reproduction caveat:** The uploaded final notebook's annotation audit may clip invalid boxes in memory without writing repaired labels back to disk. Verify annotation geometry and persist repairs if required before training.
