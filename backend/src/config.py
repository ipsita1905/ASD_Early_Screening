import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_DIR = os.path.join(BASE_DIR, "datasets")
MODEL_DIR = os.path.join(BASE_DIR, "models")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

IMAGE_SIZE = (224, 224)

FEATURE_MODEL = os.path.join(
    MODEL_DIR,
    "feature_model.keras"
)

RF_MODEL = os.path.join(
    MODEL_DIR,
    "random_forest.pkl"
)