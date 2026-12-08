/** Zero-dependency Node.js 18+ ESM SDK for JiStudio Skyscanner Flights Scraper (Apify). */
const ACTOR_ID = "jistudio~skyscanner-flights-scraper";

export class SkyscannerClient {
  constructor(apifyToken = process.env.APIFY_TOKEN || "") {
    if (!apifyToken) throw new Error("Provide apifyToken or set APIFY_TOKEN.");
    this.token = apifyToken;
  }

  async searchFlights({ origin, destination, departDate, returnDate = "", adults = 1, cabinClass = "economy", currency = "USD", market = "US", maxResults = 15 }) {
    const body = { origin, destination, departDate, adults, cabinClass, currency, market, maxResults };
    if (returnDate) body.returnDate = returnDate;
    const url = `https://api.apify.com/v2/acts/${ACTOR_ID}/run-sync-get-dataset-items?token=${encodeURIComponent(this.token)}`;
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
    return res.json();
  }
}
