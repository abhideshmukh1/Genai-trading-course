# GenAI Trading Course

## Project Goal
Build a learning-focused trading analytics project while practicing Python, Git, GitHub, and developer workflow discipline.

## Problem This Project Solves
This project automates foundational steps in a trading workflow:
- Downloading historical market data from Yahoo Finance via yfinance
- Visualizing price behavior for faster market inspection
- Creating a base structure that can grow into strategy testing and automation

## Current Scope
- Fetch monthly price data for a configurable ticker (Chapter 1)
- Plot closing prices over time
- Fetch news and social media sentiment for a configurable stock query (Chapter 2)
- Generate plain-English buy/hold/sell insight from sentiment data
- Keep code simple and readable for learning and iteration

## Setup

### Prerequisites
- Python 3.10+
- Git
- A virtual environment in the project root named .venv

### Installation (Windows PowerShell)
1. Create virtual environment (if not already created):
    python -m venv .venv
2. Activate virtual environment:
    .\.venv\Scripts\Activate
3. Install dependencies:
    pip install -r requirements.txt

### Installation (Git Bash)
1. Create virtual environment (if not already created):
    python -m venv .venv
2. Activate virtual environment:
    source .venv/Scripts/activate
3. Install dependencies:
    pip install -r requirements.txt

## Chapter 1: Price Data & Visualization
Run the main script from the project root:

```bash
python src/main.py
```

Expected result:
- Console prints welcome text
- A matplotlib window opens with the AAPL closing-price chart

## Chapter 2: Sentiment Analysis Pipeline

Fetches news (and optionally tweets) for a configurable stock query, runs sentiment analysis via Hugging Face Transformers, and outputs a plain-English trading insight.

### Setup
Create a `.env` file in the project root (never commit this):
```
NEWS_API_KEY=your_newsapi_key
TWITTER_BEARER_TOKEN=your_twitter_token
USE_TWITTER=false        # set to true if you have paid X API credits
NEWS_LOOKBACK_DAYS=3     # days of news history to fetch
```

Load it and run:
```bash
set -a && source .env && set +a
python src/chapter2.py
```

### Switching Stocks
Change the query at the bottom of `src/chapter2.py`:
```python
result = run_pipeline(query="Tesla OR TSLA")
```

### Notes
- Twitter/X data requires a paid API plan. Set `USE_TWITTER=false` to run on news only.
- News window defaults to last 3 days. Adjust via `NEWS_LOOKBACK_DAYS`.

## Testing
Run tests from the project root after activating your virtual environment.

Run all tests:

python -m unittest discover -s tests -p "test_*.py"

Run only the main workflow tests:

python -m unittest tests.test_main

If you see import errors (for example, missing transformers), reinstall dependencies:

pip install -r requirements.txt

## Project Structure
- src/ - Main Python code
- data/ - Market data files
- notebooks/ - Analysis notebooks
- tests/ - Unit tests

## Limitations (Current Version)
- Chapter 2 requires paid X (Twitter) API access for tweet data (news-only mode available)
- No backtesting logic yet
- No portfolio/risk logic yet
- No CI pipeline yet

## Roadmap
1. Add configurable ticker and date range inputs
2. Add signal generation for at least one strategy
3. Add test coverage for data fetch and transformation logic
4. Add result export (CSV/plots)
5. Add cloud-ready packaging and deployment workflow

## Employer-Friendly Notes
This repository is part of a structured training journey. The focus is on clean incremental progress, disciplined commits, and clear documentation of assumptions and limitations.
