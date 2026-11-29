# Playfair Open API — curl examples
# The public feed is live today, no key needed.

# Latest predictions (the live public feed)
curl https://www.playfairapp.com/markets/data.json

# One ticker's calls — filter the feed with jq
curl -s https://www.playfairapp.com/markets/data.json \
  | jq '.predictions[] | select(.ticker == "NVDA")'

# One trader's calls
curl -s https://www.playfairapp.com/markets/data.json \
  | jq '.predictions[] | select(.speaker == "Quoth the Raven")'

# Hosted /v1 endpoints (rolling out with the playground)
# curl https://api.playfairapp.com/v1/predictions?limit=10
# curl https://api.playfairapp.com/v1/traders/quoth-the-raven
# curl https://api.playfairapp.com/v1/stocks/NVDA
# curl https://api.playfairapp.com/v1/streaks
