import os
import json
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://apis.deutschebahn.com/db-api-marketplace/apis/open-boards/v1/departures"
MAGDEBURG_HBF = "8010224"

headers = {
    "DB-Client-Id": os.getenv("DB_CLIENT_ID"),
    "DB-Api-Key": os.getenv("DB_API_KEY"),
    "Content-Type": "application/json",
    "Accept": "application/json",
}

now = datetime.now(ZoneInfo("Europe/Berlin")).replace(microsecond=0)

body = {
    "stopPlaceOrStation": {"evaNumbers": [MAGDEBURG_HBF]},
    "timeWindow": {"timeStart": now.isoformat()},
    "maxViaStops": 3,
    "maxEntriesPerTransportType": 10,
    "languages": ["deu"],
}

response = requests.post(URL, headers=headers, json=body)
print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    raise SystemExit

data = response.json()

os.makedirs("data/raw", exist_ok=True)
filename = f"data/raw/departures_{now:%Y%m%d_%H%M}.json"
with open(filename, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Saved to", filename)
print("Top-level keys:", list(data.keys()))