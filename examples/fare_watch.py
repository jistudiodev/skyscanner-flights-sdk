import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from skyscanner_sdk import SkyscannerClient

origin = sys.argv[1] if len(sys.argv) > 1 else "SGN"
dest = sys.argv[2] if len(sys.argv) > 2 else "SIN"
date = sys.argv[3] if len(sys.argv) > 3 else "2026-12-20"

client = SkyscannerClient()
items = client.search_flights(origin=origin, destination=dest, depart_date=date, max_results=5)
print(f"Found {len(items)} live fares for {origin} -> {dest} on {date}:")
for it in items[:5]:
    print(" -", it.get("airline") or it.get("carrier"), "|", it.get("price"), it.get("currency"))
