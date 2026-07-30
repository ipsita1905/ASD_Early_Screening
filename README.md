# 🧠 ASD Early Screening System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange)](https://www.tensorflow.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

A professional AI-assisted web application for the early screening of Autism Spectrum Disorder (ASD) using facial image analysis. This project is designed as a decision-support tool and is not intended to serve as a medical diagnostic system.

## 🌟 Project Overview

The ASD Early Screening System provides an end-to-end machine learning pipeline that allows users to:

- Upload a facial image through a user-friendly Streamlit interface
- Preprocess the image for model input
- Extract deep features using a pretrained EfficientNetB0-based model
- Classify the image using a trained Random Forest classifier
- View the predicted class, confidence score, and screening recommendation
- Download a PDF screening report for documentation and review

This project is well-suited for academic demonstrations, internships, and final-year machine learning projects due to its clear workflow, deployment-ready interface, and practical real-world relevance.

## ✨ Features

- 🖼️ Image upload support for JPG, JPEG, and PNG files
- ⚡ Automated image preprocessing and feature extraction
- 🤖 Machine learning-based prediction for autistic vs non-autistic classification
- 📊 Confidence score display for transparency
- 📄 PDF report generation with prediction details and disclaimer
- 🌐 Simple and intuitive web interface using Streamlit
- 📦 Modular backend architecture for easy extension and experimentation

## 🔄 System Workflow

The system follows a simple and effective workflow from image input to prediction and reporting:

```mermaid
flowchart TD
    A[👤 User uploads facial image] --> B[🧼 Image preprocessing]
    B --> C[🧠 Feature extraction using EfficientNetB0]
    C --> D[🌲 Random Forest classification]
    D --> E[📊 Display prediction and confidence]
    E --> F[📄 Generate PDF screening report]
```

## 🧠 Model Architecture

The prediction pipeline uses a hybrid approach:

1. A pretrained EfficientNetB0 feature extractor is used to obtain high-level image embeddings.
2. These embeddings are passed into a trained Random Forest classifier.
3. The classifier predicts one of two classes:
   - Autistic
   - Non-Autistic

This design combines the strengths of deep feature extraction with classical machine learning for robust prediction.

## 🔬 Prediction Pipeline

```mermaid
flowchart LR
    A[Input Image] --> B[Resize and normalize]
    B --> C[EfficientNetB0 Feature Extraction]
    C --> D[Flatten feature vector]
    D --> E[Random Forest Classifier]
    E --> F[Predicted Label + Confidence]
```

## 🛠️ Technologies Used

- Python
- TensorFlow / Keras
- EfficientNetB0
- Scikit-learn
- Random Forest
- OpenCV
- NumPy
- Streamlit
- ReportLab
- Pillow
- Joblib

## 📚 Dataset

The project uses the Autism Spectrum Disorder Multi-Modal Dataset (Image Dataset), containing binary classes:

- Autistic
- Non-Autistic

The model is trained to learn visual patterns from these labeled images for screening purposes.

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/ASD-Early-Screening.git
cd ASD-Early-Screening
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r backend/requirements.txt
```

## ▶️ Running the Application

Start the Streamlit app from the project root:

```bash
streamlit run frontend/app/streamlit_app.py
```

Then open the local URL displayed in the terminal in your browser.

## 📦 Output

The application provides:

- A predicted label: Autistic or Non-Autistic
- A confidence score in percentage
- A downloadable PDF screening report containing:
  - prediction
  - confidence score
  - recommendation
  - disclaimer

## 🗂️ Project Structure

```text
ASD-Early-Screening/
│
├── backend/
│   ├── src/
│   │   ├── config.py
│   │   ├── feature_extraction.py
│   │   ├── predict.py
│   │   └── __init__.py
│   ├── models/
│   ├── datasets/
│   ├── outputs/
│   ├── requirements.txt
│   └── .venv/
│
├── frontend/
│   └── app/
│       ├── streamlit_app.py
│       └── report.py
│
├── README.md
└── .gitignore
```

## 🚀 Future Improvements

Potential enhancements for the next version include:

- 🔍 Explainable AI for better transparency of predictions
- 🧪 Improved model performance with larger and more diverse datasets
- 📱 Mobile-friendly deployment or web app optimization
- 🧬 Multi-modal screening using text, audio, or behavioral data
- ☁️ Cloud deployment with Docker and scalable hosting

## ⚠️ Disclaimer

This application is an AI-assisted screening tool only. It is not intended to replace professional medical advice, diagnosis, or treatment. Any prediction should be reviewed by a qualified healthcare professional.

## 📄 License

This project is licensed under the MIT License.

## 👨‍💻 Author

Developed by Ipsita Das

---

If you want, I can also help you add a professional “How It Works” section with screenshots, a demo GIF, or a deployment section for GitHub Pages / Render / Streamlit Cloud.
