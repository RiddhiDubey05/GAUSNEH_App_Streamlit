import tensorflow as tf
import numpy as np
import json
from tensorflow.keras.preprocessing import image

MODEL_PATH = "model/breed_model.h5"
CLASS_PATH = "model/class_names.json"
IMG_SIZE = (224, 224)

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_PATH) as f:
    class_indices = json.load(f)

class_names = {v: k for k, v in class_indices.items()}

def predict_breed(img_path):
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    predictions = model.predict(img_array)
    predicted_class = np.argmax(predictions)
    confidence = np.max(predictions)

    return class_names[predicted_class], confidence
