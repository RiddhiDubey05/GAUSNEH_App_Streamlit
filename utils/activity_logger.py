import csv
import os
from datetime import datetime, timedelta

DATA_FILE = "data/activity_log.csv"
FIELDNAMES = ["timestamp", "cow_id", "activity"]

def log_activity(cow_id, activity):
    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists(DATA_FILE)

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "cow_id": cow_id,
            "activity": activity
        })

    _cleanup_old_logs()


def _cleanup_old_logs():
    if not os.path.exists(DATA_FILE):
        return

    cutoff = datetime.now() - timedelta(days=1)
    clean_rows = []

    with open(DATA_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                ts = datetime.fromisoformat(row["timestamp"])
                if ts >= cutoff:
                    clean_rows.append({
                        "timestamp": row["timestamp"],
                        "cow_id": row["cow_id"],
                        "activity": row["activity"]
                    })
            except:
                continue

    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(clean_rows)
