from io import BytesIO

try:
    from reportlab.pdfgen import canvas
    REPORTLAB_AVAILABLE = True
except ImportError:
    canvas = None
    REPORTLAB_AVAILABLE = False


def build_pdf_bytes(assessment_doc: dict) -> bytes:
    """Generates the PDF report using ReportLab preserving the original report lines."""
    if not REPORTLAB_AVAILABLE:
        raise RuntimeError("reportlab is not installed in the backend Python environment.")

    score = assessment_doc["prediction"]["predicted_score"]
    category = assessment_doc["prediction"]["category"]
    plan_name = assessment_doc["study_plan"]["plan_name"]
    advice = assessment_doc["prediction"]["advice"]

    buffer = BytesIO()
    c = canvas.Canvas(buffer)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(72, 780, "AI Study Planner Report")
    c.setFont("Helvetica", 12)
    c.drawString(72, 745, f"Predicted Score: {round(score, 2)}%")
    c.drawString(72, 720, f"Category: {category}")
    c.drawString(72, 695, f"Recommended Plan: {plan_name}")
    c.drawString(72, 670, f"Study Advice: {advice}")
    c.drawString(72, 645, "Follow the recommended timetable!")

    y = 605
    c.setFont("Helvetica-Bold", 12)
    c.drawString(72, y, "Daily Study Timetable:")
    c.setFont("Helvetica", 11)
    for task in assessment_doc["study_plan"]["tasks"]:
        y -= 20
        c.drawString(84, y, f"- {task['title']} ({task['time_slot']}): {task['description']}")

    recs = assessment_doc.get("recommendations", [])
    if recs:
        y -= 30
        c.setFont("Helvetica-Bold", 12)
        c.drawString(72, y, "Personalized Recommendations:")
        c.setFont("Helvetica", 11)
        for rec in recs:
            y -= 20
            c.drawString(84, y, f"- {rec['message']}")

    c.save()
    buffer.seek(0)
    return buffer.read()
