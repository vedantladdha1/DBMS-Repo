# Indian Equity Portfolio & Risk Analytics Platform

An end-to-end academic project combining **Database Management Systems (DBMS)** and **Computational Data Science (CDS)** to build a reproducible analytics platform for Indian equities.

The system stores market data and portfolio records in a normalized relational database, exposes the data through analytical SQL, and applies statistical and machine-learning methods to study asset behaviour, portfolio risk, diversification and performance.

> **Project status:** In progress. This README describes the target design and execution plan. Results, model scores and dashboard capabilities should be added only after they have been implemented and validated.

## 1. Project objectives

### DBMS objectives
- Translate financial and portfolio-management requirements into entities, relationships and business rules.
- Design an ER model and convert it into a normalized relational schema (target: 3NF where appropriate).
- Implement PostgreSQL tables with primary keys, foreign keys, CHECK/UNIQUE/NOT NULL constraints and appropriate indexes.
- Demonstrate relational algebra concepts through equivalent SQL queries.
- Use joins, CTEs, subqueries, window functions, views, transactions and query-plan analysis with EXPLAIN ANALYZE.

### CDS objectives
- Build a reproducible data pipeline for historical Indian equity prices.
- Perform data validation, exploratory analysis and feature engineering.
- Calculate returns, volatility, drawdowns, correlations and portfolio-level risk measures.
- Use PCA to study common market factors and reduce correlated feature dimensions.
- Apply clustering to group securities by return/risk behaviour.
- Use anomaly detection to flag unusual return or volume observations for investigation.
- Compare portfolio construction approaches and evaluate them on a strictly out-of-sample period.

### Business objective
Provide a transparent research tool that helps users explore portfolio composition, historical behaviour, risk and alternative weighting strategies. This is an educational analytics project, not an investment recommendation.

## 2. Initial data scope

- 15 NSE-listed equities spanning multiple sectors.
- NIFTY 50 as a market benchmark (ticker: ^NSEI).
- Approximately 3 years of daily OHLCV history, subject to source availability.
- Synthetic investors, portfolios and trades for demonstrating database operations. Synthetic records must always be labelled as synthetic and never represented as real client data.

Initial equity universe:

RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK, SBIN, ITC, HINDUNILVR, TATAMOTORS, MARUTI, SUNPHARMA, CIPLA, BAJFINANCE, ONGC, WIPRO.

### Data provenance
Historical price data is retrieved through yfinance from Yahoo Finance using NSE ticker suffixes (.NS). Yahoo Finance is the retrieval interface; NSE is the underlying exchange. The benchmark ticker is ^NSEI. Source availability, adjusted-price behaviour, missing dates and corporate-action handling must be checked during ingestion.

Do not describe Yahoo Finance as an official NSE API. Record retrieval date, ticker, date range, source and data-quality checks. Review source terms before redistributing data.

## 3. Target architecture

~~~text
Yahoo Finance / public market data
              |
              v
     Python ingestion pipeline
     (download, validate, clean)
              |
              v
       Raw CSV / processed data
              |
              v
        PostgreSQL database
   (normalized relational + analytics)
              |
       +------+------+
       |             |
       v             v
   SQL analysis   Python CDS pipeline
   views/queries  EDA, features, PCA,
                  clustering, risk models
       |             |
       +------+------+
              |
              v
       Analytics dashboard
       charts, filters, SQL insights
~~~

**Proposed stack**
- Database: PostgreSQL
- Data ingestion and analysis: Python, pandas, NumPy
- CDS: scikit-learn, statsmodels, SciPy
- Data source interface: yfinance
- Database connectivity: SQLAlchemy and psycopg
- Dashboard: Streamlit (or the existing dashboard framework if already implemented)
- Visualization: Plotly
- Documentation: Markdown and ER diagrams

Keep database credentials in environment variables. Commit .env.example, never a real .env file or password.

## 4. Proposed database design

The final ER diagram and schema must be created from business rules, not copied blindly from this list. A reasonable starting model is:

