import json
import glob

files = sorted(glob.glob("data/raw/departures_*.json"))
latest = files[-1]

with open(latest, encoding="utf-8") as f:
    data = json.load(f)

print("File:", latest)
print("Number of departures:", len(data["departures"]))
print()
print(json.dumps(data["departures"][0], indent=2, ensure_ascii=False))