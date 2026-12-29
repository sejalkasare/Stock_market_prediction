from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"
VIZ_DIR = BASE_DIR / "visualizations"

DEFAULT_TICKER = "TCS.NS"
DEFAULT_PERIOD = "10y"
TEST_SIZE = 0.20
RANDOM_STATE = 42

FEATURE_COLUMNS = [
    "Open", "High", "Low", "Close", "Volume",
    "Daily_Return", "MA20", "MA50", "MA100",
    "Volatility", "High_Low_Range", "Open_Close_Diff",
    "Momentum_10", "RSI_14", "MACD", "MACD_Signal",
    "BB_Middle", "BB_Upper", "BB_Lower",
    "Return_Lag_1", "Return_Lag_2", "Return_Lag_3",
    "Return_Lag_5", "Return_Lag_10"
]
