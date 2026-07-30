import os
import joblib
import numpy as np

# from profiling.tracing import label
from src.feature_extraction import FeatureExtractor
from src.config import DATASET_DIR, RF_MODEL

# Load Feature Extractor
extractor = FeatureExtractor()

# Load Random Forest
rf_model = joblib.load(RF_MODEL)

# Test image
# image_path = os.path.join(DATASET_DIR, "test1.jpg")

def predict_image(image_path):
    """
    Predict ASD from an image.
    """

    # Extract 256 features
    features = extractor.extract_features(image_path)

    # Random Forest expects shape (1, 256)
    features = features.reshape(1, -1)

    # Prediction
    prediction = rf_model.predict(features)[0]

    # Probability
    probability = rf_model.predict_proba(features)[0]

    labels = {
        0: "Non-Autistic",
        1: "Autistic"
    }

    confidence = np.max(probability) * 100

    return labels[prediction], confidence

# Example usage
# label, confidence = predict_image(image_path)

# print("\n==============================")
# print(" ASD Screening Result")
# print("==============================")
# print("Prediction :", label)
# print(f"Confidence : {confidence:.2f}%")





# import os

# from feature_extraction import FeatureExtractor
# from config import DATASET_DIR

# extractor = FeatureExtractor()

# image_path = os.path.join(DATASET_DIR, "test1.jpg")

# print("Image Path:", image_path)

# features = extractor.extract_features(image_path)

# print("Feature Shape:", features.shape)
# Extract 256 features
# features = extractor.extract_features(image_path)

# # Random Forest expects shape (1, 256)
# features = features.reshape(1, -1)

# # Prediction
# prediction = rf_model.predict(features)[0]

# # Probability
# probability = rf_model.predict_proba(features)[0]

# labels = {
#     0: "Non-Autistic",
#     1: "Autistic"
# }

# prediction = rf_model.predict(features)[0]
# probability = rf_model.predict_proba(features)[0]

