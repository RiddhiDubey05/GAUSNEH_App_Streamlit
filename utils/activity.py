def infer_activity(box_height, frame_height):
    ratio = box_height / frame_height

    if ratio > 0.55:
        return "Walking"
    elif ratio > 0.35:
        return "Eating"
    else:
        return "Resting"
