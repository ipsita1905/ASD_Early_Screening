# ASD Early Screening

ASD Early Screening is an AI-assisted web application designed to support early screening for autism spectrum disorder (ASD) using a facial image. The system combines image preprocessing, feature extraction, machine learning prediction, and PDF report generation in a simple Streamlit interface.

## Project Overview

This project provides a lightweight end-to-end workflow for:
- uploading an image through a web interface
- preprocessing the image for model input
- extracting features using a trained deep learning model
- predicting whether the sample is likely to be autistic or non-autistic
- generating a downloadable PDF report

## Features

- User-friendly Streamlit interface
- Image upload and preview
- AI-based prediction with confidence score
- PDF report generation for each prediction
- Simple project structure for training, inference, and reporting

## Tech Stack

- Python 3.10+
- Streamlit
- TensorFlow / Keras
- OpenCV
- MediaPipe
- NumPy, Pandas, scikit-learn
- ReportLab
- Pillow

## Project Structure

```text
backend & frontend/
├── app/
│   ├── report.py
│   └── streamlit_app.py
├── datasets/
├── models/
├── outputs/
│   └── reports/
├── src/
│   ├── config.py
│   ├── feature_extraction.py
│   └── predict.py
├── requirements.txt
└── README.md
```

## Installation

1. Open the project folder:

```bash
cd "backend & frontend"
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the Streamlit app with:

```bash
streamlit run app/streamlit_app.py
```

Then open the local URL shown in the terminal.

## Model Setup

The application expects trained model files to be available in the models folder. Make sure the required files are placed there before running inference.

Typical files include:
- feature_model.keras
- random_forest.pkl

If your model names differ, update the paths in src/config.py accordingly.

## How the Pipeline Works

1. The user uploads an image in the Streamlit app.
2. The image is saved temporarily and passed to the prediction pipeline.
3. The feature extractor preprocesses the image and extracts a feature vector.
4. The classifier predicts the label and confidence score.
5. A PDF report is generated and made available for download.

## Output

When a prediction is completed, the app displays:
- the predicted label
- the confidence percentage
- a PDF report saved under outputs/reports

## Notes and Limitations

- This project is an AI-assisted screening tool and is not a medical diagnosis system.
- Prediction quality depends on the quality and diversity of the training data.
- For production or clinical use, the model should be trained, validated, and reviewed carefully by domain experts.

## Contribution

If you want to improve the project, you can:
- improve the model accuracy
- enhance the UI and user experience
- add better report formatting or additional analytics

For any major changes, it is recommended to discuss the idea first before implementing it.
