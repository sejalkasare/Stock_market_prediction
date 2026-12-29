import numpy as np
import pandas as pd

from src.features import create_features, calculate_rsi

def sample_data(rows=180):
    dates = pd.date_range("2020-01-01", periods=rows, freq="D")
    close = 100 + np.cumsum(np.random.default_rng(42).normal(0, 1, rows))
    return pd.DataFrame({
        "Open": close - 0.5,
        "High": close + 1,
        "Low": close - 1,
        "Close": close,
        "Volume": 100000
    }, index=dates)

def test_rsi_range():
    values = calculate_rsi(sample_data()["Close"]).dropna()
    assert (values >= 0).all()
    assert (values <= 100).all()

def test_feature_creation():
    output = create_features(sample_data())
    assert "Target" in output.columns
    assert "MA20" in output.columns
    assert "RSI_14" in output.columns
    assert "MACD" in output.columns
    assert output["Target"].isin([0, 1]).all()
    assert len(output) > 0
