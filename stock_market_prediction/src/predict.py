import argparse
import json
import joblib

from config import MODEL_DIR, DEFAULT_TICKER, FEATURE_COLUMNS
from src.data_loader import download_stock_data
from src.features import create_features

def predict_latest(ticker):
    metadata = json.loads(
        (MODEL_DIR / "metadata.json").read_text(encoding="utf-8")
    )

    raw = download_stock_data(ticker, metadata.get("period", "10y"))
    df = create_features(raw)
    latest = df.iloc[[-1]]
    X = latest[FEATURE_COLUMNS]

    model = joblib.load(MODEL_DIR / "best_model.pkl")
    scaler = joblib.load(MODEL_DIR / "scaler.pkl")
    model_name = metadata["best_model"]

    X_input = scaler.transform(X) if model_name in {"Logistic Regression", "SVM"} else X

    prediction = int(model.predict(X_input)[0])
    confidence = float(model.predict_proba(X_input)[0].max()) if hasattr(model, "predict_proba") else None

    return {
        "ticker": ticker,
        "date": str(latest.index[-1].date()),
        "close": float(latest["Close"].iloc[0]),
        "prediction": "UP" if prediction == 1 else "DOWN",
        "confidence": confidence,
        "model": model_name
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", default=DEFAULT_TICKER)
    args = parser.parse_args()

    result = predict_latest(args.ticker)
    print("\nLATEST PREDICTION")
    print("-----------------")
    for key, value in result.items():
        if key == "confidence" and value is not None:
            value = f"{value:.2%}"
        print(f"{key}: {value}")