| Table | Purpose | Important fields (illustrative) |
|---|---|---|
| dim_asset | Security master | asset_id, symbol, company_name, sector, exchange |
| fact_asset_prices | Daily market observations | asset_id, trade_date, open, high, low, close, adj_close, volume |
| fact_asset_returns | Derived asset returns | asset_id, trade_date, daily_return, log_return |
| dim_investor | Demonstration investor records | investor_id, investor_name, created_at |
| dim_portfolio | Portfolio master | portfolio_id, investor_id, portfolio_name, strategy |
| fact_portfolio_weights | Asset weights by portfolio/date | portfolio_id, asset_id, effective_date, weight |
| fact_portfolio_trades | Synthetic trade ledger | trade_id, portfolio_id, asset_id, trade_date, side, quantity, price |
| fact_portfolio_daily | Daily portfolio valuation/returns | portfolio_id, trade_date, portfolio_value, portfolio_return |
| fact_portfolio_performance | Period-level performance metrics | portfolio_id, period, total_return, annualized_return, volatility, sharpe_ratio |
| fact_tail_risk | Tail-risk measurements | portfolio_id, as_of_date, confidence_level, VaR, CVaR |
| fact_risk_contribution | Asset-level risk contribution | portfolio_id, asset_id, as_of_date, risk_contribution |
| fact_active_weight | Active weight against benchmark/target | portfolio_id, asset_id, as_of_date, active_weight |

Use composite unique constraints where the natural grain requires them (for example, one price row per asset and trading date). Define delete/update behaviour deliberately. Avoid storing values that can be derived unless there is a documented performance or audit reason.

Distinguish master/dimension data, sourced observations, derived analytical facts and synthetic demonstration data.

## 5. Step-by-step execution plan

Complete each phase in order. Keep this README and docs/implementation_status.md updated as work progresses.

### Phase 1 — Requirements and business rules
1. Define user stories: inspect an asset, compare assets, create a sample portfolio, inspect holdings and compare strategies.
2. Specify the grain of every table.
3. Write business rules for valid weights, trade sides, positive quantities/prices, unique daily prices and portfolio ownership.
4. Document assumptions, limitations and what is synthetic.

**Deliverables:** docs/problem_statement.md, docs/requirements.md, docs/business_rules.md.

### Phase 2 — ER modelling and relational design
1. Identify entities, attributes, primary keys and foreign keys.
2. Draw the ER diagram with cardinalities and optional/mandatory relationships.
3. Convert the ER model into relational schemas.
4. Explain functional dependencies and normalization through 1NF, 2NF and 3NF.
5. Document any intentional denormalization in analytical tables.

**Deliverables:** docs/er_diagram.png (or editable source), docs/schema.md, docs/normalization.md.

### Phase 3 — Data acquisition and quality checks
1. Make the ticker universe configurable.
2. Download daily OHLCV data and the NIFTY 50 benchmark.
3. Save untouched source extracts under data/raw/; never silently overwrite raw files.
4. Validate schema, date range, duplicate keys, nulls, non-positive prices, impossible OHLC relationships and missing trading days.
5. Standardize dates, symbols and numeric types; document adjusted versus unadjusted prices.
6. Produce a data-quality report and reproducible processed dataset.

**Deliverables:** ingestion scripts, data/raw/, data/processed/, docs/data_sources.md, reports/data_quality_report.md.

### Phase 4 — PostgreSQL implementation
1. Provide database setup instructions and an environment-variable template.
2. Write ordered SQL scripts for schema creation, constraints, indexes and seed data.
3. Load asset master data and price observations using repeatable, idempotent loading logic.
4. Generate clearly labelled synthetic investors, portfolios, holdings and trades.
5. Add validation queries to reconcile source row counts with loaded records.
6. Ensure scripts run from a clean database and document their execution order.

**Deliverables:** ordered SQL scripts, loading scripts, docs/database_setup.md.

