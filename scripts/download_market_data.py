"""Download a manageable Indian-market dataset for the DBMS project.

Run: python scripts/download_market_data.py
Outputs: data/raw/*.csv
"""
from pathlib import Path
import yfinance as yf
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

STOCKS = {
    "RELIANCE": "Reliance Industries",
    "TCS": "Tata Consultancy Services",
    "INFY": "Infosys",
    "HDFCBANK": "HDFC Bank",
    "ICICIBANK": "ICICI Bank",
    "SBIN": "State Bank of India",
    "ITC": "ITC",
    "HINDUNILVR": "Hindustan Unilever",
    "TATAMOTORS": "Tata Motors",
    "MARUTI": "Maruti Suzuki India",
    "SUNPHARMA": "Sun Pharmaceutical Industries",
    "CIPLA": "Cipla",
    "BAJFINANCE": "Bajaj Finance",
    "ONGC": "Oil and Natural Gas Corporation",
    "WIPRO": "Wipro",
}

START = "2023-01-01"


def download_one(symbol: str, company: str) -> pd.DataFrame:
    ticker = f"{symbol}.NS"
    df = yf.download(ticker, start=START, auto_adjust=False, progress=False)
    if df.empty:
        print(f"WARNING: no data returned for {ticker}")
        return pd.DataFrame()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df = df.reset_index()
    df.insert(0, "Symbol", symbol)
    df.insert(1, "Company_Name", company)
    df.columns = [str(c).replace(" ", "_") for c in df.columns]
    out = RAW / f"{symbol}_daily.csv"
    df.to_csv(out, index=False)
    print(f"Saved {len(df)} rows: {out}")
    return df


all_rows = []
for symbol, company in STOCKS.items():
    try:
        data = download_one(symbol, company)
        if not data.empty:
            all_rows.append(data)
    except Exception as exc:
        print(f"ERROR {symbol}: {exc}")

if all_rows:
    combined = pd.concat(all_rows, ignore_index=True)
    combined.to_csv(RAW / "equity_prices_combined.csv", index=False)
    print(f"Combined dataset: {len(combined)} rows")

try:
    index_df = yf.download("^NSEI", start=START, auto_adjust=False, progress=False)
    if not index_df.empty:
        if isinstance(index_df.columns, pd.MultiIndex):
            index_df.columns = index_df.columns.get_level_values(0)
        index_df.reset_index().to_csv(RAW / "nifty50_daily.csv", index=False)
        print(f"Saved NIFTY 50 benchmark: {len(index_df)} rows")
except Exception as exc:
    print(f"ERROR downloading NIFTY 50: {exc}")

# A lightweight stock master file for the relational schema.
master = pd.DataFrame([{"Symbol": s, "Company_Name": n} for s, n in STOCKS.items()])
master.to_csv(RAW / "stock_master.csv", index=False)
print("Finished download attempt. Review logs and source files before loading into SQL.")
