# 📈 Financial Market Analytics Dashboard

An end-to-end financial analytics platform built with **Python**, **SQLite**, **Yahoo Finance API**, and **Plotly** that automates stock market data ingestion, financial KPI computation, interactive dashboard generation, and executive reporting.

The application fetches historical stock market data, stores it locally using SQLite, computes key financial metrics, generates interactive dashboards, and produces professional HTML reports. It also includes multi-stock comparison with correlation analysis and market performance visualization.

---

## Features

### Automated ETL Pipeline
- Downloads historical stock data using Yahoo Finance (`yfinance`)
- Cleans and preprocesses market data
- Stores historical records in SQLite
- Modular architecture for maintainability

### Financial Analytics
Computes important financial KPIs including:

- Latest Price
- Average Price
- Highest & Lowest Price
- 52-Week High
- 52-Week Low
- Daily Returns
- Monthly Returns
- Yearly Returns
- Simple Moving Average (SMA20 & SMA50)
- Exponential Moving Average (EMA20 & EMA50)
- Rolling Volatility
- Sharpe Ratio
- Maximum Drawdown
- Compound Annual Growth Rate (CAGR)

### Interactive Dashboard

Built using Plotly.

Includes:

- Closing Price Trend
- Moving Averages
- Candlestick Chart
- Trading Volume
- Daily Returns
- Rolling Volatility

### Executive HTML Report

Automatically generates a professional report containing:

- KPI Summary
- Executive Summary
- Risk Analysis
- Growth Analysis
- Recommendation Engine
- Monthly Returns
- Yearly Returns
- Embedded Interactive Dashboard

### Multi-Stock Market Analytics

Compare multiple stocks simultaneously.

Current supported examples:

- AAPL
- MSFT
- NVDA
- META
- AMZN
- GOOGL

Market comparison includes:

- Relative Performance
- CAGR Comparison
- Annual Volatility
- Correlation Heatmap
- Best & Worst Performing Stock

---

# Project Architecture

```
                Yahoo Finance API
                        │
                        ▼
               Data Ingestion (ETL)
                        │
                        ▼
               Data Cleaning
                        │
                        ▼
                SQLite Database
                        │
                        ▼
           Financial Analytics Engine
                        │
                        ▼
           Interactive Plotly Dashboard
                        │
                        ▼
          Executive HTML Report
                        │
                        ▼
         Multi-Stock Market Comparison
```

---

# Project Structure

```
Financial-Market-Analytics-Dashboard/

│
├── assets/
│   ├── dashboard.html
│   ├── dashboard.png
│   ├── market_dashboard.html
│   ├── market_dashboard.png
│   ├── correlation_heatmap.html
│   ├── relative_performance.html
│   ├── annual_returns.html
│   └── volatility_comparison.html
│
├── data/
│   └── market.db
│
├── reports/
│   ├── report.html
│   └── report_template.html
│
├── src/
│   ├── config.py
│   ├── database.py
│   ├── fetcher.py
│   ├── metrics.py
│   ├── dashboard.py
│   ├── market_compare.py
│   ├── market_dashboard.py
│   ├── report.py
│   ├── report_renderer.py
│   └── utils.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/kanakrajarora/Financial-Market-Analytics-Dashboard.git
```

Navigate to the project

```bash
cd Financial-Market-Analytics-Dashboard
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Usage

Run

```bash
python main.py
```

The application will automatically:

- Download market data
- Store data in SQLite
- Compute financial KPIs
- Generate Plotly dashboards
- Generate executive HTML report
- Perform multi-stock comparison
- Save all visualizations

---

# Financial Metrics

| Metric | Description |
|---------|-------------|
| SMA | Simple Moving Average |
| EMA | Exponential Moving Average |
| CAGR | Compound Annual Growth Rate |
| Sharpe Ratio | Risk-adjusted return metric |
| Rolling Volatility | Annualized rolling standard deviation of returns |
| Maximum Drawdown | Largest peak-to-trough decline |
| Daily Return | Daily percentage price change |
| Monthly Return | Monthly percentage return |
| Yearly Return | Annual percentage return |

---

# Dashboard Modules

## Single Stock Dashboard

- Price Trend
- SMA20 & SMA50
- EMA20 & EMA50
- Candlestick Chart
- Trading Volume
- Rolling Volatility

---

## Market Comparison Dashboard

- Relative Performance
- CAGR Comparison
- Volatility Comparison
- Correlation Heatmap
- Best Performer
- Worst Performer

---

# Executive Report

The HTML report contains:

- Executive Summary
- KPI Cards
- Risk Analysis
- Growth Analysis
- Recommendation Engine
- Interactive Dashboard
- Monthly Performance
- Yearly Performance
- Market Comparison

---

# 🛠 Technologies Used

### Programming

- Python 3.11+

### Data Processing

- Pandas
- NumPy

### Data Source

- Yahoo Finance API (`yfinance`)

### Database

- SQLite
- SQLAlchemy

### Visualization

- Plotly
- Kaleido

### Reporting

- Jinja2

---

# Future Improvements

Potential enhancements include:

- Incremental ETL (download only new market data)
- Portfolio analytics
- Technical indicators (RSI, MACD, Bollinger Bands)
- Company fundamentals integration
- Streamlit web interface
- Docker deployment
- CI/CD with GitHub Actions
- Unit and integration tests

---

# Screenshots

## Financial Dashboard

```
assets/dashboard.png
```

---

## Market Comparison Dashboard

> Add screenshot here

```
assets/market_dashboard.png
```

---

## Correlation Heatmap

> Add screenshot here

```
assets/correlation_heatmap.png
```

---

# License

This project is released under the MIT License.

---

## Author

**Kanak Raj Arora**