# Skyscanner Flights API SDK — Live Airfare Search & Fare Watch (Python / Node.js / n8n)

[![Skyscanner Flights Scraper — Live Multi-Airline Fares on Apify](https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/skyscanner-hero-v1.png)](https://apify.com/jistudio/skyscanner-flights-scraper)

Zero-dependency **Python** & **Node.js (ESM)** SDK + **CLI Fare Watch** + **n8n flight deal alert workflow** backed by [`jistudio/skyscanner-flights-scraper`](https://apify.com/jistudio/skyscanner-flights-scraper) on Apify Cloud (`$0` start fee, Pay-Per-Event from `$0.56 / 1,000` results with Store discounts).

- **Live multi-airline fares**: Direct & connecting flights, airlines, durations, layovers, cabin classes (`economy`, `premium_economy`, `business`, `first`), currencies, and booking provider links.
- **One-way & round-trip** support with flexible IATA airport codes (`SGN`, `HAN`, `SIN`, `NRT`, `LAX`, `LHR`, `JFK`, etc.).
- **Zero cookies, zero browser setup, zero pip/npm dependencies.**

---

## How It Works

<p align="center">
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/skyscanner-step1-v1.png" width="820" alt="Step 1: Configure IATA origin, destination & dates"/><br/>
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/step-arrow-down.svg" width="40" alt=""/><br/>
  <img src="https://api.apify.com/v2/key-value-stores/0J5jsCbmj4kPfyj6H/records/skyscanner-step2-v1.png" width="820" alt="Step 2: Structured flight itineraries JSON"/>
</p>

---

## Quickstart

### 1. Python SDK (Zero Dependencies)

```bash
export APIFY_TOKEN="YOUR_APIFY_API_TOKEN"
python examples/fare_watch.py SGN SIN 2026-12-20
```

```python
from python.skyscanner_sdk import SkyscannerClient

client = SkyscannerClient(apify_token="YOUR_APIFY_API_TOKEN")
flights = client.search_flights(
    origin="SGN",
    destination="SIN",
    depart_date="2026-12-20",
    adults=1,
    currency="USD",
    max_results=10,
)
for f in flights[:3]:
    print(f.get("airline"), "|", f.get("price"), f.get("currency"), "| Stops:", f.get("stops"))
```

### 2. Node.js 18+ (Zero Dependencies)

```javascript
import { SkyscannerClient } from "./node/index.mjs";

const client = new SkyscannerClient(process.env.APIFY_TOKEN);
const flights = await client.searchFlights({ origin: "LAX", destination: "NRT", departDate: "2026-12-20", maxResults: 5 });
console.log(flights);
```

---

## JiStudio Ecosystem

- **Apify Actor**: [apify.com/jistudio/skyscanner-flights-scraper](https://apify.com/jistudio/skyscanner-flights-scraper) · **Public Task**: [Live Flight Search Task](https://apify.com/jistudio)
- **GitHub Org**: [github.com/jistudiodev](https://github.com/jistudiodev)
- **License**: MIT — Independent travel research SDK; not affiliated with Skyscanner Ltd.
