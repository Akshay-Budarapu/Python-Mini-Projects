"""Crop Recommendation System using Decision Tree Classifier.

Extracted and enhanced from `ML.ipynb` (Cells 38-66).
Fixes the case-sensitive filename (`Crop_recommendation.csv`), removes the raw
syntax-error cell, eliminates the `StandardScaler` feature-name warning, adds
stratified train/test splitting, macro Precision/Recall/F1 evaluation, and
generates EDA + confusion-matrix visualizations.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Tuple

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src.fallback_tree import (
    NumpyDecisionTreeClassifier,
    NumpyStandardScaler,
    stratified_split,
)

FEATURE_COLS = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]


def _classification_metrics(y_true: np.ndarray, y_pred: np.ndarray, n_classes: int) -> Tuple[Dict[str, float], np.ndarray]:
    cm = np.zeros((n_classes, n_classes), dtype=int)
    for t, p in zip(y_true, y_pred, strict=True):
        cm[t, p] += 1

    accuracy = float(np.trace(cm) / np.sum(cm))
    precisions, recalls, f1s = [], [], []
    for c in range(n_classes):
        tp = cm[c, c]
        fp = cm[:, c].sum() - tp
        fn = cm[c, :].sum() - tp
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        precisions.append(prec)
        recalls.append(rec)
        f1s.append(f1)

    return {
        "accuracy": round(accuracy, 4),
        "macro_precision": round(float(np.mean(precisions)), 4),
        "macro_recall": round(float(np.mean(recalls)), 4),
        "macro_f1": round(float(np.mean(f1s)), 4),
    }, cm


class CropRecommender:
    """Decision Tree classifier recommending the best crop from soil & climate data."""

    def __init__(self, random_state: int = 42, test_size: float = 0.2) -> None:
        self.random_state = random_state
        self.test_size = test_size
        self.backend_used: str = "unknown"
        self.scaler: Any = None
        self.model: Any = None
        self.classes_: list[str] = []

    def train_and_evaluate(self, csv_path: Path, output_dir: Path) -> Dict[str, Any]:
        if not csv_path.exists():
            raise FileNotFoundError(f"Dataset not found: {csv_path}")

        df = pd.read_csv(csv_path).drop_duplicates().dropna()
        self.classes_ = sorted(df["label"].unique().tolist())
        label_to_idx = {lbl: idx for idx, lbl in enumerate(self.classes_)}

        X = df[FEATURE_COLS].to_numpy(dtype=float)
        y = df["label"].map(label_to_idx).to_numpy(dtype=int)

        try:
            from sklearn.model_selection import train_test_split  # type: ignore
            from sklearn.preprocessing import StandardScaler  # type: ignore
            from sklearn.tree import DecisionTreeClassifier  # type: ignore

            self.backend_used = "scikit-learn"
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=self.test_size, random_state=self.random_state, stratify=y
            )
            self.scaler = StandardScaler()
            self.model = DecisionTreeClassifier(random_state=self.random_state)
        except ImportError:
            self.backend_used = "numpy-cart-fallback"
            X_train, X_test, y_train, y_test = stratified_split(
                X, y, test_size=self.test_size, random_state=self.random_state
            )
            self.scaler = NumpyStandardScaler()
            self.model = NumpyDecisionTreeClassifier(random_state=self.random_state)

        X_train_s = self.scaler.fit_transform(X_train)
        X_test_s = self.scaler.transform(X_test)
        self.model.fit(X_train_s, y_train)

        y_pred = self.model.predict(X_test_s)
        metrics, cm = _classification_metrics(y_test, y_pred, len(self.classes_))

        importances = {
            feat: round(float(imp), 4)
            for feat, imp in sorted(
                zip(FEATURE_COLS, self.model.feature_importances_, strict=True),
                key=lambda kv: kv[1],
                reverse=True,
            )
        }

        output_dir.mkdir(parents=True, exist_ok=True)
        charts = self._generate_charts(df, cm, importances, output_dir)

        report = {
            "backend": self.backend_used,
            "rows": int(len(df)),
            "num_classes": len(self.classes_),
            "train_samples": int(len(X_train)),
            "test_samples": int(len(X_test)),
            "metrics": metrics,
            "feature_importances": importances,
            "charts_generated": [c.name for c in charts],
        }
        (output_dir / "crop_metrics.json").write_text(
            json.dumps(report, indent=2), encoding="utf-8"
        )
        return report

    def recommend(
        self,
        N: float,
        P: float,
        K: float,
        temperature: float,
        humidity: float,
        ph: float,
        rainfall: float,
    ) -> str:
        if self.model is None or self.scaler is None:
            raise RuntimeError("Model must be trained before calling recommend().")
        if ph < 0 or ph > 14:
            raise ValueError("Soil pH must be between 0 and 14.")
        if humidity < 0 or humidity > 100:
            raise ValueError("Humidity must be between 0 and 100.")

        arr = np.array([[N, P, K, temperature, humidity, ph, rainfall]], dtype=float)
        scaled = self.scaler.transform(arr)
        idx = int(self.model.predict(scaled)[0])
        return self.classes_[idx].title()

    def _generate_charts(
        self, df: pd.DataFrame, cm: np.ndarray, importances: Dict[str, float], output_dir: Path
    ) -> list[Path]:
        sns.set_theme(style="whitegrid")
        saved: list[Path] = []

        # 1. Feature Correlation Heatmap
        fig, ax = plt.subplots(figsize=(8, 6.5))
        sns.heatmap(df[FEATURE_COLS].corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
        ax.set_title("Crop Dataset Feature Correlation Heatmap")
        plt.tight_layout()
        p1 = output_dir / "feature_correlation_heatmap.png"
        fig.savefig(p1, dpi=150)
        plt.close(fig)
        saved.append(p1)

        # 2. Feature Importances
        fig, ax = plt.subplots(figsize=(8.5, 5))
        feats = list(importances.keys())[::-1]
        vals = list(importances.values())[::-1]
        ax.barh(feats, vals, color="#16a34a")
        ax.set_title("Decision Tree Feature Importances")
        ax.set_xlabel("Relative Importance (Gini)")
        plt.tight_layout()
        p2 = output_dir / "feature_importances.png"
        fig.savefig(p2, dpi=150)
        plt.close(fig)
        saved.append(p2)

        # 3. Confusion Matrix (22 crops)
        fig, ax = plt.subplots(figsize=(11, 9.5))
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            xticklabels=self.classes_,
            yticklabels=self.classes_,
            cbar=False,
            ax=ax,
        )
        ax.set_title("Decision Tree Confusion Matrix (Test Set)")
        ax.set_xlabel("Predicted Crop")
        ax.set_ylabel("Actual Crop")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        p3 = output_dir / "confusion_matrix.png"
        fig.savefig(p3, dpi=150)
        plt.close(fig)
        saved.append(p3)

        return saved
