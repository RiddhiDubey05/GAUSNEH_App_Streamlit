import os
import cv2
import csv
from ultralytics import YOLO
from activity import get_activity
from analytics import update_analytics, get_summary

# =========================
# PATH SETUP
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

VIDEO_PATH = os.path.join(BASE_DIR, "videos", "cow.mp4")
MODEL_PATH = os.path.join(BASE_DIR, "models", "yolov8n.pt")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

os.makedirs(OUTPUT_DIR, exist_ok=True)

CSV_PATH = os.path.join(OUTPUT_DIR, "cow_log.csv")

print("🎥 Video:", VIDEO_PATH)
print("📁 Exists:", os.path.exists(VIDEO_PATH))

# =========================
# LOAD MODEL
# =========================
model = YOLO(MODEL_PATH)

# =========================
# VIDEO CAPTURE
# =========================
cap = cv2.VideoCapture(VIDEO_PATH)
if not cap.isOpened():
    raise RuntimeError("❌ Video not found or cannot be opened")

# =========================
# CSV LOGGER
# =========================
csv_file = open(CSV_PATH, "w", newline="")
writer = csv.writer(csv_file)
writer.writerow(["Frame", "Cow", "Activity", "X1", "Y1", "X2", "Y2"])

# =========================
# ID MANAGEMENT
# =========================
cow_id_map = {}
next_id = 1

def assign_id(track_id):
    global next_id
    if track_id not in cow_id_map:
        cow_id_map[track_id] = f"Cow {next_id}"
        next_id += 1
    return cow_id_map[track_id]

frame_count = 0

# =========================
# MAIN LOOP
# =========================
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    results = model.track(
        frame,
        persist=True,
        conf=0.4,
        iou=0.5,
        tracker="botsort.yaml"
    )

    if results[0].boxes is not None:
        for box in results[0].boxes:
            cls = int(box.cls[0])
            if cls != 19:  # cow class
                continue

            track_id = int(box.id[0]) if box.id is not None else -1
            cow_name = assign_id(track_id)

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            activity = get_activity(track_id, (x1, y1, x2, y2))
            alerts = []  # future health alerts

            update_analytics(cow_name, activity, alerts)

            # Draw box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f"{cow_name} | {activity}"
            cv2.putText(frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

            writer.writerow([frame_count, cow_name, activity, x1, y1, x2, y2])

    cv2.imshow("GAUSNEH – Cow CCTV Monitoring", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# =========================
# CLEANUP
# =========================
cap.release()
csv_file.close()
cv2.destroyAllWindows()

# =========================
# FINAL SUMMARY
# =========================
summary = get_summary()

print("\n📊 DAILY COW SUMMARY")
for cow, stats in summary.items():
    print(f"\n{cow}")
    for k, v in stats.items():
        print(f"  {k}: {v}")

print(f"\n✅ CSV saved at: {CSV_PATH}")
