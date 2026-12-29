import argparse
import json
import joblib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from config import (
    DATA_DIR, MODEL_DIR, REPORT_DIR, VIZ_DIR,
    DEFAULT_TICKER, DEFAULT_PERIOD, TEST_SIZE,
    RANDOM_STATE, FEATURE_COLUMNS
)
from src.data_loader import download_stock_data, save_data
from src.features import create_features
from src.evaluate import (
    evaluate_model, save_confusion_matrix,
    save_results, save_classification_report
)

def train_pipeline(ticker, period):
    for directory in [DATA_DIR, MODEL_DIR, REPORT_DIR, VIZ_DIR]:
        directory.mkdir(parents=True, exist_ok=True)

    print(f"Downloading {ticker} ({period})...")
    raw = download_stock_data(ticker, period)
    save_data(raw, DATA_DIR / "stock_data.csv")

    print("Creating features...")
    df = create_features(raw)

    X = df[FEATURE_COLUMNS]
    y = df["Target"]

    split = int(len(df) * (1 - TEST_SIZE))
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    models = {
        "Logistic Regression": (
            LogisticRegression(max_iter=2000, random_state=RANDOM_STATE),
            X_train_scaled, X_test_scaled
        ),
        "Random Forest": (
            RandomForestClassifier(
                n_estimators=300, max_depth=12, min_samples_leaf=3,
                random_state=RANDOM_STATE, n_jobs=-1
            ),
            X_train, X_test
        ),
        "SVM": (
            SVC(kernel="rbf", C=1.0, probability=True, random_state=RANDOM_STATE),
            X_train_scaled, X_test_scaled
        )
    }

    results = []
    fitted = {}

    for name, (model, train_x, test_x) in models.items():
        print(f"Training {name}...")
        model.fit(train_x, y_train)
        metrics, pred = evaluate_model(model, test_x, y_test, name)
        results.append(metrics)
        fitted[name] = (model, pred)

    results_df = pd.DataFrame(results).sort_values("F1", ascending=False)
    best_name = results_df.iloc[0]["Model"]
    best_model, best_pred = fitted[best_name]

    print("\nMODEL COMPARISON")
    print(results_df.to_string(index=False))
    print(f"\nBest model by F1: {best_name}")

    joblib.dump(best_model, MODEL_DIR / "best_model.pkl")
    joblib.dump(scaler, MODEL_DIR / "scaler.pkl")

    metadata = {
        "ticker": ticker,
        "period": period,
        "best_model": best_name,
        "features": FEATURE_COLUMNS,
        "train_rows": len(X_train),
        "test_rows": len(X_test)
    }
    (MODEL_DIR / "metadata.json").write_text(
        json.dumps(metadata, indent=2), encoding="utf-8"
    )

    save_results(results, REPORT_DIR / "model_results.csv")
    save_classification_report(
        y_test, best_pred, REPORT_DIR / "classification_report.txt"
    )
    save_confusion_matrix(
        y_test, best_pred, best_name, VIZ_DIR / "confusion_matrix.png"
    )

    plt.figure(figsize=(14, 6))
    plt.plot(df.index, df["Close"], label="Close")
    plt.plot(df.index, df["MA20"], label="MA20")
    plt.plot(df.index, df["MA50"], label="MA50")
    plt.title(f"{ticker} Price and Moving Averages")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "price_moving_averages.png", dpi=150)
    plt.close()

    plt.figure(figsize=(6, 5))
    sns.countplot(x=df["Target"])
    plt.title("Target Distribution")
    plt.xlabel("Target (0=DOWN, 1=UP)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(VIZ_DIR / "target_distribution.png", dpi=150)
    plt.close()

    if best_name == "Random Forest":
        importance = pd.Series(
            best_model.feature_importances_, index=FEATURE_COLUMNS
        ).sort_values(ascending=True)
        plt.figure(figsize=(10, 8))
        importance.plot(kind="barh")
        plt.title("Random Forest Feature Importance")
        plt.xlabel("Importance")
        plt.tight_layout()
        plt.savefig(VIZ_DIR / "feature_importance.png", dpi=150)
        plt.close()

    print("\nAll artifacts saved.")
    return results_df

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", default=DEFAULT_TICKER)
    parser.add_argument("--period", default=DEFAULT_PERIOD)
    args = parser.parse_args()
    train_pipeline(args.ticker, args.period)
