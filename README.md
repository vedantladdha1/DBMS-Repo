# Indian Equity Portfolio & Risk Management Database

A DBMS project built around publicly accessible Indian equity-market data. The project demonstrates ER modeling, relational design, normalization, relational algebra, SQL querying, transactions, indexing and analytics.

## Initial data scope
- 15 NSE-listed equities across 7 sectors
- 3 years of daily OHLCV history (downloaded by the ingestion script)
- NIFTY 50 benchmark (^NSEI)
- Synthetic investors, portfolios and trades (generated separately; never presented as real investor data)

## Data provenance
Historical prices are fetched using `yfinance` from Yahoo Finance, which provides public-access market-history data for Indian NSE ticker suffixes (`.NS`). The NSE is the underlying exchange; Yahoo Finance is the retrieval interface. This is for educational use and is not investment advice. Check source terms and data availability before redistribution.

## Setup
1. Install Python 3.10+ and packages: `pip install -r requirements.txt`
2. Run `python scripts/download_market_data.py`
3. CSV outputs are written to `data/raw/`.
4. Process and load into PostgreSQL as later phases are developed.

## Project phases
1. Requirements and business rules
2. ER diagram and relational schema
3. Normalization
4. Market data acquisition and cleaning
5. PostgreSQL schema and sample synthetic data
6. Relational algebra and SQL query bank
7. Views, transactions, indexes and dashboard

## Selected securities
RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK, SBIN, ITC, HINDUNILVR, TATAMOTORS, MARUTI, SUNPHARMA, CIPLA, BAJFINANCE, ONGC, WIPRO.
