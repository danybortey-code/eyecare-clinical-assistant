from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os


def create_oct_report(filename):
    c = canvas.Canvas(filename, pagesize=letter)

    text = c.beginText(50, 750)
    text.setFont("Helvetica", 12)

    content = [
        "ZEISS CIRRUS OCT REPORT",
        "",
        "Patient: John Doe",
        "Age: 67",
        "",
        "Average RNFL Thickness: 77 µm",
        "RNFL Symmetry: 39%",
        "",
        "Inferior RNFL thinning detected.",
        "Outside normal limits.",
        "",
        "Recommendation:",
        "Correlate with visual field testing and optic nerve exam."
    ]

    for line in content:
        text.textLine(line)

    c.drawText(text)
    c.save()


def create_vft_report(filename):
    c = canvas.Canvas(filename, pagesize=letter)

    text = c.beginText(50, 750)
    text.setFont("Helvetica", 12)

    content = [
        "HUMPHREY VISUAL FIELD REPORT",
        "",
        "Patient: John Doe",
        "Age: 67",
        "",
        "Test Reliability: Good",
        "",
        "Findings:",
        "Arcuate defect present in superior field.",
        "Glaucoma hemifield test outside normal limits.",
        "",
        "Interpretation:",
        "Visual field loss consistent with glaucomatous pattern."
    ]

    for line in content:
        text.textLine(line)

    c.drawText(text)
    c.save()


if __name__ == "__main__":
    os.makedirs("generated_reports", exist_ok=True)

    create_oct_report("generated_reports/oct_sample.pdf")
    create_vft_report("generated_reports/vft_sample.pdf")

    print("Sample reports generated.")