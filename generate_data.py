import csv
import random
from datetime import datetime, timedelta

def generate_mock_data(filename, days=30):
    cow_ids = [f"Cow {i}" for i in range(1, 11)]
    activities = ["Grazing", "Resting", "Walking", "Eating"]
    users = ["Admin", "Caretaker_1", "Caretaker_2"]
    
    start_date = datetime.now() - timedelta(days=days)
    
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "cow_id", "activity", "user"])
        
        for day in range(days * 24): # Every hour for 30 days
            timestamp = start_date + timedelta(hours=day)
            for cow in cow_ids:
                activity = random.choice(activities)
                user = random.choice(users)
                writer.writerow([timestamp.isoformat(), cow, activity, user])

if __name__ == "__main__":
    generate_mock_data("data/activity_log.csv")
    print("30 days of mock data generated in data/activity_log.csv")
