"""Data utilities for IoT Smart Grid project.

Provides loading, cleaning, imputation, outlier detection, feature engineering,
and windowing helpers focused on hourly time-series data.
"""

from typing import List, Tuple
import pandas as pd
import numpy as np


def load_data(path: str, ts_col: str = 'Timestamp') -> pd.DataFrame:
    """Load CSV and parse timestamp column."""
    df = pd.read_csv(path, parse_dates=[ts_col])
    df = df.sort_values(ts_col).reset_index(drop=True)
    df[ts_col] = pd.to_datetime(df[ts_col])
    df = df.set_index(ts_col)
    return df


def drop_final_partial_day(df: pd.DataFrame, expected_hours_per_day: int = 24) -> pd.DataFrame:
    """Drop final day if it's not a full day's worth of hours (e.g., last 23 hours).

    Returns a copy with final partial day removed.
    """
    idx = df.index
    if len(idx) == 0:
        return df.copy()
    last_day = idx[-1].normalize()
    day_hours = (idx.normalize() == last_day).sum()
    if day_hours < expected_hours_per_day:
        cutoff = idx[idx.normalize() < last_day][-1]
        return df.loc[:cutoff].copy()
    return df.copy()


def ensure_hourly_index(df: pd.DataFrame) -> pd.DataFrame:
    """Resample or reindex to a continuous hourly DatetimeIndex, preserving existing data.

    Missing hours will be NaN and should be imputed downstream.
    """
    start, end = df.index.min(), df.index.max()
    try:
        full_idx = pd.date_range(start=start, end=end, freq='H')
    except ValueError:
        # Some pandas builds/platforms prefer lowercase 'h'
        full_idx = pd.date_range(start=start, end=end, freq='h')
    return df.reindex(full_idx)


def impute_linear(df: pd.DataFrame, limit: int = 6) -> pd.DataFrame:
    """Simple linear interpolation for short gaps; limit controls max consecutive hours to fill."""
    return df.interpolate(method='time', limit=limit).ffill().bfill()


def detect_outliers_iqr(series: pd.Series) -> pd.Series:
    """Return boolean mask of outliers using IQR method."""
    s = series.dropna()
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return (series < lower) | (series > upper)


def create_lag_features(df: pd.DataFrame, cols: List[str], lags: List[int]) -> pd.DataFrame:
    """Create lag features for given columns and lag hours.

    Example: create_lag_features(df, ['Power_Consumption_kWh'], [24,168])
    """
    out = df.copy()
    for c in cols:
        for l in lags:
            out[f'{c}_lag_{l}'] = out[c].shift(l)
    return out


def create_rolling_stats(df: pd.DataFrame, cols: List[str], windows: List[int]) -> pd.DataFrame:
    """Create rolling mean and std for specified windows (hours)."""
    out = df.copy()
    for c in cols:
        for w in windows:
            out[f'{c}_roll_mean_{w}'] = out[c].rolling(window=w, min_periods=1).mean()
            out[f'{c}_roll_std_{w}'] = out[c].rolling(window=w, min_periods=1).std().fillna(0)
    return out


def make_windows(features: pd.DataFrame, target: pd.Series, window: int = 168) -> Tuple[np.ndarray, np.ndarray, list]:
    """Convert dataframe into overlapping windows (X) and targets (y).

    Returns X: (n_samples, window, n_features), y: (n_samples,), and timestamps of each y (end of window).
    """
    Xs, ys, ts = [], [], []
    arr = features.values
    tarr = target.values
    idx = features.index
    n = len(features)
    for i in range(window, n):
        Xs.append(arr[i - window:i])
        ys.append(tarr[i])
        ts.append(idx[i])
    return np.array(Xs), np.array(ys), ts