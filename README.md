# 📈 Playfair Open API

**Every market call, scored. The verified prediction record — open to everyone.** 🚀

[![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Status](https://img.shields.io/badge/status-live-brightgreen)](https://www.playfairapp.com/markets)
[![Playground](https://img.shields.io/badge/try%20it-live%20playground-orange)](https://www.playfairapp.com/developers)

---

## 🤔 What is this?

People make market predictions everywhere — TV 📺, YouTube ▶️, Substack ✍️, X 🐦, TradingView 📊.

Nobody keeps score. **Playfair does.** ✅

Every call is captured the moment it's made, priced against the tape, and scored — win, loss, no hiding. This repo opens that record to everyone: builders, researchers, traders, and the curious. 🔓

## ⚡ Quickstart (30 seconds, no signup, no key)

```bash
curl https://www.playfairapp.com/markets/data.json
```

Real response (trimmed — the live feed carries the full record):

```json
{
  "generated_at": "2026-11-29T18:22:02Z",
  "predictions": [
    {
      "prediction": "Costco wins back its $30 dividend in 3 days: record at 1,123?",
      "speaker": "EdoLab-Markets",
      "sentiment": "Bullish",
      "ticker": "COST",
      "strategy": "Long",
      "asset_class": "Stocks",
      "date": "2026-11-29T18:06:07Z",
      "source": "tradingview",
      "url": "https://www.tradingview.com/chart/COST/ND6lTvS5-Costco-wins-back-its-30-dividend-in-3-days-record-at-1-123/"
    }
  ]
}
```

## 🔌 Endpoints

| Endpoint | What you get | Example |
|---|---|---|
| `GET /v1/predictions` | The latest scored calls 📋 | [sample](samples/predictions.json) |
| `GET /v1/traders/{slug}` | One predictor's full record 🧑‍💼 | [sample](samples/trader.json) |
| `GET /v1/stocks/{ticker}` | Every call on one ticker, pinned on its chart 🎯 | [sample](samples/stock.json) |
| `GET /v1/streaks` | Who's hot 🔥 and who's ice cold 🧊 right now | see the spec |

Full spec: [`openapi.yaml`](openapi.yaml) 📜 · Field definitions: [`docs/data-dictionary.md`](docs/data-dictionary.md) 📖

> 🚧 **Status: v0.1.** The public feed above is live today. The hosted `/v1` endpoints roll out with the playground at [playfairapp.com/developers](https://www.playfairapp.com/developers) — the samples in this repo are real excerpts from the live feed, so the shapes you see are the shapes you get.

## 🧑‍💻 Examples

- 🐚 [curl](examples/curl.sh)
- 🟨 [JavaScript](examples/javascript.js)
- 🐍 [Python](examples/python.py)

## 📚 Docs

- 🔑 [Authentication](docs/authentication.md)
- 🚦 [Rate limits](docs/rate-limits.md)
- 📖 [Data dictionary](docs/data-dictionary.md)

## 🤝 Contributing — yes, you! 🎉

This project gets better with more hands. **Every contribution matters** — a new endpoint idea 💡, a docs fix ✏️, a new language example 🌍, a bug report 🐛.

- Read [`CONTRIBUTING.md`](CONTRIBUTING.md) — it's short and friendly 😊
- Pick a [good first issue](https://github.com/Playfair-Technologies/playfair-open-api/labels/good%20first%20issue) 🌱
- Ask questions in Issues — no question is too small 💬

First PR? We'll walk you through it. Welcome aboard. 🙌

## 🗺️ Roadmap

- ✅ Public feed live
- 🔜 Hosted `/v1` endpoints + playground
- 🔜 Streaks + skills endpoints 🏆
- 🔜 Historical record back to 2021 🕰️
- 🔜 SDKs for Python and JavaScript 📦

## ⚖️ License

Apache-2.0 — see [`LICENSE`](LICENSE). Use it, build on it, ship it. 🚢

## 🔗 Links

- 🌐 [playfairapp.com](https://www.playfairapp.com)
- 📊 [People Markets — the live record](https://www.playfairapp.com/markets)
- 🛠️ [Playground](https://www.playfairapp.com/developers)

*Predictions are everywhere. Track records are nowhere. Until now.* ✨