### Phase 5 — DBMS coursework demonstrations
Create a curated SQL query bank with comments and expected interpretation. Include:
1. Basic SELECT, filtering, sorting and aggregation.
2. Inner, left and self joins.
3. GROUP BY, HAVING, nested queries and correlated subqueries.
4. CTEs and window functions (rank, moving average, lag/lead, rolling volatility).
5. Views and materialized views where justified.
6. Relational algebra expressions and equivalent SQL.
7. Insert/update/delete operations and multi-statement transactions.
8. Commit, rollback and constraint-violation demonstrations.
9. Index design and before/after query-plan comparison using EXPLAIN ANALYZE.
10. At least one example whose output is explained in business terms.

**Deliverables:** sql/queries/, docs/relational_algebra.md, docs/transactions.md, docs/indexing_and_optimization.md.

### Phase 6 — CDS exploratory analysis and feature engineering
1. Load analysis data from PostgreSQL rather than maintaining a separate inconsistent source of truth.
2. Explore price, return and volume distributions.
3. Calculate simple and log returns, rolling volatility, drawdown, moving averages and liquidity proxies.
4. Inspect missingness, outliers, skewness and correlations.
5. Avoid look-ahead leakage: features at time t may only use information available at or before t.
6. Document transformations and time periods used.

**Deliverables:** notebooks or scripts under notebooks/ and src/analytics/, plus EDA figures and a methodology note.

### Phase 7 — Statistical and machine-learning analysis

**A. PCA — common market factors**
- Standardize an appropriate return/feature matrix.
- Fit PCA on the training period only.
- Report explained variance and component loadings.
- Interpret leading components cautiously as statistical factors, not automatically as economic causes.

**B. Asset clustering**
- Cluster assets using risk/return and correlation-derived features.
- Compare K-Means with at least one alternative such as hierarchical clustering.
- Select cluster count using silhouette score and domain interpretability.
- Profile clusters by volatility, return, drawdown and sector mix.

**C. Anomaly detection**
- Use Isolation Forest or a robust statistical baseline to flag unusual return/volume observations.
- Review flagged observations against source data and market context.
- Treat flags as candidates for investigation, not proof of fraud or data errors.

**D. Portfolio risk and construction**
- Compare equal-weight and constrained-weight portfolios.
- Include practical constraints such as non-negative weights, maximum asset weight and weights summing to one.
- Calculate annualized return, volatility, Sharpe ratio, maximum drawdown, Value at Risk and Conditional Value at Risk.
- Explain assumptions behind the risk-free rate, annualization and VaR/CVaR method.
- Use chronological train/validation/test or walk-forward evaluation; never randomly shuffle time-series observations.
- Fit scalers, PCA and model parameters only on training data for each evaluation window.

**Deliverables:** reproducible scripts/notebooks, model evaluation tables, charts and docs/model_methodology.md.

### Phase 8 — Dashboard and application
Build a dashboard that reads from the database or a documented API. Include:
1. Market overview and benchmark performance.
2. Asset explorer with price, return, volatility and volume.
3. Correlation heatmap and PCA explained-variance view.
4. Asset cluster profiles.
5. Portfolio holdings and allocation charts.
6. Strategy comparison (equal-weight versus constrained portfolio).
7. Risk panel: volatility, drawdown, VaR, CVaR and risk contribution.
8. SQL insights page with safe, parameterized example queries.

Do not expose unrestricted database credentials or an unauthenticated write endpoint. If a SQL workbench is included, restrict it to read-only queries by default and document that it is intended for local academic use.

**Deliverables:** dashboard source, screenshots, run instructions and docs/dashboard_guide.md.

### Phase 9 — Testing, reproducibility and final report
1. Add unit tests for return calculations, portfolio weights, risk metrics and data validation.
2. Add database tests for keys, constraints, uniqueness and referential integrity.
3. Test ingestion and loading from a clean environment.
4. Record package versions and random seeds.
5. Verify dashboard numbers reconcile with SQL/Python outputs.
6. Document limitations, assumptions and future improvements.
7. Capture only measured results in the final report and CV bullets.

**Deliverables:** tests/, reports/final_report.md, dashboard screenshots and final presentation.

## 6. Suggested repository structure

