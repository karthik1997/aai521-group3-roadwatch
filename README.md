# RoadWatch — Drone-Based Road-User Detection and Traffic Counting

**University of San Diego · AAI-521 Computer Vision · Group 3**

**Team:** Karthik K, Hivanshu Kapania, and Navneet Kumar.

This repository documents a computer-vision study using the **VisDrone2019-DET** aerial-image benchmark. Its purpose is to identify and count road users in drone imagery, evaluate the limitations of small-object detection, and compare a COCO-pretrained YOLO11n detector with a detector fine-tuned on VisDrone.

## Project notebook

See [Group3_RoadWatch_Final_Project.ipynb](Group3_RoadWatch_Final_Project.ipynb), the final Colab notebook with executed experiments, code, output visualizations, and interpretation. The executed notebook includes 25 training epochs and official validation and test-dev evaluation.

## Experimental design

- Use the official VisDrone dataset splits: 6,471 training images, 548 validation images, and 1,610 test-dev images.
- Audit annotation geometry and class mappings before training; record any repairs to the annotation data.
- Examine class frequency, object dimensions, sample boxes, and scene variation.
- Fine-tune YOLO11n using the ten native VisDrone detection classes.
- Measure class-specific precision and recall, F1, mAP@0.50, mAP@0.50:0.95, image-level counting error, and small-object recall.
- Compare the original COCO detector and the fine-tuned model on the **same images** and a harmonized shared taxonomy; do not compare raw COCO category IDs with the ten VisDrone IDs.
- Review confusion matrices, failure cases, and possible differences between validation and test-dev performance.

The dataset and trained weights are **not** committed. The notebook downloads or builds needed resources when run, subject to library/data availability.

## Run in Google Colab

1. Open the notebook in Google Colab and enable a GPU.
2. Run the setup and dataset-audit cells first; examine any reported label repairs.
3. Run training and evaluation cells in order. Model training can be resource intensive.
4. Check that all plots, metrics, and qualitative interpretations correspond to the current execution rather than a prior runtime.
5. Save the notebook or exported report as a separate artifact.

The notebook was executed in a Colab environment, but reproduction on a different machine may vary by CUDA, PyTorch, and Ultralytics versions. Do not interpret traffic counts as validated vehicle tracking or collision-risk predictions.

## Dataset and acknowledgments

- VisDrone-Dataset: https://github.com/VisDrone/VisDrone-Dataset
- Ultralytics YOLO documentation: https://docs.ultralytics.com/
- This course requires attribution and disclosure of AI assistance. AI tools helped with the draft code, explanations, and formatting; the team is responsible for verification and understanding of the submitted work.

## Submission

The GitHub link represents the **code deliverable** only. AAI-521 also requires the APA 7 technical report (including appendix and references), a 10–12 minute recorded team presentation, and a final deliverable inventory submitted by the designated team member. Do not claim those separate deliverables are included unless they have actually been uploaded.

## License and use

Coursework for academic review. Dataset images and pretrained model weights retain their respective upstream terms.

## Recorded result figures

The Colab results are preserved as separate image files so that GitHub can display them without an excessively large notebook file:

![Baseline / fine-tuned comparison](figures/baseline_comparison.png)

![Training curves](figures/training_history.png)

![Model confusion matrix](figures/confusion_matrix.png)

![Failure cases](figures/failure_cases.png)

[Browse all ten figures](figures/). Three especially large in-notebook images were omitted from the GitHub-rendered notebook copy, but the corresponding separate PNGs are retained. **See [RESULTS.md](RESULTS.md) for the recorded figures and their interpretation.**

To reconstruct the **complete** original-size notebook, including every embedded output image, clone this repository and run:

```bash
python scripts/rebuild_full_notebook.py
```

This writes `Group3_RoadWatch_Full_Executed.ipynb`. The reconstruction script has been tested against a local copy of the final notebook and the preserved image outputs.
