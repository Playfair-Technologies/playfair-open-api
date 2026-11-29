"""Playfair Open API — Python examples.
The public feed is live today, no key needed.
"""
import requests

FEED = "https://www.playfairapp.com/markets/data.json"

# Latest predictions
feed = requests.get(FEED, timeout=30).json()
print(f"Feed generated at {feed['generated_at']}")
print(f"{len(feed['predictions'])} predictions in this snapshot")

# One ticker's calls
nvda = [p for p in feed["predictions"] if p["ticker"] == "NVDA"]
print(f"NVDA calls: {len(nvda)}")

# One trader's calls
qtr = [p for p in feed["predictions"] if p["speaker"] == "Quoth the Raven"]
print(f"Quoth the Raven calls: {len(qtr)}")

# Hosted /v1 endpoints (rolling out with the playground)
# streaks = requests.get("https://api.playfairapp.com/v1/streaks", timeout=30).json()

