"""Load the trained fest_model.json and predict attendance for 3 sample students."""

from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "fest_model.json"

SAMPLE_STUDENTS = [
    {"label": "Student 1", "hostel_distance_km": 2.0, "reg_days_before": 3},
    {"label": "Student 2", "hostel_distance_km": 7.0, "reg_days_before": 10},
    {"label": "Student 3", "hostel_distance_km": 12.0, "reg_days_before": 25},
]


def load_model(model_path: str | Path = MODEL_PATH) -> dict:
    return json.loads(Path(model_path).read_text(encoding="utf-8"))


def predict_student(student: dict, model: dict) -> int:
    value = float(student[model["feature"]])
    threshold = float(model["threshold"])
    if model["direction"] == "<=":
        return 1 if value <= threshold else 0
    return 1 if value > threshold else 0


def main() -> None:
    model = load_model(MODEL_PATH)
    print(
        f"Loaded model from {MODEL_PATH.name}: "
        f"if {model['feature']} {model['direction']} {model['threshold']:.4f} -> attend (1), else skip (0)\n"
    )
    for student in SAMPLE_STUDENTS:
        pred = predict_student(student, model)
        verdict = "Will Attend (1)" if pred == 1 else "Likely Skip (0)"
        print(
            f"{student['label']}: ({student['hostel_distance_km']:.0f} km, "
            f"{student['reg_days_before']} days) -> prediction = {pred} ({verdict})"
        )


if __name__ == "__main__":
    main()
