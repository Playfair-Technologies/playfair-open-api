// Playfair Open API — JavaScript examples
// The public feed is live today, no key needed.

const FEED = "https://www.playfairapp.com/markets/data.json";

// Latest predictions
const feed = await (await fetch(FEED)).json();
console.log(`Feed generated at ${feed.generated_at}`);
console.log(`${feed.predictions.length} predictions in this snapshot`);

// One ticker's calls
const nvda = feed.predictions.filter((p) => p.ticker === "NVDA");
console.log(`NVDA calls: ${nvda.length}`);

// One trader's calls
const qtr = feed.predictions.filter((p) => p.speaker === "Quoth the Raven");
console.log(`Quoth the Raven calls: ${qtr.length}`);

// Hosted /v1 endpoints (rolling out with the playground)
// const res = await fetch("https://api.playfairapp.com/v1/streaks");
// const streaks = await res.json();
