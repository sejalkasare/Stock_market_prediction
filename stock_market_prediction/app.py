import streamlit as st

from src.data.stock_search import find_ticker, validate_ticker
from src.data.market_data import get_stock_data
from src.technical.technical import add_technical_indicators
from src.technical.charts import create_candlestick_chart


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def is_valid(value):
    """Check whether a value is a valid number."""
    return value is not None and value == value


def format_value(value):
    """Format a normal numeric value."""
    if is_valid(value):
        return f"{value:.2f}"
    return "N/A"


def format_currency(value):
    """Format a value as Indian Rupees."""
    if is_valid(value):
        return f"₹{value:,.2f}"
    return "N/A"


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="AI Stock Analytics",
    page_icon="📈",
    layout="wide"
)


# =========================================================
# HEADER
# =========================================================

st.title("📈 AI-Powered Stock Market Analytics")

st.caption(
    "Market data • Technical analysis • Machine learning"
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.header("⚙️ Chart Settings")


# =========================================================
# TIME RANGE
# =========================================================

period_options = {
    "1D": "1d",
    "5D": "5d",
    "1M": "1mo",
    "6M": "6mo",
    "1Y": "1y",
    "5Y": "5y",
    "MAX": "max"
}

period_label = st.sidebar.selectbox(
    "📅 Time Range",
    list(period_options.keys()),
    index=2
)

period = period_options[period_label]


# =========================================================
# CANDLE INTERVAL
# =========================================================

interval_options = {
    "1 Minute": "1m",
    "5 Minutes": "5m",
    "10 Minutes": "10m",
    "15 Minutes": "15m",
    "30 Minutes": "30m",
    "1 Hour": "1h",
    "1 Day": "1d"
}

interval_label = st.sidebar.selectbox(
    "⏱️ Candle Interval",
    list(interval_options.keys()),
    index=1
)

interval = interval_options[interval_label]


# =========================================================
# SIDEBAR INFORMATION
# =========================================================

st.sidebar.divider()

st.sidebar.info(
    f"""
### Selected Chart

**Range:** {period_label}

**Interval:** {interval_label}

**Ticker:** Selected after analysis
"""
)


# =========================================================
# SEARCH
# =========================================================

st.subheader("🔎 Search Company")

company = st.text_input(
    "Enter company name or ticker",
    value="Reliance Industries",
    placeholder="Example: Reliance Industries"
)


# =========================================================
# ANALYZE BUTTON
# =========================================================

if st.button("🚀 Analyze Stock", type="primary"):

    try:

        # =================================================
        # FIND TICKER
        # =================================================

        ticker = find_ticker(company)

        st.write(f"**Company:** {company}")
        st.write(f"**Ticker:** `{ticker}`")


        # =================================================
        # VALIDATE TICKER
        # =================================================

        with st.spinner("Validating ticker..."):

            if not validate_ticker(ticker):

                st.error(
                    f"No valid market data found for `{ticker}`."
                )

                st.stop()


        st.success(
            f"Ticker `{ticker}` validated successfully."
        )


        # =================================================
        # DOWNLOAD MARKET DATA
        # =================================================

        with st.spinner(
            f"Downloading {interval_label} market data..."
        ):

            df = get_stock_data(
                ticker=ticker,
                period=period,
                interval=interval
            )


        # =================================================
        # CHECK DATA
        # =================================================

        if df is None or df.empty:

            st.error(
                "No market data available for this selection."
            )

            st.stop()


        # =================================================
        # TECHNICAL INDICATORS
        # =================================================

        df = add_technical_indicators(df)


        # =================================================
        # LATEST DATA
        # =================================================

        latest = df.iloc[-1]

        current_price = latest["Close"]
        day_open = latest["Open"]
        day_high = latest["High"]
        day_low = latest["Low"]
        volume = latest["Volume"]


        # =================================================
        # MARKET OVERVIEW
        # =================================================

        st.subheader("📊 Market Overview")

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric(
            "Latest Price",
            format_currency(current_price)
        )

        col2.metric(
            "Open",
            format_currency(day_open)
        )

        col3.metric(
            "High",
            format_currency(day_high)
        )

        col4.metric(
            "Low",
            format_currency(day_low)
        )

        col5.metric(
            "Volume",
            f"{volume:,.0f}"
        )


        # =================================================
        # CHART INFORMATION
        # =================================================

        st.caption(
            f"📅 Range: **{period_label}**  |  "
            f"⏱️ Interval: **{interval_label}**  |  "
            f"Data points: **{len(df):,}**"
        )


        # =================================================
        # PROFESSIONAL CANDLESTICK CHART
        # =================================================

        st.subheader("🕯️ Professional Price Chart")

        fig = create_candlestick_chart(
            df,
            ticker
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


        # =================================================
        # TECHNICAL INDICATORS
        # =================================================

        st.subheader("📉 Technical Indicators")

        col1, col2, col3, col4 = st.columns(4)


        # -------------------------------------------------
        # MA20
        # -------------------------------------------------

        ma20 = df["MA20"].iloc[-1]

        col1.metric(
            "MA20",
            format_currency(ma20)
        )


        # -------------------------------------------------
        # MA50
        # -------------------------------------------------

        ma50 = df["MA50"].iloc[-1]

        col2.metric(
            "MA50",
            format_currency(ma50)
        )


        # -------------------------------------------------
        # MA200
        # -------------------------------------------------

        ma200 = df["MA200"].iloc[-1]

        col3.metric(
            "MA200",
            format_currency(ma200)
        )


        # -------------------------------------------------
        # RSI
        # -------------------------------------------------

        rsi = df["RSI14"].iloc[-1]

        col4.metric(
            "RSI 14",
            format_value(rsi)
        )


        # =================================================
        # MACD
        # =================================================

        st.subheader("📊 MACD")

        col1, col2, col3 = st.columns(3)

        macd = df["MACD"].iloc[-1]
        signal = df["MACD_Signal"].iloc[-1]
        histogram = df["MACD_Histogram"].iloc[-1]

        col1.metric(
            "MACD",
            format_value(macd)
        )

        col2.metric(
            "Signal",
            format_value(signal)
        )

        col3.metric(
            "Histogram",
            format_value(histogram)
        )


        # =================================================
        # BOLLINGER BANDS
        # =================================================

        st.subheader("📏 Bollinger Bands")

        col1, col2, col3 = st.columns(3)

        upper_band = df["BB_Upper"].iloc[-1]
        middle_band = df["BB_Middle"].iloc[-1]
        lower_band = df["BB_Lower"].iloc[-1]

        col1.metric(
            "Upper Band",
            format_currency(upper_band)
        )

        col2.metric(
            "Middle Band",
            format_currency(middle_band)
        )

        col3.metric(
            "Lower Band",
            format_currency(lower_band)
        )


        # =================================================
        # ATR
        # =================================================

        st.subheader("⚠️ Volatility")

        atr = df["ATR14"].iloc[-1]

        st.metric(
            "ATR 14",
            format_currency(atr)
        )


        # =================================================
        # TECHNICAL SUMMARY
        # =================================================

        st.subheader("🧠 Technical Summary")

        col1, col2, col3 = st.columns(3)


        # -------------------------------------------------
        # TREND
        # -------------------------------------------------

        if (
            is_valid(ma20)
            and is_valid(ma50)
            and is_valid(ma200)
        ):

            if (
                current_price > ma20
                and ma20 > ma50
                and ma50 > ma200
            ):

                trend = "🟢 Bullish"

            elif (
                current_price < ma20
                and ma20 < ma50
                and ma50 < ma200
            ):

                trend = "🔴 Bearish"

            else:

                trend = "🟡 Neutral"

        else:

            trend = "⚪ Insufficient Data"


        col1.metric(
            "Trend",
            trend
        )


        # -------------------------------------------------
        # RSI STATUS
        # -------------------------------------------------

        if is_valid(rsi):

            if rsi >= 70:

                rsi_status = "🔴 Overbought"

            elif rsi <= 30:

                rsi_status = "🟢 Oversold"

            else:

                rsi_status = "🟡 Neutral"

        else:

            rsi_status = "⚪ N/A"


        col2.metric(
            "RSI Status",
            rsi_status
        )


        # -------------------------------------------------
        # MACD STATUS
        # -------------------------------------------------

        if (
            is_valid(macd)
            and is_valid(signal)
        ):

            if macd > signal:

                macd_status = "🟢 Positive"

            else:

                macd_status = "🔴 Negative"

        else:

            macd_status = "⚪ N/A"


        col3.metric(
            "MACD Status",
            macd_status
        )


        # =================================================
        # DATA SUMMARY
        # =================================================

        st.subheader("📋 Data Information")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Data Points",
            f"{len(df):,}"
        )

        col2.metric(
            "Time Range",
            period_label
        )

        col3.metric(
            "Candle Interval",
            interval_label
        )


        # =================================================
        # RAW DATA
        # =================================================

        with st.expander(
            "📋 View Market & Technical Data"
        ):

            st.dataframe(
                df.tail(50),
                use_container_width=True
            )


    # =====================================================
    # ERROR HANDLING
    # =====================================================

    except Exception as e:

        st.error(
            f"Unable to analyze {company}: {e}"
        )

        st.info(
            "Try another ticker, time range, or candle interval."
        )