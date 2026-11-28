"""Exact NumPy OLS Linear Regression, Ridge Regression & StandardScaler fallback.

Used automatically only if `scikit-learn` is not installed. Never presented as
`scikit-learn` results — reports exact backend name in output metrics.
"""

from __future__ import annotations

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


class NumpyLinearRegression:
    def fit(self, X: np.ndarray, y: np.ndarray) -> "NumpyLinearRegression":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        X_aug = np.column_stack([np.ones(X.shape[0]), X])
        params, _, _, _ = np.linalg.lstsq(X_aug, y, rcond=None)
        self.intercept_ = float(params[0])
        self.coef_ = params[1:]
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.intercept_ + np.asarray(X, dtype=float) @ self.coef_


class NumpyRidgeRegression:
    """Closed-form Ridge Regression (L2 regularization) with unpenalized intercept."""

    def __init__(self, alpha: float = 10.0) -> None:
        self.alpha = float(alpha)

    def fit(self, X: np.ndarray, y: np.ndarray) -> "NumpyRidgeRegression":
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        self.intercept_ = float(np.mean(y))
        y_centered = y - self.intercept_
        n_features = X.shape[1]
        A = X.T @ X + self.alpha * np.eye(n_features)
        self.coef_ = np.linalg.solve(A, X.T @ y_centered)
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.intercept_ + np.asarray(X, dtype=float) @ self.coef_


def numpy_train_test_split(X: np.ndarray, y: np.ndarray, test_size: float = 0.2, random_state: int = 42):
    rng = np.random.RandomState(random_state)
    n = len(X)
    idx = rng.permutation(n)
    n_test = int(round(n * test_size))
    return X[idx[n_test:]], X[idx[:n_test]], y[idx[n_test:]], y[idx[:n_test]]
