from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(summary_text):

    pdf = SimpleDocTemplate(
        "report/Care_Transition_Report.pdf"
    )

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "Care Transition Efficiency & Placement Outcome Analytics",
        styles["Title"]
    )

    content.append(title)

    content.append(Spacer(1,20))

    content.append(
        Paragraph(
            summary_text,
            styles["BodyText"]
        )
    )

    pdf.build(content)

    return "report/Care_Transition_Report.pdf"