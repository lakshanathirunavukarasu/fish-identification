import tensorflow as tf
from PIL import Image
from app.config import IMAGE_SIZE

def preprocess_image(image: Image.Image):

    image = image.convert("RGB")
    image = image.resize(IMAGE_SIZE)

    img_array = tf.keras.utils.img_to_array(image)

    image_batch = tf.expand_dims(img_array, 0)

    return image_batch
