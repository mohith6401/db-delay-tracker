import os
import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://apis.deutschebahn.com/db-api-marketplace/apis/station-data/v2/stations"

headers = {
    "DB-Client-Id": os.getenv("DB_CLIENT_ID"),
    "DB-Api-Key": os.getenv("DB_API_KEY"),
    "Accept": "application/json",
}
params = {"searchstring": "Magdeburg*"}

response = requests.get(URL, headers=headers, params=params)
print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    raise SystemExit

data = response.json()
print("Stations found:", data["total"])

for station in data["result"]:
    for eva in station["evaNumbers"]:
        main = "(main)" if eva["isMain"] else ""
        print(station["name"], "->", eva["number"], main)