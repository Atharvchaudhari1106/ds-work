"""Session 1 — College Fest Attendance ML Pipeline (pure NumPy + Pandas, no scikit-learn)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Iterable, Tuple

import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DATA_PATH = BASE_DIR / "fest_registrations.csv"
DEFAULT_MODEL_PATH = BASE_DIR / "fest_model.json"
FEATURE_COLS = ("hostel_distance_km", "reg_days_before")
TARGET_COL = "attended"


def predict_rule(row: pd.Series | dict) -> int:
    """Traditional hand-coded rule: predict attended = 1 if hostel_distance_km < 5."""
    return 1 if float(row["hostel_distance_km"]) < 5.0 else 0


class ThresholdModel:
    """Single-feature threshold classifier learned via 100 np.linspace cut-offs in both directions."""

    def __init__(self, n_thresholds: int = 100) -> None:
        self.n_thresholds = n_thresholds
        self.threshold_: float | None = None
        self.direction_: str | None = None  # "<=" or ">"
        self.train_accuracy_: float | None = None

    def fit(self, X: Iterable[float], y: Iterable[int]) -> "ThresholdModel":
        x_arr = np.asarray(X, dtype=float)
        y_arr = np.asarray(y, dtype=int)
        if x_arr.ndim != 1:
            raise ValueError("ThresholdModel.fit expects a 1D feature array.")

        candidates = np.linspace(float(x_arr.min()), float(x_arr.max()), self.n_thresholds)
        best_acc = -1.0
        best_threshold = float(candidates[0])
        best_direction = "<="

        for threshold in candidates:
            for direction in ("<=", ">"):
                if direction == "<=":
                    preds = (x_arr <= threshold).astype(int)
                else:
                    preds = (x_arr > threshold).astype(int)
                acc = float(np.mean(preds == y_arr))
                if acc > best_acc:
                    best_acc = acc
                    best_threshold = float(threshold)
                    best_direction = direction

        self.threshold_ = best_threshold
        self.direction_ = best_direction
        self.train_accuracy_ = best_acc
        return self

    def predict(self, X: Iterable[float]) -> np.ndarray:
        if self.threshold_ is None or self.direction_ is None:
            raise RuntimeError("Model must be fitted before calling predict().")
        x_arr = np.asarray(X, dtype=float)
        if self.direction_ == "<=":
            return (x_arr <= self.threshold_).astype(int)
        return (x_arr > self.threshold_).astype(int)


def load_data(csv_path: str | Path = DEFAULT_DATA_PATH) -> pd.DataFrame:
    """Load the college-fest registrations CSV."""
    return pd.read_csv(csv_path)


def preprocess(
    df: pd.DataFrame,
    train_size: int = 210,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Validate columns/types and split sequentially into first 210 train and last 90 test rows."""
    required = list(FEATURE_COLS) + [TARGET_COL]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    clean_df = df[required].copy()
    if clean_df.isna().any().any():
        raise ValueError("Dataset contains missing values; handle them before training.")

    clean_df["reg_days_before"] = clean_df["reg_days_before"].astype(int)
    clean_df["hostel_distance_km"] = clean_df["hostel_distance_km"].astype(float)
    clean_df[TARGET_COL] = clean_df[TARGET_COL].astype(int)

    train_df = clean_df.iloc[:train_size].reset_index(drop=True)
    test_df = clean_df.iloc[train_size:].reset_index(drop=True)
    return train_df, test_df


def train(
    train_df: pd.DataFrame,
    feature_cols: Tuple[str, ...] = FEATURE_COLS,
    target_col: str = TARGET_COL,
) -> Dict[str, ThresholdModel]:
    """Fit one ThresholdModel per feature column on the training rows."""
    models: Dict[str, ThresholdModel] = {}
    y_train = train_df[target_col].to_numpy()
    for col in feature_cols:
        model = ThresholdModel(n_thresholds=100)
        model.fit(train_df[col].to_numpy(), y_train)
        models[col] = model
    return models


def evaluate(
    models: Dict[str, ThresholdModel],
    test_df: pd.DataFrame,
    target_col: str = TARGET_COL,
) -> Tuple[dict, str, ThresholdModel]:
    """Evaluate all trained ThresholdModels and the hand-coded rule on the same test rows."""
    y_test = test_df[target_col].to_numpy()
    rule_preds = np.array([predict_rule(row) for _, row in test_df.iterrows()], dtype=int)
    rule_acc = float(np.mean(rule_preds == y_test))

    model_scores: Dict[str, float] = {}
    for col, model in models.items():
        preds = model.predict(test_df[col].to_numpy())
        model_scores[col] = float(np.mean(preds == y_test))

    best_feature = max(model_scores, key=lambda col: model_scores[col])
    best_model = models[best_feature]

    metrics = {
        "rule_test_accuracy": rule_acc,
        "model_test_accuracies": model_scores,
        "best_feature": best_feature,
        "best_train_accuracy": float(best_model.train_accuracy_),
        "best_test_accuracy": model_scores[best_feature],
    }
    return metrics, best_feature, best_model


def save_model(
    best_feature: str,
    best_model: ThresholdModel,
    metrics: dict,
    out_path: str | Path = DEFAULT_MODEL_PATH,
) -> Path:
    """Save the best ThresholdModel parameters and evaluation summary as JSON."""
    payload = {
        "model_type": "ThresholdModel",
        "feature": best_feature,
        "threshold": round(float(best_model.threshold_), 6),
        "direction": best_model.direction_,
        "n_thresholds_searched": best_model.n_thresholds,
        "train_accuracy": round(float(best_model.train_accuracy_), 6),
        "test_accuracy": round(float(metrics["best_test_accuracy"]), 6),
        "rule_test_accuracy": round(float(metrics["rule_test_accuracy"]), 6),
        "all_model_test_accuracies": {
            k: round(float(v), 6) for k, v in metrics["model_test_accuracies"].items()
        },
    }
    out_file = Path(out_path)
    out_file.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return out_file


def main() -> None:
    df = load_data(DEFAULT_DATA_PATH)
    train_df, test_df = preprocess(df, train_size=210)
    models = train(train_df)
    metrics, best_feature, best_model = evaluate(models, test_df)
    out_file = save_model(best_feature, best_model, metrics, DEFAULT_MODEL_PATH)

    print(f"Loaded {len(df)} rows -> Train: {len(train_df)}, Test: {len(test_df)}")
    print("\nTest Accuracy Comparison (last 90 rows):")
    for col, acc in metrics["model_test_accuracies"].items():
        m = models[col]
        print(
            f"  ThresholdModel[{col:18s}]: acc = {acc:.4f} ({int(round(acc * len(test_df)))}/{len(test_df)})"
            f"  | rule: x {m.direction_} {m.threshold_:.4f} (train acc = {m.train_accuracy_:.4f})"
        )
    rule_acc = metrics["rule_test_accuracy"]
    print(
        f"  Hand-coded rule (< 5 km)          : acc = {rule_acc:.4f} "
        f"({int(round(rule_acc * len(test_df)))}/{len(test_df)})"
    )
    print(
        f"\nBest model: {best_feature} {best_model.direction_} {best_model.threshold_:.4f} "
        f"(test acc = {metrics['best_test_accuracy']:.4f})"
    )
    print(f"Saved model to: {out_file.name}")


if __name__ == "__main__":
    main()
