from PIL import Image, ImageDraw, ImageFont
import os


def create_report_image(filename, title, lines):
    width, height = 900, 1100
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)

    try:
        title_font = ImageFont.truetype("arial.ttf", 34)
        body_font = ImageFont.truetype("arial.ttf", 24)
    except:
        title_font = ImageFont.load_default()
        body_font = ImageFont.load_default()

    y = 60
    draw.text((50, y), title, fill="black", font=title_font)

    y += 70
    for line in lines:
        draw.text((50, y), line, fill="black", font=body_font)
        y += 42

    image.save(filename)


if __name__ == "__main__":
    os.makedirs("generated_reports", exist_ok=True)

    create_report_image(
        "generated_reports/oct_sample_image.png",
        "ZEISS CIRRUS OCT REPORT",
        [
            "Patient: John Doe",
            "Age: 67",
            "",
            "Average RNFL Thickness: 77 um",
            "RNFL Symmetry: 39%",
            "",
            "Inferior RNFL thinning detected.",
            "Outside normal limits.",
            "",
            "Recommendation:",
            "Correlate with visual field testing and optic nerve exam."
        ]
    )

    create_report_image(
        "generated_reports/vft_sample_image.png",
        "HUMPHREY VISUAL FIELD REPORT",
        [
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
    )

    print("Image sample reports generated.")