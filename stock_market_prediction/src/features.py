import numpy as np
import pandas as pd

def calculate_rsi(series: pd.Series, window: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()
    rs = avg_gain / avg_loss.replace(0, np.nan)
    return 100 - (100 / (1 + rs))

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()

    data["Daily_Return"] = data["Close"].pct_change()
    data["MA20"] = data["Close"].rolling(20).mean()
    data["MA50"] = data["Close"].rolling(50).mean()
    data["MA100"] = data["Close"].rolling(100).mean()
    data["Volatility"] = data["Daily_Return"].rolling(20).std()
    data["High_Low_Range"] = data["High"] - data["Low"]
    data["Open_Close_Diff"] = data["Close"] - data["Open"]
    data["Momentum_10"] = data["Close"] / data["Close"].shift(10) - 1

    data["RSI_14"] = calculate_rsi(data["Close"], 14)

    ema12 = data["Close"].ewm(span=12, adjust=False).mean()
    ema26 = data["Close"].ewm(span=26, adjust=False).mean()
    data["MACD"] = ema12 - ema26
    data["MACD_Signal"] = data["MACD"].ewm(span=9, adjust=False).mean()

    data["BB_Middle"] = data["Close"].rolling(20).mean()
    bb_std = data["Close"].rolling(20).std()
    data["BB_Upper"] = data["BB_Middle"] + 2 * bb_std
    data["BB_Lower"] = data["BB_Middle"] - 2 * bb_std

    for lag in [1, 2, 3, 5, 10]:
        data[f"Return_Lag_{lag}"] = data["Daily_Return"].shift(lag)

    data["Tomorrow_Close"] = data["Close"].shift(-1)
    data["Target"] = (data["Tomorrow_Close"] > data["Close"]).astype(int)

    return data.dropna().copy()
