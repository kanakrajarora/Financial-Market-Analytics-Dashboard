from datetime import datetime


class ReportGenerator:
    """
    Generates executive summary and report data
    for the Financial Market Analytics Dashboard.
    """

    def __init__(
        self,
        ticker,
        summary,
        monthly_returns,
        yearly_returns,
    ):

        self.ticker = ticker
        self.summary = summary
        self.monthly_returns = monthly_returns
        self.yearly_returns = yearly_returns

    ####################################################################
    # Executive Summary
    ####################################################################

    def executive_summary(self):

        latest = self.summary["Latest Price"]

        cagr = self.summary["CAGR"]

        sharpe = self.summary["Sharpe Ratio"]

        drawdown = abs(
            self.summary["Maximum Drawdown"]
        ) * 100

        summary = []

        summary.append(
            f"{self.ticker} closed at ${latest:.2f}."
        )

        summary.append(
            f"The stock achieved a CAGR of {cagr:.2f}% over the selected period."
        )

        summary.append(
            f"Risk-adjusted performance produced a Sharpe Ratio of {sharpe:.2f}."
        )

        summary.append(
            f"The maximum historical drawdown was {drawdown:.2f}%."
        )

        return summary

    ####################################################################
    # Risk Analysis
    ####################################################################

    def risk_analysis(self):

        sharpe = self.summary["Sharpe Ratio"]

        drawdown = abs(
            self.summary["Maximum Drawdown"]
        )

        messages = []

        if sharpe >= 1.5:

            messages.append(
                "Excellent risk-adjusted performance."
            )

        elif sharpe >= 1:

            messages.append(
                "Good risk-adjusted performance."
            )

        elif sharpe >= 0.5:

            messages.append(
                "Moderate risk-adjusted performance."
            )

        else:

            messages.append(
                "Weak risk-adjusted performance."
            )

        if drawdown > 0.40:

            messages.append(
                "Historical downside risk has been high."
            )

        elif drawdown > 0.25:

            messages.append(
                "Moderate historical downside risk."
            )

        else:

            messages.append(
                "Historical downside risk has remained relatively controlled."
            )

        return messages

    ####################################################################
    # Growth Analysis
    ####################################################################

    def growth_analysis(self):

        cagr = self.summary["CAGR"]

        messages = []

        if cagr > 25:

            messages.append(
                "Exceptional long-term growth."
            )

        elif cagr > 15:

            messages.append(
                "Strong long-term growth."
            )

        elif cagr > 8:

            messages.append(
                "Stable long-term appreciation."
            )

        else:

            messages.append(
                "Limited long-term growth."
            )

        latest_year = self.yearly_returns.dropna()

        if len(latest_year):

            last = latest_year.iloc[-1] * 100

            messages.append(
                f"Most recent annual return was {last:.2f}%."
            )

        return messages

    ####################################################################
    # Recommendation Engine
    ####################################################################

    def recommendation(self):

        sharpe = self.summary["Sharpe Ratio"]

        cagr = self.summary["CAGR"]

        drawdown = abs(
            self.summary["Maximum Drawdown"]
        )

        score = 0

        if sharpe > 1:

            score += 2

        elif sharpe > 0.5:

            score += 1

        if cagr > 20:

            score += 2

        elif cagr > 10:

            score += 1

        if drawdown < 0.25:

            score += 2

        elif drawdown < 0.40:

            score += 1

        if score >= 5:

            return "Strong Long-Term Candidate"

        if score >= 3:

            return "Moderate Long-Term Candidate"

        return "Requires Further Evaluation"

    ####################################################################
    # Build Report Data
    ####################################################################

    def generate(self):

        return {

            "generated_at":

                datetime.now().strftime(
                    "%d %B %Y %H:%M"
                ),

            "ticker":

                self.ticker,

            "summary":

                self.summary,

            "monthly":

                self.monthly_returns.tail(12),

            "yearly":

                self.yearly_returns,

            "executive":

                self.executive_summary(),

            "risk":

                self.risk_analysis(),

            "growth":

                self.growth_analysis(),

            "recommendation":

                self.recommendation()

        }