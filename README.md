# GenAI Trading Course

## Project Goal
Build a learning-focused trading analytics project while practicing Python, Git, GitHub, and developer workflow discipline.

## Problem This Project Solves
This project automates foundational steps in a trading workflow:
- Downloading historical market data from Yahoo Finance via yfinance
- Visualizing price behavior for faster market inspection
- Creating a base structure that can grow into strategy testing and automation

## Current Scope
- Fetch monthly price data for a sample ticker
- Plot closing prices over time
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

## Run The Project
Run the main script from the project root:

python ./src/main.py

Expected result:
- Console prints welcome text
- A matplotlib window opens with the AAPL closing-price chart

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
- Uses a single hardcoded ticker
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
