import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def create_candlestick_chart(
    df: pd.DataFrame,
    ticker: str
) -> go.Figure:
    """
    Create a professional multi-panel stock chart.

    Panels:
    1. Candlestick + Moving Averages + Bollinger Bands
    2. Volume
    3. RSI
    4. MACD
    """

    data = df.copy()

    # =====================================================
    # CREATE FIGURE
    # =====================================================

    fig = make_subplots(
        rows=4,
        cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.55, 0.15, 0.15, 0.15],
        subplot_titles=(
            "Price",
            "Volume",
            "RSI (14)",
            "MACD"
        )
    )

    # =====================================================
    # CANDLESTICK
    # =====================================================

    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data["Open"],
            high=data["High"],
            low=data["Low"],
            close=data["Close"],
            name="Price"
        ),
        row=1,
        col=1
    )

    # =====================================================
    # MOVING AVERAGES
    # =====================================================

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA20"],
            mode="lines",
            name="MA20",
            line=dict(width=1.5)
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA50"],
            mode="lines",
            name="MA50",
            line=dict(width=1.5)
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MA200"],
            mode="lines",
            name="MA200",
            line=dict(width=1.5)
        ),
        row=1,
        col=1
    )

    # =====================================================
    # BOLLINGER BANDS
    # =====================================================

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["BB_Upper"],
            mode="lines",
            name="BB Upper",
            line=dict(width=1, dash="dot")
        ),
        row=1,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["BB_Lower"],
            mode="lines",
            name="BB Lower",
            line=dict(width=1, dash="dot")
        ),
        row=1,
        col=1
    )

    # =====================================================
    # VOLUME
    # =====================================================

    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data["Volume"],
            name="Volume",
            opacity=0.5
        ),
        row=2,
        col=1
    )

    # =====================================================
    # RSI
    # =====================================================

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["RSI14"],
            mode="lines",
            name="RSI",
            line=dict(width=1.5)
        ),
        row=3,
        col=1
    )

    # RSI 70 line
    fig.add_hline(
        y=70,
        line_dash="dash",
        row=3,
        col=1
    )

    # RSI 30 line
    fig.add_hline(
        y=30,
        line_dash="dash",
        row=3,
        col=1
    )

    # =====================================================
    # MACD
    # =====================================================

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MACD"],
            mode="lines",
            name="MACD",
            line=dict(width=1.5)
        ),
        row=4,
        col=1
    )

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data["MACD_Signal"],
            mode="lines",
            name="Signal",
            line=dict(width=1.5)
        ),
        row=4,
        col=1
    )

    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data["MACD_Histogram"],
            name="Histogram",
            opacity=0.5
        ),
        row=4,
        col=1
    )

    # =====================================================
    # LAYOUT
    # =====================================================

    fig.update_layout(
        title=f"{ticker} — Professional Technical Analysis",
        height=1000,
        hovermode="x unified",
        xaxis_rangeslider_visible=False,
        template="plotly_white",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0
        ),
        margin=dict(
            l=50,
            r=50,
            t=100,
            b=50
        )
    )

    # =====================================================
    # AXIS LABELS
    # =====================================================

    fig.update_yaxes(
        title_text="Price",
        row=1,
        col=1
    )

    fig.update_yaxes(
        title_text="Volume",
        row=2,
        col=1
    )

    fig.update_yaxes(
        title_text="RSI",
        range=[0, 100],
        row=3,
        col=1
    )

    fig.update_yaxes(
        title_text="MACD",
        row=4,
        col=1
    )

    fig.update_xaxes(
        rangeslider_visible=False
    )

    return fig