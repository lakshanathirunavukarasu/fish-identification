import tensorflow as tf
import numpy as np
from keras.models import load_model
from app.utils.labels import CLASS_NAMES
from app.config import MODEL_PATH

model = load_model(MODEL_PATH)

def predict_species(image_batch):

    predictions = model.predict(image_batch)
    score = tf.nn.softmax(predictions[0])

    class_index = np.argmax(score)
    confidence = float(np.max(score)) * 100

    return {
        "species": CLASS_NAMES[class_index],
        "confidence": round(confidence, 2)
    }
