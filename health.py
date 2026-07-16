# health.py

from collections import defaultdict

# Time counters per cow
activity_duration = defaultdict(lambda: {
    "Eating": 0,
    "Walking": 0,
    "Standing": 0,
    "Lying": 0
})

alerts = defaultdict(list)

# Thresholds (in frames ~ seconds)
NO_EAT_LIMIT = 300        # ~10 sec (adjust later)
NO_MOVE_LIMIT = 400
LYING_LIMIT = 500

def update_health(cow_name, activity):
    # Reset others, increment current
    for key in activity_duration[cow_name]:
        if key == activity:
            activity_duration[cow_name][key] += 1
        else:
            activity_duration[cow_name][key] = 0

    # ALERT CONDITIONS
    if activity_duration[cow_name]["Eating"] > NO_EAT_LIMIT:
        alerts[cow_name].append("⚠️ Not eating for long")

    if activity_duration[cow_name]["Walking"] == 0 and \
       activity_duration[cow_name]["Standing"] > NO_MOVE_LIMIT:
        alerts[cow_name].append("⚠️ No movement detected")

    if activity_duration[cow_name]["Lying"] > LYING_LIMIT:
        alerts[cow_name].append("⚠️ Excessive lying")

    return alerts[cow_name]
