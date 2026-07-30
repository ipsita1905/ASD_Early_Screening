from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime

def generate_report(prediction, confidence, output_path):

    doc = SimpleDocTemplate(output_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "<b>ASD EARLY SCREENING REPORT</b>",
            styles["Heading1"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Date:</b> {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 12))

    story.append(
        Paragraph(
            f"<b>Prediction:</b> {prediction}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Confidence:</b> {confidence:.2f}%",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 12))

    if prediction == "Autistic":

        recommendation = (
            "Consult a qualified healthcare professional for a comprehensive clinical evaluation."
        )

    else:

        recommendation = (
            "Continue regular developmental monitoring."
        )

    story.append(
        Paragraph(
            f"<b>Recommendation:</b> {recommendation}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "<b>Disclaimer:</b> This application is an AI-assisted screening tool only and is not intended to provide a medical diagnosis.",
            styles["Italic"]
        )
    )

    doc.build(story)

    return output_path