<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/prediction-tracker.svg" width="860" alt="Playfair prediction tracker — live scored calls">
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/calls-tape.svg" width="880" alt="Latest scored calls">
</p>

<p align="center">
  <img src="assets/playfair-logo-black.png" width="300" alt="Playfair">
</p>

<h1 align="center">Playfair Open API</h1>

<p align="center"><strong>Every market call, scored. The verified prediction record — open to everyone.</strong> 🚀</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/typing-headline.svg" width="880" alt="Every call, scored.">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-blue" alt="License"></a>
  <a href="https://www.playfairapp.com/markets"><img src="https://img.shields.io/badge/status-live-brightgreen" alt="Status"></a>
  <a href="https://www.playfairapp.com/developers"><img src="https://img.shields.io/badge/try%20it-live%20playground-orange" alt="Playground"></a>
  <a href="https://github.com/Playfair-Technologies/playfair-open-api/wiki"><img src="https://img.shields.io/badge/docs-wiki-purple" alt="Wiki"></a>
</p>

<p align="center">
  <a href="#-quickstart-30-seconds-no-signup-no-key">Quickstart</a> ·
  <a href="#-endpoints">Endpoints</a> ·
  <a href="https://github.com/Playfair-Technologies/playfair-open-api/wiki">Wiki</a> ·
  <a href="#-contributing--yes-you-">Contributing</a> ·
  <a href="#%EF%B8%8F-roadmap">Roadmap</a> ·
  <a href="https://playfairapp.com/markets/estate_map_public_20261129.html">Data map</a>
</p>

---

## 🤔 What is this?

People make market predictions everywhere  — TV📺, video🎥, newsletters✍️, social media🐦, charting platforms📊.

Nobody keeps score. **Playfair does.** ✅

Every call is captured the moment it's made, priced against the tape, and scored — win, loss, no hiding. This repo opens that record to everyone: builders, researchers, traders, and the curious. 🔓

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/flow-diagram.svg" width="880" alt="How a prediction becomes a record">
</p>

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
      "source": "Playfair History"
    }
  ]
}
```

## 📊 The record, by the numbers

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/stats-strip.svg" width="880" alt="Playfair record by the numbers">
</p>


<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/form-table.svg" width="880" alt="Form table — live feed">
</p>

## 🎴 Live cards — one stock, every call, scored

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/tracker-nvda.svg" width="430" alt="NVDA — every call, scored">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/tracker-gld.svg" width="430" alt="GLD — every call, scored">
</p>
<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/tracker-btc.svg" width="430" alt="BTC — every call, scored">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/tracker-spy.svg" width="430" alt="SPY — every call, scored">
</p>

## 🎯 How scoring works

<p align="center">
  <img src="https://raw.githubusercontent.com/Playfair-Technologies/playfair-open-api/main/assets/scoring-explainer.svg" width="880" alt="How a call is scored — the 5 percent bar">
</p>

## 🔌 Endpoints

| Endpoint | What you get | Example |
|---|---|---|
| `GET /v1/predictions` | The latest scored calls 📋 | [sample](samples/predictions.json) |
| `GET /v1/traders/{slug}` | One predictor's full record 🧑‍💼 | [sample](samples/trader.json) |
| `GET /v1/stocks/{ticker}` | Every call on one ticker, pinned on its chart 🎯 | [sample](samples/stock.json) |
| `GET /v1/streaks` | Who's hot 🔥 and who's ice cold 🧊 right now | see the spec |

Full spec: [`openapi.yaml`](openapi.yaml) 📜 · Field definitions: [`docs/data-dictionary.md`](docs/data-dictionary.md) 📖 · Deep dives: [the Wiki](https://github.com/Playfair-Technologies/playfair-open-api/wiki) 📚

> 🚧 **Status: v0.1.** The public feed above is live today. The hosted `/v1` endpoints roll out with the playground at [playfairapp.com/developers](https://www.playfairapp.com/developers) — the samples in this repo are real excerpts from the live feed, so the shapes you see are the shapes you get.

## 🧑‍💻 Examples

- 🐚 [curl](examples/curl.sh)
- 🟨 [JavaScript](examples/javascript.js)
- 🐍 [Python](examples/python.py)

## 📚 Docs

- 🔑 [Authentication](docs/authentication.md)
- 🚦 [Rate limits](docs/rate-limits.md)
- 📖 [Data dictionary](docs/data-dictionary.md)
- 📚 [Wiki — guides, scoring, endpoint deep dives](https://github.com/Playfair-Technologies/playfair-open-api/wiki)

## 🤝 Contributing — yes, you! 🎉

This project gets better with more hands. **Every contribution matters** — a new endpoint idea 💡, a docs fix ✏️, a new language example 🌍, a bug report 🐛.

- Read [`CONTRIBUTING.md`](CONTRIBUTING.md) — it's short and friendly 😊
- Pick a [good first issue](https://github.com/Playfair-Technologies/playfair-open-api/labels/good%20first%20issue) 🌱
- Ask questions in Issues — no question is too small 💬

First PR? We'll walk you through it. Welcome aboard. 🙌

## 🗺️ Roadmap

- ✅ Public feed live
- ✅ v0.1.0 release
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
- 📚 [Wiki](https://github.com/Playfair-Technologies/playfair-open-api/wiki)
- 🗺️ [Data map — what's inside Playfair](https://playfairapp.com/markets/estate_map_public_20261129.html)

---

<p align="center">
  <img src="assets/playfair-logo-black.png" width="140" alt="Playfair">
</p>

<p align="center"><em>Every Opinion, scored. Track records by Playfair.</em> ✨</p>
