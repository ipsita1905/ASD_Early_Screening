import streamlit as st
import tempfile
import os
import sys

from PIL import Image
from datetime import datetime

PROJECT_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

BACKEND_DIR = os.path.join(PROJECT_DIR, "backend")

sys.path.insert(0, BACKEND_DIR)

from src.predict import predict_image
from report import generate_report

st.set_page_config(
    page_title="ASD Early Screening",
    layout="centered"
)

st.title("🧠 ASD Early Screening System")

st.write(
    "Upload a facial image to perform AI-assisted ASD screening."
)

uploaded_file = st.file_uploader(
    "Choose an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".jpg"
    ) as temp:

        image.save(temp.name)

        temp_path = temp.name

    if st.button("Predict"):

        label, confidence = predict_image(temp_path)

        # Create reports folder
        os.makedirs("outputs/reports", exist_ok=True)

        pdf_path = os.path.join(
            "outputs",
            "reports",
            f"ASD_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        generate_report(
            label,
            confidence,
            pdf_path
        )

        st.success(f"Prediction: {label}")

        st.metric(
            "Confidence",
            f"{confidence:.2f}%"
        )

        st.progress(confidence/100)

        st.write(f"Confidence: {confidence:.2f}%")

        with open(pdf_path, "rb") as file:

            st.download_button(
                "📄 Download Report",
                file,
                file_name="ASD_Report.pdf",
                mime="application/pdf"
            )

        os.remove(temp_path)