"""Structural integrity tests for the Group 3 final notebook."""
import json
from pathlib import Path

def test_final_notebook_structure():
    root = Path(__file__).resolve().parents[1]
    notebook = json.loads((root / "Group3_RoadWatch_Final_Project.ipynb").read_text(encoding="utf-8"))
    cells = notebook["cells"]
    assert len(cells) >= 40
    code = [cell for cell in cells if cell["cell_type"] == "code"]
    assert len(code) >= 20
    assert sum(bool(cell.get("execution_count")) for cell in code) >= 15
    assert not [out for cell in code for out in cell.get("outputs", []) if out.get("output_type") == "error"]
    source = "\n".join("".join(cell.get("source", [])) if isinstance(cell.get("source", []), list) else cell.get("source", "") for cell in cells)
    for term in ("VisDrone", "YOLO", "RUN_FINAL_TEST", "mAP50", "AI-assistance"):
        assert term in source, f"Missing expected element: {term}"
