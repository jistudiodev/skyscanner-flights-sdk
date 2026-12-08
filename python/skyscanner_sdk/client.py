"""Zero-dependency Python SDK for JiStudio Skyscanner Flights Scraper on Apify Cloud."""
import json
import os
import urllib.parse
import urllib.request

ACTOR_ID = "jistudio~skyscanner-flights-scraper"


class SkyscannerClient:
    def __init__(self, apify_token: str | None = None, timeout: int = 90):
        self.token = apify_token or os.environ.get("APIFY_TOKEN", "")
        if not self.token:
            raise ValueError("Provide apify_token or set APIFY_TOKEN environment variable.")
        self.timeout = timeout

    def search_flights(
        self,
        origin: str,
        destination: str,
        depart_date: str,
        return_date: str = "",
        adults: int = 1,
        cabin_class: str = "economy",
        currency: str = "USD",
        market: str = "US",
        max_results: int = 15,
    ) -> list[dict]:
        payload = {
            "origin": origin.upper(),
            "destination": destination.upper(),
            "departDate": depart_date,
            "adults": adults,
            "cabinClass": cabin_class,
            "currency": currency.upper(),
            "market": market.upper(),
            "maxResults": max_results,
        }
        if return_date:
            payload["returnDate"] = return_date
        qs = urllib.parse.urlencode({"token": self.token})
        url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?{qs}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
