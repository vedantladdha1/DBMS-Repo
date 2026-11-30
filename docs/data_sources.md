# Data sources and acquisition

## Primary market data for this prototype
- Retrieval: Yahoo Finance through the `yfinance` Python library.
- NSE symbols use the `.NS` suffix.
- Benchmark: NIFTY 50 index symbol `^NSEI`.
- Data fields requested: Date, Open, High, Low, Close, Adjusted Close, Volume.

## Independent exchange source
NSE publishes daily equity reports and UDiFF bhavcopies through its All Reports portal: https://www.nseindia.com/all-reports . These are useful for validating or replacing the prototype feed in a future iteration.

## Public dataset alternative
A public repository with broad historical Indian market data is https://github.com/aswinv90/indian-market-historical-data . It describes NSE/BSE equities, indices and corporate-action datasets. Before using or redistributing files, review its license, source provenance and file layout.

## Data integrity notes
- Prices and volumes are market observations; investor, portfolio and trade records in this project will be synthetic.
- Do not interpret the sample portfolio outputs as recommendations.
- Preserve the retrieval date and source metadata for reproducibility.
