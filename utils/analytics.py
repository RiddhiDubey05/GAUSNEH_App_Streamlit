def health_score(row):
    score = (
        row["eating_pct"] * 0.5 +
        row["walking_pct"] * 0.3 +
        row["resting_pct"] * 0.2
    ) * 100
    return round(score, 1)

def health_status(score):
    if score >= 70:
        return "Healthy"
    elif score >= 50:
        return "Observe"
    else:
        return "ALERT"
