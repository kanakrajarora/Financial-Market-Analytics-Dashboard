import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from src.config import ASSETS_DIR


class MarketDashboard:

    """
    Interactive dashboard for comparing multiple stocks.
    """

    def __init__(self, comparison):

        self.comparison = comparison

    ####################################################################
    # Relative Performance
    ####################################################################

    def relative_performance(self):

        df = self.comparison.normalized_prices()

        fig = go.Figure()

        for stock in df.columns:

            fig.add_trace(

                go.Scatter(

                    x=df.index,

                    y=df[stock],

                    mode="lines",

                    name=stock

                )

            )

        fig.update_layout(

            title="Relative Performance (Normalized to 100)",

            template="plotly_white",

            hovermode="x unified",

            xaxis_title="Date",

            yaxis_title="Normalized Price"

        )

        fig.write_html(

            ASSETS_DIR / "relative_performance.html"

        )

        return fig

    ####################################################################
    # Annual Return Comparison
    ####################################################################

    def annual_returns(self):

        annual = self.comparison.annual_returns()

        fig = px.bar(

            x=annual.index,

            y=annual.values,

            text=annual.round(2),

            labels={

                "x": "Stock",

                "y": "CAGR (%)"

            },

            title="Annualized Growth (CAGR)"

        )

        fig.update_traces(

            textposition="outside"

        )

        fig.update_layout(

            template="plotly_white"

        )

        fig.write_html(

            ASSETS_DIR / "annual_returns.html"

        )

        return fig

    ####################################################################
    # Volatility Comparison
    ####################################################################

    def volatility(self):

        vol = self.comparison.volatility()

        fig = px.bar(

            x=vol.index,

            y=vol.values,

            text=vol.round(2),

            labels={

                "x":"Stock",

                "y":"Volatility (%)"

            },

            title="Annualized Volatility"

        )

        fig.update_traces(

            textposition="outside"

        )

        fig.update_layout(

            template="plotly_white"

        )

        fig.write_html(

            ASSETS_DIR / "volatility_comparison.html"

        )

        return fig

    ####################################################################
    # Correlation Heatmap
    ####################################################################

    def correlation(self):

        corr = self.comparison.correlation()

        fig = px.imshow(

            corr,

            text_auto=".2f",

            color_continuous_scale="RdBu_r",

            title="Correlation Matrix"

        )

        fig.update_layout(

            template="plotly_white"

        )

        fig.write_html(

            ASSETS_DIR / "correlation_heatmap.html"

        )

        return fig

    ####################################################################
    # Executive Dashboard
    ####################################################################

    def executive_dashboard(self):

        summary = self.comparison.summary()

        annual = self.comparison.annual_returns()

        volatility = self.comparison.volatility()

        fig = make_subplots(

            rows=2,

            cols=2,

            subplot_titles=(

                "Annual Return",

                "Volatility",

                "Best Performer",

                "Worst Performer"

            ),

            specs=[

                [{},{}],

                [{"type":"indicator"},{"type":"indicator"}]

            ]

        )

        ###########################################################

        fig.add_trace(

            go.Bar(

                x=annual.index,

                y=annual.values,

                name="Return"

            ),

            row=1,

            col=1

        )

        ###########################################################

        fig.add_trace(

            go.Bar(

                x=volatility.index,

                y=volatility.values,

                name="Volatility"

            ),

            row=1,

            col=2

        )

        ###########################################################

        fig.add_trace(

            go.Indicator(

                mode="number+delta",

                value=summary["Best CAGR"],

                title={

                    "text":summary["Best Performer"]

                }

            ),

            row=2,

            col=1

        )

        ###########################################################

        fig.add_trace(

            go.Indicator(

                mode="number",

                value=summary["Worst CAGR"],

                title={

                    "text":summary["Worst Performer"]

                }

            ),

            row=2,

            col=2

        )

        ###########################################################

        fig.update_layout(

            title="Market Comparison Dashboard",

            height=800,

            template="plotly_white",

            showlegend=False

        )

        fig.write_html(

            ASSETS_DIR / "market_dashboard.html"

        )

        try:

            fig.write_image(

                ASSETS_DIR / "market_dashboard.png"

            )

        except:

            pass

        fig.show()

    ####################################################################
    # Generate Everything
    ####################################################################

    def generate(self):

        self.relative_performance()

        self.annual_returns()

        self.volatility()

        self.correlation()

        self.executive_dashboard()