"""Solar Power Generation Prediction — Multi-Model Regression & Diagnostics.

Extracted and enhanced from `ML.ipynb` (Cells 1-30).
Trains and compares Linear Regression (original model) against Ridge Regression
(and Random Forest when scikit-learn is available), fits scalers strictly on
training data, generates residual + actual-vs-predicted + coefficient plots,
and cleanly labels which backend executed.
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

from src.fallback_ols import (
    NumpyLinearRegression,
    NumpyRidgeRegression,
    NumpyStandardScaler,
    numpy_train_test_split,
)

TARGET_COL = "generated_power_kw"


def _regression_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
    err = y_true - y_pred
    mae = float(np.mean(np.abs(err)))
    mse = float(np.mean(err ** 2))
    rmse = float(np.sqrt(mse))
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y_true - np.mean(y_true)) ** 2))
    r2 = float(1.0 - ss_res / ss_tot)
    return {"mae": round(mae, 4), "mse": round(mse, 4), "rmse": round(rmse, 4), "r2": round(r2, 4)}


class SolarPowerPredictor:
    """Leakage-free solar power regression pipeline with model comparison."""

    def __init__(self, random_state: int = 42, test_size: float = 0.2) -> None:
        self.random_state = random_state
        self.test_size = test_size
        self.feature_names: list[str] = []
        self.backend_used: str = "unknown"
        self.scaler: Any = None
        self.model: Any = None

    def train_and_evaluate(self, csv_path: Path, output_dir: Path) -> Tuple[Dict[str, Any], pd.DataFrame]:
        if not csv_path.exists():
            raise FileNotFoundError(f"Dataset not found: {csv_path}")

        df = pd.read_csv(csv_path).drop_duplicates().dropna()
        self.feature_names = [c for c in df.columns if c != TARGET_COL]
        X = df[self.feature_names].to_numpy(dtype=float)
        y = df[TARGET_COL].to_numpy(dtype=float)

        try:
            from sklearn.ensemble import RandomForestRegressor  # type: ignore
            from sklearn.linear_model import LinearRegression, Ridge  # type: ignore
            from sklearn.model_selection import train_test_split  # type: ignore
            from sklearn.preprocessing import StandardScaler  # type: ignore

            self.backend_used = "scikit-learn"
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=self.test_size, random_state=self.random_state
            )
            self.scaler = StandardScaler()
            X_train_s = self.scaler.fit_transform(X_train)
            X_test_s = self.scaler.transform(X_test)
            candidates = {
                "LinearRegression": LinearRegression(),
                "Ridge(alpha=10.0)": Ridge(alpha=10.0),
                "RandomForest(n=100)": RandomForestRegressor(n_estimators=100, random_state=self.random_state),
            }
        except ImportError:
            self.backend_used = "numpy-ols-fallback"
            X_train, X_test, y_train, y_test = numpy_train_test_split(
                X, y, test_size=self.test_size, random_state=self.random_state
            )
            self.scaler = NumpyStandardScaler()
            X_train_s = self.scaler.fit_transform(X_train)
            X_test_s = self.scaler.transform(X_test)
            candidates = {
                "LinearRegression": NumpyLinearRegression(),
                "Ridge(alpha=10.0)": NumpyRidgeRegression(alpha=10.0),
            }

        comparison: Dict[str, Dict[str, Any]] = {}
        trained: Dict[str, Any] = {}
        for name, est in candidates.items():
            est.fit(X_train_s, y_train)
            comparison[name] = {
                "train": _regression_metrics(y_train, est.predict(X_train_s)),
                "test": _regression_metrics(y_test, est.predict(X_test_s)),
            }
            trained[name] = est

        # Keep original LinearRegression as default reference model for coefficient interpretability
        self.model = trained["LinearRegression"]
        y_test_pred = self.model.predict(X_test_s)

        coefs = sorted(zip(self.feature_names, self.model.coef_, strict=True), key=lambda kv: abs(kv[1]), reverse=True)
        top_features = [{"feature": name, "standardized_coef": round(float(val), 4)} for name, val in coefs[:5]]

        output_dir.mkdir(parents=True, exist_ok=True)
        charts = self._generate_charts(df, y_test, y_test_pred, coefs[:10], output_dir)

        report = {
            "backend": self.backend_used,
            "rows": int(len(df)),
            "num_features": len(self.feature_names),
            "train_samples": int(len(X_train)),
            "test_samples": int(len(X_test)),
            "train_metrics": comparison["LinearRegression"]["train"],
            "test_metrics": comparison["LinearRegression"]["test"],
            "model_comparison": comparison,
            "top_standardized_features": top_features,
            "charts_generated": [c.name for c in charts],
        }
        (output_dir / "solar_metrics.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        return report, df

    def predict(self, sample_features: Dict[str, float]) -> float:
        if self.model is None or self.scaler is None:
            raise RuntimeError("Model must be trained before calling predict().")
        missing = [f for f in self.feature_names if f not in sample_features]
        if missing:
            raise ValueError(f"Missing required features: {missing}")
        row = np.array([[float(sample_features[f]) for f in self.feature_names]])
        pred = float(self.model.predict(self.scaler.transform(row))[0])
        return round(max(0.0, pred), 2)

    @staticmethod
    def _generate_charts(df, y_test, y_test_pred, top_coefs, output_dir: Path) -> list[Path]:
        sns.set_theme(style="whitegrid")
        saved: list[Path] = []

        fig, ax = plt.subplots(figsize=(9, 4.8))
        sns.histplot(df[TARGET_COL], bins=30, kde=True, color="#7c3aed", ax=ax)
        ax.set_title("Distribution of Generated Solar Power (kW)")
        ax.set_xlabel("Generated Power (kW)")
        plt.tight_layout()
        p1 = output_dir / "target_distribution.png"
        fig.savefig(p1, dpi=150)
        plt.close(fig)
        saved.append(p1)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
        ax1.scatter(y_test, y_test_pred, alpha=0.45, s=16, color="#2563eb")
        lims = [min(y_test.min(), y_test_pred.min()), max(y_test.max(), y_test_pred.max())]
        ax1.plot(lims, lims, "r--", linewidth=1.6, label="Ideal Fit")
        ax1.set_title("Actual vs. Predicted (Test Set)")
        ax1.set_xlabel("Actual Power (kW)")
        ax1.set_ylabel("Predicted Power (kW)")
        ax1.legend()

        residuals = y_test - y_test_pred
        ax2.scatter(y_test_pred, residuals, alpha=0.45, s=16, color="#0d9488")
        ax2.axhline(0, color="red", linestyle="--", linewidth=1.4)
        ax2.set_title("Residual Diagnostic Plot (Test Set)")
        ax2.set_xlabel("Predicted Power (kW)")
        ax2.set_ylabel("Residual (Actual - Predicted kW)")
        plt.tight_layout()
        p2 = output_dir / "actual_vs_predicted_and_residuals.png"
        fig.savefig(p2, dpi=150)
        plt.close(fig)
        saved.append(p2)

        names = [k for k, _ in top_coefs][::-1]
        vals = [v for _, v in top_coefs][::-1]
        colors = ["#16a34a" if v >= 0 else "#dc2626" for v in vals]
        fig, ax = plt.subplots(figsize=(9.5, 5.2))
        ax.barh(names, vals, color=colors)
        ax.axvline(0, color="black", linewidth=0.9)
        ax.set_title("Top 10 Standardized Linear Regression Coefficients")
        ax.set_xlabel("kW Impact per 1 Standard Deviation")
        plt.tight_layout()
        p3 = output_dir / "top_feature_coefficients.png"
        fig.savefig(p3, dpi=150)
        plt.close(fig)
        saved.append(p3)

        return saved
