import streamlit as st
import cv2
import tempfile
import numpy as np
from ultralytics import YOLO

st.set_page_config(layout="wide")
st.title("📡 Live Cow Monitor – Real-Time Detection")

# Video Selection
st.sidebar.markdown("### 🎥 Video Source")
sample_videos = {
    "Select Sample": None,
    "Calf Eating": "temp_calf_eating.mp4",
    "Cow Resting": "temp_cow_resting.mp4",
    "Cow Standing": "temp_cow_standing.mp4",
    "General Monitoring": "temp_video.mp4"
}
selected_sample = st.sidebar.selectbox("Choose a sample video:", list(sample_videos.keys()))
video_file = st.file_uploader("OR Upload your own cow video", type=["mp4", "avi", "mov"])

if video_file:
    # Save temp video
    tfile = tempfile.NamedTemporaryFile(delete=False)
    tfile.write(video_file.read())
    video_path = tfile.name
elif selected_sample != "Select Sample":
    video_path = sample_videos[selected_sample]
else:
    st.info("Please select a sample video from the sidebar or upload one to begin.")
    st.stop()

# Load YOLO model (pretrained COCO – cows = class 19)
model = YOLO("yolov8n.pt")

# Tracker (Assuming Sort is installed or available in the path)
try:
    from sort import Sort
    tracker = Sort(max_age=20, min_hits=3)
except ImportError:
    # Fallback to a simple static tracker if sort is not found
    st.warning("Sort tracker not found. Tracking may be less stable.")
    class SimpleTracker:
        def update(self, detections):
            if len(detections) == 0: return []
            return np.column_stack((detections[:, :4], np.arange(len(detections))))
    tracker = SimpleTracker()

cap = cv2.VideoCapture(video_path)
frame_box = st.empty()

# Store last positions to compute activity
cow_memory = {}
if "frame_count" not in st.session_state:
    st.session_state["frame_count"] = 0

def get_activity(prev, curr):
    dist = np.linalg.norm(np.array(prev) - np.array(curr))
    if dist < 2:
        return "Resting"
    elif dist < 10:
        return "Grazing"
    else:
        return "Walking"

def get_position(x, y, w, h):
    """Determine position in the enclosure"""
    if x < 300:
        return "Left Wing"
    elif x > 600:
        return "Right Wing"
    else:
        return "Center Area"

import csv
import os
from datetime import datetime

# Ensure data directory exists
os.makedirs("data", exist_ok=True)
DATA_FILE = "data/activity_log.csv"

# Initialize CSV if not exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "cow_id", "activity", "user"])

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (900, 500))
    height, width = frame.shape[:2]

    # YOLO Detection
    results = model(frame, conf=0.4, classes=[19], verbose=False)[0]

    detections = []
    bboxes = []
    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf)
        detections.append([x1, y1, x2, y2, conf])
        bboxes.append((x1, y1, x2, y2))

    detections = np.array(detections)
    tracks = tracker.update(detections)

    for i, track in enumerate(tracks):
        x1, y1, x2, y2, track_id = map(int, track)
        cx, cy = (x1+x2)//2, (y1+y2)//2
        w, h = x2-x1, y2-y1

        # Calf Detection Heuristic: Smaller than average cow in same frame
        avg_h = np.mean([t[3]-t[1] for t in tracks]) if len(tracks) > 0 else h
        is_calf = h < avg_h * 0.7
        label = f"Calf {track_id}" if is_calf else f"Cow {track_id}"

        # Activity & State
        if track_id in cow_memory:
            activity = get_activity(cow_memory[track_id], (cx, cy))
        else:
            activity = "Initializing"
        
        cow_memory[track_id] = (cx, cy)
        position = get_position(cx, cy, width, height)

        # Log to CSV (simulating hourly logs by taking active frames)
        if st.session_state.get("frame_count", 0) % 30 == 0: # Log every 30 frames
             with open(DATA_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow([datetime.now().isoformat(), label, activity, "LiveMonitor"])

        # Draw
        color = (0, 255, 255) if is_calf else (0, 255, 0)
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        
        # Fancy Overlay
        cv2.rectangle(frame, (x1, y1-30), (x1+200, y1), color, -1)
        cv2.putText(
            frame,
            f"{label} | {activity}",
            (x1+5, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 0),
            2
        )
        
        # Position Info
        cv2.putText(
            frame,
            f"Loc: {position}",
            (x1, y2+20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            1
        )

        # Emergency Detection
        if activity == "Resting" and is_calf:
            cv2.putText(frame, "CARE: MONITOR CALF", (x1, y2+40), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0,0,255), 1)
            if st.session_state["frame_count"] % 60 == 0:
                st.toast(f"🚩 EMERGENCY: {label} has been inactive at {position}!", icon="🚑")

    frame_box.image(frame, channels="BGR")
    st.session_state["frame_count"] = st.session_state.get("frame_count", 0) + 1

cap.release()
st.success("Live analysis complete. All cows/calves tracked and logged.")
