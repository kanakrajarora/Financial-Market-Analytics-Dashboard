import pandas as pd
import numpy as np

from src.fetcher import fetch_stock_data


class MarketComparison:

    """
    Multi-stock comparison engine.
    """

    def __init__(self, tickers, start_date):

        self.tickers = tickers
        self.start_date = start_date

        self.data = None

    ############################################################
    # Download all stocks
    ############################################################

    def download(self):

        frames = []

        for ticker in self.tickers:

            print(f"Downloading {ticker}...")

            df = fetch_stock_data(
                ticker=ticker,
                start=self.start_date
            )

            if not df.empty:
                frames.append(df)

        self.data = pd.concat(
            frames,
            ignore_index=True
        )

        return self.data

    ############################################################
    # Pivot Closing Prices
    ############################################################

    def pivot_close(self):

        close = self.data.pivot(

            index="date",

            columns="ticker",

            values="close"

        )

        return close

    ############################################################
    # Daily Returns
    ############################################################

    def daily_returns(self):

        close = self.pivot_close()

        returns = close.pct_change()

        return returns

    ############################################################
    # Normalized Prices
    ############################################################

    def normalized_prices(self):

        close = self.pivot_close()

        normalized = close / close.iloc[0] * 100

        return normalized

    ############################################################
    # Correlation Matrix
    ############################################################

    def correlation(self):

        returns = self.daily_returns()

        return returns.corr()

    ############################################################
    # Annual Returns
    ############################################################

    def annual_returns(self):

        close = self.pivot_close()

        annual = {}

        years = len(close) / 252

        for stock in close.columns:

            first = close[stock].iloc[0]

            last = close[stock].iloc[-1]

            annual[stock] = (

                (last / first)

                ** (1 / years)

                - 1

            ) * 100

        return pd.Series(annual).sort_values(
            ascending=False
        )

    ############################################################
    # Annual Volatility
    ############################################################

    def volatility(self):

        returns = self.daily_returns()

        vol = (

            returns.std()

            * np.sqrt(252)

            * 100

        )

        return vol.sort_values()

    ############################################################
    # Best Performer
    ############################################################

    def best_stock(self):

        annual = self.annual_returns()

        return annual.idxmax(), annual.max()

    ############################################################
    # Worst Performer
    ############################################################

    def worst_stock(self):

        annual = self.annual_returns()

        return annual.idxmin(), annual.min()

    ############################################################
    # Summary
    ############################################################

    def summary(self):

        best, best_return = self.best_stock()

        worst, worst_return = self.worst_stock()

        summary = {

            "Stocks Analysed":

                len(self.tickers),

            "Best Performer":

                best,

            "Best CAGR":

                round(best_return,2),

            "Worst Performer":

                worst,

            "Worst CAGR":

                round(worst_return,2)

        }

        return summary