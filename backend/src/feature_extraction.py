import os
import cv2
import numpy as np
from tensorflow.keras.models import load_model

from src.config import FEATURE_MODEL, IMAGE_SIZE


class FeatureExtractor:
    def __init__(self):
        """
        Load the trained feature model.
        """
        if not os.path.exists(FEATURE_MODEL):
            raise FileNotFoundError(
                f"Model not found:\n{FEATURE_MODEL}"
            )

        self.model = load_model(FEATURE_MODEL)
        print("✅ Feature model loaded successfully.")

    def preprocess_image(self, image_path):
        """
        Read and preprocess an image.
        """

        image = cv2.imread(image_path)

        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")

        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        image = cv2.resize(image, IMAGE_SIZE)

        image = image.astype(np.float32) / 255.0

        image = np.expand_dims(image, axis=0)

        return image

    def extract_features(self, image_path):
        """
        Extract feature vector from an image.
        """

        image = self.preprocess_image(image_path)

        features = self.model.predict(image, verbose=0)

        return features.flatten()