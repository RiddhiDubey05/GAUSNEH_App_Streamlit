import pandas as pd
import os
from datetime import date

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

def log_daily_activity(cow_id, counts):
    today = date.today().isoformat()
    total = sum(counts.values())

    if total == 0:
        return

    row = {
        "date": today,
        "eating_pct": counts["Eating"] / total,
        "walking_pct": counts["Walking"] / total,
        "resting_pct": counts["Resting"] / total
    }

    file_path = f"{DATA_DIR}/{cow_id}.csv"

    if os.path.exists(file_path):
        df = pd.read_csv(file_path)
        df = df[df["date"] != today]
        df = pd.concat([df, pd.DataFrame([row])]).tail(30)
    else:
        df = pd.DataFrame([row])

    df.to_csv(file_path, index=False)
