"""Data access helpers for market prices."""

import yfinance as yf


def fetch_price_data(ticker: str, period: str = "10y", interval: str = "1mo"):
    """Fetch historical OHLCV data for a ticker from Yahoo Finance."""
    return yf.download(ticker, period=period, interval=interval)
