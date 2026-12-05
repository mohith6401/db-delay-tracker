import json
import glob
import pandas as pd


def parse_departure(dep):
    journey = dep.get("journeyInfo", {})
    transport = dep.get("transport", {})
    return {
        "departure_id": dep.get("departureId"),
        "journey_id": dep.get("journeyId"),
        "station_eva": dep.get("evaNumber"),
        "train": transport.get("journeyDescription"),
        "category": transport.get("category"),
        "train_type": transport.get("type"),
        "operator_id": transport.get("administrationId"),
        "destination_eva": journey.get("destination", {}).get("evaNumber"),
        "planned_time": dep.get("timeSchedule"),
        "actual_time": dep.get("time"),
        "time_type": dep.get("timeType"),
        "planned_platform": dep.get("platformSchedule", {}).get("name"),
        "actual_platform": dep.get("platform", {}).get("name"),
    }


files = sorted(glob.glob("data/raw/departures_*.json"))
with open(files[-1], encoding="utf-8") as f:
    data = json.load(f)

rows = [parse_departure(dep) for dep in data["departures"]]
df = pd.DataFrame(rows)

df["planned_time"] = pd.to_datetime(df["planned_time"], utc=True).dt.tz_convert("Europe/Berlin")
df["actual_time"] = pd.to_datetime(df["actual_time"], utc=True).dt.tz_convert("Europe/Berlin")
df["delay_min"] = (df["actual_time"] - df["planned_time"]).dt.total_seconds() / 60
df["platform_changed"] = df["planned_platform"] != df["actual_platform"]

pd.set_option("display.width", 200)
print(df[["train", "planned_time", "delay_min", "actual_platform", "platform_changed", "time_type"]])