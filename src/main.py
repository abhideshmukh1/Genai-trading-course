"""
GenAI Trading Course - Main Script
This is where we'll learn using an IDE, Python coding, GitHub. Expand to Cloud with the help of a GenAI Trading Course. Expand to Cloud.
Vision: Enhance upon existing functionality for a real world use case. Focus on one trading strategy at a time.
"""

from get_yfinance_data import run_chapter1_workflow

def main():
    print("Welcome to GenAI trading!")
    print("Ready to analyze markets and make predictions.")
    run_chapter1_workflow(ticker="AAPL")

if __name__ == "__main__":
    main()
