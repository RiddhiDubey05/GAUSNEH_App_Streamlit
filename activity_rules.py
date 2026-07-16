def infer_activity(bbox_height_ratio):
    """
    Simple heuristic:
    - Tall bbox → standing / walking
    - Medium → eating
    - Short → sitting / resting
    """

    if bbox_height_ratio > 0.6:
        return "Standing / Walking"
    elif bbox_height_ratio > 0.35:
        return "Eating"
    else:
        return "Sitting / Resting"
