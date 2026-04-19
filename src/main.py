"""
GenAI Trading Course - Main Script
This is where we'll learn using an IDE, Python coding, GitHub. Expand to Cloud with the help of a GenAI Trading Course. Expand to Cloud.
Vision: Enhance upon existing functionality for a real world use case. Focus on one trading strategy at a time.
"""

import matplotlib.pyplot as plt

from data import fetch_price_data

def main():
    print("Welcome to GenAI trading!")
    print("Ready to analyze markets and make predictions.")

    # Start GenAI trading workflow: fetch, inspect, and visualize market data.
    ticker = "AAPL"
    data = fetch_price_data(ticker, period="10y", interval="1mo")
    if data.empty or "Close" not in data.columns:
        print("No price data available for ticker AAPL.")
        return
  
    

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Close"], label="Close Price", color="blue")
    plt.title("AAPL Stock Price Over Time - 10 Years")
    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
