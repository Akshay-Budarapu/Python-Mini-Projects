"""Mall Customer Segmentation using K-Means Clustering.

Extracted and enhanced from `ML.ipynb` (Cells 67-77).
Preserves the exact 3 features (`Age`, `Annual Income (k$)`,
`Spending Score (1-100)`), StandardScaler preprocessing, Elbow analysis
(K=2..11), and 5-cluster K-Means segmentation, while adding deterministic
`random_state=42`, Silhouette Score evaluation, cluster profile summaries,
and saved visual charts.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src.fallback_kmeans import (
    NumpyKMeans,
    NumpyStandardScaler,
    compute_silhouette_score,
)

FEATURE_COLS = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]


def run_segmentation(
    csv_path: Path, output_dir: Path, n_clusters: int = 5, max_k: int = 11, random_state: int = 42
) -> Dict[str, Any]:
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    df = pd.read_csv(csv_path).drop_duplicates().dropna()
    X = df[FEATURE_COLS].to_numpy(dtype=float)

    try:
        from sklearn.cluster import KMeans  # type: ignore
        from sklearn.metrics import silhouette_score  # type: ignore
        from sklearn.preprocessing import StandardScaler  # type: ignore

        backend = "scikit-learn"
        X_scaled = StandardScaler().fit_transform(X)

        def fit_kmeans(k: int):
            km = KMeans(n_clusters=k, n_init=10, random_state=random_state)
            km.fit(X_scaled)
            return km.labels_, float(km.inertia_), float(silhouette_score(X_scaled, km.labels_))

    except ImportError:
        backend = "numpy-kmeans-fallback"
        X_scaled = NumpyStandardScaler().fit_transform(X)

        def fit_kmeans(k: int):
            km = NumpyKMeans(n_clusters=k, n_init=10, random_state=random_state)
            km.fit(X_scaled)
            return km.labels_, float(km.inertia_), compute_silhouette_score(X_scaled, km.labels_)

    k_values = list(range(2, max_k + 1))
    inertias, silhouettes = [], []
    for k in k_values:
        _, inertia, sil = fit_kmeans(k)
        inertias.append(round(inertia, 2))
        silhouettes.append(round(sil, 4))

    labels, final_inertia, final_silhouette = fit_kmeans(n_clusters)
    df["Cluster"] = labels

    profiles = (
        df.groupby("Cluster")[FEATURE_COLS]
        .agg(["count", "mean"])
    )
    cluster_summary = []
    for cid in sorted(df["Cluster"].unique()):
        sub = df[df["Cluster"] == cid]
        cluster_summary.append(
            {
                "cluster": int(cid),
                "customers": int(len(sub)),
                "avg_age": round(float(sub["Age"].mean()), 1),
                "avg_income_k": round(float(sub["Annual Income (k$)"].mean()), 1),
                "avg_spending_score": round(float(sub["Spending Score (1-100)"].mean()), 1),
            }
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_dir / "segmented_customers.csv", index=False)

    sns.set_theme(style="whitegrid")
    charts = []

    # 1. Elbow & Silhouette Plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))
    ax1.plot(k_values, inertias, "o-", color="#dc2626", linewidth=2)
    ax1.set_title("Elbow Method (Inertia vs. K)")
    ax1.set_xlabel("Number of Clusters (K)")
    ax1.set_ylabel("Inertia")

    ax2.plot(k_values, silhouettes, "s-", color="#2563eb", linewidth=2)
    ax2.set_title("Silhouette Score vs. K")
    ax2.set_xlabel("Number of Clusters (K)")
    ax2.set_ylabel("Silhouette Score")
    plt.tight_layout()
    p1 = output_dir / "elbow_and_silhouette.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)
    charts.append(p1.name)

    # 2. Clusters: Annual Income vs Spending Score
    fig, ax = plt.subplots(figsize=(8.5, 6))
    sns.scatterplot(
        data=df,
        x="Annual Income (k$)",
        y="Spending Score (1-100)",
        hue="Cluster",
        palette="tab10",
        s=75,
        ax=ax,
    )
    ax.set_title(f"Mall Customer Segments (K={n_clusters}): Income vs. Spending Score")
    plt.tight_layout()
    p2 = output_dir / "clusters_income_vs_spending.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)
    charts.append(p2.name)

    # 3. Clusters: Age vs Spending Score
    fig, ax = plt.subplots(figsize=(8.5, 6))
    sns.scatterplot(
        data=df,
        x="Age",
        y="Spending Score (1-100)",
        hue="Cluster",
        palette="tab10",
        s=75,
        ax=ax,
    )
    ax.set_title(f"Mall Customer Segments (K={n_clusters}): Age vs. Spending Score")
    plt.tight_layout()
    p3 = output_dir / "clusters_age_vs_spending.png"
    fig.savefig(p3, dpi=150)
    plt.close(fig)
    charts.append(p3.name)

    report = {
        "backend": backend,
        "rows": int(len(df)),
        "selected_k": n_clusters,
        "inertia": round(final_inertia, 2),
        "silhouette_score": round(final_silhouette, 4),
        "elbow_inertias": dict(zip([str(k) for k in k_values], inertias)),
        "silhouette_scores": dict(zip([str(k) for k in k_values], silhouettes)),
        "cluster_profiles": cluster_summary,
        "charts_generated": charts,
    }
    (output_dir / "segmentation_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    return report
