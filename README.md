# Stock Market Trend Prediction

A Python project with two parts:

1. **Machine learning pipeline** that predicts whether the next trading day's close will move UP or DOWN.
2. **Streamlit dashboard** that shows candlestick charts and technical indicators for a stock.

> Educational project only. This is not financial advice.

## Features

- Downloads stock data from Yahoo Finance
- Builds features such as moving averages, RSI, MACD and Bollinger Bands
- Trains Logistic Regression, Random Forest and SVM using a time-based 80/20 split
- Selects the best model by F1 score
- Dashboard with price, volume, RSI and MACD charts, ATR and a trend summary

## Tech Stack

Python, pandas, NumPy, scikit-learn, yfinance, Streamlit, Plotly, Matplotlib, Seaborn, pytest

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS / Linux
pip install -r requirements.txt
```

## Usage

```bash
python -m src.train --ticker RELIANCE.NS     # train the models
python -m src.predict --ticker RELIANCE.NS   # get a prediction
streamlit run app.py                         # open the dashboard
pytest -q                                    # run tests
```

Train before you predict. The trained model files are not stored in this repository.

## Results

RELIANCE.NS, 10 years of data, 475 test days:

| Model | Accuracy | F1 | ROC AUC |
|---|---|---|---|
| Random Forest | 0.51 | 0.60 | 0.56 |
| Logistic Regression | 0.47 | 0.57 | 0.45 |
| SVM | 0.50 | 0.53 | 0.47 |

Accuracy is close to 50%, about the same as guessing. Daily price direction is very hard to predict from price history alone.

![Price and moving averages](visualizations/price_moving_averages.png)
![Feature importance](visualizations/feature_importance.png)

## Project Structure

```text
├── app.py                 # Streamlit dashboard
├── config.py              # settings
├── requirements.txt
├── src/
│   ├── data_loader.py     # data for training
│   ├── features.py        # feature engineering
│   ├── train.py
│   ├── evaluate.py
│   ├── predict.py
│   ├── data/              # ticker search and market data
│   └── technical/         # indicators and charts
├── tests/
└── visualizations/
```
