import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_DIR = os.path.join(BASE_DIR, "dataset", "train")
VAL_DIR = os.path.join(BASE_DIR, "dataset", "val")

# Get correct class names from train
valid_classes = set(
    folder for folder in os.listdir(TRAIN_DIR)
    if os.path.isdir(os.path.join(TRAIN_DIR, folder))
)

print("✅ Valid classes (from train):")
for c in sorted(valid_classes):
    print("-", c)

print("\n🧹 Cleaning val directory...\n")

for folder in os.listdir(VAL_DIR):
    folder_path = os.path.join(VAL_DIR, folder)

    if os.path.isdir(folder_path) and folder not in valid_classes:
        print(f"❌ Removing extra folder: {folder}")
        shutil.rmtree(folder_path)

print("\n✅ Val directory cleaned successfully!")
