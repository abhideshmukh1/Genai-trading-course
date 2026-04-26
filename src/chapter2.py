import os
import requests
import tweepy
from datetime import datetime, timedelta, timezone
from transformers import pipeline


# =========================================================
# 1. API KEY INPUT SECTION (WHERE YOU "ENTER" KEYS)
# =========================================================
# OPTION A (RECOMMENDED): Environment variables
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
TWITTER_BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
USE_TWITTER = os.getenv("USE_TWITTER", "true").strip().lower() in {"1", "true", "yes", "y"}

# OPTION B (MANUAL TESTING ONLY - NOT RECOMMENDED)
# Uncomment below if you want to hardcode for quick testing

# NEWS_API_KEY = "PASTE_YOUR_NEWSAPI_KEY_HERE"
# TWITTER_BEARER_TOKEN = "PASTE_YOUR_X_BEARER_TOKEN_HERE"


# =========================================================
# 2. FAILSAFE VALIDATION (STOP EARLY IF KEYS ARE MISSING)
# =========================================================
if not NEWS_API_KEY:
    raise ValueError("❌ Missing NEWS_API_KEY. Set environment variable or paste in fallback section.")

if USE_TWITTER and not TWITTER_BEARER_TOKEN:
    raise ValueError("❌ Missing TWITTER_BEARER_TOKEN. Set environment variable or paste in fallback section.")


# =========================================================
# 3. GLOBAL CONFIG
# =========================================================
QUERY = "TSLA OR $TSLA OR #TSLA"  # Stock ticker query for news and tweets
NEWS_LOOKBACK_DAYS = int(os.getenv("NEWS_LOOKBACK_DAYS", "3"))

end_date_utc = datetime.now(timezone.utc)
start_date_utc = end_date_utc - timedelta(days=NEWS_LOOKBACK_DAYS)
START_DATE = start_date_utc.strftime("%Y-%m-%d")
END_DATE = end_date_utc.strftime("%Y-%m-%d")


# =========================================================
# 4. FETCH NEWS FROM NEWSAPI (LOOKBACK WINDOW)
# =========================================================
def fetch_news(query: str = QUERY, limit: int = 20):
    """
    Fetch recent news from NewsAPI with strict error handling.
    """

    url = "https://newsapi.org/v2/everything"

    params = {
        "q": query,
        "from": START_DATE,
        "to": END_DATE,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": limit,
        "apiKey": NEWS_API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            raise RuntimeError(f"NewsAPI HTTP Error: {response.status_code} | {response.text}")

        data = response.json()

        if data.get("status") != "ok":
            raise RuntimeError(f"NewsAPI Error Response: {data}")

        articles = data.get("articles", [])

        if not articles:
            print(f"⚠️ No news found between {START_DATE} and {END_DATE}.")
            return []

        return [
            a.get("title", "") + ". " + (a.get("description") or "")
            for a in articles
        ]

    except Exception as e:
        raise RuntimeError(f"❌ News fetch failed: {e}")


# =========================================================
# 5. FETCH TWEETS FROM X (TWITTER API)
# =========================================================
def fetch_tweets(query: str = QUERY, limit: int = 20):
    """
    Fetch recent tweets using X API (Tweepy v2).
    """

    if not USE_TWITTER:
        print("⚠️ Twitter fetch disabled (USE_TWITTER=false).")
        return []

    try:
        client = tweepy.Client(bearer_token=TWITTER_BEARER_TOKEN)

        response = client.search_recent_tweets(
            query=query,
            max_results=limit
        )

        if response is None:
            raise RuntimeError("X API returned empty response.")

        if not response.data:
            print("⚠️ No tweets found for today.")
            return []

        return [tweet.text for tweet in response.data]

    except tweepy.errors.HTTPException as e:
        status_code = getattr(getattr(e, "response", None), "status_code", None)
        if status_code == 402 or "402 Payment Required" in str(e):
            print("⚠️ Twitter API credits unavailable (402). Continuing with news only.")
            return []
        raise RuntimeError(f"❌ Twitter fetch failed: {e}")
    except Exception as e:
        raise RuntimeError(f"❌ Twitter fetch failed: {e}")


# =========================================================
# 6. SENTIMENT ANALYSIS (HUGGING FACE)
# =========================================================
def analyze_sentiment(texts):
    """
    Runs sentiment analysis on combined news + tweets.
    """

    if not texts:
        raise ValueError("❌ No text data provided for sentiment analysis.")

    sentiment_pipeline = pipeline("sentiment-analysis")

    results = sentiment_pipeline(texts)

    summary = {"POSITIVE": 0, "NEGATIVE": 0}

    for r in results:
        label = r["label"].upper()
        if label in summary:
            summary[label] += 1

    return summary


# =========================================================
# 7. GENERATE HUMAN-READABLE INSIGHT (2–3 SENTENCES)
# =========================================================
def generate_insight(summary, total_count):
    """
    Converts sentiment counts into trading-style insight.
    """

    if total_count == 0:
        return "No data available to generate sentiment insight."

    pos = summary["POSITIVE"]
    neg = summary["NEGATIVE"]

    ratio = pos / total_count

    if ratio > 0.6:
        sentiment = "strongly positive"
        action = "BUY bias"
    elif ratio < 0.4:
        sentiment = "negative"
        action = "SELL bias"
    else:
        sentiment = "mixed"
        action = "HOLD bias"

    return (
        f"The market sentiment is {sentiment} based on today's news and social media activity. "
        f"Positive signals: {pos}, Negative signals: {neg}. "
        f"This suggests a {action} for the stock in the short term."
    )


# =========================================================
# 8. MAIN PIPELINE FUNCTION (NO main())
# =========================================================
def run_pipeline(query: str = QUERY):
    """
    Full workflow:
    NewsAPI → X → Sentiment → Insight
    """

    print("📡 Fetching News...")
    news = fetch_news(query=query)

    print("🐦 Fetching Tweets...")
    tweets = fetch_tweets(query=query)

    combined = news + tweets

    if not news and not tweets:
        raise ValueError("❌ No data retrieved from NewsAPI or X API.")

    print(f"✅ Total records: {len(combined)}")

    print("🧠 Running sentiment analysis...")
    sentiment_summary = analyze_sentiment(combined)

    print("📊 Generating insight...\n")

    insight = generate_insight(sentiment_summary, len(combined))

    return {
        "sentiment_summary": sentiment_summary,
        "insight": insight,
        "total_records": len(combined)
    }
result = run_pipeline(query="Tesla OR TSLA OR $TSLA OR #TSLA")
print(result["insight"])

print("a")
