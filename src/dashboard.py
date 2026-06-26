import os

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.config import ASSETS_DIR

def plot_price_trend(df):

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["close"],
            name="Close",
            line=dict(width=3)
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["SMA20"],
            name="SMA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["SMA50"],
            name="SMA50"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["EMA20"],
            name="EMA20"
        )
    )

    fig.add_trace(
        go.Scatter(
            x=df["date"],
            y=df["EMA50"],
            name="EMA50"
        )
    )

    fig.update_layout(
        title="Price Trend with Moving Averages",
        template="plotly_white",
        hovermode="x unified"
    )

    fig.write_html(ASSETS_DIR / "price_trend.html")

    return fig

def plot_candlestick(df):

    fig = go.Figure()

    fig.add_trace(

        go.Candlestick(

            x=df["date"],

            open=df["open"],

            high=df["high"],

            low=df["low"],

            close=df["close"]

        )

    )

    fig.update_layout(

        title="Candlestick Chart",

        template="plotly_white"

    )

    fig.write_html(

        ASSETS_DIR / "candlestick.html"

    )

    return fig

def plot_volume(df):

    fig = px.bar(

        df,

        x="date",

        y="volume",

        title="Trading Volume"

    )

    fig.update_layout(

        template="plotly_white"

    )

    fig.write_html(

        ASSETS_DIR / "volume.html"

    )

    return fig

def plot_returns(df):

    fig = px.line(

        df,

        x="date",

        y="Daily Return",

        title="Daily Returns"

    )

    fig.update_layout(

        template="plotly_white"

    )

    fig.write_html(

        ASSETS_DIR / "returns.html"

    )

    return fig

def plot_volatility(df):

    fig = px.line(

        df,

        x="date",

        y="Rolling Volatility",

        title="Rolling Volatility"

    )

    fig.update_layout(

        template="plotly_white"

    )

    fig.write_html(

        ASSETS_DIR / "volatility.html"

    )

    return fig

def create_dashboard(df):

    fig = make_subplots(

        rows=2,

        cols=2,

        subplot_titles=(

            "Closing Price",

            "Volume",

            "Daily Return",

            "Rolling Volatility"

        )

    )

    fig.add_trace(

        go.Scatter(

            x=df["date"],

            y=df["close"],

            name="Close"

        ),

        row=1,

        col=1

    )

    fig.add_trace(

        go.Bar(

            x=df["date"],

            y=df["volume"],

            name="Volume"

        ),

        row=1,

        col=2

    )

    fig.add_trace(

        go.Scatter(

            x=df["date"],

            y=df["Daily Return"],

            name="Return"

        ),

        row=2,

        col=1

    )

    fig.add_trace(

        go.Scatter(

            x=df["date"],

            y=df["Rolling Volatility"],

            name="Volatility"

        ),

        row=2,

        col=2

    )

    fig.update_layout(

        height=900,

        title="Financial Market Analytics Dashboard",

        template="plotly_white",

        showlegend=False

    )

    fig.write_html(

        ASSETS_DIR / "dashboard.html"

    )

    try:

        fig.write_image(

            ASSETS_DIR / "dashboard.png"

        )

    except Exception:

        pass

    fig.show()

def generate_dashboard(df):

    plot_price_trend(df)

    plot_candlestick(df)

    plot_volume(df)

    plot_returns(df)

    plot_volatility(df)

    create_dashboard(df)