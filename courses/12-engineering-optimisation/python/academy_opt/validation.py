"""Holdout scores. A training score is not accepted here."""

from __future__ import annotations

import numpy as np
from sklearn.model_selection import GroupKFold, KFold

from academy_opt.classroom import split_scores


def sibling_demonstration() -> dict[str, float]:
    return split_scores()


def grouped_holdout_metrics(
    features: np.ndarray,
    target: np.ndarray,
    groups: np.ndarray,
    predict_fold,
) -> dict[str, float | list[int]]:
    """Out-of-fold metrics. predict_fold(train_index, test_index) returns test predictions."""
    splitter = GroupKFold(n_splits=4)
    mean = np.full(target.shape, np.nan, dtype=float)
    fold_sizes: list[int] = []
    for train_index, test_index in splitter.split(features, groups=groups):
        predicted = np.asarray(predict_fold(train_index, test_index), dtype=float)
        if predicted.shape != test_index.shape:
            raise ValueError("a fold prediction must cover every held-out row")
        mean[test_index] = predicted
        fold_sizes.append(int(test_index.size))
    if not np.isfinite(mean).all():
        raise RuntimeError("grouped cross-validation left a row without a prediction")
    residual = target - mean
    total = float(np.sum((target - np.mean(target)) ** 2))
    residual_ss = float(np.sum(residual**2))
    r2 = 1.0 - residual_ss / total if total > 0.0 else 1.0
    return {
        "r2": float(r2),
        "rmse": float(np.sqrt(np.mean(residual**2))),
        "mae": float(np.mean(np.abs(residual))),
        "fold_sizes": fold_sizes,
        "held_out_count": int(target.size),
    }


def random_holdout_r2(features: np.ndarray, target: np.ndarray, predict_fold, seed: int = 0) -> float:
    splitter = KFold(n_splits=4, shuffle=True, random_state=int(seed))
    mean = np.full(target.shape, np.nan, dtype=float)
    for train_index, test_index in splitter.split(features):
        mean[test_index] = np.asarray(predict_fold(train_index, test_index), dtype=float)
    residual = target - mean
    total = float(np.sum((target - np.mean(target)) ** 2))
    return float(1.0 - np.sum(residual**2) / total) if total > 0.0 else 1.0
