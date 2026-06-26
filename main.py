from src.fetcher import fetch_stock_data
from src.database import save_data, load_data
from src.config import DEFAULT_TICKER, DEFAULT_START_DATE
from src.utils import logger
from src.metrics import run_financial_analysis
from src.dashboard import generate_dashboard
from src.report import ReportGenerator
from src.report_renderer import HTMLReport
import webbrowser
from src.market_compare import MarketComparison
from src.market_dashboard import MarketDashboard
from src.report import ReportGenerator
from src.report_renderer import HTMLReport
from src.dashboard import generate_dashboard
from src.metrics import run_financial_analysis


def main():

    logger.info("Downloading Market Data...")

    ############################################################
    # Single Stock Analysis
    ############################################################

    df = fetch_stock_data(

        ticker=DEFAULT_TICKER,

        start=DEFAULT_START_DATE

    )

    if df.empty:

        logger.error("No market data downloaded.")

        return

    save_data(df)

    db_df = load_data()

    processed_df, summary, monthly, yearly = run_financial_analysis(db_df)

    ############################################################
    # Console Summary
    ############################################################

    print("\n" + "=" * 70)
    print("FINANCIAL MARKET ANALYTICS DASHBOARD")
    print("=" * 70)

    print(f"{'Ticker':<30}{DEFAULT_TICKER}")

    print("-" * 70)

    for key, value in summary.items():

        print(f"{key:<30}{value}")

    print("=" * 70)

    ############################################################
    # Dashboard
    ############################################################

    logger.info("Generating dashboard...")

    generate_dashboard(processed_df)

    ############################################################
    # Executive Report
    ############################################################

    logger.info("Generating HTML report...")

    report = ReportGenerator(

        ticker=DEFAULT_TICKER,

        summary=summary,

        monthly_returns=monthly,

        yearly_returns=yearly

    )

    report_data = report.generate()

    renderer = HTMLReport()

    report_path = renderer.render(report_data)

    ############################################################
    # Multi Stock Comparison
    ############################################################

    logger.info("Running market comparison...")

    comparison = MarketComparison(

        tickers=[

            "AAPL",

            "MSFT",

            "NVDA",

            "AMZN",

            "META",

            "GOOGL"

        ],

        start_date="2020-01-01"

    )

    comparison.download()

    dashboard = MarketDashboard(comparison)

    dashboard.generate()

    ############################################################

    print()

    print("=" * 70)

    print("MARKET COMPARISON")

    print("=" * 70)

    for key, value in comparison.summary().items():

        print(f"{key:<30}{value}")

    print("=" * 70)

    ############################################################

    print()

    print(f"Dashboard saved in : assets/")

    print(f"Report saved at    : {report_path}")

    logger.info("Application completed successfully.")

if __name__ == "__main__":

    main()