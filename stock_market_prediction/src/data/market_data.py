import pandas as pd
import yfinance as yf


def get_stock_data(
    ticker: str,
    period: str = "1y",
    interval: str = "1d"
) -> pd.DataFrame:

    if not ticker or not ticker.strip():
        raise ValueError("Ticker cannot be empty.")

    ticker = ticker.strip().upper()

    try:
        data = yf.download(
            ticker,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False
        )
    except Exception as e:
        raise RuntimeError(
            f"Failed to download data for {ticker}: {e}"
        )

    if data is None or data.empty:
        raise ValueError(
            f"No market data found for {ticker}. "
            f"Period={period}, Interval={interval}"
        )

    # Handle yfinance MultiIndex columns
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    required_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data = data[required_columns].copy()

    data = data.sort_index()

    data = data[
        ~data.index.duplicated(keep="last")
    ]

    data = data.dropna(
        subset=required_columns
    )

    if data.empty:
        raise ValueError(
            f"No valid market data remains for {ticker}."
        )

    return data


if __name__ == "__main__":

    ticker = "RELIANCE.NS"

    print("Testing 5-minute data...")

    df = get_stock_data(
        ticker,
        period="5d",
        interval="5m"
    )

    print("\nTicker:", ticker)
    print("Rows:", len(df))

    print("\nLatest data:")
    print(df.tail())

    print("\nColumns:")
    print(df.columns.tolist())