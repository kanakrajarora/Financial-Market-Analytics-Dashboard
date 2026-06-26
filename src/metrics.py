import pandas as pd
import numpy as np

def prepare_data(df):
    """
    Prepare stock data for analysis.
    """

    df = df.copy()

    df["date"] = pd.to_datetime(df["date"])

    df = df.sort_values("date")

    df.reset_index(drop=True, inplace=True)

    return df

def calculate_sma(df):

    df["SMA20"] = df["close"].rolling(20).mean()

    df["SMA50"] = df["close"].rolling(50).mean()

    return df

def calculate_ema(df):

    df["EMA20"] = df["close"].ewm(span=20).mean()

    df["EMA50"] = df["close"].ewm(span=50).mean()

    return df

def calculate_daily_returns(df):

    df["Daily Return"] = df["close"].pct_change()

    return df

def calculate_monthly_returns(df):

    monthly = (
        df
        .set_index("date")
        ["close"]
        .resample("ME")
        .last()
        .pct_change()
    )

    return monthly

def calculate_yearly_returns(df):

    yearly = (
        df
        .set_index("date")
        ["close"]
        .resample("YE")
        .last()
        .pct_change()
    )

    return yearly

def calculate_rolling_volatility(df):

    df["Rolling Volatility"] = (

        df["Daily Return"]

        .rolling(20)

        .std()

        * np.sqrt(252)

    )

    return df

def calculate_sharpe_ratio(df, risk_free_rate=0.02):

    returns = df["Daily Return"].dropna()

    annual_return = returns.mean() * 252

    annual_volatility = returns.std() * np.sqrt(252)

    sharpe = (

        annual_return - risk_free_rate

    ) / annual_volatility

    return round(sharpe, 4)

def calculate_drawdown(df):

    cumulative = (

        1 + df["Daily Return"]

    ).cumprod()

    peak = cumulative.cummax()

    drawdown = (

        cumulative - peak

    ) / peak

    return drawdown.min()

def calculate_cagr(df):

    years = len(df) / 252

    cagr = (

        df["close"].iloc[-1]

        /

        df["close"].iloc[0]

    ) ** (1 / years) - 1

    return cagr

def generate_summary(df):

    summary = {

        "Latest Price":

            round(df["close"].iloc[-1],2),

        "Average Price":

            round(df["close"].mean(),2),

        "Highest Price":

            round(df["close"].max(),2),

        "Lowest Price":

            round(df["close"].min(),2),

        "52 Week High":

            round(df.tail(252)["close"].max(),2),

        "52 Week Low":

            round(df.tail(252)["close"].min(),2),

        "Average Volume":

            int(df["volume"].mean()),

        "Sharpe Ratio":

            round(calculate_sharpe_ratio(df),4),

        "Maximum Drawdown":

            round(calculate_drawdown(df),4),

        "CAGR":

            round(calculate_cagr(df)*100,2)

    }

    return summary

def run_financial_analysis(df):

    df = prepare_data(df)

    df = calculate_sma(df)

    df = calculate_ema(df)

    df = calculate_daily_returns(df)

    df = calculate_rolling_volatility(df)

    summary = generate_summary(df)

    monthly = calculate_monthly_returns(df)

    yearly = calculate_yearly_returns(df)

    return df, summary, monthly, yearly