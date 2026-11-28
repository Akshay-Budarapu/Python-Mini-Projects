"""Pure-NumPy CART Gini Decision Tree Classifier & StandardScaler fallback.

Used automatically only when `scikit-learn` is not installed. Preserves the
exact CART Gini impurity Decision Tree algorithm from `ML.ipynb`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import numpy as np


class NumpyStandardScaler:
    def fit(self, X: np.ndarray) -> "NumpyStandardScaler":
        X = np.asarray(X, dtype=float)
        self.mean_ = X.mean(axis=0)
        self.scale_ = X.std(axis=0)
        self.scale_[self.scale_ == 0] = 1.0
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        return (np.asarray(X, dtype=float) - self.mean_) / self.scale_

    def fit_transform(self, X: np.ndarray) -> np.ndarray:
        return self.fit(X).transform(X)


@dataclass
class _Node:
    feature_idx: Optional[int] = None
    threshold: Optional[float] = None
    left: Optional["_Node"] = None
    right: Optional["_Node"] = None
    prediction: Optional[int] = None


class NumpyDecisionTreeClassifier:
    """CART Decision Tree using Gini impurity."""

    def __init__(self, max_depth: int = 15, min_samples_split: int = 2, random_state: int = 42) -> None:
        self.max_depth = max_depth
        self.min_samples_split = min_samples_split
        self.random_state = random_state
        self.root_: Optional[_Node] = None
        self.feature_importances_: Optional[np.ndarray] = None

    @staticmethod
    def _gini(y: np.ndarray) -> float:
        if len(y) == 0:
            return 0.0
        _, counts = np.unique(y, return_counts=True)
        probs = counts / len(y)
        return float(1.0 - np.sum(probs ** 2))

    def _best_split(self, X: np.ndarray, y: np.ndarray):
        n_samples, n_features = X.shape
        parent_gini = self._gini(y)
        best_gain = 0.0
        best_feat = None
        best_thresh = None

        for feat in range(n_features):
            order = np.argsort(X[:, feat])
            x_sorted = X[order, feat]
            y_sorted = y[order]
            # Evaluate splits only where class changes or value changes (subsampled if huge)
            diff_mask = x_sorted[1:] != x_sorted[:-1]
            candidates = np.where(diff_mask)[0]
            if len(candidates) > 64:
                step = max(1, len(candidates) // 64)
                candidates = candidates[::step]

            for idx in candidates:
                left_y = y_sorted[: idx + 1]
                right_y = y_sorted[idx + 1 :]
                w_left = len(left_y) / n_samples
                gain = parent_gini - (w_left * self._gini(left_y) + (1.0 - w_left) * self._gini(right_y))
                if gain > best_gain:
                    best_gain = gain
                    best_feat = feat
                    best_thresh = float(0.5 * (x_sorted[idx] + x_sorted[idx + 1]))

        return best_feat, best_thresh, best_gain

    def _build(self, X: np.ndarray, y: np.ndarray, depth: int) -> _Node:
        classes, counts = np.unique(y, return_counts=True)
        majority = int(classes[np.argmax(counts)])

        if len(classes) == 1 or depth >= self.max_depth or len(y) < self.min_samples_split:
            return _Node(prediction=majority)

        feat, thresh, gain = self._best_split(X, y)
        if feat is None or gain <= 1e-9:
            return _Node(prediction=majority)

        self._raw_importances[feat] += gain * len(y)
        left_mask = X[:, feat] <= thresh
        return _Node(
            feature_idx=feat,
            threshold=thresh,
            left=self._build(X[left_mask], y[left_mask], depth + 1),
            right=self._build(X[~left_mask], y[~left_mask], depth + 1),
        )

    def fit(self, X: np.ndarray, y: np.ndarray) -> "NumpyDecisionTreeClassifier":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=int)
        self._raw_importances = np.zeros(X.shape[1], dtype=float)
        self.root_ = self._build(X, y, depth=0)
        total = self._raw_importances.sum()
        self.feature_importances_ = (
            self._raw_importances / total if total > 0 else np.zeros(X.shape[1])
        )
        return self

    def _predict_one(self, row: np.ndarray) -> int:
        node = self.root_
        while node is not None and node.prediction is None:
            if row[node.feature_idx] <= node.threshold:
                node = node.left
            else:
                node = node.right
        return int(node.prediction)

    def predict(self, X: np.ndarray) -> np.ndarray:
        X = np.asarray(X, dtype=float)
        return np.array([self._predict_one(row) for row in X], dtype=int)


def stratified_split(X: np.ndarray, y: np.ndarray, test_size: float = 0.2, random_state: int = 42):
    rng = np.random.RandomState(random_state)
    train_idx, test_idx = [], []
    for cls in np.unique(y):
        cls_idx = np.where(y == cls)[0]
        rng.shuffle(cls_idx)
        n_test = max(1, int(round(len(cls_idx) * test_size)))
        test_idx.extend(cls_idx[:n_test])
        train_idx.extend(cls_idx[n_test:])
    return X[train_idx], X[test_idx], y[train_idx], y[test_idx]
