"""Evaluation utilities: metrics, CV helpers, and plotting helpers."""

from typing import Dict, Tuple
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import matplotlib.pyplot as plt


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    return {'RMSE': rmse, 'MAE': mae, 'R2': r2}


def plot_pred_vs_actual(timestamps, y_true: np.ndarray, y_pred: np.ndarray, title: str = 'Predicted vs Actual'):
    plt.figure(figsize=(12,4))
    plt.plot(timestamps, y_true, label='Actual')
    plt.plot(timestamps, y_pred, label='Predicted')
    plt.legend()
    plt.title(title)
    plt.xlabel('Timestamp')
    plt.ylabel('Energy_Efficiency_Score')
    plt.tight_layout()
    return plt


def rolling_origin_splits(n_samples: int, initial_train_size: int, horizon: int, step: int):
    """Yield (train_start, train_end, test_start, test_end) index tuples for rolling-origin CV."""
    splits = []
    train_start = 0
    train_end = initial_train_size
    while train_end + horizon <= n_samples:
        test_start = train_end
        test_end = train_end + horizon
        splits.append((train_start, train_end, test_start, test_end))
        train_end += step
    return tuple(splits)