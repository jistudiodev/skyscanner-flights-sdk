import { SkyscannerClient } from "../node/index.mjs";

const client = new SkyscannerClient();
const items = await client.searchFlights({ origin: "SGN", destination: "SIN", departDate: "2026-12-20", maxResults: 5 });
console.log("Returned itineraries:", items.length);