~~~text
DBMS-Repo/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── problem_statement.md
│   ├── requirements.md
│   ├── business_rules.md
│   ├── er_diagram.png
│   ├── schema.md
│   ├── normalization.md
│   ├── relational_algebra.md
│   ├── data_sources.md
│   ├── database_setup.md
│   ├── transactions.md
│   ├── indexing_and_optimization.md
│   └── model_methodology.md
├── sql/
│   ├── 01_create_schema.sql
│   ├── 02_constraints_indexes.sql
│   ├── 03_seed_reference_data.sql
│   ├── 04_load_market_data.sql
│   └── queries/
├── scripts/
│   ├── download_market_data.py
│   ├── validate_market_data.py
│   ├── load_database.py
│   └── generate_synthetic_portfolios.py
├── src/
│   ├── db/
│   ├── ingestion/
│   ├── features/
│   ├── analytics/
│   └── portfolio/
├── notebooks/
├── dashboard/
├── reports/
└── tests/
~~~

This is the target structure. Mark directories and files complete only after they exist and have been tested.

## 7. Reproducibility and setup

### Prerequisites
- Python 3.10+
- PostgreSQL 15+ (or a compatible supported version)
- Git

### Initial setup
~~~bash
git clone https://github.com/vedantladdha1/DBMS-Repo.git
cd DBMS-Repo

python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
~~~

### Download the initial market dataset
~~~bash
python scripts/download_market_data.py
~~~

The existing ingestion workflow is intended to write source CSVs to data/raw/. Confirm the output and data-quality report before proceeding to database loading.

### Database configuration
Create a local PostgreSQL database and configure connection values through environment variables. Use .env.example as a template; never commit credentials. Add exact schema migration/loading commands here when those scripts are implemented.

## 8. Evaluation criteria

| Area | Evidence |
|---|---|
| Data engineering | Reproducible download, validation and loading pipeline |
| DBMS design | ER diagram, relational schema, normalization and constraints |
| SQL proficiency | Query bank covering joins, subqueries, CTEs, windows and aggregation |
| Transaction management | Reproducible commit/rollback and integrity examples |
| Performance | Index rationale and measured query-plan comparison |
| CDS | EDA, feature engineering, PCA, clustering and anomaly analysis |
| Portfolio analytics | Out-of-sample strategy comparison and risk metrics |
| Application | Working dashboard connected to the database |
| Quality | Tests, documented assumptions and reproducible setup |

## 9. Resume positioning

**Suggested project title:** Indian Equity Portfolio & Risk Analytics Platform

**Suggested resume description (edit after implementation):**

Designed a PostgreSQL-based financial analytics database for NSE equities, integrating Python market-data pipelines, normalized relational modelling and SQL analytics with a CDS workflow for PCA, asset clustering, anomaly detection and out-of-sample portfolio risk evaluation.

Add quantified bullets only after measuring final dataset size, query performance, model metrics and portfolio results. Do not use target outcomes as achieved results.

## 10. Limitations and responsible use

- Historical performance does not guarantee future performance.
- This project is for academic and technical demonstration, not personalized investment advice.
- Public market-data sources may have delays, gaps, adjustments or usage restrictions.
- Synthetic investor, portfolio and trade data is for demonstrating DBMS operations only.
- Backtests are sensitive to data quality, transaction-cost assumptions, survivorship bias and look-ahead bias. Document these limitations in every performance comparison.

## 11. Development checklist

- [ ] Requirements and business rules documented
- [ ] ER diagram and relational schema reviewed
- [ ] Normalization and functional dependencies documented
- [ ] Market data downloaded and validated
- [ ] PostgreSQL schema and constraints implemented
- [ ] Synthetic sample data clearly labelled
- [ ] Relational algebra and SQL query bank completed
- [ ] Transactions, indexes and query plans demonstrated
- [ ] EDA and feature engineering completed
- [ ] PCA, clustering and anomaly detection evaluated
- [ ] Portfolio risk and out-of-sample comparison completed
- [ ] Dashboard connected and reconciled with database outputs
- [ ] Tests and final report completed
- [ ] Resume bullets updated with verified results
