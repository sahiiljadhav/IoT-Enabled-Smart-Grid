"""Model training utilities: baselines and LSTM experiments."""

from typing import Tuple, Optional
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor

# Optional: TensorFlow may not be available in all environments.
try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
    from tensorflow.keras.callbacks import EarlyStopping
    TF_AVAILABLE = True
except Exception:
    TF_AVAILABLE = False


def train_ridge(X_train: np.ndarray, y_train: np.ndarray, alpha: float = 1.0) -> Ridge:
    model = Ridge(alpha=alpha)
    model.fit(X_train, y_train)
    return model


def train_rf(X_train: np.ndarray, y_train: np.ndarray, n_estimators: int = 100, max_depth: Optional[int] = None) -> RandomForestRegressor:
    model = RandomForestRegressor(n_estimators=n_estimators, max_depth=max_depth, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    return model


def build_lstm_model(input_shape: Tuple[int, int], units: int = 128, dropout: float = 0.2):
    """Return a compiled LSTM model (Keras Sequential)."""
    if not TF_AVAILABLE:
        raise RuntimeError('TensorFlow/Keras not available in environment')
    model = Sequential()
    model.add(LSTM(units, input_shape=input_shape, return_sequences=True))
    model.add(Dropout(dropout))
    model.add(LSTM(max(units // 2, 16), return_sequences=False))
    model.add(Dropout(dropout))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    return model


def train_lstm(X_train: np.ndarray, y_train: np.ndarray, X_val: Optional[np.ndarray] = None, y_val: Optional[np.ndarray] = None, epochs: int = 100, batch_size: int = 64, patience: int = 10):
    """Train LSTM model with early stopping; returns model and history."""
    if not TF_AVAILABLE:
        raise RuntimeError('TensorFlow/Keras not available in environment')
    n_timesteps, n_features = X_train.shape[1], X_train.shape[2]
    model = build_lstm_model((n_timesteps, n_features))
    callbacks = [EarlyStopping(monitor='val_loss', patience=patience, restore_best_weights=True)]
    history = model.fit(X_train, y_train, validation_data=(X_val, y_val) if X_val is not None else None,
                        epochs=epochs, batch_size=batch_size, callbacks=callbacks, verbose=2)
    return model, history