"""Data access helpers for market prices."""

import matplotlib.pyplot as plt
import yfinance as yf


def fetch_price_data(ticker: str, period: str = "10y", interval: str = "1mo"):
    """Fetch historical OHLCV data for a ticker from Yahoo Finance."""
    return yf.download(ticker, period=period, interval=interval)


def run_chapter1_workflow(ticker: str = "AAPL"):
    """Run Chapter 1 flow: fetch, inspect, and visualize market data."""
    data = fetch_price_data(ticker, period="10y", interval="1mo")
    if data.empty or "Close" not in data.columns:
        print(f"No price data available for ticker {ticker}.")
        return

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Close"], label="Close Price", color="blue")
    plt.title(f"{ticker} Stock Price Over Time - 10 Years")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
