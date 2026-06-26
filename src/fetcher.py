import pandas as pd
import yfinance as yf


def fetch_stock_data(ticker: str, start: str, end=None):
    """
    Fetch historical stock data from Yahoo Finance.
    """

    df = yf.download(
        ticker,
        start=start,
        end=end,
        auto_adjust=True,
        progress=False
    )

    if df.empty:
        return pd.DataFrame()

    # Handle MultiIndex columns (new yfinance versions)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    df.reset_index(inplace=True)

    df.columns = [str(col).lower() for col in df.columns]

    df["ticker"] = ticker

    return df