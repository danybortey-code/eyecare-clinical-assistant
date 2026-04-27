from PIL import Image, ImageFilter, ImageOps
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_image(uploaded_file):
    """
    Extract text from uploaded OCT/VFT images using basic image preprocessing.
    """

    image = Image.open(uploaded_file)

    # Convert to grayscale
    image = ImageOps.grayscale(image)

    # Increase contrast
    image = ImageOps.autocontrast(image)

    # Sharpen text
    image = image.filter(ImageFilter.SHARPEN)

    extracted_text = pytesseract.image_to_string(image)

    return extracted_text.strip()