#!/usr/bin/env python3
"""Rebuild the full executed RoadWatch notebook from the GitHub-size-adjusted version.

The repository stores three large PNG outputs separately in figures/. The script
inserts those original images back into the notebook without rerunning training.
"""
from __future__ import annotations
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Group3_RoadWatch_Final_Project.ipynb"
TARGET = ROOT / "Group3_RoadWatch_Full_Executed.ipynb"
EXTERNAL_PLOTS = (
    (12, 0, "figures/annotated_training_samples.png"),
    (24, 6, "figures/fine_tuned_prediction_gallery.png"),
    (31, 1, "figures/failure_cases.png"),
)

def main() -> None:
    notebook = json.loads(SOURCE.read_text(encoding="utf-8"))
    notebook["cells"] = [
        cell for cell in notebook["cells"]
        if cell.get("id") != "github-display-note"
    ]
    assert len(notebook["cells"]) == 44, "Unexpected cell count; check notebook version."
    for index, output_index, relative_path in EXTERNAL_PLOTS:
        image_path = ROOT / relative_path
        assert image_path.is_file(), f"Missing output figure: {image_path}"
        output = notebook["cells"][index]["outputs"][output_index]
        assert output["output_type"] in ("display_data", "execute_result")
        output.setdefault("data", {})["image/png"] = base64.b64encode(
            image_path.read_bytes()
        ).decode("ascii")
        print(f"Restored {relative_path}")
    TARGET.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"Rebuilt: {TARGET} ({TARGET.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
