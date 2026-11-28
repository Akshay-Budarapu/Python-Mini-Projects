"""NumPy K-Means++ Clustering & Silhouette Score fallback.

Used automatically only when `scikit-learn` is not installed. Preserves the
exact K-Means clustering algorithm from `ML.ipynb`.
"""

from __future__ import annotations

import numpy as np


class NumpyStandardScaler:
    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        X = np.asarray(X, dtype=float)
        self.mean_ = X.mean(axis=0)
        self.scale_ = X.std(axis=0)
        self.scale_[self.scale_ == 0] = 1.0
        return (X - self.mean_) / self.scale_


class NumpyKMeans:
    """Lloyd's K-Means with k-means++ initialization and multiple restarts."""

    def __init__(self, n_clusters: int = 5, n_init: int = 10, max_iter: int = 300, random_state: int = 42) -> None:
        self.n_clusters = n_clusters
        self.n_init = n_init
        self.max_iter = max_iter
        self.random_state = random_state
        self.labels_: np.ndarray | None = None
        self.cluster_centers_: np.ndarray | None = None
        self.inertia_: float = float("inf")

    def _init_plusplus(self, X: np.ndarray, rng: np.random.RandomState) -> np.ndarray:
        n = X.shape[0]
        centers = [X[rng.randint(0, n)]]
        for _ in range(1, self.n_clusters):
            dists = np.min([np.sum((X - c) ** 2, axis=1) for c in centers], axis=0)
            total = dists.sum()
            if total == 0:
                centers.append(X[rng.randint(0, n)])
            else:
                probs = dists / total
                centers.append(X[rng.choice(n, p=probs)])
        return np.array(centers)

    def fit(self, X: np.ndarray) -> "NumpyKMeans":
        X = np.asarray(X, dtype=float)
        rng = np.random.RandomState(self.random_state)
        best_inertia = float("inf")
        best_labels = None
        best_centers = None

        for _ in range(self.n_init):
            centers = self._init_plusplus(X, rng)
            for _ in range(self.max_iter):
                dists = np.linalg.norm(X[:, None, :] - centers[None, :, :], axis=2)
                labels = np.argmin(dists, axis=1)
                new_centers = np.array([
                    X[labels == k].mean(axis=0) if np.any(labels == k) else centers[k]
                    for k in range(self.n_clusters)
                ])
                if np.allclose(new_centers, centers, atol=1e-6):
                    centers = new_centers
                    break
                centers = new_centers

            inertia = float(np.sum((X - centers[labels]) ** 2))
            if inertia < best_inertia:
                best_inertia = inertia
                best_labels = labels
                best_centers = centers

        self.inertia_ = best_inertia
        self.labels_ = best_labels
        self.cluster_centers_ = best_centers
        return self


def compute_silhouette_score(X: np.ndarray, labels: np.ndarray) -> float:
    """Exact Euclidean Silhouette Score across all points."""
    X = np.asarray(X, dtype=float)
    n = len(X)
    dists = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
    unique_labels = np.unique(labels)
    if len(unique_labels) < 2:
        return 0.0

    scores = np.zeros(n, dtype=float)
    for i in range(n):
        own = labels == labels[i]
        own_count = int(own.sum())
        a = float(dists[i, own].sum() / (own_count - 1)) if own_count > 1 else 0.0
        b = min(
            float(dists[i, labels == other].mean())
            for other in unique_labels
            if other != labels[i]
        )
        scores[i] = (b - a) / max(a, b) if max(a, b) > 0 else 0.0
    return float(scores.mean())
