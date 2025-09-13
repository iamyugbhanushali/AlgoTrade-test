"""
data_service.py

Provides `fetch_data(symbol, start, end, interval)` which returns a pandas DataFrame
with columns: ['open', 'high', 'low', 'close', 'volume'] and a DatetimeIndex.

Usage:
    from data_service import fetch_data
    df = fetch_data("AAPL", "2020-01-01", "2025-09-10", interval="1d")

This file also contains a __main__ demo that will save sample CSVs for:
    AAPL, TSLA, BTC-USD
"""
from typing import Optional
import logging
import time

import pandas as pd
import yfinance as yf

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names to lowercase and underscores, e.g. 'Adj Close' -> 'adj_close'."""
    df = df.copy()
    df.columns = [c.lower().strip().replace(" ", "_") for c in df.columns]
    return df


def fetch_data(symbol: str, start: str, end: str, interval: str = "1d") -> pd.DataFrame:
    """
    Fetch OHLCV historical data for `symbol` from Yahoo Finance.
    Returns a DataFrame with columns: ['open','high','low','close','volume']
    """
    df = yf.download(
        tickers=symbol,
        start=start,
        end=end,
        interval=interval,
        progress=False,
        auto_adjust=True,   # Adjust prices so "Adj Close" merges into "Close"
        threads=True,
    )

    if df is None or df.empty:
        raise ValueError(f"No data returned for symbol={symbol}")

    # Flatten MultiIndex columns if present
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [c[0].lower() for c in df.columns.to_flat_index()]
    else:
        df.columns = [c.lower() for c in df.columns]

    # Keep only OHLCV
    keep = ["open", "high", "low", "close", "volume"]
    missing = [c for c in keep if c not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns {missing}. Got {list(df.columns)}")

    df = df[keep].copy()
    df.index = pd.to_datetime(df.index)
    return df

# Optional helper to save samples when running the script directly
if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(description="Download sample OHLCV CSVs using data_service.fetch_data")
    parser.add_argument("--outdir", "-o", default="data", help="Directory to save CSVs")
    parser.add_argument("--start", default="2020-01-01", help="Start date YYYY-MM-DD")
    parser.add_argument("--end", default=None, help="End date YYYY-MM-DD (default: today)")
    parser.add_argument("--interval", default="1d", help="Data interval (1d,1h,1m, etc.)")
    args = parser.parse_args()

    outdir = args.outdir
    os.makedirs(outdir, exist_ok=True)

    import datetime

    if args.end is None:
        args.end = datetime.date.today().isoformat()

    samples = ["AAPL", "TSLA", "BTC-USD"]
    for s in samples:
        try:
            df = fetch_data(s, start=args.start, end=args.end, interval=args.interval)
            fn = os.path.join(outdir, f"{s}_{args.start}_{args.end}_{args.interval}.csv")
            df.to_csv(fn, index=True)
            logging.info(f"Saved {fn} ({len(df)} rows)")
        except Exception as e:
            logging.error(f"Could not fetch/save {s}: {e}")
