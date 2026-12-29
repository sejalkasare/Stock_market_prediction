# Stock Market Trend Prediction

End-to-end ML project that predicts whether the next trading day's close will move UP (1) or DOWN (0) from historical OHLCV data.

Educational project only; not financial advice or a guaranteed trading system.

## Structure

```text
stock-market-prediction/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/.gitkeep
├── models/.gitkeep
├── reports/.gitkeep
├── visualizations/.gitkeep
├── notebooks/README.md
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── features.py
│   ├── evaluate.py
│   ├── train.py
│   └── predict.py
└── tests/test_features.py
```

## Setup

Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Train

Default ticker:
```bash
python -m src.train
```

Other examples:
```bash
python -m src.train --ticker RELIANCE.NS
python -m src.train --ticker INFY.NS
python -m src.train --ticker AAPL
```

The pipeline downloads data from Yahoo Finance, engineers features, uses a chronological 80/20 split, trains Logistic Regression, Random Forest and SVM, evaluates them, selects the best model by F1 score, and saves artifacts.

## Predict

```bash
python -m src.predict --ticker TCS.NS
```

## Dashboard

```bash
streamlit run app.py
```

## Tests

```bash
pytest -q
```

## Target

`Target = 1` when tomorrow's closing price is greater than today's close; otherwise `0`.

Do not put invented accuracy numbers on your resume. Use the actual results produced by the project.
